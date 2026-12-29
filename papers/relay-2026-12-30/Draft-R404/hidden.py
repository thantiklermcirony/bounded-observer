"""Hidden.md. Synthetic finite-memory tests. Run with assertions enabled."""
import numpy as np
from math import sqrt
from ledger import adj, close, rand, norm2, basis

rng = np.random.default_rng(40411)


def normed(x):
    return x / np.linalg.norm(x)


def trace(x):
    t = np.trace(x)
    close(t.imag, 0)
    return t.real


def pt(S, n, h):
    return S.reshape(n,h,n,h).transpose(2,1,0,3).reshape(n*h,n*h)


def neg(X):
    return -np.minimum(np.linalg.eigvalsh(X),0).sum()


def evaluate(W, rho, d, h):
    # State in orthonormal Bell coordinates (index 0 first), then hidden.
    # W visible-first on input and output, shape (d*out,d*h).
    out = W.shape[0]//d
    n = d*d
    F = np.concatenate([np.eye(d)[None,:,:],basis(d)])/sqrt(d)
    op = W.reshape(d,out,d,h)
    # Bell input i with tensor entries F_i(l,k). Project output onto Phi.
    blocks = np.einsum('kolh,ilk->ioh',op,F)/sqrt(d)
    B = blocks[0]
    row = blocks.transpose(1,0,2).reshape(out,n*h)
    M = row[:,h:]
    T = sum(adj(b)@b for b in blocks[1:])
    closed = adj(B)@B+T
    close(closed,np.einsum('olah,olak->hk',op.conj(),op)/d)
    assert np.linalg.eigvalsh(closed).max() <= 1+1e-9
    a,s = trace(rho[:h,:h]),trace(rho)
    hidden = np.trace(rho.reshape(n,h,n,h),axis1=0,axis2=2)
    c = trace(B@hidden@adj(B))
    f = trace(row@rho@adj(row))
    sig = rho[h:,h:]
    g = trace(B@rho[:h,:h]@adj(B))
    k = trace(M@sig@adj(M))
    Tbig = np.kron(np.eye(n-1),T)
    L = Tbig-pt(adj(M)@M,n-1,h)
    vals = np.linalg.eigvalsh(L)
    assert vals.min() >= -1e-9 and vals.max() <= 2+1e-9
    x = rand(n-1,h)
    total = sum(norm2(blocks[j+1]@x[i]-blocks[i+1]@x[j])
                for i in range(n-1) for j in range(i+1,n-1))
    close(np.vdot(x.ravel(),L@x.ravel()),total)
    eta = neg(pt(sig,n-1,h))
    full = neg(pt(rho,n,h))
    assert eta <= full+1e-9
    assert g-k <= sqrt(max(0.,s*f))+1e-9
    gap = a+c-s-sqrt(max(0.,s*f))
    assert gap <= 2*eta+1e-9
    assert k-trace(Tbig@sig) <= 2*eta+1e-9
    return 1-(a+c)/2, f, eta, full, gap


def example(d,x):
    h = d*d
    O = basis(d).reshape(-1,d)/sqrt(h-1)
    t,u = np.cos(x),np.sin(x)
    W = np.block([[t*np.eye(d),-u*adj(O)],
                  [u*O,np.eye((h-1)*d)+(t-1)*O@adj(O)]])
    W = W.reshape(h,d,h,d).transpose(1,0,3,2).reshape(h*d,h*d)
    coeff = np.diag([t]+[u/sqrt(h-1)]*(h-1)).ravel()
    p,f,eta,full,gap = evaluate(W,np.outer(coeff,coeff),d,h)
    close(f,np.cos(2*x)**2)
    close(eta,u**2*(h-2)/2)
    close(p,(u**2+t**2*u**2+u**2*(1-((h-2+t)/(h-1))**2))/2)
    return p,f,eta,full,gap


def main():
    counts = [0,0]
    for d in (2,3,4):
        n = d*d
        for h in (1,2,4):
            for trial in range(60):
                out = h+(trial%3)
                raw = rand(out*d,h*d)
                W = np.linalg.qr(raw)[0] if trial%2 else raw/np.linalg.norm(raw,2)
                s = rng.uniform() if trial%4>=2 else 1.
                Y = np.column_stack([np.kron(normed(rand(n,1)),normed(rand(h,1)))
                                     for _ in range(4)])
                p,f,eta,full,gap = evaluate(W,s*Y@adj(Y)/4,d,h)
                assert gap <= 1e-9 and 2*p+sqrt(max(f,0.)) >= 1-1e-9
                close([eta,full],0.)
                counts[0] += 1
                Z = normed(rand(n*h,1+trial%7))
                evaluate(W,s*Z@adj(Z),d,h)
                counts[1] += 1
    print(f"{counts[0]} separable and {counts[1]} general states, mixed and lossy cases included.")
    for d in (2,3,4):
        for x in np.linspace(0.,np.pi/2,21):
            example(d,x)
        p,f,eta,full,gap = example(d,np.pi/4)
        assert gap>0 and eta>=gap/2
        print(f"d={d}: local error {p:.9f}, final agreement {max(f,0.):.9f}, lower bound {gap/2:.9f}, sector negativity {eta:.9f}.")
    # Same target and history on every trial. Memory-free real rotations saturate.
    for x in np.linspace(0.,np.pi/4,101):
        c,s = np.cos(x),np.sin(x)
        W = np.array([[c,-s],[s,c]],complex)
        v = np.einsum('ijk,jk->i',np.concatenate([np.eye(2)[None,:,:],basis(2)]).conj(),W)/2
        p,f,eta,_,gap = evaluate(W,np.outer(v,v.conj()),2,1)
        close(2*p+sqrt(max(f,0.)),1.)
        close([gap,eta],0.)
    # Incompatible control: one extra classical flag lets a second device
    # apply I only to replacements and X only to ordinary launches.
    bell = np.eye(2)/sqrt(2)
    pauli = np.array([[0.,1.],[1.,0.]])
    a = abs(np.vdot(bell,bell))**2
    c = abs(np.vdot(bell,np.eye(2)@bell))**2
    f = abs(np.vdot(bell,pauli@bell))**2
    close(a+c-1-sqrt(f),1.)
    print("101 memory-free boundary points checked. A leaked test flag can fake a unit gap.")
    print("Synthetic calculations only.")


if __name__ == "__main__":
    main()
