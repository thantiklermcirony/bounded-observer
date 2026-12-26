"""Exact combinatorics and finite numerical examples for Ticks and Alias."""
import numpy as np
from itertools import product
for r in range(2,38):
    j=np.arange(r)
    f=np.fft.fft(np.cos(2*np.pi*(r//2)*j/r)/r)
    assert np.max(abs(f[:r//2]))<1e-13 and abs(f[r//2])>.49

for L in range(1,8):
    array=np.array([(-1)**sum(x) for x in product(range(2),repeat=L)]).reshape((2,)*L)
    assert all(np.all(array.sum(axis=a)==0) for a in range(L))
    assert np.count_nonzero(array)==2**L
print('First detectable ticks r=2..37 and exact alternating boxes L=1..7 passed.')

tau,sigma=1.,np.sqrt(2.)
for J,K in [(2,2),(3,4),(4,5),(5,6),(8,8)]:
    # Columns with repeated first phases and repeated second phases.
    E=2*np.pi*np.array([j/tau+k/sigma for j,k in product(range(J),range(K))])
    r=len(E)
    signed=np.array([(-1)**(j+k) for j,k in product(range(J),range(K))])
    times=[p*tau for p in range(1,r//2+1)]
    times.extend(p*tau+q*sigma for q in range(1,r//2+1)
                 for p in range(r//(2*q)))
    def matrix(ts):
        z=np.exp(-1j*np.outer(ts,E))
        return np.vstack((np.ones(r),z.real,z.imag))
    sep=matrix([a*j for a in (tau,sigma) for j in range(1,r+1)])
    mixed=matrix(times)
    ranks=[np.linalg.matrix_rank(x,tol=1e-8) for x in (sep,mixed)]
    assert ranks==[J+K-1,r]
    if J%2==K%2==0:
        assert np.max(abs(sep@signed))<1e-9 and np.max(abs(mixed@signed))>.01
    print('%2d energies, separate rank %2d, mixed rank %2d with %d positive times'%
          (r,ranks[0],ranks[1],len(times)))

for n in range(1,11):
    v=np.eye(2*(n+1))[:,:2]
    shift=np.roll(np.eye(2*(n+1)),2,axis=0)
    other=shift.copy()
    other[1,-1]*=-1
    for U in [shift,other]:
        x=v.copy()
        cols=[x]
        for j in range(n):
            x=U@x
            cols.append(x)
            assert not (v.T@x).any()
        full=np.column_stack(cols)
        assert np.array_equal(full.T@full,np.eye(2*(n+1)))
        assert np.array_equal(v.T@U@x,np.diag([1,1 if U is shift else -1]))
print('10 growing Gram records split exactly at the next tick.')
