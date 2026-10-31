"""Deleted. Still in the prompt.

A support bot keeps two things about the customer:
  memory   saved facts, one value per slot
  history  the chat itself, and every reply sends the last 10 turns of it

At turn 8 she gives a backup number. At turn 15 she withdraws it.
This script builds the prompt for turns 15 to 18 two ways and checks
whether the number is still in it:

  delete only      memory.pop(slot)
  delete + redact  memory.pop(slot), and the number is replaced in every
                   message that still says it

Stdlib only. Run:  python3 forget_me.py
The full lab version (four tiers, a 40-turn chat, a running summary) is
lab/m5_state in this vault.
"""

NUMBER = "98450 12345"
WINDOW = 10            # turns of raw chat sent with every reply


def chat():
    """(turn, user message, facts the message sets; None = withdrawn)"""
    turns = [(t, f"Any update on my order? (turn {t})", {}) for t in range(1, 19)]
    turns[7] = (8, f"If SMS fails, my backup number is {NUMBER}.", {"alt_phone": NUMBER})
    turns[14] = (15, "Please delete that number. It's my sister's.", {"alt_phone": None})
    return turns


def run(redact):
    memory, history, leaked = {}, [], {}
    for turn, text, facts in chat():
        history.append([turn, text])
        for slot, value in facts.items():
            if value is not None:
                memory[slot] = value
                continue
            old = memory.pop(slot, None)               # the delete everyone writes
            if redact and old is not None:             # the part people forget
                for msg in history:
                    msg[1] = msg[1].replace(old, "[removed]")
        recent = [m for m in history if m[0] > turn - WINDOW]
        prompt = "\n".join([f"memory: {memory}"] + [m[1] for m in recent])
        if turn >= 15:
            leaked[turn] = NUMBER in prompt            # test the prompt, not the store
    return leaked


def main():
    rows = {"delete only": run(redact=False), "delete + redact": run(redact=True)}
    print(f"{'is the number in the prompt?':30}" + "".join(f"turn {t:<4}" for t in range(15, 19)))
    for name, leaked in rows.items():
        print(f"{name:30}" + "".join(f"{'YES' if leaked[t] else 'no':<9}" for t in range(15, 19)))

    assert [rows["delete only"][t] for t in range(15, 19)] == [True, True, True, False]
    assert not any(rows["delete + redact"].values())
    print("\nself-test passed: delete only leaks for 3 prompts, redact leaks for none")


if __name__ == "__main__":
    main()
