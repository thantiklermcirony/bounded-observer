"""R516 comparison scores from a separate preparation circuit. See TransferPlan.md."""
from math import comb
from collections import Counter
from itertools import permutations, combinations
from fractions import Fraction as Q
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
from io import BytesIO, StringIO
import json, csv, argparse
import numpy as np
from extract import ROOT, ARCHIVE, BASE, CAMPAIGNS

PLAN="1fcd40c076905bd4561ecd62ba0ccce5372dd4cec13f8e54f3e1dd7f1b10e84f"
ORIENT=list(permutations(range(3),2))


def derive(z):
    buf=StringIO()
    writer=csv.writer(buf,lineterminator="\n")
    writer.writerow(["campaign","job","offset","b48","b49","b50"]+
                    [f"R{48+i}_I{48+j}" for i,j in ORIENT])
    for name,folder in zip(("standard","matched"),CAMPAIGNS):
        base=BASE+folder+"/"
        config=json.loads(z.read(base+"campaign.json"))
        assert config["backend"]=="ibm_kingston" and not config["dry_run"]
        assert config["physical_qubits"]==[48,49,50]
        assert config["completed_pairs"]==40
        jobs=[]
        for j in range(40):
            key=base+f"pair{j:03d}"
            meta=json.loads(z.read(key+".json"))
            assert meta["secret_bits"]==config["secret_bits"][j]
            assert meta["A"]["t_done"]<=meta["B"]["t_submit"]
            with np.load(BytesIO(z.read(key+".npz")), allow_pickle=False) as data:
                for k in ("A__c","B__cal0__c","B__cal1__c"):
                    assert data[k].shape==(1024,3) and np.isfinite(data[k]).all()
                jobs.append(tuple(data[k].astype(np.complex128) for k in ("A__c","B__cal0__c","B__cal1__c")))
        def med(t):
            x=np.concatenate([v[t] for v in jobs])
            return np.median(x.real,axis=0)+1j*np.median(x.imag,axis=0)
        axis=med(2)-med(1)
        assert np.all(abs(axis)>0)
        for j,(signal,_,_) in enumerate(jobs):
            delta=(signal[::2]-signal[1::2])/axis
            r=np.sign(delta.real).astype(np.int64)
            i=np.sign(delta.imag).astype(np.int64)
            for offset in (0,1):
                c=r.T @ np.roll(i,-offset,axis=0)
                writer.writerow([name,j,offset,*config["secret_bits"][j],*[c[u,v] for u,v in ORIENT]])
    return buf.getvalue().encode("utf8")


def null(s):
    # Each bit is assigned to 20 jobs. Tied scores contribute half a success.
    dp=Counter({(0,0):1})
    for v in s:
        nxt=Counter()
        for (k,x),count in dp.items():
            nxt[k,x-v]+=count
            if k<20:
                nxt[k+1,x+v]+=count
        dp=nxt
    law={x:m for (k,x),m in dp.items() if k==20}
    assert sum(law.values())==comb(40,20)
    return law


def evaluate(scores,truth):
    pred=np.sign(scores).astype(int)
    assert np.all(truth.sum(axis=0)==20)
    score=pred*(2*truth-1)
    total=int(score.sum())
    d=Counter({0:1})
    for k in range(3):
        nxt=Counter()
        for j,v in null(list(map(int,pred[:,k]))).items():
            for i,w in d.items():
                nxt[i+j]+=v*w
        d=nxt
    assert sum(d.values())==comb(40,20)**3
    p=Q(sum(m for j,m in d.items() if abs(j)>=abs(total)),sum(d.values()))
    mix=np.ptp(truth,axis=1)>0
    print("  hits %.1f/120, ties %d, by qubit"%(60+total/2,(score==0).sum()),
          (20+score.sum(axis=0)/2).tolist(), "mixed %.1f/%d"%((score[mix]+1).sum()/2,score[mix].size))
    print("  two-sided %.9g adjusted %.9g"%(p,min(1,4*p)))
    return total,p


def report(c):
    rows=list(csv.reader(StringIO(c.decode("utf8"))))[1:]
    assert len(rows)==160
    rec={}
    for name in ("standard","matched"):
        for offset in (0,1):
            arr=np.array([[int(v) for v in r[1:]] for r in rows if r[0]==name and int(r[2])==offset])
            assert (arr[:,0]==np.arange(40)).all() and arr.shape==(40,11)
            truth=arr[:,2:5]
            cs=np.zeros((40,3,3),dtype=np.int64)
            for col,(i,j) in enumerate(ORIENT):
                cs[:,i,j]=arr[:,col+5]
            sums=cs.sum(axis=(1,2))
            if not offset:
                hit=0
                for b in (0,1):
                    v=sums[(truth==b).all(axis=1)]
                    hit+=((np.sign(v)*(2*b-1)+1)/2).sum()
                    print(name,"homogeneous",b,"n",len(v),"scores",v.tolist(),"mean",round(v.mean(),3))
                print(" Homogeneous hits",hit,"of",int((np.ptp(truth,axis=1)==0).sum()))
            value=sum(int((truth[:,i]-truth[:,j])@(cs[:,i,j]-cs[:,j,i])) for i,j in combinations(range(3),2))
            print(name,"offset",offset,"mismatch statistic",value)
            for mode,x in (("R",cs.sum(axis=2)),("I",cs.sum(axis=1))):
                print(" ",mode)
                score,p=evaluate(x,truth)
                if not offset:
                    rec[name,mode]=score,p
    for mode in ("R","I"):
        a,b=rec["standard",mode],rec["matched",mode]
        print(mode,"shared direction passes both",a[0]*b[0]>0 and 4*max(a[1],b[1])<Q(1,20))


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--archive",type=Path)
    parser.add_argument("--save",type=Path)
    args=parser.parse_args()
    assert sha256((ROOT/"TransferPlan.md").read_bytes()).hexdigest()==PLAN
    csvfile=ROOT/"transfer.csv"
    if args.archive:
        raw=args.archive.read_bytes()
        assert sha256(raw).hexdigest()==ARCHIVE
        with ZipFile(BytesIO(raw)) as z:
            table=derive(z)
        if args.save:
            with open(args.save,"xb") as dest:
                dest.write(table)
        else:
            assert table==csvfile.read_bytes()
    else:
        table=csvfile.read_bytes()
    print("Preparation score table SHA256",sha256(table).hexdigest())
    report(table)
