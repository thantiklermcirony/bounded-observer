"""Exact fixed-sample design for the phase readout. Python standard library."""
from fractions import Fraction as F
from math import comb,ceil,log

def thresholds(p,q,limit=1024):
    # Find the least fixed N admitting a deterministic count cutoff.
    for n in range(1,limit+1):
        lo,hi = p.denominator**n,q.denominator**n
        fp,fn=lo,0
        for k in range(1,n+1):
            w=comb(n,k-1)
            fp-=w*p.numerator**(k-1)*(p.denominator-p.numerator)**(n-k+1)
            fn+=w*q.numerator**(k-1)*(q.denominator-q.numerator)**(n-k+1)
            if 20*fp<=lo and 20*fn<=hi:
                return n,k,F(fp,lo),F(fn,hi)
            if 20*fn>hi:break
    raise RuntimeError('not found')

for label,p,q in [('marked',F(0),F(1,2)), ('marked guard',F(1,50), F(12,25)),
        ('mass',F(8,25),F(1,2)),('mass guard',F(17,50),F(12,25)),
        ('mass low reference contrast',F(89,250),F(1,2))]:
    n,k,fp,fn=thresholds(p,q)
    print(f'{label}: p<={p} vs p>={q}; n={n}, choose upper for >= {k} plus counts')
    print('worst false upper %.8f, worst false lower %.8f'%(float(fp),float(fn)))
    assert 0<=fp<=F(1,20) and 0<=fn<=F(1,20)
