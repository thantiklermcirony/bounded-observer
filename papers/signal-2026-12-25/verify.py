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
    for name in table:
        require(name and "\\" not in name and ":" not in name and
                not set(name.split("/")) & {"", ".", ".."}, name)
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


def check_links(table):
    count = 0
    for name, b in table.items():
        if not name.endswith((".md", ".html")):
            continue
        pat = r"\]\(([^ )\n]+)\)" if name.endswith(".md") else r"""(?:href|src)\s*=\s*["']([^"']+)["']"""
        for link in re.findall(pat, b.decode("utf-8-sig")):
            u = urlsplit(link)
            if u.scheme in ("http", "https", "mailto", "data"):
                continue
            require(not u.scheme and not u.netloc, name+" "+link)
            path = posixpath.normpath(posixpath.join(posixpath.dirname(name), unquote(u.path))) if u.path else name
            require(path in table, name+" "+link)
            if u.fragment and path.endswith(".html"):
                require(re.search(r"""(?:id|name)=["']"""+re.escape(unquote(u.fragment))+r"""["']""",
                                  table[path].decode("utf8")), name+" "+link)
            count += 1
    return count


def read_zip(table, name, prefix):
    manifest(table[name+".sha256"], {name:table[name]})
    with zipfile.ZipFile(io.BytesIO(table[name])) as z:
        body = inventory(z, prefix+"/")
    manifest(body["SHA256SUMS.txt"], {k:v for k,v in body.items() if k!="SHA256SUMS.txt"})
    return body


def check_rename(old, new):
    source, log = "Echo/Echo.lean", "Echo/Echo-log.txt"
    changed = {p for p in old if old[p]!=new[p]}
    require(changed == {source, log, "SHA256SUMS.txt"}, "R133 differences "+repr(changed))
    require(old[source].count(b"quadratic")==2 and
            old[source].replace(b"quadratic", b"quadraticDifference133")==new[source],
            "unexpected R133 Lean edit")
    require(old[log].replace(b"Echo.quadratic", b"Echo.quadraticDifference133")==new[log],
            "unexpected R133 compiler report")
    adjusted = old["SHA256SUMS.txt"]
    for name in (source, log):
        def digest(b):
            return hashlib.sha256(b).hexdigest().encode("ascii")
        adjusted = adjusted.replace(digest(old[name]), digest(new[name]))
    require(adjusted==new["SHA256SUMS.txt"], "R133 manifest changed outside the two entries")
    lean(source, old)


def check_ida(local):
    links = 0
    for stem, proof in (("IDA-Measurement", "Recall.lean"), ("IDA-Next-Step", "Mechanism/ReturnCue.lean"),
                        ("IDA-Return-Prototype", None)):
        files = read_zip(local, stem+".zip", stem)
        links += check_links(files)
        if proof:
            lean(proof, files)
        for path, data in files.items():
            if path in ("SHA256SUMS.txt", proof):
                continue
            if path=="README.md" and proof:
                data = data.replace(b"("+proof.encode()+b")", b"(../"+stem.encode()+b".zip)")
                data += ("\n\nIn this reading copy, the Lean links open [the separate archive](../"+
                         stem+".zip) containing the original proof and study instructions.\n").encode()
            require(local.get(stem+"/"+path)==data, stem+" "+path)
    require(local["IDA-A-Way-Back.html"]==local["IDA-Return-Prototype/IDA-A-Way-Back.html"],
            "IDA card copy")
    return links


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--portable",action="store_true",help="standard-library integrity check (default)")
    ap.parse_args()
    root = Path(__file__).resolve().parent
    local = {}
    for p in root.rglob("*"):
        if "__pycache__" in p.parts:
            continue
        require(not p.is_symlink(), p)
        if p.is_file():
            local[p.relative_to(root).as_posix()] = p.read_bytes()
    manifest(local["SHA256SUMS.txt"],{k:v for k,v in local.items() if k!="SHA256SUMS.txt"})
    wrapper = {".gitattributes","README.md","CHECKS.md","verify.py","SHA256SUMS.txt","COLLECTION-SHA256.txt"}
    require(wrapper.issubset(local), "missing collection documents")
    manifest(local["COLLECTION-SHA256.txt"],{k:v for k,v in local.items() if k not in wrapper})
    archive = root.parent/"Bounded-Observer-R128-R140.zip"
    receipt = Path(str(archive)+".sha256")
    if root.name=="signal-2026-12-25" or archive.exists() or receipt.exists():
        manifest(receipt.read_bytes(), {archive.name:archive.read_bytes()})
        with zipfile.ZipFile(archive) as z:
            members = inventory(z, "R128-R140/")
        require(members==local, "combined ZIP differs from collection directory")
        print("Combined archive and receipt verified.")
    else:
        print("Standalone extraction. Check the enclosing ZIP receipt separately.")
    reports = {}
    for n in range(128,141):
        label = f"R{n}"
        stem = "Inside-"+label
        name = "Bounded-Observer-"+label+".zip"
        original = read_zip(local, name, stem)
        current = {k[len(stem)+1:]:v for k,v in local.items() if k.startswith(stem+"/")}
        require(set(current)==set(original), "study inventory "+label)
        if n==133:
            check_rename(original, current)
            manifest(current["SHA256SUMS.txt"],{k:v for k,v in current.items() if k!="SHA256SUMS.txt"})
        else:
            require(original==current, "individual ZIP differs "+label)
        require(label+".md" in local, "missing guide "+label)
        saved = local[label+"-checks.txt"].decode("utf-8-sig").strip().splitlines()
        require(saved[0]==local[name+".sha256"].decode("utf-8-sig").strip() and saved[-1]=="PASS",
                "saved run "+label)
        for path in current:
            if path.endswith(".lean"):
                reports[stem+"/"+path] = lean(path, current)
    require(set(reports)=={p for p in local if p.endswith(".lean")}, "additional Lean files")
    require(len(reports)==57 and sum(reports.values())==678, "saved report counts")
    print("13 original study ZIPs match. Only R133 Echo source, its log and manifest differ as documented.")
    print("57 study Lean sources and 678 saved dependency reports checked.")
    links = check_links(local)+check_ida(local)
    print(len(local),"collection files and",links,"local link targets checked, including IDA companions.")
    print("PASS. No new Lean compilation, numerical replay, browser test or external link check.")


if __name__=="__main__":
    main()


