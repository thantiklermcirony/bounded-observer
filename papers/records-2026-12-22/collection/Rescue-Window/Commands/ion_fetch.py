"""Retrieve only the six public GST text records, checking Git blob IDs."""
from pathlib import Path
import hashlib, json, urllib.request, sys
base="pyGSTio/supplemental-info-arXiv-1605.07674"
rev="fc939f90f7a2b32a20aec34f36465259f38837a3"
def retrieve(dest):
    dest=Path(dest)
    dest.mkdir(parents=True,exist_ok=True)
    tree=json.loads((dest/'tree.json').read_text(encoding='utf-8-sig')) if (dest/'tree.json').exists() else json.load(urllib.request.urlopen(f"https://api.github.com/repos/{base}/git/trees/{rev}?recursive=1",timeout=25))
    rows=sorted((x for x in tree["tree"] if x["path"].startswith("ExperimentalData/201") and "-RB_" not in x["path"] and x["path"].endswith(".txt")),key=lambda x:x["path"])
    assert len(rows)==6
    for x in rows:
        path=x["path"]
        out=dest/Path(path).name
        raw=out.read_bytes() if out.exists() else urllib.request.urlopen(f"https://raw.githubusercontent.com/{base}/{rev}/{path}",timeout=30).read()
        assert hashlib.sha1(b"blob %d\0"%len(raw)+raw).hexdigest()==x["sha"]
        if not out.exists(): out.write_bytes(raw)
        print(out.name,hashlib.sha256(raw).hexdigest())
if __name__=='__main__':
    retrieve(sys.argv[1] if len(sys.argv)>1 else 'ion-data')
