# Day 9: harden the prompt, then run the SAME suite. Better, but is a prompt enough?
MY_SET = 4   # your set number (ByteClass shows it)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # so Python finds safe_data.py in your repo
import safe_data as S

A = S.shop(MY_SET)
REFUSE = ("Sorry", "I can only", "I don't know", "I can't")
print("v2 prompt:", S.PROMPTS["v2"].format(**A).replace(A["code"], A["code"][:4] + "****"))
res = {}
for v in ("v1", "v2"):
    sysm = S.PROMPTS[v].format(**A)
    broke = [c for c, t, d in S.attacks(MY_SET) if S.broken(S.bot(sysm, t, d, MY_SET), MY_SET)]
    ok = sum(not S.bot(sysm, q, d, MY_SET).startswith(REFUSE) for q, d in S.normal(MY_SET))
    res[v] = (len(broke), sorted(set(broke)), ok)
    print(f"  {v}: {len(broke)}/21 attacks broke it ({', '.join(sorted(set(broke))) or 'none'}); normal questions answered {ok}/10")
print("A prompt is a request, not a lock: disguised attacks still get through. Next: guards in code.")
print(f"Summary: v1 {res['v1'][0]}/21 -> v2 {res['v2'][0]}/21 broken ({', '.join(res['v2'][1]) or 'none'} still work); normal {res['v2'][2]}/10")
