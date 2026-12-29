"""Phase recovery. Exact carrier histories, reduced memories, and stationary records."""
from itertools import product
from math import sqrt,comb
import numpy as np

I = np.eye
H = np.array([[1.,1.],[1.,-1.]])/sqrt(2)
X,Z = I(2)[::-1],np.diag([1.,-1.])
rng = np.random.default_rng(40602)


def adj(A):
    return A.conj().T


def close(A,B):
    np.testing.assert_allclose(A,B,atol=2e-10,rtol=1e-10)


def tensor(seq):
    Y = np.ones((1,1))
    for a in seq:
        Y = np.kron(Y,a)
    return Y


def outer(a):
    return np.outer(a,a.conj())


def helstrom(a,b):
    return .5+np.linalg.svd(a-b,compute_uv=False).sum()/4


def circuit(n):
    words = np.array(list(product((0,1),repeat=n)))
    W = np.array([I(2)]*len(words))
    for r in words.T:
        W = H@np.where(r[:,None,None]==0,I(2),Z)@W
    gram = np.einsum('aij,bij->ab',W,W.conj())/2
    f = sum((words[:,i]*words[:,j] for i in range(2,n,2) for j in range(1,i,2)), start=0*words[:,0])
    signs = (-1)**f
    M = gram*np.outer(signs,signs)
    e,o = words[:,::2].sum(1)%2,words[:,1::2].sum(1)%2
    close(M,(e[None,:]==e[:,None])&(o[None,:]==o[:,None]))
    return M,words


def decode(M,words,p,selected):
    # Reference and tag labels determined by the carrier string in this subspace.
    n = words.shape[1]
    e = np.where(words==1,sqrt(p),sqrt(1-p))
    e[:,0] = 1/sqrt(2)
    amp = np.prod(e,axis=1)
    y = M*outer(amp)
    for j in range(1,n):
        if j not in selected:
            y *= (words[:,j,None]==words[None,:,j])
    size = 2**(n-1)
    y = y.reshape(2,size,2,size)
    good = y[0,:,0,:]+y[0,:,1,:]
    bad = y[0,:,0,:]-y[0,:,1,:]
    # Actual Bell blocks after simultaneous phase correction on the stream.
    close(np.trace(good),.5)
    close(np.trace(bad),.5)
    val = helstrom(2*good,2*bad)
    vals,R = np.linalg.eigh(good-bad)
    P = (R*(vals>0))@adj(R)
    F = np.trace(P@good+(I(size)-P)@bad).real
    close(F,val)
    count = sum(i%2==0 for i in selected)
    close(F,.5+.5*sqrt(1-(1-2*p)**(2*count)))
    return F


def stationary(n,p):
    # Noncommuting, random cross terms in allowed shells. Trace out the two-level tag.
    weights = [p**k*(1-p)**(n-k) for k in range(n+1)]
    sizes = [comb(n,k) for k in range(n+1)]
    def rand(u,v):
        return rng.normal(size=(u,v))+1j*rng.normal(size=(u,v))
    A,B = [],[]
    for w,g in zip(weights,sizes):
        V = np.linalg.qr(rand(g,g))[0]
        a = w*rng.uniform(size=g)
        A.append((V*np.sqrt(a))@adj(V))
        B.append((V*np.sqrt(w-a))@adj(V))
        close(A[-1]@A[-1]+B[-1]@B[-1],w*I(g))
    actual = matched = 0.
    for k in range(n):
        g,h = sizes[k:k+2]
        U,_,Vh = np.linalg.svd(rand(g,h),full_matrices=False)
        C = A[k]@U@Vh@B[k+1]
        block = np.block([[A[k]@A[k],C],[adj(C),B[k+1]@B[k+1]]])
        assert np.linalg.eigvalsh(block)[0]>-1e-10
        actual += np.linalg.svd(C,compute_uv=False).sum()
        take = min(g,h)
        matched += np.linalg.eigvalsh(A[k])[-take:]@np.linalg.eigvalsh(B[k+1])[-take:]
    assert actual<=matched+1e-10 and matched<=sqrt(p*(1-p))+1e-10
    return matched


def main():
    count = 0
    for n in range(1,9):
        M,words = circuit(n)
        for p in (0.,.1,.3,.5):
            cases = [set(),set(range(1,n,2)),set(range(2,n,2)),set(range(1,n))]
            if n<=5:
                cases = [set(i+1 for i,x in enumerate(mask) if x) for mask in product((0,1),repeat=n-1)]
            for marked in cases:
                a = decode(M,words,p,marked)
                count+=1
                if n==5 and p==.1 and marked in [{1,3},{2},{2,4}]:
                    print(f"p=0.1, keep {sorted(marked)}: F={a:.8f}")
            T = lambda M: H@((1-p)*M+p*Z@M@Z)@H
            for R,k in [(X,1),(Z,1),(1j*X@Z,2)]:
                close(T(T(R)),R*(1-2*p)**k)
    print(f"{count} carrier/partner choices passed through eight calls, including all short masks.")
    for n in range(1,9):
        for p in (.05,.1,.4,.5):
            even,odd = [],[]
            for w in product((0,1),repeat=n-1):
                x = p**sum(w)*(1-p)**(n-1-sum(w))
                u,v = x*(1-p),x*p
                if sum(w)%2: u,v=v,u
                even.append(u)
                odd.append(v)
            close(np.sqrt(np.sort(even))@np.sqrt(np.sort(odd)),sqrt(p*(1-p)))
            for _ in range(3):
                stationary(n,p)
            # One energy-matched quantum partner attains the bound.
            vec = np.array([0,sqrt(1-p),sqrt(p),0])
            close(helstrom(outer(vec),outer(np.kron(Z,I(2))@vec)),.5+sqrt(p*(1-p)))
            # A coherent preparation and classical label can do the same without stationarity.
            b = np.array([sqrt(1-p),sqrt(p)])
            close(helstrom(outer(b),outer(Z@b)),.5+sqrt(p*(1-p)))
    print("96 random stationary records, 32 sorted classical bounds and both attainments checked.")
    print("Thermal marginals, fixed interaction. Synthetic, no lab data.")


if __name__=='__main__':
    main()
