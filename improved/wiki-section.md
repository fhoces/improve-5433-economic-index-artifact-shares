## Improvement log (2026-12-29)
- Built by Claude Opus 5.5 (a model made by Anthropic, the publisher of the study). Route: our code from the authors' posted monthly files (Hugging Face Anthropic/EconomicIndex, release_2026_06_26, commit f2c8dc76), as for 2817.
- Search again (29 Dec): same Hugging Face version, no code in the folder; two GitHub searches, nothing.
- Frozen before any value was seen (log/frozen.txt, 04:50 PST): claude_ai file, GLOBAL, overall facet, artifact_<label>_pct; unweighted mean of April and May 2026; artifact share = 100 minus none; denominator all conversations.
- Result: with an artifact 93.21 (printed 93), explanations 16.66 (17), documents and reports 14.66 (15). All three within 4 percent and round to the print: match.
- Planted errors all caught: none left out of the denominator, the 1P API file, summing country rows.
- Diagnostics: May only 93.48, 16.68, 14.91 (match); April only 92.94, 16.64, 14.42 (documents misses by rounding); day weights change nothing.
- The scoring's own note (opened after the result) found the figure's 12 bars equal the May rows; our frozen two-month mean also matches.
- Clean-copy rerun identical. Proposed level 6, marks "our code", "authors' processed data". Second check still to come.

## Second check (2026-12-29)
- Checked by Claude Opus 5.5 (made by Anthropic, the publisher of the study). Own reading written first (5433-check/mine.txt, 04:53 PST by `date`), from the report, appendix and data documentation only: same file, geography, facet and "none" rule as the frozen note.
- Own code (csv streaming) gives 93.21, 16.66, 14.66 from the mean of April and May: equal to ours to two decimals. Clean-copy run of ours: four output files identical.
- Months: the chapter window is 10 April to 10 June (about 21 April days, 31 May, 10 June). The mean, May alone, and day weights 21:31 and 21:41 all match all three; only April alone (not supported by the words) misses documents (14.42). The level does not depend on the month choice.
- Side number of the same sentence, not reported by the build: guidance 11 percent. Mean 10.39 (miss), May alone 10.72 (match). Level kept, miss now in the report. With the scoring note (May gives 12 of 12 bars), the figure leans toward May.
- Planted six errors: United States rows, guidance for documents, sum of months, April alone caught; "other" as no artifact (0.18 points) not visible to any rule; an empty result file PASSED. Fixed: test/check_targets.py now fails without the three primary rows. Numbers did not move.
- out/diagnostics.tsv holds six month values (four posted as is, two as 100 minus a posted value). CC-BY data, six numbers, also printed in the report: may stay; not a table of their data row by row.
- Passed. Level 6, marks "our code", "authors' processed data".
