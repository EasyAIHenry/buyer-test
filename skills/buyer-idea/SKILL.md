---
name: buyer-idea
description: Use when someone wants to test a business, product, class or service idea before launching. Asks 5 plain questions and writes the idea and the pitch to buyer-test/.
---

# buyer-idea: write down the idea and the pitch

Goal: get the idea into two small files so simulated buyers can react to it.

## Do this
1. Ask the user these five questions in ONE message, in plain words. If any answer is missing, ask again for just that one. Do not guess a price or currency.
   - What are you selling? (one sentence)
   - Who is it for? Give 2 to 4 different kinds of person.
   - What will it cost them? (a number)
   - In which currency? (for example SGD or USD)
   - What do they get, and by when? (the result, not the features)
2. Make the folder `buyer-test/` in the current project.
3. Write `buyer-test/customer.json`:
   ```json
   {"who": "<one line>", "price": 199, "currency": "SGD", "segments": ["<kind 1>", "<kind 2>"]}
   ```
   `price` is a number with no symbol.
4. Write `buyer-test/pitch.md`: the pitch in under 120 words, in the seller's own voice. No hype words. Include the price WITH its currency and what the buyer gets, and when.
5. Show both files and ask: "Is this how you would pitch it?" Fix anything they change. (If the user already said to skip questions, say what you wrote and continue.)
6. Tell them the next step is `/buyer-panel`.

## Rules
- Never invent facts about the user's business.
- Keep the pitch honest. A pitch that overpromises gives a result that means nothing.
