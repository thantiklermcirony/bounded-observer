"""Analyze stored grand-canonical histograms without reusing candidate energies as inputs."""
from pathlib import Path
from collections import Counter
import json,numpy as np, math
from simulate import tasks
from offsets import offsets
def read(path,schedule):
    rows=[json.loads(line) for line in Path(path).read_text().splitlines()]
    assert [tuple(row[0]) for row in rows]==list(schedule)
    for params,cost,blocks in rows:
        assert len(blocks)==4 and cost>=params[6]+params[7]
        for b in blocks:
            assert sum(x[1] for x in b)==params[7]//4 and all(x[1]>0 for x in b)
            assert sorted(dict(b).items())==list(map(tuple,b))
    return rows
def estimate(row):
    (M,T,F,xi,Q,bias,w,n,j,seed),_,blocks=row
    counts=np.array([[dict(block).get(q,0) for q in (Q-1,Q+1)] for block in blocks])
    def one(data):
        lo,hi=data.sum(0)
        return bias-xi/(2*T)*math.log(hi/lo) if min(lo,hi)>0 else np.nan
    return one(counts),one(counts[:2]),one(counts[2:]),min(counts.sum(0))
def stats(rows):
    a,b,c,ns=np.array([estimate(row) for row in rows]).T
    n=len(a)
    err=np.std(a,ddof=1)/np.sqrt(n)
    return [a.mean(),err,min(a),max(a),b.mean(),c.mean(),a[::2].mean(),a[1::2].mean(),int(min(ns))]
def predictions():
    out={}
    for line in Path('predict.txt').read_text().splitlines()[1:]:
        m,xi,q,a,b=line.split()
        out[int(m),int(q)]=float(a),float(b)
    return out
def results():
    pred=predictions()
    primary=read('streams.txt',tasks())
    for i in range(0,len(primary),6):
        g=primary[i:i+6]
        M,T,F,xi,Q=g[0][0][:5]
        rep=stats(g)
        alt=pred[M,Q]
        yield [M,T,Q,*rep,*alt]
def additional():
    reps=read('offsets.txt',offsets())
    for k in range(0,len(reps),3):
        g=reps[k:k+3]
        Q,bias=g[0][0][4:6]
        yield [Q,bias,*stats(g)[:4],stats(g)[-1]]
def main():
    print("M T Q estimate se min max first second start0 start1 min_side reference modified abs_error_ref abs_error_mod flags")
    for row in results():
        M,T,Q,y,se,lo,hi,f,s,i0,i1,floor,a,b=row
        flags=[]
        if floor<500:flags.append("sparse")
        if not np.isfinite(row).all():flags.append("missing")
        if abs(f-s)>max(.03,4*se):flags.append("split")
        if abs(i0-i1)>max(.03,4*se):flags.append("start")
        print(M,T,Q,*(format(x,'.5f') for x in row[3:11]),floor,*(format(x,'.5f') for x in (a,b,abs(y-a),abs(y-b))),','.join(flags) or '-')
    print("offset Q bias estimate se min max min_side")
    if Path('offsets.txt').exists() and len(Path("offsets.txt").read_text().splitlines())==18:
        for q,h,y,se,lo,hi,count in additional():
            print(q,h,*(format(x,'.5f') for x in (y,se,lo,hi)),count)
if __name__=='__main__':main()
