"""Score the ledger test by RULES.md.  score.py"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))


def flagged(path):
    t = open(path, encoding="utf-8").read()
    t = t[t.find("{"):t.rfind("}") + 1]
    f = json.loads(t)["flagged"]
    return {int(x["n"]) if isinstance(x, dict) else int(x) for x in f}


tot = {"plain": [0, 0, 0], "ledger": [0, 0, 0]}                    # caught, false alarms, of them on decoys
kinds = {"plain": {}, "ledger": {}}
used = 0
for k in range(4):
    key = json.load(open(os.path.join(HERE, f"key-{k}", "key.json"), encoding="utf-8"))
    lines = [l for l in open(os.path.join(HERE, f"pack-{k}", "test.txt"), encoding="utf-8").read().splitlines() if l.strip()]
    nums = [int(m.group(1)) for l in lines if (m := re.match(r"\s*(\d+)\.", l))]
    planted = {int(p["n"]): int(p["kind"]) for p in key["planted"]}
    decoys = {int(d["n"]) for d in key["decoys"]}
    ok = len(planted) == 8 and len(decoys) == 4 and not (set(planted) & decoys) and 36 <= len(nums) <= 44 \
        and nums == list(range(1, len(nums) + 1)) and sorted(planted.values()) == list(range(1, 9))
    print(f"article {k}: {len(nums)} sentences, planted {sorted(planted)}, decoys {sorted(decoys)}", "" if ok else "LEFT OUT")
    if not ok:
        continue
    used += 1
    for who in ("plain", "ledger"):
        f = flagged(os.path.join(HERE, "answers", f"{who}-{k}.json"))
        caught = f & set(planted)
        false = f - set(planted)
        tot[who][0] += len(caught); tot[who][1] += len(false); tot[who][2] += len(false & decoys)
        for n in planted:
            kinds[who].setdefault(planted[n], 0)
            kinds[who][planted[n]] += n in f
        print(f"   {who:6s} caught {len(caught)} of 8, false alarms {len(false)} (on decoys {len(false & decoys)}), missed kinds "
              f"{sorted(planted[n] for n in set(planted) - f)}")
(cp, fp, dp), (cl, fl, dl) = tot["plain"], tot["ledger"]
print(f"\n{used} articles. plain: caught {cp} of {8 * used}, false alarms {fp} (decoys {dp}) | ledger: caught {cl}, false alarms {fl} (decoys {dl})")
print("caught by kind (1 to 8), plain:", [kinds['plain'].get(i, 0) for i in range(1, 9)], "ledger:", [kinds['ledger'].get(i, 0) for i in range(1, 9)])
if cl - cp >= 5 and fl <= fp + 4:
    print("RESULT: the ledger wins")
elif cp >= cl and fp <= fl:
    print("RESULT: plain holds")
else:
    print("RESULT: mixed")
