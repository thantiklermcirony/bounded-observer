"""Finite conserving isometries, rotations, leakage and compression identities."""
import numpy as np

rng = np.random.default_rng(497)
def rand(d,n):
    return rng.normal(size=(d,n)) + 1j*rng.normal(size=(d,n))

def dag(x):
    return x.conj().T

def tn(x):
    return np.linalg.svd(x,compute_uv=False).sum()

def density(d):
    z = rand(d,d)
    return (z @ dag(z))/np.linalg.norm(z)**2

def close(x,y):
    assert np.linalg.norm(x-y) < 1e-10

def check(k):
    es, ec = np.array([0,1,2,2]), np.arange(k)
    e = np.array([-1,0,1])
    inp = (es[:,None]+ec[None,:]).ravel()
    out = (inp[:,None]+e[None,:]).ravel()
    J = np.zeros((len(out),len(inp)),complex)
    for x in set(inp):
        a,b = np.where(out==x)[0],np.where(inp==x)[0]
        J[np.ix_(a,b)] = np.linalg.qr(rand(len(a),len(b)))[0]
    close(dag(J)@J,np.eye(len(inp)))
    rho = density(4)*((es[:,None]-es[None,:])%2==0)
    c = density(k)
    w,h = np.linalg.eigh(rho)
    psi = h*np.sqrt(w)
    V = np.einsum('sblij,ia->bslaj',J.reshape(4,k,3,4,k),psi).reshape(48*k,k)
    close(dag(V)@V,np.eye(k))
    for t in (0,1/23,1/3,1):
        u = np.exp(-1j*np.pi*t*ec)
        W = np.repeat(np.exp(-1j*np.pi*t*(es[:,None]+e)).ravel(),4)
        alpha = rho.diagonal()@np.exp(-1j*np.pi*t*es)
        close(dag(V)@(np.kron(u,W)[:,None]*V),alpha*np.diag(u))
    def marg(z):
        mat = (V@z@dag(V)).reshape(k,4,12,k,4,12)
        return np.einsum('biacia->bc',mat),np.einsum('biabja->ij',mat)
    h = np.diag((-1.)**ec)
    rot = np.diag((-1.)**es)
    ref,sig = marg(c)
    h_ref,h_sig = marg(h@c@h)
    close(h_ref,h@ref@h)
    close(h_sig,rot@sig@rot)
    tau = (c+h@c@h)/2
    assert tn(marg(tau)[0]-tau)<=tn(ref-c)+1e-10
    # Exercise the compression inequality (5) at a non-asymptotic cutoff.
    for d in range(1,k+1):
        q = np.linalg.eigh(tau)[1][:,-d:]
        B = np.kron(dag(q),np.eye(48))@V@q
        Y = rand(d,d)
        Y /= np.linalg.norm(Y)
        tq = dag(q)@tau@q
        A = dag(B)@np.kron(Y,np.eye(48))@B
        Tq = np.einsum('bici->bc',(B@tq@dag(B)).reshape(d,48,d,48))
        left = np.linalg.eigvalsh(tq).min()*np.linalg.norm(np.kron(Y,np.eye(48))@B-B@Y)**2
        right = tn(Tq-tq)*np.linalg.norm(Y,2)**2+2*np.linalg.norm(Y-A,2)*np.linalg.norm(Y,2)
        assert left <= right + 1e-10

for k in (2,3,4):
    for _ in range(16):
        check(k)
print("48 energy-preserving dilations with mixed signal and reference.")
print("192 cross identities, 48 pairs of rotated marginals and 144 compression inequalities passed.")
print("Tolerance 1e-10. These checks concern intermediate identities.")
