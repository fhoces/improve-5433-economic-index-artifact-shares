# Improvement of "Anthropic Economic Index report: Cadences" (Massenkoff, Lyubich, Sacher, Hitzig, Zhang, Heller and McCrory)

Anthropic, 26 June 2026, https://www.anthropic.com/research/economic-index-june-2026-report

**What was improved, and how it was checked: see the report, [IMPROVEMENT-REPORT.md](IMPROVEMENT-REPORT.md).**

This repository holds one improvement made by the census of quantitative analyses of AI and the US economy: Python code, written by the
census project, that computes from the authors' posted monthly files the shares of Claude.ai conversations that produce an artifact, an
explanation and a document (Figure 2.1 of the report: 93, 17 and 15 percent). Everything is in `improved/`. It holds none of the authors'
files. The report is published by Anthropic, which also makes the model that did this work; the improvement report says so.

## Where to get the original materials

- **The report**: https://www.anthropic.com/research/economic-index-june-2026-report.
- **The posted files**: the Hugging Face dataset Anthropic/EconomicIndex, folder `release_2026_06_26` (addresses and hashes in
  `improved/inputs/SOURCES.tsv`).

## Running

Python 3 with pandas. From `improved/`:

    python3 code/run_all.py <release_2026_06_26 folder> out
    python3 test/check_targets.py out
