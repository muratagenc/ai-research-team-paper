# An audited AI research team with a calibrated simulated world: a solar-cell case study, and what the checks caught

Technical report v0.1 (2026-12-30). DOI: [10.5281/zenodo.25785655](https://doi.org/10.5281/zenodo.25785655). PDF: [paper/paper.pdf](paper/paper.pdf), source: [paper/paper.md](paper/paper.md).

An open-source AI research team (researcher, researcher2) took one goal: beat the best reported solar-cell efficiency.
researcher2 tests every candidate in ai-simworld, a simulated world whose physics belongs to code, not to the team.
The report claims no new solar cell; it reports what the checks caught.

| | |
|---|---|
| researcher2 (orchestrator) | https://github.com/muratagenc/researcher2 |
| researcher (v1) | https://github.com/muratagenc/researcher |
| ai-simworld (calibrated worlds) | https://github.com/muratagenc/ai-simworld |
| research-results (full run folders) | https://github.com/muratagenc/research-results |
| dtv8 (debate team) | https://github.com/muratagenc/dtv8 |

`data/`: calibration pre-registrations, results and per-module pairs (copied from ai-simworld), study metadata.
`tools/figures.py` rebuilds every figure from `data/`; `tools/build_paper.py` builds HTML and PDF.
Authors and credits: [AUTHORS.md](AUTHORS.md). License: MIT.

Support the open-source work: https://muratagenc.github.io/gekf-site/donate/
