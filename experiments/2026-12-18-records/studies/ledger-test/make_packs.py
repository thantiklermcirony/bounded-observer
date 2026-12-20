"""Four evidence packs of twelve claims each, drawn by a fixed seed from the project's registry.
Only claims about the law, physics and AI; claims about living things are left out."""
import json, os, sys
import numpy as np

# Public edition. Use an explicit input and keep the archived packs intact.
if len(sys.argv) != 2:
    raise SystemExit("Usage: python make_packs.py PATH_TO_REGISTRY_JSON")
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "recreated")
REG = sys.argv[1]
LEAVE = ("door-", "rescue-", "t-", "drug-", "snapshot-", "overshoot-", "noise-closes", "f-one-operator",
         "f-fluctuation", "f-h1", "f-logodds", "f-earlier", "f-one-law-yeast", "f-one-law-cyano",
         "one-law-bet-10", "one-law-bet-11", "one-law-bet-13", "one-law-bet-15")

claims = [c for c in json.load(open(REG, encoding="utf-8"))["claims"] if not c["id"].startswith(LEAVE)]
rng = np.random.default_rng(2026_12_18)
by = lambda f: [c for c in claims if f(c)]
P_part = rng.permutation(by(lambda c: c["mark"] == "P" and c.get("proof") in ("paper", "machine-part")))
P_mach = rng.permutation(by(lambda c: c["mark"] == "P" and c.get("proof") == "machine"))
H = rng.permutation(by(lambda c: c["mark"] == "H"))
F = rng.permutation(by(lambda c: c["mark"] == "F"))
D = rng.permutation(by(lambda c: c["mark"] == "D"))
print("eligible: P part", len(P_part), "P machine", len(P_mach), "H", len(H), "F", len(F), "D", len(D))
packs = [[] for _ in range(4)]
for k in range(4):                                                  # each pack: 2 part or paper, 5 machine, 3 H, 1 F, 1 D or F
    packs[k] += list(P_part[2 * k:2 * k + 2]) + list(P_mach[5 * k:5 * k + 5]) + list(H[3 * k:3 * k + 3]) + [F[k]]
    packs[k].append(D[k] if k < len(D) else F[4] if k == 2 else P_mach[20 + k])
keep = ("id", "mark", "proof", "title", "statement")
for k, p in enumerate(packs):
    p = [{f: c.get(f, "") for f in keep} for c in rng.permutation(p)]
    os.makedirs(os.path.join(HERE, f"pack-{k}"), exist_ok=True)
    json.dump({"meaning of mark": {"P": "proved", "D": "derived or argued, not proved", "H": "hypothesis or bet, open",
                                   "F": "tested and failed"},
               "meaning of proof": {"machine": "every step checked by a computer (Lean)",
                                    "machine-part": "part of it checked by a computer, the rest on paper",
                                    "paper": "proved on paper only", "": "not a proof"},
               "claims": p}, open(os.path.join(HERE, f"pack-{k}", "pack.json"), "w", encoding="utf-8", newline="\r\n"), indent=1, ensure_ascii=False)
    print(k, [(c["id"], c["mark"], c["proof"]) for c in p])
