"""Secondary calculation from the same archive, after seeing the binary result."""
import argparse
from collections import Counter
from hashlib import sha256
from pathlib import Path
from io import BytesIO, StringIO
from itertools import combinations,product
import csv
from zipfile import ZipFile
import numpy as np
from extract import BASE, CAMPAIGNS, ROOT, ARCHIVE

if not __debug__:
    raise RuntimeError("Enable assertions")
PLAN="7c5a2f81dddf940f82aa1052747ef745b52a274f0fa5ef7e4b641e79e986e5eb"


def align(x,y):
    a=np.sign(x[::2]-x[1::2]).astype(np.int64)
    b=np.sign(y-np.roll(y,-1)).astype(np.int64)
    v=np.zeros(1024,dtype=np.int64)
    v[::2]=a
    r=np.correlate(np.r_[b,b[:-1]],v,"valid")
    z=a*b[::2]
    assert r[0]==z.sum()
    for k in [-1,1,31,512]:
        t=np.roll(y,-k)
        assert r[k]==a @ np.sign(t[::2]-t[1::2])
    return [(z>0).sum(),(z<0).sum(),r[-1],r[1]],r


def derive(z):
    buf=StringIO()
    wr=csv.writer(buf,lineterminator="\n")
    wr.writerow("campaign,job,channels,axes,bit,positive,negative,shiftminus,shift1,job_rotation_histogram".split(","))
    for name,sub in zip(("standard","matched"),CAMPAIGNS):
        for j in range(40):
            key=BASE+sub+f"/pair{j:03d}.npz"
            with np.load(BytesIO(z.read(key)),allow_pickle=False) as data:
                def center(i):
                    x=data[f"B__cal{i}__c"].astype(np.complex128)
                    return np.median(x.real,axis=0)+1j*np.median(x.imag,axis=0)
                o=center(0)
                axis=center(1)-o
                def ctrl(u):
                    d=(data[f"B__ctrl_u{u}__c1"].astype(np.complex128)-o)/axis
                    assert d.shape==(1024,3) and np.isfinite(d).all()
                    return {"R":d.real,"I":d.imag}
                values=[ctrl(0),ctrl(1)]
            for r,s in combinations(range(3),2):
                for a,b in product("RI", repeat=2):
                    stats=[align(d[a][:,r],d[b][:,s]) for d in values]
                    hist=Counter(map(int,stats[0][1]+stats[1][1]))
                    code=" ".join(f"{k}:{v}" for k,v in sorted(hist.items()))
                    for bit in (0,1):
                        wr.writerow([name,j,f"{r+48}-{s+48}",a+b,bit,*stats[bit][0],code if bit==0 else ""])
    return buf.getvalue().encode("utf8")


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("archive",type=Path)
    p.add_argument("--save",type=Path)
    a=p.parse_args()
    raw=a.archive.read_bytes()
    assert sha256(raw).hexdigest()==ARCHIVE and sha256((ROOT/"Followup.md").read_bytes()).hexdigest()==PLAN
    with ZipFile(BytesIO(raw)) as z:
        result=derive(z)
    if a.save:
        with open(a.save,"xb") as h:
            h.write(result)
    else:
        assert result==(ROOT/"analog.csv").read_bytes()
    print("80 B jobs. Calibrated analog differences. Left and right shift checks passed.")
    print("Derived CSV SHA256",sha256(result).hexdigest())
