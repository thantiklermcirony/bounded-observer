"""Prepare the self-contained charts by forward counting from every start.
Unlike bound.matrix this uses no matrix squaring.
"""
from bound import F,advance,comb,overlap
from globaltest import first
from pathlib import Path

def samples():
    series=[]
    thresholds=[]
    for d in range(13):
        v=[[int(i==j) for i in range(d+1)] for j in range(d+1)]
        row=[[0.,0.]]
        for n in range(1,401):
            v=list(map(advance,v))
            ratios=[]
            for r in range(min(d,n)+1):
                peak=max(v[i][i+r] for i in range(d+1-r))
                ratios.append(F(peak,comb(2*n,n+r)))
            q=max(ratios)
            if n in [2,3,10,30,100,400]:assert q==overlap(d,n)
            row.append([float(1-q),float((1-q)*F(2*n,2*n+1))])
        series.append(row)
        t=[first(d,False),first(d,True)]
        assert all(row[r-1][j]<.95<=row[r][j] for j,r in enumerate(t))
        thresholds.append(t)
    long=[]
    for line in Path(__file__).with_name('longer.txt').read_text().splitlines()[1:10]:
        a=line.split()
        long.append([int(a[0]),int(a[1]),int(a[2]),float(a[5])])
    return dict(series=series,thresholds=thresholds,local=long)
