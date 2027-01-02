"""Enumerate reader families and verify the physical pair filters."""
from itertools import combinations
from math import comb
import numpy as np

def odd(m,x):return (m&x).bit_count()%2
def family(n):
    return [1<<i for i in range(n)]
def crossings(n):
    return [(x,y) for x,y in combinations(range(1,1<<n),2) if not x&y]
def passes(mask,miss):
    return all(any(odd(m,x)*odd(m,y) for m in mask) for x,y in miss)
def signatures(n,mask):
    seen=set()
    for x,y in combinations(range(1<<n),2):
        sig=tuple(odd(m,x)+odd(m,y) for m in mask)
        if sig in seen:return False
        seen.add(sig)
    return True

def minimum(n):
    bits=family(n)
    options=sorted(set(range(1,1<<n))-set(bits))
    needed=crossings(n)
    checks=0
    for j in range(len(options)+1):
        for sub in combinations(options,j):
            checks+=1
            if passes(sub,needed):return bits+list(sub),checks

def greedy(n):
    q=family(n)
    miss=crossings(n)
    options=list(range(1,1<<n))
    while miss:
        def h(m,x,y):return odd(m,x)*odd(m,y)
        m=max(options,key=lambda m:sum(h(m,x,y) for x,y in miss))
        q.append(m)
        miss=[(x,y) for x,y in miss if not h(m,x,y)]
    return q

def filters(n,q):
    N=1<<n
    B=np.array([[odd(m,x) for m in q] for x in range(N)],dtype=int)
    count=0
    for i,j in combinations(range(N),2):
        kept=np.all(B[:,B[i]==B[j]]==B[i,B[i]==B[j]],axis=1)
        assert list(np.flatnonzero(kept))==[i,j]
        count+=1
    return count

def main():
    tot=0
    for n in range(1,5):
        q,c=minimum(n)
        print('n',n,'minimum total',len(q),'masks',q,'families visited',c)
        assert signatures(n,q)
        tot+=filters(n,q)
    for n in range(5,8):
        q=greedy(n)
        print('n',n,'one working choice of length',len(q),'masks',q)
        assert signatures(n,q)
        tot+=filters(n,q)
    print('two-string projections',tot)
    n=4;bits=family(n)
    can=sorted(set(range(1,1<<n))-set(bits));miss=crossings(n)
    good=0
    for r in range(1<<len(can)):
        q=bits+[a for i,a in enumerate(can) if r>>i&1]
        works=passes(q,miss)
        assert works==signatures(n,q)
        good+=int(works)
    print('all four-bit families containing the individual readings',1<<len(can),'working',good)
    assert len(miss)==(3**4-2*2**4+1)//2

if __name__=='__main__':main()
