"""Finite traces, gate orders, membership, capacity and missing-path controls."""
import numpy as np
rng=np.random.default_rng(6641)
for m in range(1,6):
    D=2**m
    labels=np.arange(D)
    diff=labels[:,None]^labels
    signs=np.array([[(-1)**int(i&j).bit_count() for j in range(D)] for i in range(D)])
    assert np.all(signs@signs==D*np.eye(D))
    for _ in range(12):
        V,_=np.linalg.qr(rng.normal(size=(D,D))+1j*rng.normal(size=(D,D)))
        joint=abs(V)**2/D
        changes=np.array([joint[diff==j].sum() for j in labels])
        f=np.array([1-np.linalg.norm(z[:,None]*V-V*z)**2/(2*D) for z in signs])
        assert np.max(abs(signs@f/D-changes))<3.e-13
        for J in labels:
            sub=(labels&J)==labels
            assert abs(np.mean(signs[J,sub]*f[sub])-changes[(labels&J)==J].sum())<3.e-13
        k=int(rng.integers(0,m+1))
        H=V+V.conj().T
        keep=np.array([int(j).bit_count()<=k for j in labels])[diff]
        tail=H*(~keep)
        assert abs(np.vdot(tail,H*keep))<1.e-12
        blocks=[]
        for j in labels:
            if int(j).bit_count()>k:continue
            B=H*(diff==j)
            touches=[np.linalg.norm(s[:,None]*B-B*s)>1.e-12 for s in signs[1<<np.arange(m)]]
            assert sum(touches)==int(j).bit_count()
            blocks.append(B)
        assert np.allclose(sum(blocks),H*keep)
    print(f"{m} bits. {D} basis states. 12 random order, changed-set and minimum-decomposition cases.")
# Redistribute unequal counts across strings and construct permutations
# achieving the total-variation lower bound on toggle error for each bit.
for _ in range(240):
    m=int(rng.integers(1,7))
    num=rng.integers(0,9,size=2**m)
    if not sum(num):continue
    pi=num/sum(num)
    labels=np.repeat(np.arange(2**m),num)
    H=-pi[pi>0]@np.log2(pi[pi>0])
    err=[]
    for j in range(m):
        b=1<<j
        perm=np.arange(len(labels))
        for r in range(2**m):
            if r&b:continue
            n=min(num[r],num[r^b])
            a=np.flatnonzero(labels==r)[:n]
            c=np.flatnonzero(labels==(r^b))[:n]
            perm[a],perm[c]=c,a
        assert np.all(perm[perm]==np.arange(len(labels)))
        err.append(np.mean(labels[perm]!=(labels^b)))
        assert abs(err[-1]-.5*sum(abs(pi-pi[np.arange(len(pi))^b])))<1.e-12
    assert m-sum(err)<=H+1.e-12<=np.log2(sum(num))+2.e-12
print("Unequal multiplicities and toggles, 240 draws. Entropy bound passed.")
H=np.array([[0,1,1,0],[1,0,0,1],[1,0,0,-1],[0,1,-1,0]])
assert (abs(H)@abs(H))[0,3]==2 and (H@H)[0,3]==0
assert np.array_equal(H@H,2*np.eye(4))
print("Two routes of length two cancel. Every power has zero endpoint block.")
