#!/usr/bin/env python3
"""Deal a panel of simulated buyers from a short description of your customer.

Usage:  python3 make_buyers.py buyer-test/customer.json --count 100 --out buyer-test/buyers.json

customer.json needs:
  "who":      one line, who the customer is
  "price":    the price you plan to charge (a number)
  "currency": the currency, e.g. "SGD" or "USD"
  "segments": 2-5 short descriptions of different kinds of customer
Optional: "worries" (list of worries to deal out; a sensible default is used).
Same --seed gives the same panel, so a before/after test compares like with like.
Standard library only. Makes no network calls.
"""
import argparse, json, random, sys

WORRIES = [
    ("trust",   "I don't know if this really works for someone like me"),
    ("price",   "It costs more than I expected, or than other options"),
    ("time",    "I don't have the time to use it properly"),
    ("need",    "I'm not sure I actually need this right now"),
    ("options", "I already have a free or cheaper way to do this"),
    ("effort",  "It looks like too much work to get started"),
]
STYLES = ["buys on impulse", "researches for days", "asks friends first", "waits for a discount", "only buys after seeing proof"]
BUDGET = ["tight", "tight", "comfortable", "comfortable", "generous"]
MOODS = ["curious", "sceptical", "busy", "hopeful", "tired of being sold to"]


def deal(customer, count, seed):
    rng = random.Random(seed)
    worries = [(w[0], w[1]) for w in WORRIES]
    for extra in customer.get("worries", []):
        worries.append(("custom", extra))
    segs = customer["segments"]
    out = []
    for i in range(1, count + 1):
        key, text = rng.choice(worries)
        out.append({
            "id": f"B{i:03d}",
            "segment": segs[(i - 1) % len(segs)],
            "age": rng.randint(22, 60),
            "budget": rng.choice(BUDGET),
            "buying_style": rng.choice(STYLES),
            "mood": rng.choice(MOODS),
            "main_worry_key": key,
            "main_worry": text,
        })
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("customer")
    ap.add_argument("--count", type=int, default=100)
    ap.add_argument("--seed", type=int, default=2611)
    ap.add_argument("--out", default="buyers.json")
    a = ap.parse_args()
    customer = json.load(open(a.customer))
    for need in ("who", "price", "currency", "segments"):
        if need not in customer:
            sys.exit(f"customer.json is missing '{need}'")
    if not isinstance(customer["price"], (int, float)) or isinstance(customer["price"], bool) or customer["price"] < 0:
        sys.exit("'price' must be a number, e.g. 199")
    if not customer["segments"]:
        sys.exit("'segments' must list at least one kind of customer")
    buyers = deal(customer, a.count, a.seed)
    json.dump({"customer": customer, "seed": a.seed, "buyers": buyers}, open(a.out, "w"), indent=2)
    print(f"dealt {len(buyers)} buyers (seed {a.seed}) -> {a.out}")


if __name__ == "__main__":
    main()
