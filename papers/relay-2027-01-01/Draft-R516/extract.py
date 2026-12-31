"""Rebuild R516 observations. python -B extract.py PATH_TO_ORIGINAL_ZIP"""
import argparse
from collections import Counter
from hashlib import sha256
from pathlib import Path
from io import BytesIO, StringIO
from itertools import combinations
import json
import csv
from zipfile import ZipFile
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")
ARCHIVE = "fde82ffdcb35c9461aafb53cbf54f65bda9e27662bd6b933fb5753951b9e8cd9"
PLAN = "2ca444dc8769cee5e9a5401436a1e69ac41cb300a6a7ebe9086c76584f83ee2a"
CAMPAIGNS = ("zero_iq/20261107T073452Z", "zero_iq_energy_matched/20261107T075634Z")
BASE = "silentnoisehun-quantum-space-memory-68f84f0/measurement_raw/"
ROOT = Path(__file__).resolve().parent


def counts(s, t):
    u,v=s.reshape(-1,2),t.reshape(-1,2)
    a,b=u[:,0]-u[:,1],v[:,0]-v[:,1]
    d=a*b
    joint,crossed=int(s@t),int(s@v[:,::-1].reshape(-1))
    assert joint-crossed==d.sum()
    # All rotations via exact integer cross-correlation. Entry j shifts t left by j.
    w=np.column_stack([a,-a]).reshape(-1)
    shifts=np.correlate(np.r_[t,t[:-1]],w,mode='valid')
    assert len(shifts)==1024 and shifts.sum()==0 and shifts[0]==d.sum()
    return [s.sum(),t.sum(),joint,crossed,(d>0).sum(),(d<0).sum(),shifts[1]],shifts


def derive(z):
    buf=StringIO()
    wr=csv.writer(buf,lineterminator="\n")
    wr.writerow("campaign,job,channels,bit,errors1,errors2,joint,crossed,positive,negative,shift1,job_rotation_histogram".split(","))
    seen=set()
    for name,sub in zip(("standard","matched"),CAMPAIGNS):
        base=BASE+sub+"/"
        cfg=json.loads(z.read(base+"campaign.json"))
        assert cfg["backend"]=="ibm_kingston" and cfg["dry_run"] is False
        assert (cfg["pairs"],cfg["shots"],cfg["physical_qubits"])==(40,1024,[48,49,50])
        last=0
        for j in range(40):
            key=base+f"pair{j:03d}"
            meta=json.loads(z.read(key+".json"))
            b=meta["B"]
            assert meta["pair"]==j and last<=b["t_submit"]<=b["t_done"]
            assert b["job_id"] not in seen
            last=b["t_done"]
            seen.add(b["job_id"])
            with np.load(BytesIO(z.read(key+".npz")),allow_pickle=False) as data:
                def read(label):
                    y=data["B__"+label]
                    assert y.shape==(1024,3) and np.iscomplexobj(y) and np.isfinite(y).all()
                    return y.astype(np.complex128)
                def center(i):
                    y=read(f"cal{i}__c")
                    return np.median(y.real,axis=0)+1j*np.median(y.imag,axis=0)
                o=center(0)
                axis=center(1)-o
                assert np.all(np.abs(axis)>0)
                e=[]
                for bit in (0,1):
                    score=((read(f"ctrl_u{bit}__c1")-o)/axis).real
                    e.append(((score>0.5)!=bit).astype(np.int64))
            for r,s in combinations(range(3),2):
                stats=[counts(t[:,r],t[:,s]) for t in e]
                hist=Counter(map(int,stats[0][1]+stats[1][1]))
                code=" ".join(f"{k}:{v}" for k,v in sorted(hist.items()))
                for bit in (0,1):
                    wr.writerow([name,j,f"{r+48}-{s+48}",bit,*stats[bit][0],code if bit==0 else ""])
    assert len(seen)==80
    return buf.getvalue().encode("utf8")


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("archive",type=Path)
    p.add_argument("--save",type=Path)
    a=p.parse_args()
    assert sha256((ROOT/"Plan.md").read_bytes()).hexdigest()==PLAN
    raw=a.archive.read_bytes()
    assert sha256(raw).hexdigest()==ARCHIVE
    with ZipFile(BytesIO(raw)) as z:
        result=derive(z)
    if a.save:
        with open(a.save,"xb") as h:
            h.write(result)
    else:
        assert result==(ROOT/"observed.csv").read_bytes()
    print("80 B jobs, 163840 three-channel first reads. All source and plan checks passed.")
    print("Derived CSV SHA256",sha256(result).hexdigest())
