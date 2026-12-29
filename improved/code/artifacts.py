"""Shares of conversations by artifact, from the posted monthly files of the
Anthropic Economic Index release of 26 June 2026 (folder release_2026_06_26).

Reads one source file in chunks (csv module, one row at a time) and keeps only
the rows needed: category "overall", metric artifact_<label>_pct.
"""
import csv
import os
from collections import defaultdict

CLAUDE_AI = "aei_claude_ai_2026-06-26.csv"
API_1P = "aei_1p_api_2026-06-26.csv"
PREFIX, SUFFIX = "artifact_", "_pct"


def find_file(inputs, name):
    for root, _dirs, files in os.walk(inputs):
        if name in files:
            return os.path.join(root, name)
    raise SystemExit(f"STOP: input file {name} not found under the inputs folder given")


def read_overall_artifacts(path):
    """Return {(geo_level, geo_id): {month_start: {label: value}}} for the overall facet."""
    out = defaultdict(lambda: defaultdict(dict))
    with open(path, newline="") as fh:
        for row in csv.DictReader(fh):
            m = row["metric_id"]
            if row["category_name"] != "overall" or not (m.startswith(PREFIX) and m.endswith(SUFFIX)):
                continue
            label = m[len(PREFIX):-len(SUFFIX)]
            key = (row["geo_level"], row["geo_id"])
            month = row["date_start"]
            if label in out[key][month]:
                raise SystemExit(f"STOP: two values for {key} {month} {label}")
            out[key][month][label] = float(row["value"])
    return out


def combine(months, weights):
    """Weighted mean over months of each label; weights {month: w}."""
    labels = set().union(*[months[m].keys() for m in weights])
    tot = sum(weights.values())
    res = {}
    for lab in labels:
        missing = [m for m in weights if lab not in months[m]]
        if missing:
            raise SystemExit(f"STOP: label {lab} missing in {missing}")
        res[lab] = sum(months[m][lab] * w for m, w in weights.items()) / tot
    return res


def targets_from_shares(shares, renormalise_without_none=False):
    """A = share with an artifact, B = explanations, C = documents and reports (percent)."""
    none = shares["none"]
    a = 100.0 - none
    b = shares["explanation_or_answer"]
    c = shares["document_or_report"]
    if renormalise_without_none:  # planted error P1
        b, c, a = b / (a / 100.0), c / (a / 100.0), 100.0
    return {"A": a, "B": b, "C": c}
