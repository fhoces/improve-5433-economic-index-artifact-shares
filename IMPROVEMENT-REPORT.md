# Improvement report: Anthropic Economic Index report: Cadences

| | |
|---|---|
| Study | Anthropic Economic Index report: Cadences |
| Authors | Maxim Massenkoff, Eva Lyubich, Szymon Sacher, Zoe Hitzig, Shaoyi Zhang, Ryan Heller and Peter McCrory (Anthropic), 2026 |
| Version used | The report of 26 June 2026, https://www.anthropic.com/research/economic-index-june-2026-report, with its PDF edition and appendix. Pages below are those of the PDF edition |
| Census score before | 3 of 6: the authors posted aggregated monthly files of the conversations, with no code that makes the report's results |
| Census score after | 3 of 6 since 31 December 2026: the average of two monthly shares that the authors posted is arithmetic on finished results, not a run on data; marks "our code", "authors' processed data". Before that date: 5 of 6: our code runs from the authors' posted monthly files to the scored output and matches all three printed numbers; marks "our code", "authors' processed data" |
| Date | 29 December 2026 |
| Done by | Claude Opus 5.5 (search, code, checks and report), a model made by Anthropic, the publisher of the study, under the census project's improvement protocol |
| Cost | 3.05 dollars at API list prices: 1.35 for the searches, the code and its checks and 1.70 for the second check and this repository |

## 1. Summary
The authors posted monthly shares of conversations by kind of output ("artifact") but no code for this report. This work adds a short program that reads the posted file of Claude chat and Cowork and computes the three numbers the census scored: the share of conversations that produce an artifact, and the shares of explanations and of documents and reports. All three match the printed 93, 17 and 15 percent, so the score rose to 5 of 6 until 31 December 2026. It is 3 of 6 since, as published, because the code averages shares that the authors had already computed. The conversations are private.

## 2. What the authors published
- The report, its PDF edition and an appendix with the full prompt of the artifact classifier (appendix, pages 11 to 13).
- On Hugging Face, dataset Anthropic/EconomicIndex, folder release_2026_06_26 (version f2c8dc763ffb71835f6d1a05b76cd4e67351c2a9): two files of monthly aggregates for April and May 2026 (Claude chat and Cowork; first-party API) and a documentation file. No code in that folder. The code in other folders of the same dataset makes earlier reports and was not used.
- Searched again on 29 December 2026: the folder listing on Hugging Face (same version, same three files, no code) and two GitHub repository searches (no result).

## 3. What was improved
A program of about 150 lines in `code/` reads the posted file of Claude chat and Cowork row by row, keeps the global rows of the "overall" facet for the 32 artifact labels, averages April and May, and forms the share with an artifact as 100 minus the share labelled "none" (the report's footnote 9 calls "none" the catch-all for conversations with no concrete output). A check in `test/` compares the results with the printed numbers. The choices were written down and dated before any value of the files was seen.

Result (unrounded, percent of conversations): with an artifact 93.21 (printed 93); explanations 16.66 (printed 17); documents and reports 14.66 (printed 15). Each lies within 4 percent of the printed number and rounds to it.

## 4. How it was checked
- The rule: a number matches when it lies within 4 percent of the printed one and rounds to it. All three match.
- Structure: one value per label and month, 32 labels in each month, and the labels sum to 100.02 (April) and 100.03 (May), as expected from values rounded to two decimals.
- Three planted errors, each caught (all three numbers miss): leaving "none" out of the denominator (with an artifact becomes 100); using the first-party API file (84.14, 8.09 and 5.79); adding up the country rows instead of reading the global row.
- Diagnostics named in advance: May alone gives 93.48, 16.68 and 14.91 (all match); April alone gives 92.94, 16.64 and 14.42 (the last rounds to 14, a miss); weights by days in the month or by days inside the report's window give the same result as the primary to within 0.05 points.
- A second run from a clean copy gave identical output files. A second check by a new agent (29 December 2026) computed the three shares with its own code before reading this one: the same values. It ran this program from a clean copy (identical files) and planted six errors of its own. Four were caught: United States rows in place of the global row, guidance in place of documents, a sum of the two months in place of a mean, and April alone. An empty result file passed; the check was changed so that it now fails. Counting "other" as no artifact moves the share by 0.18 points, which no rule can see.
- Side number, found by the second check after the result: the same sentence of the report prints guidance at 11 percent (label advice_or_recommendation). The two-month mean gives 10.39, a miss (outside 4 percent, rounds to 10); May alone gives 10.72, a match. It was not one of the three scored numbers and does not change the level. It suggests that the printed bars lean toward May.

## 5. What it does not do
It does not classify any conversation: the conversations and their labels are private, and the shares are the authors' own aggregates. It does not rebuild the report's main output, the share of personal use by day of the week (Figure 1.1), because the daily and hourly series are not posted. It does not cover the survey of Chapter 3, whose answers are not published.

## 6. Choices the paper does not state
- Months. Chapter 2 covers conversations sampled between April 10 and June 10, 2026 (footnote 8, page 18); the files hold the calendar months of April and May. Default: the unweighted mean of the two months. The appendix (page 2) says a fixed number of conversations is sampled each hour, so the two months carry about equal samples. May alone also matches; April alone misses the documents share by rounding. The printed bars may come from May alone; the text does not say.
- Display names: "explanations" is the label explanation_or_answer, "documents and reports" is document_or_report (appendix, chapter 2).
- All choices, with their places in the paper, are in `out/choices.tsv`.

## 7. How to get the data
The two monthly files and their documentation are public, under CC-BY, at huggingface.co/datasets/Anthropic/EconomicIndex, folder release_2026_06_26 (no sign-in). Download the folder and give its path to the program. The repository holds no data. A later release re-issued April and May 2026 with different values; use the folder named above.

## 8. How to run it
Python 3 with its standard library only. From the repository folder:
`python3 code/run_all.py <folder release_2026_06_26> out` then `python3 test/check_targets.py out`. The run takes about two seconds and little memory.

## 9. Files
- `code/artifacts.py`, `code/run_all.py`: the chain.
- `test/check_targets.py`: the comparison with the printed numbers and the planted errors.
- `out/shares.tsv` (our three shares), `out/diagnostics.tsv`, `out/checks.txt`, `out/structure.txt`, `out/choices.tsv`.

## Note of 29 December 2026: the 10 percent match rule

On 29 December 2026 the project lead changed the census project's match rule: a re-run number matches when it is within 10 percent of the printed number and in the same direction. The condition that it also round to the printed digits was dropped, and a printed bound is compared as the printed number. The rules for a match stated in this file are those in force when it was written (within 4 percent, and in some cases rounding to the printed digits). Under the new rule the level of this study, 5 of 6, does not change.

## Note of 31 December 2026: the level of the study

Some levels of the census changed on this date, after a second assessment of its studies. Nothing in the code or the results of this repository changed. The level with this improvement went from 5 to 3, the level of the study as published: the average of two monthly shares that the authors posted is arithmetic on finished results, not a run on data. The improvement no longer raises the level. It adds code that anyone can run to get the three printed shares from the posted files. The three shares still match the printed 93, 17 and 15. What the repository adds is the code itself: which rows and months of the posted files give the printed numbers, and a check of them. The working notes (`improved/log/` and `improved/wiki-section.md`) keep the levels of their date, on the scale of 1 to 7 used until 29 December 2026.

31 December 2026: as published 3 of 6, unchanged; with this improvement 5 to 3 of 6.
