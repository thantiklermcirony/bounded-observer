"""R358. Cross-check the volume and singular-value tests with actual qubit maps."""
from itertools import product
import numpy as np
from loop import S, assignment, T

rng = np.random.default_rng(358)
s = np.array(S).T
I = np.eye(2, dtype=complex)
P = np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
root = np.sqrt(3.)
tol = 1e-9


def check(a,b):
    assert np.max(np.abs(a-b)) < tol


def expectation(rho):
    return np.array([np.trace(p @ rho).real for p in P])


def rho(x):
    return (I+sum(u*p for u,p in zip(x,P)))/2


def unitary(n):
    z = rng.normal(size=(n,2))+1j*rng.normal(size=(n,2))
    return np.linalg.qr(z)[0]


def depol(r):
    return [np.sqrt((1+3*r)/4)*I]+[np.sqrt((1-r)/4)*p for p in P]


def apply(ks,state):
    return sum(k @ state @ k.conj().T for k in ks)


def bloch(ks):
    return np.column_stack([expectation(apply(ks,p/2)) for p in P])


def contrast(x):
    return root*x @ s.T/4


def run():
    # Four otherwise untrusted states, three binary observables and a selective CP map.
    nums = [0,0]
    for i in range(1200):
        raw = rng.normal(size=(3,4))
        x = raw/np.linalg.norm(raw,axis=0)*rng.uniform(.1,1,4)
        raw = rng.normal(size=(3,3))
        b = raw/np.linalg.norm(raw,axis=1)[:,None]*rng.uniform(.2,1,(3,1))
        offset = (1-np.linalg.norm(b,axis=1))*rng.uniform(-1,1,3)
        u = unitary(2)
        filt = u @ np.diag([1,rng.uniform(.06,.96)]) @ u.conj().T
        if i%3==0:
            ks = depol(rng.uniform(-1/3,-.01))
        elif i%3==1:
            ks = list(unitary(8).reshape(4,2,2))
        else:
            ks = [unitary(2)]
        t = bloch(ks)
        a = contrast(x)
        probs,ref,raw_scores = [],[],[]
        for v in x.T:
            state = rho(v)
            pre = filt @ state @ filt
            p = np.trace(pre).real
            probs.append(p)
            ref.append(expectation(pre/p))
            after = apply([k @ filt for k in ks],state)
            check(np.trace(after),p)
            raw_scores.append(offset+b @ expectation(after/p))
        af = contrast(np.array(ref).T)
        predicted = np.linalg.det(a)*(np.linalg.det(filt).real**4)/np.prod(probs)
        check(np.linalg.det(af),predicted)
        m = contrast(np.array(raw_scores).T)
        check(m,b @ t @ af)
        vols = [np.linalg.det(u) for u in (a,b,t,af,m)]
        assert max(abs(u) for u in vols) <= 1+tol and vols[2] >= -1/27-tol
        dim = np.linalg.svd(t,compute_uv=False).sum()
        q = np.sqrt(np.linalg.svd(m,compute_uv=False)).sum()
        assert q*q <= 3*dim+tol
        if vols[2] < 0:
            assert dim<=1+tol
        nums[int(vols[2]<0)] += 1
        # Rank-one success filter always erases the input.
        proj = u[:,[0]] @ u[:,[0]].conj().T
        for v in x.T:
            tmp = apply([k @ proj for k in ks],rho(v))
            check(tmp/np.trace(tmp),apply(ks,proj))
    print('1200 selective maps and 1200 singular controls passed. Positive and negative:',*nums)
    # Rebuild each compatible network by actual Pauli mixtures.
    pairs = list(product(range(2),repeat=2))
    fits = 0
    for vals in product((-1,-T,0,T,1),repeat=4):
        edges = [(i,j,d) for (i,j),d in zip(pairs,vals)]
        g = assignment(edges)
        if g is None:
            continue
        fits += 1
        for i,j,d in edges:
            x = g[0,i]*s/root
            b = g[1,j]*np.eye(3)
            mu = np.cbrt(float(d))
            ks = depol(g[0,i]*g[1,j]*mu)
            e = b @ np.column_stack([expectation(apply(ks,rho(v))) for v in x.T])
            check(e,mu*s/root)
            check(np.linalg.det(contrast(e)),float(d))
    print('Pauli realization of complete signed-scale tables:',fits,'networks.')
    # Square.md: one-axis reflection on the fourth edge, attains distance.
    for o in [np.eye(3),np.diag([-1.,1.,1.])]:
        if np.linalg.det(o)>0:
            ks = depol(1/3)
        else:
            ks = [P[0] @ k for k in depol(-1/3)]
        target = o @ s/root
        e = np.column_stack([expectation(apply(ks,rho(v))) for v in (s/root).T])
        check(e,target/3)
        check(abs(target-e)/2,1/(3*root))
    print('Single-axis reversal and ordinary links attain 1/(3 sqrt(3)) probability error.')


if __name__ == '__main__':
    run()
