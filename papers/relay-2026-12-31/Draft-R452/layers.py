"""Synthetic checks of the alternating-layer witness."""
import os
for key in ('MKL_NUM_THREADS','OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
from math import pi,exp,factorial
from scipy.special import roots_legendre,gammainc
from itertools import product

def close(a,b,tol=5e-10):
    if np.max(np.abs(a-b))>tol:
        raise ArithmeticError(np.max(np.abs(a-b)))

def steps(q,s):
    F=np.exp(2j*pi*np.outer(np.arange(q),np.arange(q))/q)/np.sqrt(q)
    return (F*np.exp(-2j*pi*s*np.arange(q)))@F.conj().T

def test(q,J,rng):
    dims=[(q-1)**t for t in range(J+1)]
    start=np.cumsum([0]+dims)
    def active(t,s):  # t even uses plus, t odd uses minus
        U=np.eye(start[-1],dtype=complex)
        for a in range(1-t%2,J,2):
            for j in range(dims[a]):
                b=start[a+1]+j*(q-1)
                ids=[start[a]+j,*range(b,b+q-1)]
                U[np.ix_(ids,ids)]=steps(q,s)
        return U
    for i in (0,1):
        U=active(i,.31)
        close(U@U.conj().T,np.eye(len(U)))
        close(active(i,.61)@U,active(i,.92))
    for _ in range(10):
        times=rng.dirichlet(np.ones(J+1))
        x=active(0,times[0])[:,0]
        w=np.array([1.+0j])
        for n,t in enumerate(times[1:],1):
            x=active(n,t)@x
            w=np.kron(w,steps(q,t)[1:,0])
            close(x[start[n]:start[n+1]],w)
            close(np.linalg.norm(x[start[n+1]:]),0)
    cols=np.array([steps(q,j/q)[:,0] for j in range(q)]).T
    close(cols@cols.conj().T/q,np.eye(q)/q)
    return 10*J

def integrated(q,n,order):
    ids=np.arange(q)
    F=np.exp(2j*pi*np.outer(ids,ids)/q)/q
    nodes,weights=roots_legendre(order)
    slots=(nodes+1)/2
    pairs=np.array(list(product(range(order),repeat=n)))
    rem=np.ones(len(pairs))
    wt=np.ones(len(pairs))
    rows=np.ones((len(pairs),1),complex)
    for i in range(n):
        ind=pairs[:,i]
        s=rem*slots[ind]
        wt*=rem*weights[ind]/2
        rem-=s
        v=np.exp(-2j*pi*np.outer(s,ids))@F[1:].T
        rows=(rows[:,:,None]*v[:,None,:]).reshape(len(pairs),-1)
    close(sum(wt),1/factorial(n))
    return rows.T@(wt[:,None]*rows.conj())

def main():
    rng=np.random.default_rng(452)
    tests=sum(test(q,J,rng) for q,J in [(2,5),(3,5),(4,4),(5,3),(6,3),(9,2)])
    print(tests,"top-layer comparisons passed using full layer matrices.")
    print("Normalized simplex block conditional on count n. Quadrature check.")
    print("q n     trace     lower    largest    upper")
    for q,n in [(3,1),(5,2),(8,2),(3,3),(4,3)]:
        s=integrated(q,n,4*q+4)*factorial(n)
        close(s,integrated(q,n,4*q+9)*factorial(n))
        tr=np.trace(s).real
        eig=np.linalg.eigvalsh(s)
        bound=factorial(n)/q**n
        assert eig[0]>-1e-10 and eig[-1]<=bound+1e-10 and tr>=1-n*n/q-1e-10
        print(q,n,*(f"{v:10.6f}" for v in (tr,max(0,1-n*n/q),eig[-1],bound)))
    print("Rate 1, tolerance 0.01, k=4. Asymptotic dimension example.")
    k=4
    assert gammainc(k+1,1)<.01<gammainc(k,1)
    for q in (512,1024,2048,4096):
        bound=exp(1)*(1-1/q)*q**k*(gammainc(k,1)-.01-2/q)
        print(f"q={q:4d}  W={2*pi*(q-1):10.2f}   lower bound on m*r = {bound:.6e}")
    print("Numerical checks passed. No physical input data.")
if __name__=='__main__':
    main()
