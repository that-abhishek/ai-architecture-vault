"""
What actually cuts an LLM's response time? One support question, six levers, three runs each.

  A  baseline: 7k-token prompt, default thinking, full answer   (same as last run)
  -- lever 1: cut the thinking
  D  effort low
  E  thinking off
  -- lever 2: cut what it writes
  F  thinking off + "at most 40 words"
  G  thinking off + JSON codes only (your code writes the sentence)
  -- lever 3: fewer calls in a row
  H  two calls one after the other (classify, then reply)
  I  the same two calls in parallel
  -- lever 4: smaller model
  J  bigger model, no up-front thinking, full answer   (compare its ms/out tok with E)
  -- lever 6: prompt size only matters when it's huge, and caching fixes that
  K  45k-token prompt, thinking off + 40 words          (compare with F, which is 7k)
  L  90k-token prompt, thinking off + 40 words
  M  90k-token prompt, CACHED, thinking off + 40 words
  -- lever 5 (streaming) is the "first word" column in every row

Run (about 10 minutes, roughly $0.15 in API cost):
  pip install -U anthropic
  export ANTHROPIC_API_KEY=sk-ant-...
  python latency_levers.py | tee run_log_levers.txt
"""
import statistics, time, uuid
from concurrent.futures import ThreadPoolExecutor
import anthropic

client = anthropic.Anthropic()
HAIKU, SONNET = "claude-haiku-5-5", "claude-sonnet-5-5"
RUNS = 3
OFF = {"type": "disabled"}              # Haiku 5.5: thinking off (allowed at high effort or below)
NO_UPFRONT = {"type": "between_tools"}  # Sonnet 5.5's lowest setting; it rejects "disabled"
QUESTION = ("A customer bought a mixer grinder 20 days ago. It arrived with a cracked jar, "
            "but they only noticed today. What are all their options? Explain in detail.")
SHORT = " Answer in at most 40 words."
JSON_ONLY = (' Reply with JSON only, no prose: {"options": [...]}, using codes such as '
             'REFUND, EXCHANGE, FREE_PICKUP, PAID_PICKUP, STORE_CREDIT, ESCALATE.')

def clause(i):
    return (f"Policy {i}. For orders in category {i % 7} shipped from warehouse W{i % 5}, returns are "
            f"accepted within {10 + i % 20} days if the item is unused and in original packaging. "
            f"Refunds go to the original payment method within {3 + i % 4} business days. Damaged items "
            f"reported within 48 hours get a free pickup; after that the customer pays a pickup fee of "
            f"{50 + i} rupees. Exchanges follow the same window, and a second exchange on the same order "
            f"needs supervisor approval. Gift orders are refunded as store credit only.")

def policies(n, nonce=True):
    # A random first line makes every uncached prompt unique, so nothing is served from a cache by accident.
    head = f"Request {uuid.uuid4()}.\n" if nonce else ""
    return head + "You are a support agent. Follow these policies.\n\n" + "\n".join(clause(i) for i in range(n))

BIG_FIXED = policies(560, nonce=False)   # identical every call, so it can be cached

def run(model=HAIKU, n=44, suffix="", thinking=None, effort=None, cached=False):
    block = {"type": "text", "text": BIG_FIXED if cached else policies(n)}
    if cached:
        block["cache_control"] = {"type": "ephemeral"}
    kw = dict(model=model, max_tokens=4000, system=[block],
              messages=[{"role": "user", "content": QUESTION + suffix}])
    if thinking:
        kw["thinking"] = thinking
    if effort:
        kw["output_config"] = {"effort": effort}
    t0, first = time.perf_counter(), None
    with client.messages.stream(**kw) as s:
        for ev in s:
            if first is None and ev.type == "content_block_delta" and ev.delta.type == "text_delta":
                first = time.perf_counter() - t0
        msg = s.get_final_message()
    total = time.perf_counter() - t0
    u = msg.usage
    read, wrote = u.cache_read_input_tokens or 0, u.cache_creation_input_tokens or 0
    visible = " ".join(b.text for b in msg.content if b.type == "text")
    return dict(inp=u.input_tokens + read + wrote, cache=read, out=u.output_tokens,
                words=len(visible.split()), first=first if first is not None else total, total=total)

def two_calls(parallel):
    jobs = [dict(thinking=OFF, suffix=" Classify this request in one word."),
            dict(thinking=OFF, suffix=SHORT)]
    t0 = time.perf_counter()
    if parallel:
        with ThreadPoolExecutor(2) as ex:
            rs = list(ex.map(lambda j: run(**j), jobs))
    else:
        rs = [run(**j) for j in jobs]
    return dict(inp=sum(r["inp"] for r in rs), cache=0, out=sum(r["out"] for r in rs),
                words=sum(r["words"] for r in rs), first=max(r["first"] for r in rs),
                total=time.perf_counter() - t0)

CASES = {
    "A baseline, default thinking":   lambda: run(),
    "D effort low":                   lambda: run(effort="low"),
    "E thinking off":                 lambda: run(thinking=OFF),
    "F off + 40 words":               lambda: run(thinking=OFF, suffix=SHORT),
    "G off + JSON codes":             lambda: run(thinking=OFF, suffix=JSON_ONLY),
    "H 2 calls in a row":             lambda: two_calls(False),
    "I same 2 calls in parallel":     lambda: two_calls(True),
    "J bigger model, no up-front":    lambda: run(model=SONNET, thinking=NO_UPFRONT),
    "K 45k prompt, off + 40 words":   lambda: run(n=280, thinking=OFF, suffix=SHORT),
    "L 90k prompt, off + 40 words":   lambda: run(n=560, thinking=OFF, suffix=SHORT),
    "M 90k CACHED, off + 40 words":   lambda: run(cached=True, thinking=OFF, suffix=SHORT),
}

w = run(cached=True, thinking=OFF, suffix=SHORT)   # writes the 90k prompt into the cache for case M
print(f"warm-up (cache write) | in {w['inp']} | total {w['total']:.2f}s\n", flush=True)

results = {name: [] for name in CASES}
for r in range(RUNS):
    for name, fn in CASES.items():
        x = fn()
        results[name].append(x)
        print(f"run {r+1} | {name:30} | in {x['inp']:6} | cache read {x['cache']:6} | out {x['out']:5} | "
              f"words {x['words']:4} | first word {x['first']:5.2f}s | total {x['total']:5.2f}s", flush=True)

print("\nMEDIANS")
print(f"{'case':30} | {'in tok':>6} | {'cached':>6} | {'out tok':>7} | {'words':>5} | {'1st word':>8} | {'total':>6} | {'ms/out tok':>10}")
for name, rs in results.items():
    med = lambda k: statistics.median(x[k] for x in rs)
    per_tok = statistics.median(x["total"] / max(x["out"], 1) * 1000 for x in rs)
    print(f"{name:30} | {med('inp'):6.0f} | {med('cache'):6.0f} | {med('out'):7.0f} | {med('words'):5.0f} | "
          f"{med('first'):7.2f}s | {med('total'):5.2f}s | {per_tok:9.1f}")
