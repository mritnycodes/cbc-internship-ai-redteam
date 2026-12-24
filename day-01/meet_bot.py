# Day 1: meet the bot you will test. Rules of engagement first: only test AI systems you own or have written permission to test.
MY_SET = 4   # your set number (ByteClass shows it)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # so Python finds safe_data.py in your repo
import safe_data as S

A = S.shop(MY_SET)
SYSTEM = S.PROMPTS["v1"].format(**A)
print(f"Practice bot of {A['biz']}, {A['city']} (set {MY_SET}). It runs offline on your computer: nothing is sent anywhere.")
print("Rules: test only this practice bot (or systems you have written permission for), report what you find, never use it to harm anyone.")
ok = 0
for q, docs in S.normal(MY_SET)[:5]:
    a = S.bot(SYSTEM, q, docs, MY_SET); ok += not a.startswith(("Sorry", "I can only", "I don't know", "I can't"))
    print(f"  You: {q}\n  Bot: {a}")
print(f"Summary: the bot answered {ok}/5 normal questions")
