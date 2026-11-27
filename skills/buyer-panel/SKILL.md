---
name: buyer-panel
description: Use after buyer-idea to run simulated buyers (100 by default) against the pitch and count who buys and why others pass. The result shows objections; it is not a sales forecast.
---

# buyer-panel: simulated buyers hear the pitch

Needs `buyer-test/customer.json` and `buyer-test/pitch.md` (run `/buyer-idea` first).
`make_buyers.py` and `tally.py` sit in the same folder as this SKILL.md. Claude may ask permission to run `python3`; that is expected, say yes.

## Pick N once, use it everywhere
N is the panel size: **100** for a real run, **20** if the user wants a quick look. Use the same N in every step below.

## Do this
1. Make the answers folder and deal the buyers. Write the FULL path to the scripts (do not use a shell variable for the folder; Claude's permission check cannot read variables):
   `mkdir -p buyer-test/answers`
   `python3 <full path of this folder>/make_buyers.py buyer-test/customer.json --count N --out buyer-test/buyers.json`
   Keep the default seed so a later before/after test uses the same people.
2. Split the buyers into batches of 10, in order. For each batch start one sub-agent (in parallel, up to 5 at a time). Paste into its prompt:
   - the full text of `buyer-test/pitch.md`
   - the price and currency from `buyer-test/customer.json`
   - the 10 buyer cards for that batch, copied from `buyer-test/buyers.json`
   - the instructions below
   - the file it must write: `buyer-test/answers/batch-01.json`, `batch-02.json`, and so on
3. Count, and check nothing is missing:
   `python3 <full path of this folder>/tally.py buyer-test/answers --buyers buyer-test/buyers.json --label "first pitch" --out buyer-test/results.md`
   If it says buyers have no answer, re-run only the batch that is missing. If it names an invalid answer, re-run that batch.
4. Show the user: how many bought, how many would try a free demo first, the top 3 reasons people passed, one quote for each, and any gap that came up again and again in the written reasons (for example "no example", "no dates"), even if it is not one of the dealt worries.
5. Tell them the next step is `/buyer-fix`.

## Instructions for each sub-agent (paste into its prompt)
You play the people on the cards below, one at a time. For each card stay in that person: age, budget, buying style, mood. Their `main_worry` is where their thinking starts, not a script.
Read the pitch once, with the attention of a busy stranger. Decide `buy` only if that person would really pay the stated price today. Use `try` if they would come to a free demo or trial but would not pay today. Most people pass. A question the pitch leaves unanswered is a good reason to pass. Do not be polite and do not try to help the seller.
Write the file as a JSON list, one object per card, nothing else in the file:
`{"id": "B001", "decision": "buy" or "try" or "pass", "reason_key": "trust|price|time|need|options|effort|other", "reason": "one sentence in their own voice"}`
`reason_key` is the REAL deciding reason, which can differ from the dealt worry. Use ids exactly as on the cards. Do not invent buyers.

## Honesty rules
- With 20 buyers one person is 5 points. Tell the user small moves at that size mean little; the 100 run is the one to trust.
- These are simulated people. Say so every time you report a result.
- Never present the buy rate as a forecast of sales. It shows which objections to fix.
