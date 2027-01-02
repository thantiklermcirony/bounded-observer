"""One coherent qutrit, a two-level reference, and two observationally matched controls."""
import numpy as np
from itertools import product
if not __debug__:raise RuntimeError('Run without -O')
P=np.diag([1.,0.,0.])
I=np.eye(3)
Z=I-P
W=np.array([[0,1,1],[np.sqrt(2),0,0],[0,1,-1]])/np.sqrt(2)
assert np.allclose(W.T@W,I)
def lift(U):return np.kron(U,U.conj())
def superop(rotation):
    u=[rotation.T@(Z+t*P) for t in np.exp(2j*np.pi*np.arange(5)/5)]
    X=sum(map(lift,u))/5
    assert np.linalg.norm(X-lift(rotation.T)@(lift(P)+lift(Z)))<1e-12
    return X
def run():
    X=superop(W)
    Y=superop(I)
    assert np.linalg.norm(X.conj().T@X-Y.conj().T@Y)<1e-12
    v=I.ravel()
    D=np.outer(v,v)/3
    pair=np.c_[np.zeros(2),np.eye(2)].ravel()/np.sqrt(2)
    rho=np.outer(pair,pair)
    # For complete depolarization of the qutrit the joint overlap is 1/6.
    print('p  n  rotating Bell overlap  aligned Bell overlap  rotating 3-letter diagonal success  rotating vs aligned joint purity')
    for p,n in product((0.,.02,.1,.6),range(1,5)):
        scores=[]; purities=[]
        for F,U in ((X,W),(Y,I)):
            G=np.linalg.matrix_power((1-p)*F+p*D,n)
            R=lift(np.linalg.matrix_power(U,n))@G
            assert np.linalg.norm(G-(1-p)**n*np.linalg.matrix_power(F,n)-(1-(1-p)**n)*D)<1e-12
            rb=rho.reshape(2,3,2,3).transpose(0,2,1,3).reshape(4,9)
            state=(rb@R.T).reshape(2,2,3,3).transpose(0,2,1,3).reshape(6,6)
            assert np.linalg.norm(state-state.conj().T)<1e-12
            assert abs(np.trace(state)-1)<1e-12 and np.linalg.eigvalsh(state).min()>-1e-12
            f=np.vdot(pair,state@pair).real
            if F is Y or n<=2:
                correct=1 if (n==1 or F is Y) else .5
                assert abs(f-((1-p)**n*correct+(1-(1-p)**n)/6))<1e-12
            if F is X:
                s=R.diagonal()[::4].real.mean()
                if n<=3:
                    assert abs(s-((1-p)**n*(1 if n<=2 else 2/3)+(1-(1-p)**n)/3))<1e-12
                if n==3 and p==0:
                    assert np.linalg.norm(R[:,0]-R[:,8])<1e-12
                    assert np.linalg.norm(R[:,4].reshape(3,3)@R[:,0].reshape(3,3))<1e-12
                if n>=2:assert f<=.5+1e-12
            scores.append(f)
            v2=np.trace(state@state).real
            purities.append(v2)
            if n<=2 or F is Y:
                assert abs(v2-((1-p)**(2*n)*correct+(1-(1-p)**(2*n))/6))<1e-12
        print(p,n,*['%.9f'%x for x in (*scores,s,*purities)])
    print('Both input-side return maps matched. Forward tests separated the two channels.')
if __name__=='__main__':run()
