"""Propagate the reference through the actual conserving turns, keeping outcomes."""
import numpy as np
from schedule import target
p=(5-np.sqrt(5))/10;q=1-p
A,B=np.sqrt([[p,0.,q,0.],[0.,q,0.,p]])
plus=np.array([1.,1.])/np.sqrt(2)
msgs=[(A+B)/np.sqrt(2),(A-B)/np.sqrt(2)]
X=np.array([[0.,1.],[1.,0.]])
def matrices(r,f):
    V=np.eye(16)[:,::2].copy()
    for k,P,Q in [(0,p,q),(2,q,p)]:
        a,b=2*k+1,2*k+2
        for i,j,flip in [(a,b,Q),(b,a,P)]:
            sine=flip*f/(r*np.sqrt(p*q))
            V[2*i,i]=np.sqrt(1-sine*sine)
            V[2*j+1,i]=sine
    assert np.linalg.norm(V.T@V-np.eye(8))<1.e-12
    return V

def branch(M,F,rho,x,y):
    r=M@np.kron(np.outer(x,x),rho)@M.T
    proj=np.kron(np.eye(8),F[:,None]*np.array([1,y])[:,None])
    return np.trace((proj.T@r@proj).reshape((4,2,4,2)),axis1=0,axis2=2)
def physical(n,R):
    w,score,s=target(n,R)
    init=np.outer(plus,plus)
    state=init
    actual=0.;mass=1.
    for r,f in s:
        U=matrices(r,f)
        states=np.array([[branch(U,plus,state,x,y) for y in [1,-1]] for x in msgs])
        actual+=np.trace(states[0,0]+states[1,1])-1
        state=np.sum(states,axis=(0,1))/2
        mass*=r
        assert np.max(abs(state-(np.eye(2)+mass*X)/2))<1.e-11
        # Conditional on either truth (averaging the answer), and separately
        # on either answer (averaging the truth). Joint conditioning differs.
        for axis in [0,1]:
            assert np.max(abs(np.sum(states,axis=axis)-state[None,:,:]))<1.e-11
    assert np.isclose(actual,score,atol=2e-10,rtol=0)
    assert abs(np.linalg.norm(state-init,ord='nuc')-(1-w))<2.e-10
    return (n+actual)/2
if __name__=='__main__':
    print('Expected correct for final reserves 0, 20%, 80%, 98%, 100%')
    for n in [1,2,5,10,25,50]:
        res=[physical(n,R) for R in [0,.2,.8,.98,1.]]
        print('%3d  '%n+' '.join('%11.7f'%u for u in res))
    print('465 sequential turns. Separate sign and answer conditioning passed.')
