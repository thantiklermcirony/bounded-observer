"""Two-setting test of the three-reader subspace. No experimental data."""
import numpy as np
from math import comb,pi
from fractions import Fraction as Q
from relation import pure,partial,digits,basis,orbit,alpha,L,g,energies,close,ket
def tail(n,k,p):
    return sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k,n+1))
def check(n,cap):
    k=next(k for k in range(n+1) if tail(n,k,cap)<=Q(1,100))
    print(f'{n} fair trials, null cap {cap}, require {k} or more passes, '
          f'tails at {k-1} and {k} are {float(tail(n,k-1,cap)):.8f}, {float(tail(n,k,cap)):.8f}')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions.')
    U=basis(pi-alpha)
    U=np.kron(U,np.kron(U,U))
    E=np.diag((energies((g,)*3)==0).astype(float))
    for q in digits:
        a,b=orbit(q),orbit(q,2)
        F=pure(a)+pure(b)
        S=U.conj().T@np.diag([int(sum(v)%3==q) for v in L])@U
        close(E@S,F)
        close(S@E,F)
        assert np.linalg.eigvalsh(np.eye(27)+F-E-S).min()>-1.e-11
        for i in digits:
            for x,y in [(a,a),(a,b),(b,a),(b,b)]:
                r=np.outer(x,y.conj()).reshape((3,)*6)
                # Keep site i, trace out the other two in descending order.
                for j in sorted(set(digits)-{i},reverse=True):
                    r=np.trace(r,axis1=j,axis2=j+r.ndim//2)
                close(r,np.vdot(y,x)*np.eye(3)/3)
        close(np.vdot(ket(0,1,2),(S+E)@ket(0,1,2)),4/3)
        classical=S/9
        close(np.trace(S@classical),1)
        close(np.trace(E@classical),2/9)
        for v in [0.,.5,7/13,10/13,1.]:
            rho=v*F/2+(1-v)*np.eye(27)/27
            close(np.trace((E+S)@rho),(5+13*v)/9)
    print('Both projectors intersect in the target subspace for all q.')
    print('Equal Schmidt weights on all cuts, classical and white-noise controls passed.')
    for cap in [Q(2,3),Q(2,3)+Q(1,100),Q(5,6)]:check(100,cap)
