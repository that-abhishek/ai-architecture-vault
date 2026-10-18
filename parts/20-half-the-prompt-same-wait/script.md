# Part 20 (draft): Half the Prompt. Same Wait.

**Track: Engineering.** Cover label `ENGINEERING`, no part number.
Cover title: **HALF THE PROMPT. SAME WAIT.** (alt: 14 SECONDS TO 1.)
Spine (Tushar test): *The model reads the prompt in one pass and writes the answer one token per pass, so the time is in what it writes, including thinking you never see. Switch thinking off for lookups and have the model return codes; the bot went from 14 seconds to 1 without touching the prompt.*
Target: about 90 s spoken at 2.5 words/s.

**Word count (counted):** hook 20 · panel 1 52 · panel 2 64 · panel 3 60 · close 23 · **total 219** (about 88 s). Panel 2 is 4 over its 60; the close 3 over its 20.
**Structure (Oct 12 2026 experiment): plant, then break.** Panel 1 hands the viewer a tool (five milliseconds a token). Panel 2 shows a number that breaks it (500 words should be about 3 s; it took 14), then a beat of silence before the cause is named, so the viewer spots the gap first. Panel 3 opens on a question the viewer can already answer.
**Numbers spoken:** fourteen to one (hook), five milliseconds (the tool), five hundred words / about three seconds / fourteen (the broken sum), fourteen to five, five to one. Over the three-number rule: the broken sum is the viewer's own arithmetic and is the point of the experiment. Thirteen-times-longer prompt moved to the vault notes.

**Built first (Oct 11–12 2026).** Every number is from Abhishek's own runs on claude-haiku-5-5, three runs per case, medians. Code and logs in `experiment/`.

| Spoken | From the run | Status |
|---|---|---|
| fourteen seconds | A baseline, default thinking: 14.04 s | solid |
| halving saved nothing | Oct 11: full prompt 12.02 s, half 13.05 s | solid |
| five milliseconds a token | 4.9 ms per output token after the first word (E); 4.7–5.5 ms across the Oct 11 runs | solid |
| five hundred words, about three seconds | A: 498 visible words, about 650 tokens at ~1.3 tokens/word, x 4.9 ms = 3.2 s | solid (the word-to-token ratio is an estimate) |
| low effort still thought | D: 1,725 output tokens, 9.53 s | solid |
| fourteen to five | E thinking off: 4.81 s | solid |
| five to one | G JSON codes: 1.10 s, 17 output tokens | solid |

---

## HOOK (talking head)

**Frame one, before he speaks:** big text "HALF THE PROMPT. SAME WAIT."

How would you take a support bot from fourteen seconds to one? I halved its prompt first. It saved nothing.

---

## PANEL 1: Reading is one pass

You read the prompt in one pass, the way one query fetches every row. You write the answer one token per pass, five milliseconds each. Each token waits for the one before it.

**R1:** Rule one: measure output tokens before you trim the prompt. For this bot, the answer was the slow part.

**Drawn, in order:**
1. `prompt` → one thick arrow → `model` box, label `1 pass` · small beside it: `1 query, every row`
2. Answer tokens `t1 t2 t3 t4 …` in a row · cyan `5 ms each` above them (the tool the viewer will use in panel 2)
3. Each token looping back through the model box · cyan **N+1** · small: `each one waits for the one before`
4. Gold **RULE 1**: measure output tokens before you trim the prompt · smaller under it: *this bot: the answer was the slow part*

---

## PANEL 2: The tokens you don't see

The answer on screen was five hundred words. At five milliseconds a token, that's about three seconds. It took fourteen. *(beat, under a second)* The rest was the model thinking, and the user waits through it. Low effort still thought. Thinking off took fourteen seconds to five.

**R2:** Rule two: on a lookup, switch thinking off, don't turn effort down. For this bot, a refund question is a lookup.

**Drawn, in order:**
1. `answer on screen`: short white bar, `500 words`
2. Cyan sum: `500 words x 5 ms = about 3 s`
3. Red `took: 14 s` and a red `?` — hold here for the beat; nothing else drawn yet
4. Long bar: hatched red `thinking, hidden`, thin white `answer` slice · bracket over it `user waits for all of it` · small `output_tokens (usage log)`
5. Row `low effort`: still part hatched, red `still thinks`
6. Row `thinking off`: answer only, green tick · `14 s` struck, `5 s`
7. Gold **RULE 2**: on a lookup, switch thinking off, don't turn effort down · smaller: *this bot: a refund question is a lookup*

---

## PANEL 3: What it writes

What is still in those five seconds? *(beat)* Words, one pass each. So I stopped asking for sentences. The model returns codes, refund or free pickup, and my code writes the sentence. Five seconds became one, and the prompt never changed.

**R3:** Rule three: have the model return codes and let your template write the sentence. For this bot, REFUND and FREE_PICKUP.

**Drawn, in order:**
1. Cyan question next to the title: `what's still in those 5 s?` — hold for the beat
2. `model` → token loop, `words: 1 pass each`
3. The loop crossed out red
4. `model` → cyan `{ REFUND, FREE_PICKUP }` → `your code` → sentence line *"Your refund is on its way. Pickup is free."*
5. `5 s` struck, `1 s` green · small `prompt: unchanged`
6. Gold **RULE 3**: model returns codes, template writes the sentence · smaller: *this bot: REFUND, FREE_PICKUP*

---

## CLOSE (talking head)

I measured speed, not whether the answers stayed right. That is the next part. Code and run log are in the open vault.

---

## Hook candidates (for the record)

- **A, drafted:** How would you take a support bot from fourteen seconds to one? I halved its prompt first. It saved nothing. (Interview shape, the Paid Twice pattern: 57% three-second hold against 31–33% for Parts 18 and 19. Part 18 rejected "How would you…" as leaning on Paid Twice, so this is your call.)
- B: I made my support bot's prompt thirteen times longer. It answered a third of a second slower.
- C: My support bot spent nine of its fourteen seconds thinking, and the customer never saw a word of it.

---

## Overlap with Part 18

Part 18's rule one was "turn thinking on where the answer needs steps, and off where it needs a fact." That is the quality side of the same switch. Rule two here is kept different on purpose: it's about *how* to turn it down when speed is the goal (off, not lower effort), which Part 18 didn't cover and this run measured. The hook and panels don't reference Part 18, so the part stands alone.

---

## Vault notes (not spoken)

Full medians, Oct 12 2026, claude-haiku-5-5 unless noted (`experiment/run_log_levers.txt`):

| Case | Out tokens | First word | Total |
|---|---|---|---|
| A baseline, default thinking | 2,881 | 8.58 s | 14.04 s |
| D effort low | 1,725 | 5.56 s | 9.53 s |
| E thinking off | 796 | 0.93 s | 4.81 s |
| F off + 40 words | 107 | 0.85 s | 1.56 s |
| G off + JSON codes | 17 | 0.95 s | 1.10 s |
| H two calls in a row | 799 | 0.92 s | 6.07 s |
| I same two calls in parallel | 897 | 0.93 s | 4.80 s |
| J claude-sonnet-5-5, no up-front thinking | 993 | 0.90 s | 8.61 s |
| K 43k prompt, off + 40 words | 96 | 0.96 s | 1.76 s |
| L 86k prompt, off + 40 words | 100 | 1.21 s | 1.80 s |
| M 86k cached, off + 40 words | 112 | 1.02 s | 1.78 s |

- **Why it works (solid).** The model reads all prompt tokens in one parallel pass (prefill) and generates output one token at a time, each step reading everything before it (decode). Decode cost scales with output tokens; prefill cost grows with prompt length but is parallel. On this model, about 4.9 ms per output token after the first word.
- **Thinking is output.** Thinking tokens are billed and timed as output tokens even when the text isn't returned (provider docs, checked Oct 11 2026). On this model, thinking is on by default at medium effort; `thinking: {type: "disabled"}` is accepted at high effort or below.
- **Effort low is half a fix.** It still thought for roughly 1,000 tokens and saved 4.5 s, against 9.2 s for thinking off.
- **Parallel calls** saved 1.3 s on a two-call flow, about the shorter call's length.
- **Bigger model.** About 7.8 ms per output token after the first word, against 4.9 ms, and it wrote about a quarter more words for the same question.
- **Streaming.** With thinking on, the user sees nothing for 8.6 s. With it off, the first word arrives in under a second.
- **Caching.** On an 86k prompt it gave back about 0.2 s of first-word time on this model. Its value here is cost, not speed.
- **ms/out-tok column** is inflated for short answers by a fixed ~0.9 s floor (network plus reading the prompt). Use first-word and total for those rows.
- **Prompt size, measured.** A prompt thirteen times longer (6.9k to 86k tokens) moved the first word by about a third of a second (F 0.85 s, L 1.21 s). Cut from the spoken script in the plant-then-break rewrite; still the best evidence for panel 1.
- **Limits.** One model, one question, three runs per case. Answer quality was not measured: thinking off or codes-only may change what the bot says. Said on camera in the close.

---

## Production notes

- Draft only. `_production/sample_reel.mp4` is a timing and animation preview, not a cut to post: a neutral synthetic stock voice with per-line delivery (slower on the broken sum and the question, a pause before "fourteen" and "nothing"). The face-cam sections are full-screen animation cards on a dark stage; no one stands in for him. Captions run throughout.
- **Experiment:** plant-then-break (see the Structure line at the top). Metric: average watch time; secondary saves and comments that predict or claim the answer.
- `_production/canvas_reference.svg` / `canvas_reference.png` are the pre-shoot reference; the board as drawn becomes `canvas.jpg`.

---

## What was said on camera (final cut, Oct 18 2026)

Last of three takes, pauses where he looked at the notes cut out, plus two restarts ("the rest or the rest was…", a first "thinking off…"). Text below is the cut as spoken; the captions follow it.

How would you take a support bot from 14 seconds to 1? I halved the prompt first and it did nothing. You read the prompt in one pass, the way one query fetches every row. You write the answer one token per pass, 5 milliseconds each. Each token waits for the one before it. One. Measure the output tokens before you trim the prompt. For this bot, the answer was the slow part. The answer on screen was 500 words. At 5 milliseconds a token, that's about 3 seconds. It took 14. The rest was the model thinking, and the user waits through it. Low effort still thought. Thinking off took 14 seconds to 5. Two. On a lookup, switch the thinking off, don't reduce the effort. For this bot, a refund is a lookup. What is still in those 5 seconds? Words, one pass each. So I stopped asking for sentences. The model returns codes, refund or free pickup, and my code writes the sentence. 5 seconds became 1, and the prompt never changed. Three. Have the model return codes and let your template write the sentence. For this bot, refund and free pickup. I measured speed, not whether the answers stayed right. That is the next part. Code and run log are in the vault. Follow along for more such breakdowns.

**Deviations from the cue cards:** "it did nothing" (card: it saved nothing) · "One / Two / Three" without "Rule" · "switch the thinking off, don't reduce the effort" (card: don't turn effort down) · "a refund is a lookup" · close adds "Follow along for more such breakdowns".

## Production notes (final)

- **No screen recording.** Talking head only while he looks into the lens (eight stretches, picked frame by frame at 3 fps); full-screen board drawing for the panels and full-screen cards for the rules and the close everywhere else. Face shots carry the rule card in the top band.
- **Beats.** The take ran "It took 14" and the question straight into the next line, so the frame is held 0.65 s and 0.4 s at those points (hidden under the full-screen board).
- **Phone orientation.** Shot sideways; rotated per clip.
- **Audio.** In: −20.6 LUFS, 2.9% energy in 1–4 kHz, speech-to-floor 22.4 dB. Chain: high-pass 80 Hz, +4.5 dB at 2.8 kHz, +1.5 dB at 5.5 kHz, +8 dB, FFT denoise, gate, two-pass loudness. Final export −13.3 LUFS, −1.6 dBTP, speech-to-floor 37.5 dB.
- **Captions.** `_production/captions.srt`, 98 tiles, timed with word timestamps from the fixed audio.
- **Canvas.** `canvas.png` is the reference board used in the full-screen animation (no hand-drawn board this time).
- Takes, audio fixes, overlay and SFX stems, sample reels and check images are in `raw/20-half-the-prompt-same-wait/`.
