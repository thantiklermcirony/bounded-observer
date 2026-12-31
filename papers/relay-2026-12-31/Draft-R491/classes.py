"""Flat Fourier codes, disjoint energy bands and integer mode cells."""
import numpy as np
import math
from functools import reduce

def verify(n,period):
    # Band j uses two energies with the same residue modulo period.
    E=np.array([[j,j+period*(n+1+j)] for j in range(n)])
    assert len(set(E.flatten()))==2*n
    gap=reduce(math.gcd,E[:,1]-E[:,0])
    assert gap==period
    q=np.arange(n)
    U=np.exp(2j*np.pi*np.outer(q,q)/n)/np.sqrt(n)
    assert np.allclose(U.conj().T@U,np.eye(n))
    cells=[q[q%gap==t] for t in set(q%gap)]
    score=0
    for J in cells:
        X=U[J]
        assert np.allclose(X@X.conj().T,np.eye(len(J)))
        # Rank-one POVM in this cell.
        projs=[np.outer(x,x.conj()) for x in X.T]
        assert np.allclose(sum(projs),np.eye(len(J)))
        # Dual meets the primal, including cells with repeated columns.
        dual=len(J)*np.eye(len(J))/n**2
        for F in projs:
            assert np.linalg.eigvalsh(dual-F/n)[0]>-1e-12
        primal=sum(np.trace(F@F).real/n for F in projs)
        assert abs(np.trace(dual)-primal)<1e-11
        score+=primal
    assert abs(score-sum((len(J)/n)**2 for J in cells))<1e-11
    return score

count=0
for n in range(2,22):
    for p in range(1,n+2):
        score=verify(n,p);count+=1
        if n==6 and p<=6:print('Six labels. Integer period',p,'success ceiling %.8f'%score)
print('Primal and dual matched for',count,'codes.')

# In Z + sqrt(5) Z, positions are exact coordinate pairs.
for shift in (0,1):
    band=[(shift,0),(shift,1)]
    assert (band[1][0]-band[0][0],band[1][1]-band[0][1])==(0,1)
assert all((1,k)!=(0,l) for k in range(-8,9) for l in range(-8,9))
print('Four-site clock. Within-band steps have horizontal coordinate zero.')
print('Integer control. Two bands at {0,2} and {1,3} also fail, by parity.')
assert math.gcd(2-0,3-1)==2 and (1-0)%2==1
