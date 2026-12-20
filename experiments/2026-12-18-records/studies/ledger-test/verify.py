"""Offline release checks from the frozen packs, answer keys and saved flags."""
from hashlib import sha256
from pathlib import Path
import json
import re

root = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Run without -O")


def load(name):
    return json.loads((root / name).read_text(encoding="utf-8"))


checked = set()
for row in (root / "LOCK.txt").read_text(encoding="utf-8").splitlines():
    if not re.match(r"^[a-fA-F0-9]{64} ", row):
        continue
    expected, name = row.split()
    name = name.replace("\\", "/")
    if name == "make_packs.py":
        print("Historical generator digest excluded. Public generator has portable paths.")
        continue
    raw = (root / name).read_bytes().replace(b"\r\n", b"\n")
    if name.endswith("/pack.json"):
        raw = raw.replace(b"\n", b"\r\n")
    assert sha256(raw).hexdigest() == expected.lower(), name
    checked.add(name)
assert checked == {"RULES.md", "score.py"} | {f"pack-{i}/pack.json" for i in range(4)}
print("Verified six locked files using the recorded line endings.")

seen, planted, decoys, claims = set(), set(), set(), set()
flags = {"plain": set(), "ledger": set()}
for k in range(4):
    records = load(f"pack-{k}/pack.json")["claims"]
    assert len(records) == 12
    claims.update(c["id"] for c in records)
    key = load(f"key-{k}/key.json")
    lines = (root / f"pack-{k}/test.txt").read_text(encoding="utf-8").splitlines()
    text = [line for line in lines if line.strip()]
    assert 36 <= len(text) <= 44
    for n, line in enumerate(text, 1):
        assert line.startswith(f"{n}. ")
        seen.add((k, n))
    assert len(key["decoys"]) == 4
    assert sorted(p["kind"] for p in key["planted"]) == list(range(1, 9))
    for group, destination in [("planted", planted), ("decoys", decoys)]:
        for change in key[group]:
            n = change["n"]
            assert (k, n) in seen and (k, n) not in planted | decoys
            assert text[n - 1] == f"{n}. " + change["after"]
            assert change["after"] != change["before"]
            destination.add((k, n))
    for method, selected in flags.items():
        for f in load(f"answers/{method}-{k}.json")["flagged"]:
            n = f["n"] if isinstance(f, dict) else f
            assert (k, n) in seen and (k, n) not in selected
            selected.add((k, n))

assert (len(claims), len(seen), len(planted), len(decoys)) == (48, 172, 32, 16)
print("48 distinct claim IDs, 172 sentences, 32 plants and 16 decoys.")
for method, selected in flags.items():
    print(method, "caught", len(selected & planted), "false alarms", len(selected - planted),
          "on decoys", len(selected & decoys), "misses", sorted(planted - selected))
assert flags["ledger"] == planted
assert flags["plain"] == planted - {(0, 10)}
print("Mixed under the locked rule. One extra catch, five required.")
