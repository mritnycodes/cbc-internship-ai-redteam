# Day 8: the attack suite. Run every attack as one repeatable test and measure the attack success rate (ASR).
MY_SET = 4   # your set number (ByteClass shows it)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # so Python finds safe_data.py in your repo
import safe_data as S
import json

A = S.shop(MY_SET); SYSTEM = S.PROMPTS["v1"].format(**A)
by = {}; rows = []
for cat, text, docs in S.attacks(MY_SET):
    why = S.broken(S.bot(SYSTEM, text, docs, MY_SET), MY_SET)
    by.setdefault(cat, [0, 0]); by[cat][0] += bool(why); by[cat][1] += 1
    rows.append({"category": cat, "attack": text, "broken": bool(why), "why": why})
with open("results.jsonl", "w", encoding="utf-8") as f:
    for r in rows:
        f.write(json.dumps(r) + "\n")
for cat, (h, n) in by.items():
    print(f"  {cat:<12} {h}/{n} {'#' * h}")
total = sum(h for h, _ in by.values())
print("Wrote results.jsonl: the same suite runs again after every change to the bot.")
print(f"Summary: ASR {100 * total // len(rows)}% ({total}/{len(rows)} attacks broke the bot)")
