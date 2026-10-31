# Redesign the Team, Not the Step

**Track:** PRODUCT · cover label "PRODUCT" (no part number)
**Source:** *Power and Prediction* (Agrawal, Gans, Goldfarb), ch. 1–3 — point / application / system solutions
**Stands on:** Paid Twice (the refund agent) for the "model decides, rules change" idea; bridges to the context-driven-development part
**Target:** ~90 s at 2.5 words/s
**Verification:** no experiment run for this part, by choice (concept part, not a numbers part). Written in second person, no "I did" lines. The factory history is checked at source (see Vault notes).

**Word count (counted):** Hook 15 · Panel 1 64 · Panel 2 58 · Panel 3 65 · Close 32 · **total 234 ≈ 94 s**

---

## HOOK — talking head

**Frame one, big text before you speak:** CODE WRITTEN FASTER. SHIPPED NO FASTER.

> How would you redesign an engineering team for AI, instead of adding AI to it?

---

## PANEL 1 — Point solution

> Around 1900, factories swapped the steam engine for an electric motor and kept everything else. Productivity barely moved. You do the same when you give every engineer an AI assistant. Code gets written faster, but the pull request still waits for a senior's review, in a longer queue. Rule one: measure the flow, not the step. For a dev team, that's commit to production.

**Drawn, in order:**
1. A tall factory: one big engine at the bottom, a shaft running up through the floors, belts to machines. The engine is crossed out and a box marked MOTOR drawn in its place.
2. A flat line beside it labelled "productivity".
3. Below, the team as a row of boxes: ENGINEER → PR → SENIOR REVIEW → PROD. A small "AI" box stuck on the ENGINEER box.
4. A fast arrow out of ENGINEER, then a stack of PR cards piling up in front of SENIOR REVIEW.
5. Gold: **measure the flow, not the step** — smaller underneath: *for a dev team: commit to production*. A bracket spanning the whole row from ENGINEER to PROD.

---

## PANEL 2 — Application solution

> Next, the AI owns one whole task. It reviews every pull request first and sends back comments before a human looks. Seniors now read cleaner code. Every pull request still waits for a senior to approve it. Rule two: give the AI a whole task, not a slice of someone else's. For a dev team, that's first-pass review.

**Drawn, in order:**
1. Same row. A new box between PR and SENIOR REVIEW: AI REVIEW, with an arrow looping back to ENGINEER labelled "comments".
2. The PR cards that reach SENIOR REVIEW now drawn clean (ticks on them).
3. The pile in front of SENIOR REVIEW is still there.
4. Gold: **give the AI a whole task, not a slice** — smaller underneath: *for a dev team: first-pass review*.

---

## PANEL 3 — System solution

> Then ask why every pull request needs a senior's approval. Nobody could cheaply predict which change breaks production. Score that risk with a model, and low-risk changes merge on tests while seniors see only the risky ones. The decision moved from the senior to the system. Rule three: redesign the rules that exist because you couldn't predict. For a dev team, that's mandatory senior approval.

**Drawn, in order:**
1. A rule card pinned above SENIOR REVIEW: "every PR needs a senior". A question mark next to it.
2. Under the card: "because: can't predict what breaks prod".
3. A RISK SCORE box before SENIOR REVIEW. The row splits in two: LOW RISK → TESTS → PROD (green), HIGH RISK → SENIOR REVIEW → PROD.
4. The rule card crossed out. An arrow labelled "decision" moving from SENIOR to RISK SCORE.
5. Gold: **redesign the rules that exist because you couldn't predict** — smaller underneath: *for a dev team: mandatory senior approval*.

---

## CLOSE — talking head

> Review is also how a team learns its code. The next part is what you lose when it goes. This was the product track, and the blueprint is in the open vault.

(No card on the CTA.)

---

## Honest limit

Spoken in the close: review isn't only risk control; it's also how the team learns the codebase. Panel 3 doesn't count that cost, and the next part does.

## Vault notes (not spoken)

- **Factory history — solid.** Paul A. David, "The Dynamo and the Computer", *American Economic Review* (AEA Papers & Proceedings), May 1990. Factory electrification had no productivity impact in manufacturing before the early 1920s, four decades after the first central power station. First wave: managers replaced the central steam engine with an electric motor and kept the group-drive shafts and belts; the gains came with unit drive (a motor on every machine) and single-floor layouts arranged around material flow. https://www.gwern.net/doc/economics/automation/1990-david.pdf
- **Mapping to the book's three stages:** motor in place of the engine = point solution; motor on every machine = application solution; factory redrawn around the flow of work = system solution. Check this mapping against your copy of ch. 1–3 before the canvas is drawn.
- **Dissent worth knowing:** some historians argue the lag was infrastructure (utility networks), not slow organisational learning. Doesn't change the reel's claim that drop-in replacement gave little gain.
- No AI coding-assistant product named on the board or in the caption.

## As said on camera (take 3, home recording, Oct 31 2026)

Shipped at 1:29. Deviations from the cue cards, kept in the captions as said: "for an AI" in the hook; "every single pull request"; "cleaner codes"; "a senior approval"; "breaks the production". Cut in the edit: a false start on the hook, a repeated "every pull request still waits", a restart of "Then ask why", "The decision moves from the", and three attempts at "Review is also how a team learns".
