---
name: buyer-fix
description: Use after buyer-panel to rebuild the offer around the top objections, re-run the same buyers, and show before and after.
---

# buyer-fix: answer the top objections, then test again

Needs `buyer-test/results.md`, `buyer-test/buyers.json` and `buyer-test/answers/` from `/buyer-panel`.

## Do this
1. Read `buyer-test/results.md` and the written reasons in `buyer-test/answers/`. Take the top 3 reasons people did not buy. If reasons are tied, prefer the ones that repeat most in the written reasons. Include a gap that repeats there even if it is not in the counts.
2. For each, propose ONE real change the seller could actually make (a guarantee, a free sample, a smaller first step, a clearer result, dates and times, a payment plan). Rank them by effort, easiest first.
3. Ask the user which changes they can really offer AND the exact terms (for a guarantee: the condition and the time limit; for a demo: when, how long, where; for dates: the dates). Use only what they give. Never invent terms or promises.
   Say plainly which reasons no change to the offer can fix (for example "I don't need this now"). Do not force a fix for those; suggest asking real people instead.
4. Write `buyer-test/pitch-v2.md` with the chosen changes built in. Under 120 words (check with `wc -w`), price with currency.
5. Move `buyer-test/answers/` to `buyer-test/answers-v1/` and `results.md` to `results-v1.md`, then `mkdir -p buyer-test/answers`. Re-run the panel on the SAME `buyer-test/buyers.json` (do not deal new buyers) with `pitch-v2.md`: follow `/buyer-panel` steps 2 to 3 with the label "after changes" and `--out buyer-test/results-v2.md`.
6. Show before and after: "X would buy of N" then "Y of N", how many would try a free demo, and which reasons went down. Read the written reasons too: a change can shift what people say without moving the buy count.
7. Tell the user the real next step: test the new pitch on 5 real people before spending money.

## Rules
- Same buyers, same seed. Otherwise the comparison means nothing.
- If the number does not move, say so. A flat result is useful: the objection is not the offer.
- At N=20 one person is 5 points. Do not celebrate or panic over one or two buyers.
