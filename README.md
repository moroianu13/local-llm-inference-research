# Local LLM consumer hardware benchmark — v1.0

Adrian Moroianu · Independent Researcher · December 2026

Independent research report, not peer reviewed. This snapshot is a release candidate for owner review. No DOI has been registered yet.

## Main findings

- 4K performance: 1.781× uncached and 2.009× warm geometric B/A client throughput ratios (100 matched measurement pairs).
- Separate 8K coding study: 542 matched tasks (1,084 responses); strict pass@1 differences of −0.61 pp on HumanEval+ and +2.12 pp on MBPP+. Neither difference was statistically significant after Holm correction.
- No quality equivalence, physical 12 GB hardware, or task-matched coding speedup claim.

## Files

- `consumer-llm-manuscript-v1.0.pdf` — full typeset report, eight charts.
- `paper.md` — editable manuscript source.
- `figure-data.json`, `fig1.svg`–`fig8.svg`, `render_paper.py` — aggregate chart data, exported figures and renderer.
- `EVIDENCE.md` — experimental provenance, hashes, audit scope and limitations.
- `requirements.txt` — tested Python package versions for rendering.
- `CITATION.cff`, `zenodo-metadata.json` — citation and proposed deposit metadata, no invented DOI.
- `LICENSE-NOTICE.md`, `LICENSE-MIT.txt` — licensing scope.
- `SHA256SUMS.txt` — checksums of the package files other than itself.

## Rebuild figures and PDF

With Python and the packages in `requirements.txt` available, run `python render_paper.py` in a working copy of this directory. The script replaces the working copy's eight SVGs and PDF. WeasyPrint requires its platform-specific rendering libraries and the original layout uses DejaVu Sans/Serif fonts. Rendering across platforms and dependency versions need not be byte-identical. The distributed files are the reviewed canonical exports. Rebuilding does not run inference, execute generated code or access the private research repository.

The original research history and raw evidence are deliberately excluded. This release candidate is an aggregate-level reproduction package, not the full benchmark harness or raw-data replication package. See the manuscript and evidence note for limitations and disclosures.

## Licenses

Original manuscript and figures: CC BY 4.0; original rendering code: MIT. See the licensing notice for exact scope.
