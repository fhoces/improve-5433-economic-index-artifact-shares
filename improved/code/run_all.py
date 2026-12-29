"""One command: python3 code/run_all.py <inputs folder> [<out folder>]

Computes the three shares of Figure 2.1 of the report "Cadences" from the
posted monthly file of Claude chat and Cowork, with the choices frozen in
log/frozen.txt, then the diagnostics and the planted errors. Writes
out/shares.tsv, out/diagnostics.tsv and out/structure.txt.
The comparison with the printed numbers is in test/check_targets.py.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import artifacts as A  # noqa: E402

APR, MAY = "2026-04-01", "2026-05-01"
SETTINGS = {
    # choice d of log/frozen.txt: equal weights on the two posted months (primary)
    "primary_weights": {APR: 1.0, MAY: 1.0},
    "diagnostic_weights": {
        "april_only": {APR: 1.0},
        "may_only": {MAY: 1.0},
        "hours_in_month_30_31": {APR: 30.0, MAY: 31.0},
        "days_inside_window_21_31": {APR: 21.0, MAY: 31.0},
    },
    "geo": ("global", "GLOBAL"),  # choice c
}


def main():
    if len(sys.argv) < 2:
        raise SystemExit("usage: python3 code/run_all.py <inputs folder> [<out folder>]")
    inputs = sys.argv[1]
    outdir = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out")
    os.makedirs(outdir, exist_ok=True)

    data = A.read_overall_artifacts(A.find_file(inputs, A.CLAUDE_AI))
    months = data[SETTINGS["geo"]]

    # structure checks
    lines = []
    for m in sorted(months):
        s = sum(months[m].values())
        lines.append(f"claude_ai GLOBAL overall {m}: {len(months[m])} labels, sum of posted percents {s:.2f}")
        if len(months[m]) != 32:
            raise SystemExit(f"STOP: {len(months[m])} labels in {m}, expected 32")
    with open(os.path.join(outdir, "structure.txt"), "w") as fh:
        fh.write("\n".join(lines) + "\n")

    rows = []
    prim = A.combine(months, SETTINGS["primary_weights"])
    for k, v in A.targets_from_shares(prim).items():
        rows.append(("primary", k, v))
    with open(os.path.join(outdir, "shares.tsv"), "w") as fh:
        fh.write("variant\ttarget\tshare_pct\n")
        for r in rows:
            fh.write(f"{r[0]}\t{r[1]}\t{r[2]:.4f}\n")

    diag = []
    for name, w in SETTINGS["diagnostic_weights"].items():
        for k, v in A.targets_from_shares(A.combine(months, w)).items():
            diag.append((name, k, v))
    # A as the sum of non-none labels (choice e alternative)
    diag.append(("A_as_sum_of_non_none", "A", sum(v for lab, v in prim.items() if lab != "none")))
    # planted errors
    for k, v in A.targets_from_shares(prim, renormalise_without_none=True).items():
        diag.append(("P1_without_none_in_denominator", k, v))
    api = A.read_overall_artifacts(A.find_file(inputs, A.API_1P))
    api_months = api[SETTINGS["geo"]]
    for k, v in A.targets_from_shares(A.combine(api_months, SETTINGS["primary_weights"])).items():
        diag.append(("P2_1p_api_platform", k, v))
    # P3: wrong aggregation, sum over countries of the overall shares
    country = {}
    for (lvl, gid), ms in data.items():
        if lvl != "country":
            continue
        for m in (APR, MAY):
            for lab, v in ms.get(m, {}).items():
                country.setdefault(m, {}).setdefault(lab, 0.0)
                country[m][lab] += v
    for k, v in A.targets_from_shares(A.combine(country, SETTINGS["primary_weights"])).items():
        diag.append(("P3_sum_over_countries", k, v))
    with open(os.path.join(outdir, "diagnostics.tsv"), "w") as fh:
        fh.write("variant\ttarget\tshare_pct\n")
        for r in diag:
            fh.write(f"{r[0]}\t{r[1]}\t{r[2]:.4f}\n")
    print("wrote", outdir)


if __name__ == "__main__":
    main()
