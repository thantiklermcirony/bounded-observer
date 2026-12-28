"""Exact integer certificate. L = large, S = small. Each seed pattern is
symmetrized by exchanging parties of the same kind. A pair of strings
contains the digits of the L outputs and the S outputs respectively."""
from collections import Counter
from itertools import permutations,product
from fractions import Fraction as F
tables=[
 [('136','',3),('035','',3),('036','',6)],
 [('13','2',1),('35','4',1),('36','4',1),('03','2',1),
  ('03','1',2),('36','5',2),('16','3',1),('05','3',1),('06','3',2)],
 [('3','12',2),('3','45',2),('1','23',1),('5','34',1),
  ('6','34',1),('0','23',1),('0','13',2),('6','35',2)],
 [('', '123',6),('', '345',6)]]

def law(p):
    d=Counter()
    for left,right,m in tables[sum(p)]:
        assert len(left)+len(right)==len(set(left+right))==3
        a=list(permutations(left))
        b=list(permutations(right))
        for x,y in product(a,b):
            ix,iy=iter(x),iter(y)
            t=tuple(int(next(iy if i else ix)) for i in p)
            d[t]+=F(m,12*len(a)*len(b))
    assert sum(d.values())==1
    return d

def pair(d,i):
    out=Counter()
    for a,w in d.items():
        out[a[:i]+a[i+1:]]+=w
    return out

settings=list(product((0,1),repeat=3))
laws={p:law(p) for p in settings}
for p,d in laws.items():
    for i in range(3):
        other=p[:i]+(1-p[i],)+p[i+1:]
        assert pair(d,i)==pair(laws[other],i)
    r=Counter()
    for a,w in d.items():
        order=tuple(sorted(range(3),key=a.__getitem__))
        r[order]+=w
    if sum(p) in [0,3]:
        assert len(r)==6 and set(r.values())=={F(1,6)}
    elif sum(p)==1:
        assert all(p[o[1]]==1 for o in r)
        assert len(r)==2 and set(r.values())=={F(1,2)}
    else:
        assert all(p[o[1]]==1 for o in r)
        assert len(r)==4 and set(r.values())=={F(1,4)}
    print(''.join('S' if i else 'L' for i in p),len(d),'raw triples',len(r),'rankings')
print('all 12 single-setting changes preserve the other raw pair')
print('strict results, lone-small hits 3, lone-large hits 0')
