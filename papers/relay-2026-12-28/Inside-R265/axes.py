"""Decode a hidden qubit with unequal storage and flight axes. No SDP."""
import numpy as np
from phase import distribution

def predicted(a,locked):
    c2=np.cos(a/2)**2
    if locked:
        return np.array([c2,(1-c2)/2,(1-c2)/2,0.])
    return np.array([c2,1-c2,1-c2,c2])/2

def spectrum(p,a,g,w):
    # S^-t G^t after the common left rotation R^dagger.
    t=np.arange(len(p))
    c,s=np.cos(a/2),np.sin(a/2)
    U=np.exp(-1j*np.outer(t,[0,w]))[:,:,None]*np.array([[c,s],[-s,c]])[None,:,:]
    U=U*np.exp(1j*np.outer(t,[0,g]))[:,None,:]
    X=np.array([[0,1],[1,0]])
    Y=np.array([[0,-1j],[1j,0]])
    Z=np.diag([1,-1])
    ch=np.einsum('bij,tij->tb',np.array([np.eye(2),X,Y,Z]).conj(),U)/2
    state=ch.T@(p[:,None]*ch.conj())
    assert abs(np.trace(state)-1)<1e-12
    return state

if __name__=='__main__':
    g=np.pi*np.sqrt(2)
    # Uniform 5th roots and, separately, independent 5th and 7th roots.
    print('Uniform phase experiments. Same frequency on two axes vs independent phases.')
    for a in (0.,np.pi/3,np.pi/2,np.arccos(-1/3),np.pi):
        for locked,n in ((True,5),(False,35)):
            u=2*np.pi/5
            w=u if locked else 2*np.pi/7
            B=spectrum(np.ones(n)/n,a,u,w)
            assert np.max(abs(B-np.diag(predicted(a,locked))))<1e-12
        print('axis angle %12.7f degrees  same %.8f   independent %.8f'%(
               np.rad2deg(a),*(predicted(a,h).max() for h in (True,False))))
    print('Direct first-contact weights for perpendicular axes.')
    print('L  equal rates (achieved, ceiling)  incommensurate rates (achieved, ceiling)')
    for L in (8,16,32,64,96):
        R,S,P=distribution(L,3*L)
        p=np.bincount((R+S).astype(int),weights=P/P.sum())
        row=[]
        for w in (g,np.pi*np.sqrt(3)):
            B=spectrum(p,np.pi/2,g,w)
            row+=[np.diag(B).real.max(),np.linalg.eigvalsh(B)[-1]]
        print('%2d   %.8f   %.8f       %.8f   %.8f'%(L,*row))
    assert abs(row[1]-.5)<.05 and abs(row[3]-.25)<.05
