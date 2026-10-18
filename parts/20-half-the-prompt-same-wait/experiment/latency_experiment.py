"""
Does halving the prompt halve the response time?

Three cases, three runs each, interleaved so network drift hits all cases equally:
  A. long prompt  (~7,000 tokens), full answer
  B. half prompt  (~3,500 tokens), full answer
  C. long prompt  (~7,000 tokens), answer capped at 40 words

Each call is split into two phases:
  think = from sending the request until the first visible word (prefill + hidden thinking)
  write = from the first visible word to the end

Run:
  pip install anthropic
  export ANTHROPIC_API_KEY=sk-ant-...
  python latency_experiment.py | tee run_log.txt
"""
import statistics, time
import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"
RUNS = 3
MAX_TOKENS = 4000   # high enough that no answer gets cut off
QUESTION = ("A customer bought a mixer grinder 20 days ago. It arrived with a cracked jar, "
            "but they only noticed today. What are all their options? Explain in detail.")

def clause(i):
    return (f"Policy {i}. For orders in category {i % 7} shipped from warehouse W{i % 5}, returns are "
            f"accepted within {10 + i % 20} days if the item is unused and in original packaging. "
            f"Refunds go to the original payment method within {3 + i % 4} business days. Damaged items "
            f"reported within 48 hours get a free pickup; after that the customer pays a pickup fee of "
            f"{50 + i} rupees. Exchanges follow the same window, and a second exchange on the same order "
            f"needs supervisor approval. Gift orders are refunded as store credit only.")

def run(n_clauses, suffix):
    system = "You are a support agent. Follow these policies.\n\n" + "\n".join(clause(i) for i in range(n_clauses))
    t0, text_start, saw_thinking = time.perf_counter(), None, False
    with client.messages.stream(model=MODEL, max_tokens=MAX_TOKENS, system=system,
                                messages=[{"role": "user", "content": QUESTION + suffix}]) as s:
        for ev in s:
            if ev.type == "content_block_start":
                kind = ev.content_block.type
                if kind in ("thinking", "redacted_thinking"):
                    saw_thinking = True
                elif kind == "text" and text_start is None:
                    text_start = time.perf_counter() - t0
        msg = s.get_final_message()
    total = time.perf_counter() - t0
    text_start = text_start if text_start is not None else total
    visible = " ".join(b.text for b in msg.content if b.type == "text")
    return dict(inp=msg.usage.input_tokens, out=msg.usage.output_tokens, words=len(visible.split()),
                think=text_start, write=total - text_start, total=total,
                thinking=saw_thinking, stop=msg.stop_reason)

CASES = {
    "A long prompt, full answer": (44, ""),
    "B half prompt, full answer": (22, ""),
    "C long prompt, 40-word answer": (44, " Answer in at most 40 words."),
}

results = {name: [] for name in CASES}
for r in range(RUNS):
    for name, (n, suffix) in CASES.items():
        x = run(n, suffix)
        results[name].append(x)
        print(f"run {r+1} | {name:30} | in {x['inp']:5} | out {x['out']:5} | visible words {x['words']:4} | "
              f"think {x['think']:5.2f}s | write {x['write']:5.2f}s | total {x['total']:5.2f}s | "
              f"thinking={x['thinking']} stop={x['stop']}", flush=True)

print("\nMEDIANS")
print(f"{'case':30} | {'in tok':>6} | {'out tok':>7} | {'words':>5} | {'think':>6} | {'write':>6} | {'total':>6} | {'ms/out tok':>10}")
for name, rs in results.items():
    med = lambda k: statistics.median(x[k] for x in rs)
    per_tok = statistics.median(x["total"] / max(x["out"], 1) * 1000 for x in rs)
    print(f"{name:30} | {med('inp'):6.0f} | {med('out'):7.0f} | {med('words'):5.0f} | {med('think'):5.2f}s | "
          f"{med('write'):5.2f}s | {med('total'):5.2f}s | {per_tok:9.1f}")
