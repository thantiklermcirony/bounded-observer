"""R543. Exact matching searches and numerical checks in rotated bases."""
from itertools import permutations, combinations, product
from collections import Counter
import numpy as np

def spectra(d):
    # Increasing integer levels, modulo shifts, scaled by d after centering.
    for tail in combinations(range(1,7),d-1):
        yield tuple(d*t-sum(tail) for t in (0,)+tail)

def matchings(a,b,c):
    d=len(a)
    # Given a permutation of b, c must be its unique energy complement.
    for p in permutations(range(d)):
        need=tuple(-a[i]-b[p[i]] for i in range(d))
        if tuple(sorted(need))==c:
            yield frozenset((i,p[i],c.index(need[i])) for i in range(d))

def packing(sets,start=0,used=frozenset()):
    best=0
    for j in range(start,len(sets)):
        if used.isdisjoint(sets[j]):
            best=max(best,1+packing(sets,j+1,used|sets[j]))
    return best

def exact():
    for d in range(2,7):
        histogram=Counter()
        for a,b,c in product(spectra(d),repeat=3):
            k=packing(list(matchings(a,b,c)))
            histogram[k]+=1
            assert 3*k<=2*d
            if 3*k==2*d: assert d==3 and a==b==c
            if d==3: assert (k==2)==(a==b==c)
        print("dimension",d,"ordered spectral triples",sum(histogram.values()),
              "packing histogram",sorted(histogram.items()))
    a,b,c=(-4,1,3),(-6,1,5),(-8,-2,10)
    assert len(list(matchings(a,b,c)))==1
    print("One hidden alphabet with three different spectra verified")

I=np.eye(3,dtype=complex)
D=range(3)
def close(x,y):
    assert np.max(np.abs(x-y))<1e-10
def tensor(m):
    return np.kron(np.kron(m[0],m[1]),m[2])
def embed(H,i):
    m=[I]*3
    m[i]=H
    return tensor(m)
def local(H):
    return sum(embed(h,i) for i,h in enumerate(H))
def word(v):
    return tensor([I[i] for i in v])
def proj(v):
    return np.outer(v,v.conj())
def reduced(psi,i):
    v=np.moveaxis(psi.reshape(3,3,3),i,0).reshape(3,9)
    return v.T@v.conj()
def moments(H,v):
    mu=np.vdot(v,H@v).real
    return mu,np.linalg.norm(H@v-mu*v)
def controlled(h,x,y):
    out=np.zeros((27,27),complex)
    components=[]
    for k in D:
        r=np.empty_like(h)
        for i,j in product(D,repeat=2):
            if i==j:r[i,j]=h[i,i] if k==i else -h[i,i]-h[k,k]
            else:r[i,j]=h[i,j] if k in (i,j) else -2*h[i,j]
        close(r,r.conj().T)
        close(np.trace(r),0)
        close(r[:,k],h[:,k])
        components.append(r)
        out+=embed(r,x)@embed(proj(I[k]),y)
    close(sum(components),0)
    return out

def check():
    rng=np.random.default_rng(543)
    def unitary():
        a=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))
        return np.linalg.qr(a)[0]
    labels=list(permutations(D))
    P=sum(proj(word(v)) for v in labels)
    penalty=sum(sum(v[i]==v[j] for i,j in combinations(D,2))*proj(word(v))
                for v in product(D,repeat=3))
    close(penalty@P,0)
    w=np.exp(2j*np.pi/3)
    codes=np.array([[sum(w**(m*q)*word((m,(m+s)%3,(m-s)%3)) for m in D)/np.sqrt(3)
                     for q in D] for s in (1,2)])
    close(sum(proj(v) for v in codes.reshape(6,27)),P)
    for block in codes:
        for v in block:
            for i in D: close(reduced(v,i),reduced(block[0],i))
    spectra0=[[-4,1,3],[-6,1,5],[-8,-2,10]]
    for _ in range(32):
        fields=[u@np.diag(s)@u.conj().T for u,s in zip([unitary() for i in D],spectra0)]
        H=local(fields)
        W=sum(controlled(fields[x],x,y) for x,y in permutations(D,2))
        close((H+W)@P,0)
        B=1+np.linalg.norm(H+W,ord=2)
        levels=np.linalg.eigvalsh(H+W+B*penalty)
        close(levels[:6],np.zeros(6))
        assert levels[6]>0.999999
        for block in codes:
            off=sum(np.linalg.norm(h-np.diag(np.diag(h)))**2 for h in fields)
            diag=np.diag(H)
            for v in block:
                mu,sd=moments(H,v)
                close(mu,0)
                close(sd**2,off/3+np.sum(abs(v*diag)**2))
    print("32 triples of rotated bare fields, exact code projector and variance identities to tolerance")
    print("Traceless pair terms cancel every bare action on six words, isolated ground multiplicity six")
    for _ in range(48):
        u=[unitary() for i in D]
        T=tensor(u)
        blocks=np.stack([np.stack([T@v for v in block]) for block in codes])
        B=np.diag([-3,1,2])
        H=[u0@B@u0.conj().T for u0 in u]
        close(local(H)@T@P,0)
        for block in blocks:
            for v in block:
                for i in D:close(reduced(v,i),reduced(block[0],i))
        H=[h+1e-4*(r+r.conj().T) for h,r in zip(H,[unitary() for i in D])]
        G=local(H)
        eig=np.stack([np.linalg.eigvalsh(h) for h in H])
        eta=max(moments(G,v)[1] for v in blocks[:,0])
        assert np.min(np.diff(eig,axis=1))>8*np.sqrt(3)*eta
        assert np.max(np.ptp(eig-eig.mean(axis=1)[:,None],axis=0))<=16*np.sqrt(3)*eta/3
    print("48 rotated common spectra and perturbed triples passed the stability check")
    for a in [1,2,3,4]:
        for b in [2,3,5]:
            energies=[-2*a-b,a-b,a+2*b]
            if min(np.diff(energies))<=0:raise ValueError()
            d=[energies[t:]+energies[:t] for t in D]
            for n in range(9):
                rows=[(i,j,n-i-j) for i in range(n+1) for j in range(n+1-i)]
                V=np.array(rows,dtype=int)@np.array(d)
                assert len(set(map(tuple,V)))==len(rows)
                edges={tuple(z) for z in (np.array(d)[:,None]-np.array(d)[None,:]).reshape(-1,3)}
                for i,r in enumerate(rows):
                    for j,s in enumerate(rows):
                        assert (tuple(V[i]-V[j]) in edges)==(sum(abs(x-y) for x,y in zip(r,s))<=2)
    print("Cyclic equality and adjacency checks passed on 12 spectra and bank sizes 0 to 8")
if __name__=='__main__':
    if not __debug__: raise RuntimeError("Enable assertions.")
    exact()
    check()
