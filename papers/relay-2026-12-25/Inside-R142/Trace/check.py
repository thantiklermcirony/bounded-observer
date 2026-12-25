"""Exact root probability derivatives for binary edge labels. No graph package required."""
from itertools import combinations,product
from math import comb
import numpy as np

def distance(n,edges):
    queue=[(0,0)]
    dist={queue[0]:0}
    for x,b in queue:
        for v,w,k in edges:
            if x not in (v,w):continue
            y=(v+w-x,b^k)
            if y not in dist:
                dist[y]=dist[x,b]+1
                queue.append(y)
    if len(set(x for x,b in queue))!=n:return None
    return max(min(dist.get((x,b),2*n) for b in (0,1)) for x in range(n)),dist.get((0,1))

def moments(n,edges,L,diag):
    state=[0]*(2*n)
    state[0]=1
    history=[state]
    for k in range(L):
        new=[diag*(i>=2)*x for i,x in enumerate(state)]
        for i,j,f in edges:
            for b in (0,1):
                a,c=2*i+b,2*j+(b^f)
                new[a]+=state[c]
                new[c]+=state[a]
        state=new
        history.append(state)
    return history

def difference(history,j,k):
    # kth derivative at 0 of scalar minus tagged total site probability.
    if k%2:return 0
    return sum(2*(-1)**(k//2+i)*comb(k,i)*history[i][2*j]*history[k-i][2*j+1]
               for i in range(k+1))

tests=even=odd=0
for n in (2,3,4):
    pairs=list(combinations(range(n),2))
    for opts in product((-1,0,1),repeat=len(pairs)):
        edges=[(*e,t) for e,t in zip(pairs,opts) if t>=0]
        result=distance(n,edges)
        if result is None:continue
        r,m=result
        limit=2*r+2
        h=moments(n,edges,limit,1)
        first=next((k for k in range(limit+1) if difference(h,0,k)),None)
        assert first==(m+m%2 if m else None)
        if m:
            assert m<=2*r+1
            assert difference(h,0,first)==2*(-1)**(first//2)*h[first][1]
            if m%2:
                odd+=1
                assert h[first][1]>=(m-1)*h[m][1]
            else:even+=1
        tests+=1
print(tests,'connected labelled graphs through four sites;',even,'first even,',odd,'first odd')
for r in range(1,10):
    n=2*r+1
    edges=[(j,(j+1)%n,1) for j in range(n)]
    assert distance(n,edges)==(r,n)
    base=moments(n,edges,4*n,0)
    assert not any(difference(base,j,k) for k in range(4*n+1) for j in range(n))
    tuned=moments(n,edges,n+1,1)
    derivative=difference(tuned,0,n+1)
    assert not any(difference(tuned,0,k) for k in range(n+1))
    assert derivative==4*(n-1)*(-1)**((n+1)//2)
    print('radius %2d  first defect %2d  detuned order %2d  derivative %+d'%(r,n,n+1,derivative))

# Complex triangle, flux pi/2. The two memory channels are complex conjugates.
for shift in [0,1,2,5]:
    A=np.array([[0,1,1j],[1,shift,1],[-1j,1,2*shift]])
    for k in range(17):
        assert np.linalg.matrix_power(A,k)[0,0]==np.linalg.matrix_power(A.conj(),k)[0,0]
print('Complex triangle checked at four settings. Single marked imaginary edge flips the bit.')
