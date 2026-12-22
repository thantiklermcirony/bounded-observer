"""Exact integer offsets and a repeated finite device that violates swap covariance."""
from fractions import Fraction as Q
from itertools import product,combinations
from math import prod

def convolve(x,y):
    a=[Q(0)]*(len(x)+len(y)-1)
    for i,u in enumerate(x):
        for j,v in enumerate(y): a[i+j]+=u*v
    return a

def conditional(word,d):
    first=[Q(j,10) for j in (1,5,2,2)]
    p=first[::-1] if word[0] else first
    for b in word:
        p=convolve(p,[(1-d)/2,(1+d)/2][::1-2*b])
    return p

def check():
    n=5;delta=Q(1,4)
    words=list(product([0,1],repeat=n))
    tables={w:conditional(w,delta) for w in words}
    levels=len(tables[words[0]])
    for y in range(levels):
        for j in range(n+1):
            # Möbius coefficients of the witness polynomial on the binary cube.
            values={w:sum(p*(Q(i)-y)**j for i,p in enumerate(tables[w])) for w in words}
            for t in range(n):
                for w in words:
                    if w[t]:values[w]-=values[w[:t]+(0,)+w[t+1:]]
            assert all(sum(w)<=j or z==0 for w,z in values.items())
    m={tuple(sum(p*(i+delta*sum(w))**k for i,p in enumerate(tables[w])) for k in (0,1,2)) for w in words}
    assert len(m)==1
    assert len({tuple(convolve(p,p[::-1])) for p in tables.values()})==1
    amp=lambda w:sum(p*(-1)**j for j,p in enumerate(tables[w]))
    a=amp((1,0,0,0,0));b=amp((0,1,0,0,0))
    assert a==-b and a!=0
    print('Five data sites. All 32 inputs share moments',*[str(x) for x in m.pop()])
    print('Ready check identical throughout. Halfway amplitudes without common phase',a,b)
    print('Width',n*delta+levels-1,'single-port cost lower bound',n*delta+(1-2*delta)*(levels-1))
    # Exhaust the two-input, two-port diagonal controls, shifts -1,0,1.
    total=0
    for top in range(1,25):
        d=Q(top,60);R=2*d
        for y in product(range(-1,2),repeat=4):
            x=[i*d+b for i,b in zip((0,1,1,2),y)]
            width=max(x)-min(x)
            assert width>=R+(1-4*d)*(max(y)-min(y))
            if d<Q(1,4) and width<R+1-4*d:assert len(set(y))==1
            total+=1
    print(total,'two-port diagonal checks. At separation 2/5, subtracting one on 11 gives width 3/5.')
    print('Independent-cost regime. 80 copies, local turn span 1/40, k=2.')
    d=Q(1,40);R=80*d
    print('Minimum',R,'next possible width at least',R+1-4*d,'shared mean at least',R+(1-4*d)*2)
    assert R==2 and R+1-4*d==Q(29,10)
    # A single global diagonal log folds all phases into one turn.
    assert max((i*d)%1 for i in range(81))==Q(39,40)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    check()
