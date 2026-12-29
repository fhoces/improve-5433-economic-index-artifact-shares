"""Compare our shares with the numbers printed in the report (chapter 2, text
above Figure 2.1). Printed targets live here only, never in code/.

usage: python3 test/check_targets.py <out folder>
Match rule (log/frozen.txt): within 4 percent of the target AND rounds
(half up, to an integer) to the printed number. Both must hold.
Planted errors P1 to P3 must each fail at least one target.
"""
import csv
import math
import os
import sys

PRINTED = {"A": 93, "B": 17, "C": 15}  # report, chapter 2: 93%, 17%, 15%
NAMES = {"A": "conversations with an artifact", "B": "explanations", "C": "documents and reports"}


def round_half_up(x):
    return math.floor(x + 0.5)


def match(value, target):
    band = abs(value - target) <= 0.04 * abs(target)
    rounds = round_half_up(value) == target
    return band and rounds, band, rounds


def read(path):
    with open(path, newline="") as fh:
        return [(r["variant"], r["target"], float(r["share_pct"])) for r in csv.DictReader(fh, delimiter="\t")]


def main():
    out = sys.argv[1]
    lines, ok_primary = [], True
    primary = read(os.path.join(out, "shares.tsv"))
    seen = sorted(t for variant, t, _v in primary if variant == "primary")
    if seen != sorted(PRINTED):  # second check: an empty or partial file must fail, not pass
        ok_primary = False
        lines.append(f"primary rows found for {seen}, expected {sorted(PRINTED)}: FAILED")
    for variant, t, v in primary:
        ok, band, rnd = match(v, PRINTED[t])
        ok_primary &= ok
        lines.append(f"{variant}\t{NAMES[t]}\tours {v:.2f}\tprinted {PRINTED[t]}\twithin 4% {band}\trounds {rnd}\t{'PASSED' if ok else 'FAILED'}")
    planted = {}
    for variant, t, v in read(os.path.join(out, "diagnostics.tsv")):
        ok, band, rnd = match(v, PRINTED[t])
        tag = "diagnostic"
        if variant.startswith("P"):
            planted.setdefault(variant, []).append(ok)
            tag = "planted error"
        lines.append(f"{variant} ({tag})\t{NAMES[t]}\tours {v:.2f}\tprinted {PRINTED[t]}\twithin 4% {band}\trounds {rnd}\t{'match' if ok else 'miss'}")
    for p, oks in planted.items():
        caught = not all(oks)
        lines.append(f"{p}: planted error caught (at least one target missed): {'PASSED' if caught else 'FAILED'}")
        ok_primary &= caught
    lines.append(f"ALL THREE PRIMARY MATCH AND ALL PLANTED ERRORS CAUGHT: {ok_primary}")
    with open(os.path.join(out, "checks.txt"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
