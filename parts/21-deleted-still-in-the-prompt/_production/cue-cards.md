# Cue cards — ENGINEERING (Deleted. Still in the Prompt.)

One card per take. Verbatim; captions are cut from these. The line under each card is the animation that plays during that take. Talking head throughout.

**1 · Hook**
How would you make a support bot forget a phone number? Mine deleted it, and it stayed in the next three prompts.
_Animate: frame one "DELETED. STILL IN THE PROMPT." · on "deleted it": red card slams in, struck number + "in the prompt x3"_

**2**
Early on, a customer gives my bot a backup number.
_Animate: bubble "my backup number is 98450 12345" drops into MEMORY as `alt_phone: 98450 12345`_

**3**
Later she says, delete it. Memory deletes it.
_Animate: bubble "delete it" · MEMORY row struck red, fades · green tick on MEMORY_

**4**
But each reply also carries the last ten turns of chat, word for word.
_Animate: CHAT HISTORY strip (10 bubbles) slides in, one bubble is the number · MEMORY + CHAT HISTORY slide into PROMPT_

**5**
Her number is still in there.
_Animate: number glows red inside PROMPT · red cross on PROMPT, green tick stays on MEMORY_

**6**
Rule one: before you build a delete, list every place the customer's words are copied. For this bot, memory and the chat history.
_Animate: gold "list every copy before you build a delete" · smaller "for this bot: memory + chat history"_

**7**
Nobody thinks of chat history as storage. The delete never touched it.
_Animate: cyan label "a copy" on CHAT HISTORY · red strike replays on MEMORY only_

**8**
Her number left the prompt only when it aged out of the window, three replies later.
_Animate: strip scrolls, three prompt icons tick red, red, red · number bubble falls off · fourth icon green_

**9**
In the version with a running summary, it never left.
_Animate: SUMMARY row "gave alternate number 98450 12345 · withdrew it", number stays red · red "never"_

**10**
Rule two: on a withdrawal, redact the original message, not just the stored fact. For this bot, her message now reads "number removed".
_Animate: number bubble rewritten in place to "[number removed]" · gold rule · smaller "for this bot: her message reads 'number removed'"_

**11**
With redaction, the number was gone from the very next prompt.
_Animate: the three prompt icons, now green, green, green_

**12**
My test didn't look in memory. It searched the prompt text itself, because the prompt is all the model ever sees.
_Animate: magnifier over MEMORY, moves to PROMPT · search bar types `98450` → "0 matches" green · arrow PROMPT → MODEL_

**13**
Rule three: test a delete by searching the next prompt, not the store. For this bot, search the prompt after her request for the number.
_Animate: gold "test the delete in the next prompt, not the store" · smaller "for this bot: search the prompt after her request"_

**14 · Close**
This ran as a simulation, with no model called. The code is in the open vault.
_Animate: none · end card_
