"""Construct the unitary columns with exact rational squared amplitudes."""
from fractions import Fraction as F
from itertools import product
from math import ceil, log2
if not __debug__: raise RuntimeError('Run with assertions enabled.')

def pack(t):
    d=len(t)
    assert d and min(t)>=0 and sum(t)==d
    M=ceil(max(t))
    left=list(enumerate(t))
    end=0
    # Each column is [(physical index, auxiliary label, squared amplitude)].
    cols=[[] for _ in t]
    for i in range(d):
        excess=end-i
        r=next((j for j,(_,x) in enumerate(left)
                if (x>=1 if excess<1 else x<=1)),0)
        original,x=left.pop(r)
        start=end
        end+=x
        assert i+1<=end<i+1+M
        if not x:continue
        for j in range(int(start),ceil(end)):
            a=min(end,j+1)-max(start,j)
            assert 0<=j-i<=M and a>0
            cols[j].append((original,j-i,a))
    assert end==d
    support=set()
    y=[0]*d
    for col in cols:
        labels=set()
        assert sum(a for _,_,a in col)==1
        for i,c,x in col:
            assert c not in labels and (i,c) not in support
            labels.add(c)
            support.add((i,c))
            y[i]+=x
    assert list(t)==y
    assert len(support)<=2*d-1
    return cols

def partitions(total,n,top):
    if n==0:
        if total==0: yield ()
        return
    for j in range(min(top,total), (total+n-1)//n-1, -1):
        for rest in partitions(total-j,n-1,j):
            yield (j,)+rest

def test():
    count=extra=0
    for d in range(1,11):
        for q in range(1,5):
            for part in partitions(d*q,d,d*q):
                t=[F(a,q) for a in part]
                cols=pack(t)
                count+=1
                M=ceil(max(t))
                k=1+max(c for col in cols for _,c,_ in col)
                assert M<=k<=M+1
                if k==M+1: extra+=1
    print('Rational spectra checked:',count,'| construction used M+1:',extra)
    print('This count does not say M+1 was necessary in each case.')
    t=[F(2),F(2),F(1,3),F(1,3),F(1,3)]
    cols=pack(t)
    print('d=5 | forced extra level | (row, label, squared amplitude), zero based')
    for col in cols:
        print(' '.join(f'({i},{r},{x})' for i,r,x in col))
    # Sharpness persists inside the spectral cap.
    for m in range(2,13):
        d=m*m+1
        eps=F(1,4*m*m*(d-m))
        spec=[m-eps]*m+[(1+m*eps)/(d-m)]*(d-m)
        assert ceil(max(spec))==m and max(spec)<m
        assert m*eps < (d-2*m)*spec[-1]
        assert max(c for col in pack(spec) for _,c,_ in col)==m
    print('Strict-cap forced extra families checked for M=2..12.')

def batch():
    # d=4, n=2, c=3/5, target 13/20. Optimal largest eigenvalue 3/8.
    lam=[F(3,8),F(3,8),F(1,8),F(1,8)]
    print('Independent blocks | per-system rate limit %.8f bits'%log2(1.5))
    for N in range(1,6):
        p=[F(1)]
        for i in range(N):
            p=[a*b for a,b in product(p,lam)]
        t=[x*len(p) for x in p];cols=pack(t)
        print('N',N,'lower',ceil(max(t)),'built',1+max(c for col in cols for _,c,_ in col))

if __name__=='__main__':test();batch()
