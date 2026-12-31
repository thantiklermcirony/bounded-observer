"""Synthetic checks of the transfer argument only. No certification data."""
import numpy as np
rng=np.random.default_rng(52901)
def proj(u):return np.outer(u,u.conj())
def op(v):
    a,b=v
    return np.array([[a,-b.conjugate()],[b,a.conjugate()]])
def basis(size):
    t=rng.normal()*size
    return op([np.cos(t),np.exp(2j*np.pi*rng.random())*np.sin(t)])
def seq(m,size):
    # The original state is a seven-qubit GHZ state. The sequence
    # uses seven sites with independent, generally noncommuting axes.
    settings=[[basis(size) for j in range(7)] for h in range(m)]
    psi=np.zeros(128,dtype=complex)
    psi[0],psi[-1]=np.sqrt(.4),np.sqrt(.6)
    prob=1.
    previous=None
    error=[]
    ref=np.diag([.4,.6])
    start=ref.copy()
    for angles in settings:
        q=[abs(u)**2 for u in angles]
        e0=[.4*(q[0][0,0]*v[0,1]+q[0][0,1]*v[0,0])+
             .6*(q[0][1,0]*v[1,1]+q[0][1,1]*v[1,0]) for v in q[1:]]
        p=proj(angles[0][:,0])
        assert abs(np.trace(p@(ref-start)))<=2*sum(np.sqrt(error))+1e-12
        R=2*p-np.eye(2)
        ref=(ref+R@ref@R)/2
        error.append(max(e0))
        aligned=np.ones((1,2),dtype=complex)
        for u in angles:
            aligned=(aligned[:,None,:]*u[None,:,:]).reshape(-1,2)
        if previous is None:
            weights=abs(aligned.conj().T@psi)**2
        else:
            weights=abs(aligned.conj().T@previous)**2@weights
        previous=aligned
        prob=weights.sum()
    b=6*sum((np.sqrt(e)+2*(1+np.sqrt(2))*sum(np.sqrt(error[:i])))**2 for i,e in enumerate(error))
    assert 1-prob<=b+1.e-10
    return max(0.,1-prob),b

def challenge():
    # Exact failure of two-question compatibility for a single remote copy.
    x=np.array([[0,1],[1,0]])
    z=np.diag([1,-1])
    psi=np.array([1,0,0,1])/np.sqrt(2)
    for h in [x,z]:
        assert np.allclose(np.kron(h,h)@psi,psi)
    assert np.linalg.norm(np.kron(x@z-z@x,np.eye(2))@psi)>1.99999
    print('One partner can agree on either of two incompatible signs. Commutator norm 2.')
if __name__=='__main__':
    challenge()
    print('Six queries, GHZ, mean mismatch probability and mean uncapped bound')
    for size in [0,1e-5,.0001,.001,.01,.1]:
        vals=np.array([seq(6,size) for _ in range(50)])
        print(f'{size:.5f}  {abs(vals[:,0].mean()):.10f} {vals[:,1].mean():.10f}')
    print('300 seven-site sequences. All mismatch and marginal bounds held.')
    print('These states test the decoder estimate using direct error inputs, not the score-to-error reduction.')
