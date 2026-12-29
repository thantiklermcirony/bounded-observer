"""R406. Standalone four-call numerical audit of a near-perfect singlet source."""
import numpy as np
from math import sqrt

rng = np.random.default_rng(40601)
I = np.eye
kron = np.kron
r = np.array([[0.,-1.],[1.,0.]])
psi = r.T.reshape(4)/sqrt(2)
C = I(8).reshape(2,2,2,8).transpose(1,2,0,3).reshape(8,8)


def adj(X):
    return X.conj().T


def norm(X):
    return np.linalg.norm(X)


def close(X,Y):
    np.testing.assert_allclose(X,Y,atol=3e-10,rtol=1e-10)


def polar(A):
    U,s,V = np.linalg.svd(A,full_matrices=False)
    return U@V


def flow(d,k):
    X = rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    e,V = np.linalg.eigh((X+adj(X))/2)
    return (V*np.exp(-1j*k*e))@adj(V)


def bounds(e):
    # Rationalized for numerical stability.
    delta = 4*sqrt(e/(1+sqrt(1-4*e)))
    ell = delta*(1+2/(1-delta/sqrt(2)))
    b = ell*sqrt(2/(1+sqrt(1-ell**2/4)))
    return delta,ell,b,(1-e)*(1-(delta+2*b)**2/8)


def iso(U,x):
    g = U.reshape(2,4,2,4)
    e = g@x
    E = sqrt(2)*e.transpose(1,0,2).reshape(4,4)
    Y = np.einsum('bjcx,axr->abjrc',g,e).reshape(4,4,4)
    return E,Y


def evaluate(U,x,R):
    # State order (four references, past outputs, current memory).
    state = x.reshape(1,1,4)
    for k in range(4):
        state = np.einsum('aimj,rsj->rmsai',U.reshape(2,4,2,4),state)
        state = state.reshape(2**(k+1),2**(k+1),4)/sqrt(2)
    close(norm(state),1)
    z = state.reshape(2,2,4,4,2,2,4)
    p = np.einsum('abcdijk,d->abcijk',z,psi)
    y = np.einsum('abcijk,ia,jb->ck',p,R.conj(),R.conj())/2
    # Exchange parity on the first two references and the last outputs.
    wave = p.reshape(4,4,4,4)
    odd = np.outer(psi,psi)
    parity = 0.
    for L in (odd,I(4)-odd):
        parity += norm(np.einsum("ab,bcdf,ed->acef",L,wave,L))**2
    assert parity+1e-10>=norm(y)**2
    return norm(p)**2,norm(y)**2,parity


def trial(U,Q,weights):
    x = Q[:,0]
    E,Y = iso(U,x)
    A = np.einsum('ijk,i->jk',Y,psi)
    p0 = norm(A)**2/4
    W = polar(A)
    z = np.linalg.solve(E,x).reshape(2,2)
    Z = sqrt(2)*(r@z).T
    V = kron(r,W)@C
    res = norm(U@kron(I(2),E)-V)
    close(res,sqrt(2)*norm(Y-psi[:,None,None]*W[None,:,:]))
    assert norm(E-W@kron(Z,I(2)))<=sqrt(2)*res*norm(z)+1e-9
    B = kron(I(2),W)
    D = adj(B)@U@B@adj(C)
    T = np.trace((adj(D)@kron(r,I(4))).reshape(2,4,2,4),axis1=1,axis2=3)/4
    R = r@adj(polar(T))
    passes = np.array([evaluate(U,q,R) for q in Q.T])
    close(sum(passes[:,0]),1)
    close(p0,passes[0,0])
    p,joint,parity = weights@passes
    assert parity+1e-10>=joint
    assert p<=p0+1e-10 and weights[0]+1e-10>=p
    e = max(1-p,1e-12)
    assert e<=.01
    delta,ell,b,limit = bounds(e)
    assert res<=delta+1e-10
    assert norm(D@kron(Z,I(4))-kron(r,I(4)))<=ell+1e-10
    assert norm(D-kron(R,I(4)))<=b+1e-10
    assert joint>=limit-1e-10
    return p,joint,limit


if __name__ == '__main__':
    for eps in (.01,.005,.001,.0001):
        print(f"p >= {1-eps:.4f}, joint bound {bounds(eps)[-1]:.8f}")
    # Columns for the reference singlet and three orthonormal complements.
    Q0 = np.stack([psi,I(4)[0],I(4)[3],abs(psi)],axis=1)
    for level in (0.,.001,.005,.01,.015):
        vals = []
        for i in range(32):
            R = flow(2,2.)
            W = flow(4,1.5)
            B = kron(I(2),W)
            base = B@kron(R,I(4))@C@adj(B)
            U = flow(8,level)@base
            Q = W@flow(4,level/2)@adj(kron(R,R))@Q0
            w = level**2*3 if i%2 else 0.
            vals.append(trial(U,Q,np.array([1-w,w/6,w/3,w/2])))
        p,joint,low = np.min(vals,axis=0)
        print(f"Noise scale {level:.3f}, min p {p:.7f}, min joint {joint:.7f}, min guarantee {low:.7f}.")
    # Evaluate the independent eight-state countermodel and the parity-only event.
    larger = I(16).reshape(2,2,2,2,16).transpose(1,2,3,0,4).reshape(16,16)
    z = kron(psi,I(2)[0]).reshape(1,1,8)
    for k in range(4):
        z = np.einsum("aimj,rsj->rmsai",larger.reshape(2,8,2,8),z)
        z = z.reshape(2**(k+1),2**(k+1),8)/sqrt(2)
    y = np.einsum("abcdef,d->abcef",z.reshape(2,2,4,4,4,8),psi).reshape(4,4,4,8)
    odd = np.outer(psi,psi)
    parity = sum(norm(np.einsum("ab,bcdf,ed->acef",L,y,L))**2 for L in [odd,I(4)-odd])
    close(norm(y),1.)
    close(parity,5/8)
    print(f"Eight-state countermodel: singlet 1, parity success {parity:.6f}.")
    from math import comb,ceil,log
    assert 100*999**4603<1000**4603 and 100*999**4602>=1000**4602
    assert 100*sum(comb(128,j)*9459**j*541**(128-j) for j in range(115))<10000**128
    assert 100*sum(comb(128,j)*9459**j*541**(128-j) for j in range(116))>=10000**128
    print("Both 1% inequalities checked by exact integer arithmetic.")
    print("No misses for the 1% screen:",ceil(log(.01)/log(.999)))
    for k in [114,115]:
        print(f"Joint lower tail through {k} of 128 at .9459: {sum(comb(128,j)*.9459**j*.0541**(128-j) for j in range(k+1)):.9f}.")
    print("Rotation-free parity bound checked on each pure component.")
    print("160 synthetic devices, including 64 mixed preparations. All checked.")
