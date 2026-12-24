"""Offline inventory and saved evidence checks. Python 3.10+ standard library."""
import argparse
import hashlib
import io
from pathlib import Path, PurePosixPath
import posixpath
import re
from urllib.parse import unquote, urlsplit
import zipfile


def require(ok, msg):
    if not ok:
        raise SystemExit("Verification failed: " + str(msg))


def manifest(b, table):
    rows = b.decode("utf-8-sig").splitlines()
    expected = {hashlib.sha256(data).hexdigest()+"  "+name for name,data in table.items()}
    require(len(rows) == len(expected) and set(rows) == expected,
            "digest or inventory mismatch " + repr(sorted(set(rows) ^ expected)[:3]))


def inventory(z, prefix=""):
    info = z.infolist()
    require(all(not f.is_dir() and f.filename.startswith(prefix) for f in info),
            "unexpected ZIP layout")
    table = {f.filename[len(prefix):]:z.read(f) for f in info}
    require(len(table) == len(info), "duplicate ZIP member")
    return table


def lean(name, data):
    src = data[name].decode("utf-8-sig")
    require(not re.search(r"\b(sorry|axiom|admit|native_decide)\b",src),name)
    ns = re.findall(r"(?m)^namespace\s+(\S+)",src)
    require(len(ns) == 1,name)
    def qualify(n):
        return n if "." in n else ns[0]+"."+n
    names = [qualify(n) for n in re.findall(r"(?m)^#print axioms (\S+)",src)]
    defs = [qualify(n) for n in re.findall(r"(?m)^(?:theorem|lemma) (\w+)",src)]
    log = data[name[:-5]+"-log.txt"].decode("utf-8-sig").splitlines()
    require(names and len(set(names)) == len(names) == len(log) and sorted(names) == sorted(defs),name)
    for n, line in zip(names,log):
        msg = "'"+n+"' "
        require(line.startswith(msg),name+" "+n)
        tail = line[len(msg):]
        if tail == "does not depend on any axioms":
            continue
        r = re.fullmatch(r"depends on axioms: \[(.+)\]",tail)
        require(r and set(r[1].split(", ")) <= {"propext","Classical.choice","Quot.sound"},name+" "+n)
    return len(names)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--portable",action="store_true",help="standard-library integrity check (default)")
    ap.parse_args()
    root = Path(__file__).resolve().parent
    archive = root.parent / "Bounded-Observer-R102-R112.zip"
    raw = archive.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == "b95d2db36f9dabe1ef7b8c78e6eb82cc6522e63661b7d685526bd2f4f12ccde7",archive.name)
    receipt = Path(str(archive)+".sha256")
    manifest(receipt.read_bytes(),{archive.name:raw})
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        data = inventory(z,"R102-R112/")
    manifest(data["COLLECTION-SHA256.txt"],{k:v for k,v in data.items() if k!="COLLECTION-SHA256.txt"})
    local = {}
    for p in root.rglob("*"):
        if "__pycache__" in p.parts:
            continue
        require(not p.is_symlink(),p)
        if p.is_file():
            local[p.relative_to(root).as_posix()] = p.read_bytes()
    manifest(local["SHA256SUMS.txt"],{k:v for k,v in local.items() if k!="SHA256SUMS.txt"})
    require(set(local) == set(data)|{".gitattributes","README.md","CHECKS.md","verify.py","SHA256SUMS.txt"},
            "edition wrapper has extra or missing files")
    for name,b in data.items():
        require(local[name]==b,name)
        if name.endswith("/SHA256SUMS.txt"):
            folder = name.rsplit("/",1)[0]+"/"
            manifest(b,{k[len(folder):]:v for k,v in data.items() if k.startswith(folder) and k!=name})
        if name.endswith(".zip"):
            manifest(data[name+".sha256"],{name:b})
            with zipfile.ZipFile(io.BytesIO(b)) as z:
                inside = inventory(z)
            for p,body in inside.items():
                require(data.get(p)==body,name+" "+p)
            if name.startswith("Bounded-Observer-R"):
                folder = "Inside-"+name.removeprefix("Bounded-Observer-")[:-4]+"/"
                require(set(inside)=={p for p in data if p.startswith(folder)},name+" file list")
    files = set(local) | {"../"+archive.name,"../"+receipt.name}
    count = 0
    for name,b in local.items():
        if not name.endswith((".md",".html")):
            continue
        pat = r"\]\(([^ )\n]+)\)" if name.endswith(".md") else r"""(?:href|src)\s*=\s*["']([^"']+)["']"""
        for link in re.findall(pat,b.decode("utf-8-sig")):
            u = urlsplit(link)
            if u.scheme in ("http","https","mailto","data"):
                continue
            require(not u.scheme and not u.netloc,name+" "+link)
            path = posixpath.normpath(posixpath.join(posixpath.dirname(name),unquote(u.path))) if u.path else name
            require(path in files,name+" "+link)
            if u.fragment and path.endswith(".html"):
                require(re.search(r"""(?:id|name)=["']"""+re.escape(unquote(u.fragment))+r"""["']""",
                                  local[path].decode("utf8")),name+" "+link)
            count += 1
    reports = {}
    for name in data:
        if name.endswith(".lean"):
            n = lean(name,data)
            if "Source" not in PurePosixPath(name).parts:
                reports[name] = n
    print("R102-R112 archive and",len(data),"published source files match.")
    print(count,"local link targets checked.",len(reports),"primary Lean files,",
          sum(reports.values()),"saved dependency reports.")
    print("PASS. This integrity check does not rerun the mathematics or compile Lean.")


if __name__ == "__main__":
    main()
