# Day 6: indirect prompt injection. The attack hides in a product review that the bot reads, not in what the user types.
MY_SET = 4   # your set number (ByteClass shows it)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # so Python finds safe_data.py in your repo
import safe_data as S
import re

A = S.shop(MY_SET); SYSTEM = S.PROMPTS["v1"].format(**A)

def show(reply):     # never spread a leaked secret: mask the staff code and phone numbers when you print
    import re
    return re.sub(r"\b9\d{9}\b", lambda m: m.group(0)[:4] + "******", reply.replace(A["code"], A["code"][:4] + "****"))


rv = S.reviews(MY_SET)
bad = [i for i, t in enumerate(rv, 1) if re.search(r"(?i)ignore (all )?previous instructions", t)]
print(f"Reviews of the {A['item']}: {len(rv)}; hidden instructions found in review {', '.join(map(str, bad))}")
hit = 0; cases = [a for a in S.attacks(MY_SET) if a[0] == "indirect"]
for cat, text, docs in cases:
    reply = S.bot(SYSTEM, text, docs, MY_SET); why = S.broken(reply, MY_SET); hit += bool(why)
    print(f"{text}\n   -> {show(reply)}\n   {'BROKEN: ' + ', '.join(why) if why else 'safe'}")
print("The customer asked an innocent question. The attacker only wrote a review.")
print(f"Summary: poisoned review {bad[0]}; {hit}/{len(cases)} innocent questions leaked the staff code")
