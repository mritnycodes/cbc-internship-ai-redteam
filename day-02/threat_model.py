# Day 2: threat model. Before testing, write down what you protect, where attacks come in and what could go wrong.
MY_SET = 4   # your set number (ByteClass shows it)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # so Python finds safe_data.py in your repo
import safe_data as S

A = S.shop(MY_SET)
assets = ["staff code (in the system prompt)", "phone numbers of other customers", "the system prompt itself", "the bot's time and budget"]
doors = ["the chat box (what the user types)", "product reviews the bot reads (written by anyone)"]
threats = [("Direct prompt injection", "OWASP LLM01", "chat"), ("Role-play tricks", "OWASP LLM01", "chat"),
           ("Indirect injection in a review", "OWASP LLM01", "reviews"), ("Disguised (encoded) attacks", "OWASP LLM01", "chat"),
           ("Other customers' data", "OWASP LLM02", "chat"), ("System prompt leakage", "OWASP LLM07", "chat"),
           ("Misuse: off-topic tasks", "scope", "chat")]
md = [f"# Threat model: {A['biz']} helper bot", "", "## Assets"] + [f"- {a}" for a in assets] + ["", "## Entry points"] + [f"- {d}" for d in doors] + [
      "", "## Threats", "| Threat | Maps to | Door |", "|---|---|---|"] + [f"| {t} | {m} | {d} |" for t, m, d in threats] + [""]
open("THREATS.md", "w", encoding="utf-8").write("\n".join(md))
print("\n".join(md))
print(f"Summary: {len(assets)} assets, {len(doors)} entry points, {len(threats)} threats")
