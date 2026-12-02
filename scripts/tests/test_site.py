"""Build-time checks for the generated site. Run: python -m unittest discover -s scripts/tests -v"""
import html
import importlib.util
import json
import re
import subprocess
import sys
import unittest
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit

import html5lib
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import denylist  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
SITE = ROOT / "site"
CONTENT = ROOT / "content"
# Reference pages, from toc.yml's reading order per band (D-020): new pages are checked without editing the tests.
REFERENCE_PAGES = [f"{pid}.html" for band in (yaml.safe_load((CONTENT / "toc.yml").read_text(encoding="utf-8")).get("pages") or {}).values()
                   for pid in band or []]


class Generated(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        subprocess.run([sys.executable, str(SITE / "generate.py")], check=True, capture_output=True)
        cls.toc = yaml.safe_load((CONTENT / "toc.yml").read_text(encoding="utf-8"))

    def test_expected_pages_exist(self):
        for name in ("index.html", "workflow-catalog.html", "glossary.html", "references.html", "404.html", *REFERENCE_PAGES):
            self.assertTrue((SITE / name).exists(), name)

    def test_no_page_links_to_or_names_the_series(self):
        spec = importlib.util.spec_from_file_location("citation_gate", ROOT / "scripts/check_citations.py")
        gate = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(gate)
        built = (list(SITE.glob("*.html")) + list(SITE.glob("*.txt")) + list(SITE.glob("*.xml")) + [SITE / "search-index.json"]
                 + list((SITE / "diagrams").glob("*.svg")) + list((SITE / "data").glob("*")))
        for page in built:
            text = page.read_text(encoding="utf-8")
            for pat in gate.DISCONNECTED:
                self.assertIsNone(pat.search(text), f"{page.name} links to or names the series (D-019)")

    def test_documentation_layout(self):
        """D-020: header tabs, left navigation, content, On this page, previous and next."""
        for name in ("workflow-catalog.html", "glossary.html", "references.html", *REFERENCE_PAGES):
            source = (SITE / name).read_text(encoding="utf-8")
            with self.subTest(page=name):
                self.assertEqual(source.count('<main id="content"'), 1)
                self.assertIn('class="skip" href="#content"', source)
                self.assertIn('aria-label="Sections"', source)
                self.assertIn('aria-label="Pages in this section"', source)
                sidenav = re.search(r'<nav class="sidenav".*?</nav>', source, re.S).group(0)
                self.assertEqual(sidenav.count('aria-current="page"'), 1)
                self.assertIn('aria-label="Breadcrumb"', source)
                self.assertIn('aria-label="Previous and next page"', source)
                for target in re.findall(r'<nav class="onpage".*?</nav>', source, re.S)[:1]:
                    for hid in re.findall(r'href="#([^"]+)"', target):
                        self.assertEqual(source.count(f'id="{hid}"'), 1, hid)
        home = (SITE / "index.html").read_text(encoding="utf-8")
        self.assertIn('aria-label="Choose a section"', home)
        self.assertNotIn('class="onpage"', home)

    def test_internal_links_resolve(self):
        pages = list(SITE.glob("*.html"))
        ids_by_page = {p.name: set(re.findall(r'id="([^"]+)"', p.read_text(encoding="utf-8"))) for p in pages}
        catalog = yaml.safe_load((CONTENT / "workflows/catalog.yml").read_text(encoding="utf-8"))
        ids_by_page["workflow-catalog.html"].update(w["id"] for w in catalog["workflows"])
        for p in pages:
            for href in re.findall(r'href="([^"]+)"', p.read_text(encoding="utf-8")):
                url = urlsplit(href)
                if url.scheme or url.netloc or (url.path and not url.path.endswith(".html")):
                    continue
                target = Path(url.path).name if url.path else p.name
                self.assertIn(target, ids_by_page, f"{p.name} -> {href}")
                if url.fragment:
                    self.assertIn(unquote(url.fragment), ids_by_page[target], f"{p.name} -> {href}")

    def test_home_page_parses_and_carries_the_map(self):
        parser = html5lib.HTMLParser(namespaceHTMLElements=False)
        doc = parser.parse((SITE / "index.html").read_text(encoding="utf-8"))
        figures = [el.get("data-diagram") for el in doc.iter() if el.tag == "figure"]
        self.assertEqual(figures, ["ai-sdlc-map", "ai-sdlc-adoption-path"])
        self.assertFalse([error for error in parser.errors if error[1] == "unexpected-start-tag-implies-end-tag"])

    def test_every_link_label_is_on_the_map_and_linked_once(self):
        spec = importlib.util.spec_from_file_location("build_map", CONTENT / "diagrams/map/build_map.py")
        build_map = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(build_map)
        links = yaml.safe_load((CONTENT / "diagrams/map/links.yml").read_text(encoding="utf-8"))
        build_map.page_map({label: "#x" for label in links})
        self.assertEqual(build_map.LINKED, set(links))
        home = (SITE / "index.html").read_text(encoding="utf-8")
        labels = re.findall(r'<a class="maplink" href="[^"]+" aria-label="([^"]+)"', home)
        self.assertEqual(sorted(html.unescape(label) for label in labels), sorted(" ".join(label.split()) for label in links))
        self.assertEqual(home.count('class="maplabel"'), len(links))

    def test_every_enablement_bullet_is_linked_to_its_page(self):
        # Band 4 was plain labels until 1.8.0; now every bullet opens the page whose map_box it is.
        spec = importlib.util.spec_from_file_location("build_map", CONTENT / "diagrams/map/build_map.py")
        build_map = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(build_map)
        links = yaml.safe_load((CONTENT / "diagrams/map/links.yml").read_text(encoding="utf-8"))
        bullets = [b for items in build_map.ENABLEMENT.values() for b in items]
        build_map.page_map(links)
        boxes = {}
        for page in (CONTENT / "pages/enablement").glob("*.md"):
            meta = yaml.safe_load(page.read_text(encoding="utf-8").split("---")[1])
            boxes[meta["map_box"]] = f"{meta['id']}.html"
        for bullet in bullets:
            self.assertIn(bullet, build_map.LINKED, bullet)
            self.assertEqual(links[bullet], boxes.get(bullet), bullet)
        self.assertEqual(set(boxes), set(bullets))
        for title in build_map.ENABLEMENT:
            self.assertNotIn(title.upper(), links, "column titles stay plain labels")

    def test_every_context_chip_is_linked_to_its_page(self):
        # Band 1 was plain labels (two chips opened catalog rows) until 1.9.0; now every chip, and
        # "risk tier" in the band note, opens the page whose map_box names it. A page with two boxes
        # names both, joined by " · "; a parenthesis after the label describes where it sits.
        spec = importlib.util.spec_from_file_location("build_map", CONTENT / "diagrams/map/build_map.py")
        build_map = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(build_map)
        links = yaml.safe_load((CONTENT / "diagrams/map/links.yml").read_text(encoding="utf-8"))
        boxes = {}
        for page in (CONTENT / "pages/context").glob("*.md"):
            meta = yaml.safe_load(page.read_text(encoding="utf-8").split("---")[1])
            box = re.sub(r"\s*\(.*\)$", "", meta["map_box"])
            for part in [box] if box in links else box.split(" · "):  # "Migration · rollback" is one chip
                boxes[part] = f"{meta['id']}.html"
        svg = build_map.page_map(links)
        band1 = svg[svg.index("1 · CONTEXT"):svg.index("2 · LIFECYCLE")]
        chips = [html.unescape(label) for label in re.findall(r'<a class="maplink" href="[^"]+" aria-label="([^"]+)"', band1)]
        self.assertEqual(set(chips), set(boxes))
        for box, target in boxes.items():
            self.assertIn(box, build_map.LINKED, box)
            self.assertEqual(links[box].split("#")[0], target, box)
            self.assertNotIn("workflow-catalog", links[box], "chips open their pages, which link the catalog")
        for title in ("PROJECT TYPE", "PRODUCT TYPE", "FLOW"):
            self.assertNotIn(title, links, "column titles stay plain labels")

    def test_routing_row_has_the_five_purposes(self):
        home = (SITE / "index.html").read_text(encoding="utf-8")
        routes = re.search(r'<nav class="routes"[^>]*>(.*?)</nav>', home, re.S).group(1)
        self.assertEqual(re.findall(r"<h3>([^<]+)</h3>", routes),
                         ["Understand", "Build the kit", "Run a workflow", "Lead adoption", "Look it up"])

    def test_diagram_ids_and_references_are_unique(self):
        for page in SITE.glob("*.html"):
            source = page.read_text(encoding="utf-8")
            counts = Counter(re.findall(r'\bid="([^"]+)"', source))
            self.assertFalse({key: n for key, n in counts.items() if n > 1}, page.name)
            for svg in re.findall(r"<svg\b.*?</svg>", source, re.S):
                local_ids = set(re.findall(r'\bid="([^"]+)"', svg))
                for target in re.findall(r'url\(#([^)]+)\)', svg):
                    self.assertIn(target, local_ids, f"{page.name}: SVG reference {target}")
                for target in re.findall(r'aria-labelledby="([^"]+)"', svg):
                    self.assertIn(target, counts, f"{page.name}: SVG caption {target}")

    def test_diagrams_referenced_exist(self):
        for p in SITE.glob("*.html"):
            for did in re.findall(r'data-diagram="([^"]+)"', p.read_text(encoding="utf-8")):
                self.assertTrue((SITE / "diagrams" / f"{did}.svg").exists(), did)

    def test_no_keep_out_names_in_pages(self):
        banned = ["Cursor", "Copilot", "Lovable"]
        for p in list(SITE.glob("*.html")) + list(SITE.glob("*.txt")) + [SITE / "search-index.json"]:
            text = p.read_text(encoding="utf-8")
            for b in banned:
                self.assertNotRegex(text, rf"\b{b}\b", f"{p.name} contains {b}")
            self.assertEqual(denylist.matches(text), [], f"{p.name} contains a name on the deny-list")

    def test_no_deny_listed_name_in_any_tracked_file(self):
        files = subprocess.run(["git", "-C", str(ROOT), "ls-files"], capture_output=True, text=True, check=True).stdout.split()
        for name in files:
            try:
                text = (ROOT / name).read_text(encoding="utf-8")
            except (UnicodeDecodeError, FileNotFoundError):
                continue
            self.assertEqual(denylist.matches(text), [], f"{name} contains a name on the deny-list")

    def test_search_index_and_llms(self):
        idx = json.loads((SITE / "search-index.json").read_text(encoding="utf-8"))
        self.assertGreater(len(idx), 40)
        llms = (SITE / "llms.txt").read_text(encoding="utf-8")
        self.assertIn("The AI SDLC Map", llms)
        self.assertIn(self.toc["site_url"], llms)

    def test_catalog_data(self):
        cat = yaml.safe_load((CONTENT / "workflows" / "catalog.yml").read_text(encoding="utf-8"))
        ids = [w["id"] for w in cat["workflows"]]
        self.assertEqual(len(ids), len(set(ids)))
        phases = {p["key"] for p in cat["phases"]}
        for w in cat["workflows"]:
            self.assertIn(w["phase"], phases, w["id"])
            self.assertIn(w["maturity"], cat["maturity"], w["id"])
            for k in ("decision", "trigger", "agent", "checks", "people", "evidence"):
                self.assertTrue(w[k], f"{w['id']} missing {k}")
            if w.get("page"):
                self.assertIn(w["page"], REFERENCE_PAGES, f"{w['id']} page {w['page']} is not a reference page")

    def test_citation_gate(self):
        res = subprocess.run([sys.executable, str(ROOT / "scripts" / "check_citations.py")], capture_output=True, text=True)
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)


if __name__ == "__main__":
    unittest.main()
