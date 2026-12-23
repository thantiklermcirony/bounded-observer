"""Portable delivery check. Each research package has its own scientific replay."""
from pathlib import Path
from zipfile import ZipFile
from hashlib import sha256
import json, re, sys
sys.dont_write_bytecode = True
import replay

if not __debug__:
    raise RuntimeError("Enable assertions")
if sys.argv[1:] not in ([], ["--portable"]):
    raise SystemExit("Use verify.py or verify.py --portable. See CHECKS.md for scientific replays.")
root = Path(__file__).resolve().parent
catalogue = json.loads((root/"order.json").read_text(encoding="utf8"))
assert [r["code"] for r in catalogue] == [f"R{i}" for i in range(41,78)]
assert all(r["code"] == r["folder"] and (root/r["folder"]/"README.md").is_file() for r in catalogue)
manifest = root/"SHA256SUMS.txt"
actual = {}
for file in root.rglob("*"):
    if not file.is_file() or file==manifest or "__pycache__" in file.parts:
        continue
    key=file.relative_to(root).as_posix()
    actual[key] = sha256(file.read_bytes()).hexdigest()
    if file.suffix in (".md",".html"):
        pat=r'\]\(([^ )]+)\)' if file.suffix==".md" else r"""(?:href|src)=["']([^"']+)["']"""
        for link in re.findall(pat,file.read_text(encoding='utf-8-sig')):
            if link.startswith(("https:","http:","#","data:","mailto:")):
                continue
            target=(file.parent/link.split("#")[0]).resolve()
            assert target.is_file() and target.is_relative_to(root.parents[1]), (file,link)
lines = manifest.read_text(encoding="utf-8").splitlines()
assert lines == [actual[p]+"  "+p for p in sorted(actual)], "Edition inventory differs"
assert sum(key.endswith(".lean") for key in actual)==178
assert sum(key.endswith(".html") for key in actual)==41
assert sum(key.endswith(".pdf") for key in actual)==2
prefixes = {replay.directory(n):f"R{n}/" for n in range(57,78)}
assert Path(str(replay.ARCHIVE)+'.sha256').read_text(encoding='utf-8-sig').split()[0]==replay.DIGEST
with ZipFile(replay.check()) as archive:
    names=archive.namelist()
    assert len(names)==len(set(names))==903 and archive.testzip() is None
    for name in names:
        prefix=max((p for p in prefixes if name.startswith(p)),key=len)
        key=prefixes[prefix]+name[len(prefix):]
        assert key in actual, key
        if not key.endswith((".md",".html","/SHA256SUMS.txt","/verify.py")):
            assert (root/key).read_bytes()==archive.read(name), key
print("R41–R77. All",len(lines),"edition digests, study links and 903 original archive members checked.")
