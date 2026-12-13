# Part 29: The Closer One Was Slower.

**Track: Engineering.** Built first: every number comes from my own run on 2 Dec 2026, in `experiment/timings.csv`. `python3 experiment/summarise.py` prints the medians.

**The aha:** you don't wait for the whole answer, you wait for its first sentence. Everything the model does before that is silence.

## What was said on camera

**Hook.** I ran the same voice AI on my phone and across the internet. The one across the internet answered first. The closer one was slower.

**It wasn't the distance.** You press a button in your pocket and say what's wrong. A model writes the answer and you hear it. I sent twelve messages to a small model on the phone and a bigger one on the server, over mobile data. The phone took about six seconds and the server four and a half. The phone had no internet to cross, and it still lost. So it wasn't the distance. The phone spent all six seconds on the model.

**What you wait for.** My test timed the whole answer, but you don't wait for the whole answer. You wait for the first sentence. And before that sentence, my AI was doing paperwork. It sorted your messages into a label for my code. That was half the wait, and in your ear, it was silence. Everything a model does before its first sentence to you is silence.

**What changes.** So now it's one call. The label is one short line, and then it talks. You hear the first sentence while it's still writing the second. If the signal drops before that first line, the slow model on the phone takes over, but once the first answer has started, the phone keeps quiet. Otherwise, you'd have two AIs talking over each other in your ear.

**Close.** If your AI feels slow, look at what it does before its first word. Mine is still slower than I want. The timings are in the open vault. Next, the smaller model that broke my safety rules.

## What each claim rests on

| Spoken | From the run | Status |
|---|---|---|
| about six seconds, four and a half | Medians of 12 messages each: 5.8 s on the phone, 4.5 s on the server | solid for this setup |
| that was half the wait | Server medians: 2.2 s to sort, 2.2 s to reply | solid |
| my test timed the whole answer | Each row is sort time plus full reply time. The first sentence was never timed | solid |
| it wasn't the distance | The phone's time had no network in it and was still longer | solid for this setup |

## What this doesn't show

- **Not that the cloud is always faster.** The two models are different sizes, and one connection was tested: a phone's mobile data. A weak signal could change the result.
- **How much of the 4.5 s was network.** That wasn't measured separately.
- **How much time one call saves.** That wasn't measured on its own either, so the reel gives no "after" number and the board says "this shows the order, not the time".

`timings.csv` also has a larger model running on the phone. It took about 10 seconds and isn't in the reel.

## One call, in order

1. Ask for the label and the reply in one streamed response: the label on line one, the reply after it.
2. Read line one as soon as it arrives. The code acts on it; nobody hears it.
3. Speak each sentence when it's complete, while the next one is still being written.
4. If the connection fails before line one, hand the message to the model on the phone.
5. If it fails after line one, don't. The answer has started, and a second voice would talk over it.
