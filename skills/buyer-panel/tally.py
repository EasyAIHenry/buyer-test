#!/usr/bin/env python3
"""Count a finished panel.

Usage:  python3 tally.py buyer-test/answers --buyers buyer-test/buyers.json --label "first pitch" [--out buyer-test/results.md]

Reads every answers/*.json. Each file is a list of objects:
  {"id": "B001", "decision": "buy" | "try" | "pass", "reason": "why, in their words",
   "reason_key": "trust|price|time|need|options|effort|other"}
"try" means: would come to a free demo or trial, but would not pay today.
reason_key is the REAL deciding reason, which may differ from the worry the buyer was dealt.
With --buyers, every id must be a dealt buyer, none missing, none twice.
Prints how many bought and the top reasons people passed. Writes results.md.
Standard library only. Makes no network calls.
"""
import argparse, glob, json, os, sys
from collections import Counter


KEYS = {"trust", "price", "time", "need", "options", "effort", "other"}


def load(folder):
    rows, seen = [], set()
    for path in sorted(glob.glob(os.path.join(folder, "*.json"))):
        data = json.load(open(path))
        if isinstance(data, dict):
            data = [data]
        for r in data:
            if r.get("decision") not in ("buy", "try", "pass"):
                sys.exit(f"{path}: {r.get('id')} has decision {r.get('decision')!r}; use 'buy', 'try' or 'pass'")
            if r.get("reason_key", "other") not in KEYS:
                sys.exit(f"{path}: {r.get('id')} has reason_key {r.get('reason_key')!r}; use one of {sorted(KEYS)}")
            if r["id"] in seen:
                sys.exit(f"{path}: duplicate buyer {r['id']}")
            seen.add(r["id"])
            rows.append(r)
    return rows


def tally(rows):
    buys = [r for r in rows if r["decision"] == "buy"]
    passes = [r for r in rows if r["decision"] == "pass"]
    tries = [r for r in rows if r["decision"] == "try"]
    worries = Counter(r.get("reason_key", "other") for r in passes + tries)
    return len(rows), len(buys), len(passes), len(tries), worries.most_common(), passes + tries


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder")
    ap.add_argument("--label", default="this run")
    ap.add_argument("--buyers", help="buyers.json from make_buyers.py: check every dealt buyer answered exactly once")
    ap.add_argument("--expect", type=int, help="fail if the panel is not this size")
    ap.add_argument("--out", default="results.md")
    a = ap.parse_args()
    rows = load(a.folder)
    if not rows:
        sys.exit("no answers found")
    if a.buyers:
        dealt = {x["id"] for x in json.load(open(a.buyers))["buyers"]}
        got = {r["id"] for r in rows}
        if got - dealt:
            sys.exit(f"answers for buyers that were never dealt: {sorted(got - dealt)[:5]}")
        if dealt - got:
            sys.exit(f"{len(dealt - got)} dealt buyers have no answer yet, e.g. {sorted(dealt - got)[:5]}")
    n, b, p, t, worries, passes = tally(rows)
    if a.expect and n != a.expect:
        sys.exit(f"expected {a.expect} buyers but found {n}; some are missing")
    lines = [f"# Panel result: {a.label}", "",
             f"**{b} of {n} would buy** ({round(100 * b / n)}%). {t} more would try a free demo or trial first. {p} passed.", "",
             "A small panel is noisy: with 20 buyers one person is 5 points. Small moves mean little.", "",
             "Simulated buyers. Use this to find objections, not to forecast sales.", "",
             "## Why people did not buy", ""]
    for key, c in worries:
        sample = next((r.get("reason", "") for r in passes if r.get("reason_key", "other") == key and r.get("reason")), "")
        lines.append(f"- **{key}**: {c} {'buyer' if c == 1 else 'buyers'}" + (f". e.g. \"{sample}\"" if sample else ""))
    text = "\n".join(lines) + "\n"
    open(a.out, "w").write(text)
    print(text)


if __name__ == "__main__":
    main()
