"""Exact powers for the earliest hidden path. Integers only."""
from math import prod

def step(x,w,delta):
    y=[0]*len(x)
    for j,t in enumerate(w):
        if j or delta is not None:
            y[j]+=t*x[j+1]
            y[j+1]+=t*x[j]
    if delta is not None:y[0]+=delta*x[0]
    return y

def test(w,k,r,delta):
    n=len(w)
    x=[int(j==k) for j in range(n+1)]
    y=x[:]
    m=k+r+(delta is not None)
    for q in range(m):
        assert x[r:]==y[r:]
        x,y=step(x,w,0),step(y,w,delta)
    assert x[r+1:]==y[r+1:]
    assert x[r]-y[r]==prod(w[:k])*prod(w[:r])*(1 if delta is None else -delta)
    return m

def alternate(x):
    return [(-1)**j*a for j,a in enumerate(x)]

count=0
for d in range(1,6):
    for n in (4*d+5,4*d+10):
        for w in ([4]*n,[1+(j*3+2)%7 for j in range(n)]):
            for k in range(d+2,n+1):
                for delta in [None,-3,0,2,5]:
                    m=test(w,k,3*d+4,delta)
                    count+=1
            for j in range(n+1):
                v=[int(i==j) for i in range(n+1)]
                assert step(v,w,-3)==[-a for a in alternate(step(alternate(v),w,3))]
print(count,'exact walk comparisons plus all columns of the sign transformation')
for k in (4,20):
    m=test([4]*20,k,10,None)
    assert test([4]*20,k,10,3)==m+1
    print('d=2 n=20 k=%d: first powers in wrong probability = %d and %d'%(k,2*m,2*m+2))
for delta in [-3,0,3]:
    bias=2
    diff=(delta+bias)**2-(delta-bias)**2
    assert diff==4*delta*bias
    print('shift %2d: normalized coefficient difference with biases +2 and -2 = %3d'%(delta,diff))
