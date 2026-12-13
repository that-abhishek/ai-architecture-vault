#!/usr/bin/env python3
"""Medians from timings.csv: how long each model took to sort a message into a label, and to write the reply.

Run: python3 experiment/summarise.py
"""
import csv
import pathlib
import statistics

rows = list(csv.DictReader((pathlib.Path(__file__).parent / "timings.csv").open()))
groups = {}
for row in rows:
    groups.setdefault(row["where"], []).append(row)

print(f"{'where':<22}{'messages':>9}{'sort':>8}{'reply':>8}{'total':>8}   (median seconds)")
medians = {}
for where, group in groups.items():
    for row in group:
        assert int(row["sort_ms"]) + int(row["reply_ms"]) == int(row["total_ms"]), row
    medians[where] = [statistics.median(int(r[k]) for r in group) / 1000 for k in ("sort_ms", "reply_ms", "total_ms")]
    print(f"{where:<22}{len(group):>9}" + "".join(f"{m:>7.1f}s" for m in medians[where]))

sort, _, total = medians["server, big model"]
print(f"\nOn the server, sorting was {sort / total:.0%} of the wait, and nobody hears it.")
assert total < medians["phone, small model"][2], "the closer one should be slower"
print("Check passed: the closer one was slower.")
