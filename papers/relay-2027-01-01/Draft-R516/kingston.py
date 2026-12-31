"""R516 statistics. Reproduce from the two compact data tables."""
import csv
from math import comb
from fractions import Fraction as Q
from pathlib import Path
from scipy.stats import binomtest
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions.")
root=Path(__file__).resolve().parent


def load(name):
    with (root/name).open(encoding="utf8") as f:
        return [{k:v if k in {"campaign","channels","job_rotation_histogram","axes"} else int(v)
                 for k,v in r.items()} for r in csv.DictReader(f)]


def tail(distributions,d):
    a=np.array([1.0])
    start=0
    for choices in distributions:
        l=min(choices)
        start+=l
        b=np.zeros(max(choices)-l+1)
        for k,v in choices.items():
            b[k-l]=v
        a=np.convolve(a,b/b.sum())
    assert abs(a.sum()-1)<1e-10 and a.min()>=0
    return min(1.0,float(a[np.abs(np.arange(len(a))+start)>=abs(d)].sum()))


def compute(rows,analog):
    assert len(rows)==80
    assert {(r["job"],r["bit"]) for r in rows}=={(j,b) for j in range(40) for b in (0,1)}
    def col(key):
        return sum(r[key] for r in rows)
    p,m=col("positive"),col("negative")
    n=p+m
    eff=p-m
    assert n<=40960
    primary=binomtest(p,n).pvalue if n else 1.
    if not analog:
        assert abs(primary-min(1,2*sum(comb(n,i) for i in range(min(p,m)+1))/2**n))<1e-10
    jobs=[0]*40
    by_bit=[0,0]
    laws=[]
    for r in rows:
        delta=r["positive"]-r["negative"]
        jobs[r["job"]]+=delta
        by_bit[r["bit"]]+=delta
        if r["bit"]==0:
            choices=dict(tuple(map(int,kv.split(":"))) for kv in r["job_rotation_histogram"].split())
            assert sum(choices.values())==1024
            laws.append(choices)
        if not analog:
            assert r["joint"]-r["crossed"]==delta
    assert len(laws)==40 and sum(jobs)==eff
    rotation=tail(laws,eff)
    reversal=tail([{v:1,-v:1} for v in jobs],eff)
    adj=min(1,primary*(24 if analog else 6))
    if not analog:
        base=sum(Q(r["errors1"]*r["errors2"],1024) for r in rows)
        print("  same, crossed, permutation %.0f %.0f %.6f"%(col("joint"),col("crossed"),base))
        print("  excess per 10000 vs crossed and permutation %.6f %.6f"%(10000*eff/81920,10000*(col("joint")-base)/81920))
    print("  plus/minus",p,m," D",eff," by bit",*by_bit," shifts",*([col("shiftminus")] if analog else []),col("shift1"))
    print("  p %.8g adjusted %.8g rotation %.8g job reversal %.8g"%(primary,adj,rotation,reversal))
    print("  D / informative %.7f; positive jobs %d, negative jobs %d; leave-one-job D range [%d,%d]"%
          (eff/n if n else 0,sum(x>0 for x in jobs),sum(x<0 for x in jobs),eff-max(jobs),eff-min(jobs)))
    return eff,adj


if __name__=="__main__":
    for analog in (False,True):
        rows=load("analog.csv" if analog else "observed.csv")
        assert len(rows)==(1920 if analog else 480)
        print("Analog, exploratory" if analog else "Binary, primary")
        hits=[]
        for channels in ["48-49","48-50","49-50"]:
            for axes in (["RR","RI","IR","II"] if analog else [""]):
                results=[]
                for name in ("standard","matched"):
                    print(name,channels,axes)
                    results.append(compute([r for r in rows if r["channels"]==channels and
                                            r["campaign"]==name and r.get("axes","")==axes],analog))
                if results[0][0]*results[1][0]>0 and all(p<.05 for _,p in results):
                    hits.append((channels,axes))
        print("Same direction with adjusted p < .05 twice",hits)
