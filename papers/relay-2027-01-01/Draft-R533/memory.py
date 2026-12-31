"""Exploratory test defined after the primary results, before inspecting these tables.
Run next to ion.py with the same raw ZIP. No data is downloaded.
"""
from math import log,log1p,expm1
import numpy as np
from ion import parse
import sys

def investigate(R,C):
    labels=(11,12,6,3)
    # 1-based CSV pairs 2..997, starts at 2,6,10, ...
    a,b,c=R[:,0::4],R[:,1::4],R[:,2::4]
    x,y,z=C[:,0::4]>=6,C[:,1::4]>=6,C[:,2::4]>=6
    group=(b==13)&x&~y&np.isin(c,labels)&(R[:,3::4]>0)
    worst=0
    nmin=10**8
    for i,l in enumerate(labels):
        n=error=cross_plus=cross_minus=0
        total1=total2=0
        for j,r in enumerate(labels):
            ix=group&(a==l)&(c==r)
            nz=int(ix.sum())
            count=int(z[ix].sum())
            pos=count if j%2==0 else nz-count
            n+=nz
            if j//2==i//2:
                error+=nz-pos if i%2==0 else pos
                total1+=nz
            else:
                cross_plus+=pos
                cross_minus+=nz-pos
                total2+=nz
        success=total1-error
        assert n==success+error+cross_plus+cross_minus
        nmin=min(n,nmin)
        print(f'prep {l} N={n} matched {success}/{total1} other + {cross_plus}/{total2} d={4*error/n:.7f} cross={2*(cross_plus-cross_minus)/n:.7f}')
        for sign,x4 in [('+',cross_plus),('-',cross_minus)]:
            log_prod=success*log1p(-2/28)+error*log1p(-14/28)+x4*log1p(-4/28)
            score=log_prod-n*log1p(-2.5/28)
            upper=-28*expm1((log_prod-log(800))/n)
            worst=max(worst,upper)
            print(f' {sign} score={score:.7f} upper={upper:.7f}')
    print(f'threshold={log(800):.7f} worst upper={worst:.8f} TV slack={(2.5-worst)/14:.8f}')
    print(f'minimum qualifying count={nmin}')

if __name__=='__main__':
    if len(sys.argv)!=2 or not __debug__:
        raise SystemExit('python -B memory.py PATH_TO_ExpDataYuOh.csv.zip')
    investigate(*parse(sys.argv[1]))
