# Cue cards — ENGINEERING · PART 20 (Half the Prompt. Same Wait.)

One card per step. Verbatim. Captions are cut from these. The line under each card is what gets drawn during that take.
Plant-then-break: after card "It took fourteen." and after "What is still in those five seconds?", stop for a beat (under a second) before the next card.

**1 · Hook (face)**
How would you take a support bot from fourteen seconds to one? I halved its prompt first. It saved nothing.

**2**
You read the prompt in one pass, the way one query fetches every row.
_Draw: prompt → model box, "1 pass" · "1 query, every row"_

**3**
You write the answer one token per pass, five milliseconds each.
_Draw: t1 t2 t3 t4 · cyan "5 ms each"_

**4**
Each token waits for the one before it.
_Draw: loops back through the model · cyan N+1 · "each one waits for the one before"_

**5**
Rule one: measure output tokens before you trim the prompt. For this bot, the answer was the slow part.
_Draw: RULE 1 — general, then this bot: the answer was the slow part_

**6**
The answer on screen was five hundred words.
_Draw: "answer on screen" bar · "500 words"_

**7**
At five milliseconds a token, that's about three seconds.
_Draw: cyan sum: 500 words x 5 ms = about 3 s_

**8**
It took fourteen.
_Draw: red "took: 14 s" and "?" · then hold a beat before the next card_

**9**
The rest was the model thinking, and the user waits through it.
_Draw: long bar: hatched "thinking, hidden", answer slice · bracket "user waits for all of it"_

**10**
Low effort still thought.
_Draw: row "low effort": still part hatched, red "still thinks"_

**11**
Thinking off took fourteen seconds to five.
_Draw: row "thinking off": answer only · 14 s struck, 5 s_

**12**
Rule two: on a lookup, switch thinking off, don't turn effort down. For this bot, a refund question is a lookup.
_Draw: RULE 2 — general, then this bot: a refund question is a lookup_

**13**
What is still in those five seconds?
_Draw: cyan "what's still in those 5 s?" · hold a beat_

**14**
Words, one pass each.
_Draw: model → token loop, "words: 1 pass each"_

**15**
So I stopped asking for sentences.
_Draw: loop crossed out red_

**16**
The model returns codes, refund or free pickup, and my code writes the sentence.
_Draw: model → { REFUND, FREE_PICKUP } → your code → sentence line_

**17**
Five seconds became one, and the prompt never changed.
_Draw: 5 s struck, 1 s · "prompt: unchanged"_

**18**
Rule three: have the model return codes and let your template write the sentence. For this bot, REFUND and FREE_PICKUP.
_Draw: RULE 3 — general, then this bot: REFUND, FREE_PICKUP_

**19 · Close (face)**
I measured speed, not whether the answers stayed right. That is the next part. Code and run log are in the open vault.
