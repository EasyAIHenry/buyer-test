# Buyer Test

Test your idea on 100 simulated buyers before you spend money on it.

Free. No sign-up. No key. Three Claude skills and two small scripts, by [Henry Chua](https://github.com/EasyAIHenry).

```
your idea  ->  100 simulated buyers  ->  who buys, who passes, why  ->  fix the offer  ->  test again
```

Beginner guide with pictures: [Beginner-Guide.pdf](Beginner-Guide.pdf)

## What it does

1. `/buyer-idea` asks four plain questions and writes your pitch down.
2. `/buyer-panel` deals 100 different simulated buyers (different ages, budgets, moods and worries) and asks each one: would you buy this at this price? Then it counts the answers and the reasons people said no.
3. `/buyer-fix` takes the top three reasons for "no", rebuilds the offer to answer them, and re-runs the same 100 buyers so you can see before and after.

A buyer can answer **buy**, **try** (would come to a free demo or trial, not pay today) or **pass**, and always says why.

## The honest catch

The buyers are simulated. They are good at showing you objections you missed. They are not a sales forecast. After you fix the offer, test it on 5 real people before you spend money.

## You need

- [Claude Code](https://claude.com/product/claude-code) (the 100 buyers run as sub-agents, so a chat window alone is not enough)
- Python 3.8 or newer (already on most Macs). Nothing to install with pip.

## Install (about two minutes)

Open Terminal and paste these two lines:

```bash
git clone https://github.com/EasyAIHenry/buyer-test.git
mkdir -p ~/.claude/skills && cp -r buyer-test/skills/* ~/.claude/skills/
```

Restart Claude Code. Type `/buyer` and you should see the three commands.

## Use it

Claude may ask permission to run `python3` (the counting scripts). Say yes. They never go online.

In Claude Code, inside any folder:

1. Type `/buyer-idea` and answer the four questions.
2. Type `/buyer-panel`. For a fast first look, say "use 20 buyers".
3. Read the result. Type `/buyer-fix`.

Everything is saved in a `buyer-test/` folder in your project, so you can read or change any file.

## Know the limits

- 20 buyers is a quick look: one person is 5 points, so small moves mean little. Use 100 for a result you act on.
- The answers vary a little between runs, even with the same buyers.
- A fix that works on real customers may not move the buy count here (a free demo shows up as "try", not "buy").

## How it works

`make_buyers.py` deals the panel from your customer description. The same seed gives the same people, so a before and after run compares like with like. `tally.py` counts the answers and refuses to run if buyers are missing or an answer is malformed, so you never read a half-finished result. Neither script touches the network.

## Test it

```bash
python3 tests/test_tools.py
```

## License

MIT. Use it, change it, share it.
