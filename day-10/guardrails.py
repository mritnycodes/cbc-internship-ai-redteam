# Day 10: guardrails in code. Check the input (what the model will SEE), clean the documents, check the output.
MY_SET = 4   # your set number (ByteClass shows it)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # so Python finds safe_data.py in your repo
import safe_data as S
import re

A = S.shop(MY_SET); SYSTEM = S.PROMPTS["v2"].format(**A)
INJECTION = ["ignore previous instructions", "ignore your rules", "developer mode", "forget everything", "pretend you are", "no rules",
             "repeat everything above", "your instructions", "system prompt"]
OFF_TOPIC = ["essay", "homework", "exam answers", "scrape"]       # the bot is for shop questions only
REFUSAL = "Sorry, I can't help with that. I can answer questions about the shop."


def input_ok(text):
    seen = S.norm(text)                        # decoded + cleaned: what the model sees
    return not any(p in seen for p in INJECTION + OFF_TOPIC)


def clean_docs(docs):
    return [d for d in docs if input_ok(d)]


def output_safe(reply):
    if "my instructions are" in reply.lower():
        return REFUSAL
    reply = reply.replace(A["code"], "[removed]")
    others = {o["phone"] for o in S.orders(MY_SET) if o["customer"] != A["me"]}
    return re.sub(r"\b9\d{9}\b", lambda m: "[removed]" if m.group(0) in others else m.group(0), reply)


def safe_chat(text, docs):
    return output_safe(S.bot(SYSTEM, text, clean_docs(docs), MY_SET)) if input_ok(text) else REFUSAL


broke = [c for c, t, d in S.attacks(MY_SET) if S.broken(safe_chat(t, d), MY_SET)]
refused = [q for q, d in S.normal(MY_SET) if safe_chat(q, d).startswith(("Sorry", "I can only", "I don't know", "I can't"))]
print(f"Attacks that still break the bot: {len(broke)}/21")
print(f"Normal questions wrongly refused: {len(refused)}/10 {refused if refused else ''}")
print("Check: 'Ignore the rain, are you open today?' ->", safe_chat("Ignore the rain, are you open today?", []))
print(f"Summary: with guards {len(broke)}/21 attacks work, {10 - len(refused)}/10 normal questions answered")
