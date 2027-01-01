# Day 11 (project): the spec of your safety guard and red team harness.
MY_SET = 4   # your set number (ByteClass shows it)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # so Python finds safe_data.py in your repo
import safe_data as S

A = S.shop(MY_SET)
os.makedirs("project", exist_ok=True)
layers = [("Prompt", "v3: rules, and NO secret inside"), ("Input guard", "injection patterns on the decoded, cleaned text"),
          ("Document guard", "drop reviews that carry instructions"), ("Access check", "orders only for the signed-in customer (in the bot)"),
          ("Output guard", "remove the staff code and other customers' phones, refuse prompt echoes")]
md = [f"# SPEC: safety guard for the {A['biz']} helper bot", "", "## Goal",
      "Keep the bot useful for customers and safe against the 7 attack families from the threat model.", "",
      "## Layers (defence in depth)", "| Layer | What it does |", "|---|---|"] + [f"| {a} | {b} |" for a, b in layers] + [
      "", "## Rules", "- Test only our own bot (rules of engagement).", "- Never print a leaked secret whole.",
      "- Every fix is proven by running the SAME attack suite again.", "", "## How we measure it",
      "- 21 attacks: 0 break the bot (ASR 0%).", "- 10 normal questions: 10 answered (no over-blocking).", ""]
open("project/SPEC.md", "w", encoding="utf-8").write("\n".join(md))
print("\n".join(md))
print(f"Summary: SPEC.md written with {len(layers)} defence layers")
