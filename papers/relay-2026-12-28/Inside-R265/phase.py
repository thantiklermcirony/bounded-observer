"""Finite propagation without a group-speed approximation. Length, phase and time limit."""
import numpy as np
from ports import coin

def distribution(L,T,a=.6,b=.8):
    C = np.kron(coin(a),coin(b))
    state = np.array([1.,0.,0.,0.])[:,None,None]
    parts = []
    for t in range(1,T+1):
        f = np.einsum('ij,jxy->ixy',C,state)
        state = np.zeros((4,t+1,t+1))
        for h,(i,j) in enumerate(((1,1),(1,0),(0,1),(0,0))):
            state[h,i:i+t,j:j+t] = f[h]
        if t>=L:
            j = np.arange(t-L+1)
            r = j+L
            assert np.max(abs(state[[0,2,3]][:,r,j]))<1e-13
            parts.append(np.stack((r,t-r,state[1,r,j]**2),axis=1))
            state[1,r,j] = 0.
    R,S,P = np.concatenate(parts).T
    assert abs(P.sum()+np.sum(state*state)-1)<2e-11
    return R,S,P

def phase_map(R,S,P,a,b):
    z=np.exp(1j*(np.outer(R,a)+np.outer(S,b)))
    return z.T@((P/P.sum())[:,None]*z.conj())

if __name__=='__main__':
    order=np.pi*np.sqrt(2)
    # Four levels, first two have the same right and left angles.
    a=np.array([.2,.2,.2,.2+order])
    b=np.array([.6,.6,.6+order,.6])
    target=np.eye(4)
    target[0,1]=target[1,0]=1
    print("Point RR launch, coins .6 .8, T=3L. L, mass, max pinching error, fixed .08, drift .08/L")
    for L in (4,8,16,32,64,96):
        R,S,P=distribution(L,3*L)
        M=phase_map(R,S,P,a,b)
        assert abs(np.diag(M)-1).max()<1.e-12
        assert np.linalg.eigvalsh(M).min()>-1e-12
        assert abs(M[0,1]-1)<1.e-12
        fixed,scaled=[abs(np.exp(1j*h*(R+S))@(P/P.sum())) for h in (.08,.08/L)]
        print("%2d  %.8f    %.8f    %.8f    %.8f"%(L,P.sum(),abs(M-target).max(),fixed,scaled))
    assert abs(M-target).max()<.05 and scaled>.99
    print("Surviving multiplicities 2, 1, 1. Limiting unassisted Bell probability 6/16.")
    print("Finite group controls: two directions generate six projective actions.")
    a=np.array([0.,np.pi,0.])
    b=np.array([0.,0.,2*np.pi/3])
    classes=[]
    for i in range(2):
        for j in range(3):
            classes.append(P[(R%2==i)&(S%3==j)].sum()/P.sum())
    print("Residue masses",*(("%.6f"%x) for x in classes))
    assert max(abs(x-1/6) for x in classes)<.02
    assert abs(phase_map(R,S,P,a,b)-np.eye(3)).max()<.05
    # A phase difference of pi on each parity coordinate t and m is exactly scalar.
    assert np.max(abs(np.exp(1j*np.pi*(R+S+R-S-L))-(-1)**L))<1.e-12
