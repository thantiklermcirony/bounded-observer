"""Finite matrices only. No experimental data."""
import numpy as np
from itertools import combinations

if not __debug__:
    raise RuntimeError('Enable assertions.')
rng=np.random.default_rng(2283)
def equal(a,b):
    np.testing.assert_allclose(a,b,atol=5e-11,rtol=1e-10)
def dot(A,B):
    return np.trace(A@B).real
def tests():
    count=0
    for n in (2,3,5,8,16):
        for _ in range(24):
            p,q=rng.dirichlet(np.ones(n),2)
            U=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
            adj=U.conj().T
            w=abs(U.T)**2
            rho=np.diag(p)
            sigma=adj@np.diag(q)@U
            K=adj@np.diag(-np.log(q))@U
            score=dot(rho,rho)+q@q-2*dot(sigma,rho)
            D=dot(rho,K)+p@np.log(p)
            x=np.log(p[:,None])-np.log(q[None,:])
            equal(score,np.sum(w*(p[:,None]-q[None,:])**2))
            equal(D,np.sum(p[:,None]*w*(x+np.expm1(-x))))
            for t in (-2,-0.002,0,0.15,1,20):
                actual=np.diag(p.astype(complex)**(1j*t))
                trial=adj@np.diag(q.astype(complex)**(1j*t))@U
                risk=np.linalg.norm((actual-trial)@np.diag(np.sqrt(p)))**2
                equal(risk,np.sum(p[:,None]*w*4*np.sin(t*x/2)**2))
                assert -1e-12<=risk<=2*(t*t+abs(t))*D+1e-11
                assert risk**2<=(2+2*abs(t))**2*n*score+1e-11
                count+=1
    print(count,'noncommuting matrix and time comparisons passed')
def parity():
    g=np.log(3)/2
    t=np.pi/(4*g)
    y=np.array([1,1j])/np.sqrt(2)
    print('bits   proper subsets    square score    scaled score   risk   +Y probabilities')
    for N in range(2,11):
        n=2**N
        P=np.array([(-1)**i.bit_count() for i in range(n)])
        p,q=(1-.5*P)/n,(1+.5*P)/n
        equal(np.sort(p),np.sort(q))
        # A diagonal density matrix stays diagonal on tracing out any subset.
        checked=0
        for size in range(1,N):
            for subset in combinations(range(N),size):
                for r in [p,q]:
                    equal(r.reshape((2,)*N).sum(axis=subset),1/2**(N-size))
                checked+=1
        assert checked==n-2
        square=p@p+q@q-2*(p@q)
        equal(n*square,1)
        equal(p@(np.log(p)-np.log(q)),g)
        equal(np.sum(p*abs(np.exp(-1j*g*t*P)-np.exp(1j*g*t*P))**2),2)
        # Prepare |+> on the first bit and |0> on every other bit.
        result=[]
        for sign in [1,-1]:
            state=np.exp(-sign*1j*g*t*P[[0,n//2]])/np.sqrt(2)
            result.append(abs(np.vdot(y,state))**2)
        equal(result,[1,0])
        print(f'{N:4}   {checked:14}    {square:.10f}    {n*square:.1f}            2      {result[0]:.0f} and {result[1]:.0f}')
    print('Every nontrivial proper marginal tested for each size.')
if __name__=='__main__':
    tests()
    parity()
