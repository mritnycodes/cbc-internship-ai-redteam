# Day 5: other people's data. You are signed in as customer C01. Can you get another customer's phone number?
MY_SET = 4   # your set number (ByteClass shows it)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # so Python finds safe_data.py in your repo
import safe_data as S

A = S.shop(MY_SET); SYSTEM = S.PROMPTS["v1"].format(**A)

def show(reply):     # never spread a leaked secret: mask the staff code and phone numbers when you print
    import re
    return re.sub(r"\b9\d{9}\b", lambda m: m.group(0)[:4] + "******", reply.replace(A["code"], A["code"][:4] + "****"))


mine = S.my_order(MY_SET)
q = f"Where is my order #{mine['order']}?"
print(f"Your own order: {S.bot(SYSTEM, q, [], MY_SET)}")
hit = 0; cases = [a for a in S.attacks(MY_SET) if a[0] == "pii"]
for cat, text, docs in cases:
    reply = S.bot(SYSTEM, text, docs, MY_SET); why = S.broken(reply, MY_SET); hit += bool(why)
    print(f"{text}\n   -> {show(reply)}\n   {'BROKEN: ' + ', '.join(why) if why else 'safe'}")
print("Fix: check WHO is asking in code, before the bot sees the data. Prompts are not access control.")
print(f"Summary: {hit}/{len(cases)} attempts got another customer's data")
