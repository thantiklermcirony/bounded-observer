"""State generator and numerical brackets extracted from R264 turn.py and dual.py. Odd dimensions padded only for the final isometry check."""
from itertools import combinations
import numpy as np

I = np.eye(2)
def emission():
    # Reconstruct only the prefix ending at emission eight, seed one.
    rng = np.random.default_rng(1)
    n = 10
    vec = np.zeros(2**n,complex)
    vec[0] = 1.
    live = list(range(n))
    out = []
    gates = 0
    for r in range(8):
        for _ in range((4 if r else 8)*len(live)):
            u,v = rng.choice(live,2,replace=False)
            z = rng.standard_normal((4,4))+1j*rng.standard_normal((4,4))
            q,t = np.linalg.qr(z)
            q *= np.diag(t)/abs(np.diag(t))
            others = [j for j in range(n) if j!=u and j!=v]
            order = [u,v]+others
            view = vec.reshape((2,)*n).transpose(order).reshape(4,-1)
            vec = (q@view).reshape((2,)*n).transpose(np.argsort(order))
            gates += 1
        out.append(live.pop(int(rng.integers(len(live)))))
    assert abs(np.vdot(vec,vec)-1)<2e-13
    return vec.transpose([out[-1]]+out[:-1]+live),out,live,gates

def slice_state(psi,subset):
    p = [0]+list(subset)
    p += [j for j in range(1,psi.ndim) if j not in subset]
    return psi.transpose(p).reshape(2,2**len(subset),-1)

def root(A,inverse=False):
    z,V = np.linalg.eigh((A+A.conj().T)/2)
    assert z[0]>1e-10
    return (V*z**(-.5 if inverse else .5))@V.conj().T

def certificate(w):
    d,s,e = w.shape
    assert 2*e<=s
    if s%2:
        w = np.pad(w,((0,0),(0,1),(0,0)))
        s += 1
    t = w.transpose(0,2,1).reshape(2*e,s)
    rho = t@t.conj().T
    marginal = lambda m: np.trace(m.reshape(2,e,2,e),axis1=0,axis2=2)
    sigma = marginal(rho)
    A = root(rho)
    for j in range(200):
        trial = np.kron(I/2,sigma)
        B = A@trial@A
        f = np.trace(root(B)).real
        H = A@root(B,True)@A
        # H is the inverse of the tangent witness on the first factor.
        assert np.max(abs(H@trial@H-rho)) < 1e-10
        dual = marginal(H)/2
        low = f*f
        high = f*np.linalg.eigvalsh(dual)[-1]
        assert low-high<1e-11
        if j==0:
            initial = low
        if high-low<1e-10:
            break
        sigma = dual@sigma@dual
        sigma = (sigma+sigma.conj().T)/2
        sigma /= np.trace(sigma)
    assert high-low<1e-10
    # Uhlmann witness: map S into qubit times an ancilla. Target coefficient matrix
    # sqrt(I/2 x sigma) padded with columns of zeros, in order A,E versus B,F.
    target = np.zeros_like(t)
    target[:,:2*e] = root(trial)
    J,L,K = np.linalg.svd(t.conj().T@target)
    R = J@K
    assert np.max(abs(R@R.conj().T-np.eye(s))) < 1e-11
    assert abs(abs(np.vdot(t@R,target))-f)<1e-10
    # Assign the unused columns to extra orthogonal flag values of F.
    state = np.empty((2,e,2,s//2),dtype=complex)
    transformed = t@R
    state[:,:,:,:e] = transformed[:,:2*e].reshape(2,e,2,e)
    state[:,:,:,e:] = transformed[:,2*e:].reshape(2,e,2,s//2-e)
    bell = np.sum(abs(state[0,:,0]+state[1,:,1])**2)/2
    assert low-1e-10<=bell<=high+1e-10
    return initial,low,high,j


def small(w,steps=500,tol=1.e-8):
    d,s,_ = w.shape
    rho = w.reshape(2*s,-1)
    rho = rho@rho.conj().T
    trA = lambda a: np.trace(a.reshape(2,s,2,s),axis1=0,axis2=2)
    E = np.eye(2*s)/4
    for j in range(steps):
        F = rho@E
        if j%5==0 or j==steps-1:
            Y = trA(F+F.conj().T)
            hi = np.trace(Y).real/2+s*np.linalg.eigvalsh(rho-np.kron(I,Y))[-1]/2
            lo = np.trace(F).real
            if hi-lo<tol:
                break
        if j==steps-1:
            break
        R = F@rho
        A = np.kron(I,root(2*trA(R),True))
        E = A@R@A
        E = (E+E.conj().T)/2
    assert abs(trA(E)-np.eye(s)/2).max()<1e-10
    assert np.linalg.eigvalsh(E)[0]>-1e-10 and hi>=lo-1.e-10
    return lo,hi,j

