# The AI SDLC Map

**The AI-assisted software lifecycle, from spec to software factory, on one page.**

A vendor-neutral reference for the AI SDLC: the software development lifecycle (SDLC) with AI
agents doing part of the work in every phase. One map in five bands (context, lifecycle, core,
enablement and assurance) and an adoption path, with every source named.

Read it at **https://vishalkhondre.github.io/ai-sdlc-map/**

The site has:

- **The map and the adoption path** on the home page.
- **SDLC workflow catalog**: 35 workflows, filterable by phase, maturity and change
  type.
- **Terminology and sources**: every term, marked as adopted, adapted, coined or common, with a
  translation table to Birgitta Böckeler's harness-engineering vocabulary on martinfowler.com.
- **References**: every source, with the terms and diagrams that cite it.

## Working on it

Start with [`CLAUDE.md`](CLAUDE.md) and the files in [`project/`](project/): goal, ground rules,
status, approach, agents, assumptions and decisions.

## How it is built

```
content/
  toc.yml               site identity
  glossary.yml          terms, attribution (adopted / adapted / coined / common), sources
  references.yml        canonical references
  workflows/catalog.yml the workflow catalog
  diagrams/map/         generator for the map and the adoption path
  diagrams/svg/         diagram SVGs (the map ones are generated)
  reviews/              editorial review reports; release-review.json binds one to the sources
  VERSION, CHANGELOG.md content edition
site/
  generate.py           content/ -> static HTML (inline SVG, no framework, no external requests)
  assets/               one CSS file, one JS file
scripts/
  check_citations.py    attribution, neutrality, diagram-credit, access-date and outdated-terms gate
  check_pages.py        page-template structure and provisional-language gate
  outdated_terms.yml    superseded terms and their replacements
  render_diagrams.py    SVG -> PNG and the OG image
  release_content.py    edition/changelog validation and source-bound editorial acceptance
  release_snapshot.py   release notes and PDF snapshot for a tagged section release
  check_browser.py      browser regressions for the home map, search, catalog and zoom
  tests/                site, citation, reference, page, agent, deny-list and release tests
.github/
  workflows/            validate on every PR; deploy to GitHub Pages from main; release on a v* tag or by hand
  instructions/, prompts/   content rules and procedures for people and agents
release/
  sections.yml          the section and pages each tagged release covers
.claude/
  agents/, skills/      the nine pipeline roles and their checklists (project/AGENTS.md)
templates/pages/        one template per page type (project/APPROACH.md)
```

## Run locally

```bash
pip install -r scripts/requirements.txt
python -m playwright install chromium     # for PNG rendering and browser checks
python scripts/check_citations.py
python scripts/check_pages.py
python site/generate.py
python scripts/render_diagrams.py
python -m unittest discover -s scripts/tests
python scripts/check_browser.py
python -m http.server -d site 8000        # then open http://localhost:8000
```

## Licence

Prose, diagrams and data under CC BY 4.0; tooling under MIT. See [`LICENSE`](LICENSE).

## Cite

<p align="center">
<em>The AI SDLC Map</em>, 2026.<br><br>
<img src="https://visitor-badge.laobi.icu/badge?page_id=vishalkhondre.github.io.ai-sdlc-map&left_text=visitors&left_color=%2371717A&right_color=%233F3F46" alt="Visitor count">
<a href="https://vishalkhondre.github.io/ai-sdlc-map/"><img src="https://img.shields.io/badge/site-live-4C66E6" alt="Site: live"></a>
<img src="https://img.shields.io/badge/topic-AI%20SDLC-4C66E6" alt="Topic: AI SDLC">
<a href="https://creativecommons.org/licenses/by/4.0/"><img src="https://img.shields.io/badge/content-CC%20BY%204.0-0B4F63" alt="Content: CC BY 4.0"></a>
<a href="https://opensource.org/licenses/MIT"><img src="https://img.shields.io/badge/code-MIT-0B4F63" alt="Code: MIT"></a>
<br><sub>© 2026 Vishal Khondre · <a href="https://www.linkedin.com/in/vishal-khondre-3a5980a/">LinkedIn</a> · <a href="https://github.com/vishalkhondre">GitHub</a> · Content CC BY 4.0, code MIT. GitHub's "Cite this repository" button reads <code>CITATION.cff</code>.</sub>
</p>
