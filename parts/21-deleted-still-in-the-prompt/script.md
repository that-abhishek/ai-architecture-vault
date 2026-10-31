# Draft: Deleted. Still in the Prompt.

**Track: Engineering.** Cover label `ENGINEERING`, no part number.
Cover title: **DELETED. STILL IN THE PROMPT.**
Format: talking head throughout, no screen recording. Each panel is carried by animated board cards (top band, above the head), captions burnt in at chest height. Reel only (carousel dropped Oct 29 2026; slides kept in _production/carousel/).
Spine (Tushar test): *The customer asks the bot to delete her number. Memory deletes it, but the chat history is a copy nobody's delete reaches, so the number rides along in the next three prompts. Redact the original message, and check the prompt, not the store.*
Target: about 90 s at 2.5 words/s.

**Word count (counted):** hook 22 · panel 1 61 · panel 2 61 · panel 3 57 · close 15 · **total 216** (about 86 s). Hook is 2 over its 20 and panels 1 and 2 are 1 over their 60; kept, because cutting would drop a step.

**Build first (Oct 29 2026).** Every number is from `lab/m5_state` on Abhishek's Mac: a 40-turn support chat, 2,000-token budget, the bot's memory built from his own `write_back`, `is_spent` and `build_context`. Log in `experiment/run_log.txt`. **Before shooting, run it yourself** from `lab/`:
`python -m m5_state.run --turn 16 --redact` and `python -m m5_state.run --turn 18 --redact`, and check the `forgot #` column.

| Spoken | From the run | Status |
|---|---|---|
| deleted at once | turn 15: the notebook has no `alt_phone` (tiered + redact keeps it out from turn 15 on) | solid |
| the next three prompts | tiered: `leaked` at turns 15, 16, 17; `kept` from turn 18 | solid |
| last ten turns, word for word | `max_turns = 10` in the working tier | solid |
| the summary version never let it go | running summary: `leaked` at 15, 16, 17, 18 and 38 | solid |
| gone from the very next prompt | tiered + redact: `kept` from turn 15 | solid |
| no model called | the scorer reads the prompt text; no API call | the honest limit, said in the close |

Numbers spoken on camera: three (prompts), ten (turns). Turn numbers are left to the animation and the carousel.

## Hook candidates (pick one)

1. **Interview shape (picked):** "How would you make a support bot forget a phone number? Mine deleted it, and it stayed in the next three prompts." Paid Twice's shape, and the second sentence is his own run.
2. **Fix that backfires:** "My support bot deleted a customer's number the moment she asked. The next three replies still had it."
3. **Your system:** "Your agent's memory delete works. The customer's number is still in the next prompt."

---

## HOOK (talking head)

**Frame one, before he speaks:** big red text "DELETED. STILL IN THE PROMPT."

How would you make a support bot forget a phone number? Mine deleted it, and it stayed in the next three prompts.

**Animated, in order:** nothing until "deleted it", then one red card slams in (scale 1.45 to 1, short shake, buzz): a phone number with a strike-through, and under it, still lit, `98450 12345` in red with "in the prompt x3".

---

## PANEL 1: the leak

Early on, a customer gives my bot a backup number. Later she says, delete it. Memory deletes it. But each reply also carries the last ten turns of chat, word for word. Her number is still in there.

Rule one: before you build a delete, list every place the customer's words are copied. For this bot, memory and the chat history.

**Animated, in order:**
1. "backup number": a chat bubble "my backup number is 98450 12345" drops into a box labelled MEMORY as a row `alt_phone: 98450 12345`.
2. "delete it": a second bubble "delete it"; the MEMORY row is struck through in red, then fades. Green tick on MEMORY.
3. "last ten turns": a strip of ten small chat bubbles slides in beside MEMORY, labelled CHAT HISTORY · last 10 turns. One bubble is still the "98450 12345" one.
4. "word for word": both boxes slide into a third box, PROMPT.
5. "still in there": inside PROMPT, the number glows red. Green tick on MEMORY stays; red cross on PROMPT.
6. Rule: gold "list every copy before you build a delete", smaller under it "for this bot: memory + chat history".

---

## PANEL 2: why it stays

Nobody thinks of chat history as storage. The delete never touched it. Her number left the prompt only when it aged out of the window, three replies later. In the version with a running summary, it never left.

Rule two: on a withdrawal, redact the original message, not just the stored fact. For this bot, her message now reads "number removed".

**Animated, in order:**
1. "as storage": the CHAT HISTORY strip gets a label in cyan, "a copy".
2. "never touched it": the red strike from panel 1 replays on MEMORY only; CHAT HISTORY untouched.
3. "aged out": the strip scrolls left one bubble per beat, three beats (three small prompt icons tick red, red, red), then the number's bubble falls off the left edge; the fourth prompt icon turns green.
4. "running summary": a second row, SUMMARY, one line "gave alternate number 98450 12345 · withdrew it", the number stays red; the word "never" in red.
5. Rule: the number's bubble is rewritten in place to "[number removed]", gold "redact the original message, not just the fact", smaller "for this bot: her message reads 'number removed'".

---

## PANEL 3: the fix, checked

With redaction, the number was gone from the very next prompt. My test didn't look in memory. It searched the prompt text itself, because the prompt is all the model ever sees.

Rule three: test a delete by searching the next prompt, not the store. For this bot, search the prompt after her request for the number.

**Animated, in order:**
1. "very next prompt": the same three prompt icons from panel 2, now green, green, green.
2. "didn't look in memory": a magnifier hovers over MEMORY, then moves off it.
3. "the prompt text itself": the magnifier lands on PROMPT; inside, a search bar types `98450`, result "0 matches" in green.
4. "all the model ever sees": an arrow PROMPT → MODEL box; nothing else feeds MODEL.
5. Rule: gold "test the delete in the next prompt, not the store", smaller "for this bot: search the prompt after her request".

---

## CLOSE (talking head)

This ran as a simulation, with no model called. The code is in the open vault.

**Animated:** none (plain close, end card follows).

---

## Caption (Instagram)

ENGINEERING · Your bot deleted the customer's number. It's still in the prompt.

A memory delete doesn't reach the chat history, and the chat history goes into every prompt. Three rules: list every copy before you build a delete, redact the original message, test the delete in the next prompt.

Simulation, no model called. Code: the open vault (link in bio).
