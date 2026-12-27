"""R264. Probe the specified ten-site state, without redoing the evaporation sweep."""
from itertools import combinations
import numpy as np

I = np.eye(2)
X = np.array([[0.,1.],[1.,0.]])
Y = np.array([[0,-1j],[1j,0]])
Z = np.diag([1.,-1.])
pauli = (I,X,Y,Z)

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

def matrix(state,P):
    # Conditional signed matrix on the held system.
    return (
        np.einsum('ab,bxr,ayr->xy',P,state,state.conj(),optimize=True))

def score(state,full=False):
    m,signs = [1.],[np.eye(state.shape[1])]
    for P in pauli[1:]:
        D = matrix(state,P)
        assert abs(D-D.conj().T).max()<1.e-13
        if full:
            w,V = np.linalg.eigh(D)
            U = (V*np.where(w<0,-1,1))@V.conj().T
            assert abs(U@U-np.eye(len(w))).max()<1e-12
            assert abs(np.trace(U@D)-sum(abs(w)))<1e-12
            signs.append(U)
        else:
            w = np.linalg.eigvalsh(D)
        m.append(sum(abs(w)))
    m = np.array(m)
    lo,hi = m@m/4,m.sum()/4
    if not full:
        return m,lo,hi
    cols = np.stack([np.einsum('ab,xy,byr->axr',P,U,state,optimize=True).ravel()
                     for P,U in zip(pauli,signs)],axis=1)
    assert np.max(abs(cols[:,0].conj()@cols-m))<1e-11
    G = (cols.conj().T@cols)/4
    val,W = np.linalg.eigh(G)
    c = W[:,-1]
    # Build the actual decoder isometry, with axes B, C, S_out, S_in.
    V = sum(lam*np.einsum('cb,ij->bcij',P,U) for lam,P,U in zip(c,pauli,signs))/np.sqrt(2)
    iso = V.reshape(-1,state.shape[1])
    assert abs(iso.conj().T@iso-np.eye(state.shape[1])).max()<1e-11
    dst = np.einsum('bcij,ajr->abcir',V,state,optimize=True)
    p = np.sum(abs(dst[0,0]+dst[1,1])**2)/2
    assert abs(p-val[-1])<1e-11 and lo-1e-11<=p<=hi+1e-11
    rho = state.transpose(0,2,1).reshape(-1,state.shape[1])
    alt = np.einsum('xy,ayr->axr',signs[-1],state).transpose(0,2,1).reshape(rho.shape)
    assert abs(rho@rho.conj().T-alt@alt.conj().T).max()<1e-11
    return m,lo,hi,p,signs

def bell_lower(state):
    d = state.shape[1]
    rho = state.reshape(2*d,-1)
    rho = rho @ rho.conj().T
    M = (rho@rho).reshape(2,d,2,d)
    return np.sum(np.sqrt(np.maximum(0,np.linalg.eigvalsh(M[0,:,0]+M[1,:,1]))))**2/2

if __name__=="__main__":
    psi,out,live,g = emission()
    print("Emission eight. Source wire labels",out,"remaining",live,"two-site gates",g)
    print("Subsets use emission numbers 1..7. Amplitude for X,Y,Z. Bell bounds are probabilities.")
    rows = {}
    print("size    best Z   sites      best minimum across X,Y,Z   best Bell lower    largest upper")
    for k in range(8):
        for s in combinations(range(1,8),k):
            rows[s] = score(slice_state(psi,s))
        w = {s:z for s,z in rows.items() if len(s)==k}
        a = max(w,key=lambda s:w[s][0][3])
        print("%2d    %.7f   %-8s       %.7f                 %.7f            %.7f"%(
             k,w[a][0][3],''.join(map(str,a)) or '-',max(min(z[0]) for z in w.values()),
             max(z[1] for z in w.values()),max(z[2] for z in w.values())))
    print("128 subsets tested. Columns may select different subsets.")
    for s in (tuple(range(1,8)),(2,3,4,5,6,7),(3,4,5,6,7),(4,5,6,7),(8,9)):
        state = slice_state(psi,s)
        m,lo,hi,p,U = score(state,True)
        q = bell_lower(state)
        assert q<=hi+1e-6
        print("sites",s,"amplitudes",*(("%.7f"%t) for t in m[1:]))
        print("turn lower %.7f  decoder %.7f  upper %.7f  fixed-marginal %.6f"%(lo,p,hi,q))
        if len(s)==7:
            assert round(q,3)==.989
    print("Optimal turns leave the entire inaccessible reduced state invariant.")
