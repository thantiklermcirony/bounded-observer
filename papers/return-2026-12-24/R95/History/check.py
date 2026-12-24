"""Verify the pinned R94 ZIP and the offline reader without extracting any files."""
from argparse import ArgumentParser
from base64 import b64decode, b64encode
from collections import Counter
from gzip import compress, decompress
from hashlib import sha256
import json
from pathlib import Path
import posixpath
import re
import sys
from zipfile import ZipFile

if not __debug__:
    raise RuntimeError("Run without -O")

HERE = Path(__file__).resolve().parent
ZIP, PAGE = HERE / "R94.zip", HERE / "index.html"
HASH = "482b8eb92c644a90b57674e7d81e1608a1e9b7675802c7faaeaa1c40fa483c6a"
TAG = '<script id="archive" type="application/octet-stream">'
BASE = "Inside-R94/"
ROOT = {i: BASE + "Baseline/"*(94-i) for i in range(67,95)}
ROOT.update({i: ROOT[67]+"Inside-Recoil/"+"Baseline/"*(67-i) for i in range(57,67)})

# Short editorial introductions. Archived titles and texts come from the ZIP.
NOTES = {
 57:"Two worlds start with the same stress. Waves that later meet reveal a sign hidden from a freely falling receiver.",
 58:"A clock opens a coupling between two waves and a memory. A second interaction tests whether the stored sign can do work.",
 59:"The same sign is recorded on two expanding backgrounds. Local access to that record can have very different futures.",
 60:"What changes when the observer pays for the read and must receive the signal locally?",
 61:"A reversed wave can leave the initial gravitational data unchanged. The later relative acceleration of nearby objects distinguishes it.",
 62:"A twisting instrument can imitate curvature. Which properties of the underlying surface can still be identified?",
 63:"A memory records a change in the shape of an expanding box. Its own mass and pressure affect that expansion.",
 64:"The apparatus and matter evolve together in a quantum model. Can the apparatus return to its starting state after reading?",
 65:"Even when an instrument returns to its starting shape, waves can retain part of its history.",
 66:"Two rules fit the same eight observations and predict 5.5 and 4. Which added comparisons force them to agree?",
 67:"Compare two observation spacings, then inspect the finite-volume experiment and its charge-transfer follow-up.",
 68:"For one pair of streams a change in expansion encodes a journey. With three balanced pairs the directional record can disappear.",
 69:"Two clocks meet in an expanding space. Their encounters can write a bit and later overwrite it.",
 70:"A station at a wave node can still bound the wave energy through the behaviour of its own clock in a specified geometry.",
 71:"A single weighted measurement admits four candidate geometries. A second weighting separates them in the model.",
 72:"One arrival can agree with two propagation laws. An earlier observer supplies a comparison that breaks the tie.",
 73:"A travelling record and the clock that paid for it dilute differently. Comparing two paths can recover an earlier reading.",
 74:"A single time-independent generator advances a local experiment. The preparation of its clocks affects the result.",
 75:"A clock changes a geometric variable which pushes back on the clock. The finite model tests arrival and the cost of the final read.",
 76:"Two probes attached to a transition test a proposed shared coupling through a correlation between their answers.",
 77:"Resolving one move into three alters the completion rate under the R76 feedback law. Successful trials alone can hide the mismatch.",
 78:"The meter can retain a path or allow a later phase comparison. Which parts of each record are accessible together?",
 79:"The second answer can depend on the first object's energy even when the first notebook is locked away.",
 80:"Delayed questions about two notebooks can test the declared memory capacity of the reference travelling between them.",
 81:"A detector that can reset after a known signal faces a different cost when incoming signs are private.",
 82:"With three particles, a single binary reading separates coherent exchange from random swaps with the same pairwise rates.",
 83:"Repeat encounters can write a singlet or triplet label on a second pair. The path order and preparation of the blank matter.",
 84:"Fixed interactions can copy one spin property while changing the orientation inside a triplet.",
 85:"Models that agree on a spin record may disagree on the time taken by the scattered wave.",
 86:"Rare late arrivals can dominate a mean. Compare which of two packets leads using an internal reference.",
 87:"Separate prediction, self-location and personal reports. The edition includes a human-data analysis and an essay on what remains.",
 88:"Rounding can hide part of an invertible map. A physical reset can transfer that information to an inaccessible register.",
 89:"A photograph of a dial can conceal its direction. Two detectors with different access to phase information face different limits.",
 90:"Nine exact return probabilities certify recovery for the specified 17-level clock. The edition also tests finite precision and internal references.",
 91:"Clock probes test a stored return and define an order on changes in calibration. A separate composition rule sets their energy cost.",
 92:"If a clock slows as a light wave stretches, the usual redshift comparison can go blind. Other readings may retain expansion information.",
 93:"A clock carried by matter, gravitational growth and a signal that escapes put different demands on the same model.",
 94:"Two assignments of six photons agree in individual energies and expansion history. Joint records distinguish them.",
}


def archive_data():
    assert sha256(ZIP.read_bytes()).hexdigest() == HASH, "R94.zip does not match the pinned edition"
    with ZipFile(ZIP) as z:
        names = z.namelist()
        assert len(names)==len(set(names))==1715
        assert all(n.startswith(BASE) and posixpath.normpath(n)==n for n in names)
        manifest = BASE+"SHA256SUMS.txt"
        hashes = {}
        for line in z.read(manifest).decode("utf-8-sig").splitlines():
            digest, name = line.split("  ",1)
            assert BASE+name not in hashes
            hashes[BASE+name]=digest
        assert set(hashes)==set(names)-{manifest}
        hashes[manifest]=sha256(z.read(manifest)).hexdigest()
        rows=[]
        for name in names:
            data=z.read(name)
            assert sha256(data).hexdigest()==hashes[name],name
            i=next(i for i in range(57,95) if name.startswith(ROOT[i]))
            short=name[len(ROOT[i]):]
            kind=Path(short).suffix
            text=data.decode("utf-8-sig") if kind in (".md",".lean") else ""
            if kind==".md":
                assert text.startswith("# "),name
                title=re.sub(r"^R\d+\s*·\s*","",text.splitlines()[0][2:]).strip()
            else:
                title=short.split("/")[-1]
            if short=="README.md":
                assert "R"+str(i) in text[:600],name
            rows.append([i,short,title,len(data),text])
    assert {i for i,path,*_ in rows if path=="README.md"}==set(NOTES)==set(ROOT)
    assert len(set((i,p) for i,p,*_ in rows))==1715
    totals=Counter(Path(p).suffix for _,p,*_ in rows)
    assert (totals[".md"],totals[".lean"],totals[".py"],totals[".html"])==(415,228,346,42)
    rows.sort(key=lambda v:(-v[0],v[1]!="README.md",v[1].lower()))
    return dict(hash=HASH,roots=ROOT,notes=NOTES,items=rows)


def check_page(archive, build):
    s=PAGE.read_text(encoding="utf8")
    left,body=s.split(TAG)
    _,right=body.split("</script>",1)
    if build:
        pack=json.dumps(archive,ensure_ascii=False,separators=(",",":")).encode()
        payload=b64encode(compress(pack,compresslevel=7,mtime=0)).decode("ascii")
        PAGE.write_bytes((left+TAG+payload+"</script>"+right).encode("utf8"))
    s=PAGE.read_text(encoding="utf8")
    code,payload=s.split(TAG)
    payload,tail=payload.split("</script>",1)
    decoded=json.loads(decompress(b64decode(payload,validate=True)))
    assert decoded==json.loads(json.dumps(archive))
    assert set(re.findall(r'href="([^"]+)"',code+tail))=={"../README.md","README.md","R94.zip"}
    for unsafe in ("innerHTML","insertAdjacentHTML","eval(","<iframe","<object"," src=","fetch("):
        assert unsafe not in code+tail
    print("PASS R94.zip SHA-256",HASH)
    print("PASS 1714 member digests and master manifest, all read directly from the ZIP")
    print("PASS 38 edition roots R57 through R94 and 1715 unique flat paths")
    print("PASS all 415 Markdown texts, 228 Lean source texts, titles and byte counts")
    print("PASS embedded catalogue, local links and offline page checks")


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    group=parser.add_mutually_exclusive_group()
    group.add_argument("--build",action="store_true",help="refresh the embedded text from the exact pinned archive")
    group.add_argument("--show",metavar="R94/Witness/README.md",help="display one archived Markdown or Lean source")
    args=parser.parse_args()
    archive=archive_data()
    if args.show:
        want=args.show if "/" in args.show else args.show+"/README.md"
        for i,path,title,size,text in archive["items"]:
            if want==f"R{i}/{path}" and text:
                sys.stdout.buffer.write(text.encode("utf-8"))
                break
        else:
            parser.error("Use one flat Markdown or Lean path from the reader, or a label such as R70")
    else:
        check_page(archive,args.build)
