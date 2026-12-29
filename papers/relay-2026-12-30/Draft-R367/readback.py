"""R367. Blind numerical reconstruction from equal-duration history comparisons.
Only table(words) and five letter labels reach the inference functions.
Use a single BLAS thread. Example tolerances are for these simulated cases.
"""
import itertools
import numpy as np
from scipy.linalg import qr,schur
from timing import feasible
from functools import reduce

X,Y,Z=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
PAULI=(X,Y,Z)
I=np.eye(2)
def kron(a):return reduce(np.kron,a)
def op(n,ops):return kron([ops.get(j,I) for j in range(n)])
def dagger(a):return a.conj().T
def tr(a):return np.trace(a)/len(a)
def dot(a,b):return np.vdot(a,b)/len(a)
def size(a):return np.linalg.norm(a)/np.sqrt(len(a))
def herm(a):return (a+dagger(a))*.5
def bracket(a,b):return (a@b-b@a)/(2j)
def twirl(site,a):return (a+sum(q@a@q for q in site))/4
def vacuum(sites,a):
    for site in sites:a=twirl(site,a)
    return a

# Simulation only. The two histories finish together using forward waits.
def synthetic(h,rng,ratio):
    d=len(h)
    spectrum,w=np.linalg.eigh(h)
    ticks=[(w*np.exp(-1j*t*spectrum))@dagger(w) for t in (1,ratio)]
    controls=[np.kron(q,np.eye(d//2)) for q in PAULI]
    u,_=np.linalg.qr(rng.standard_normal((d,d))+1j*rng.standard_normal((d,d)))
    actions=[u@q@dagger(u) for q in ticks+controls]
    def table(words):
        limits=[max(w.count(j) for w in words) for j in [0,1]]
        powers=[[np.linalg.matrix_power(actions[j],k) for k in range(m+1)] for j,m in enumerate(limits)]
        rows=[]
        for w in words:
            a=np.eye(d)
            for j in w:a=a@actions[j]
            for j in [0,1]:a=powers[j][limits[j]-w.count(j)]@a
            rows.append(a.ravel())
        v=np.array(rows).T/np.sqrt(d)
        return dagger(v)@v
    return table

def learn(table):
    basis=[()]
    ranks=[]
    while True:
        words=basis+[w+(j,) for j in range(5) for w in basis]
        gram=table(words)
        r=len(basis)
        lam,v=np.linalg.eigh(herm(gram))
        keep=lam>1e-10
        a=np.sqrt(lam[keep])[:,None]*dagger(v[:,keep])
        ranks.append(len(a))
        if len(a)==r:break
        if len(a)<r:raise ValueError("unstable span")
        ids=qr(a,pivoting=True,mode='economic')[2][:len(a)]
        basis=[words[k] for k in ids]
    inv=np.linalg.inv(a[:,:r])
    maps=[part@inv for part in np.split(a[:,r:],5,axis=1)]
    assert max(size(dagger(t)@t-np.eye(r)) for t in maps)<3e-6
    return maps,ranks,max(map(len,words))

def generator(t,u):
    # Joint shifts. Resolve aliases for this simulation within [-40,40].
    # Keep both quadratures instead of collapsing close phases onto a real axis.
    _,v=schur(t+(.37+.68j)*u,output='complex')
    a,b=(np.diag(dagger(v)@q@v) for q in (t,u))
    assert min(abs(a))>.999999 and min(abs(b))>.999999
    pairs=list(zip(np.angle(a)/(2*np.pi),np.angle(b)/(2*np.pi)))
    windows=feasible(pairs,1e-8)
    assert len(windows)==1 and windows[0][1]-windows[0][0]<2e-7,windows
    ratio=sum(windows[0])/2
    choices=np.angle(a)[:,None]+2*np.pi*np.arange(-7,8)[None,:]
    valid=(abs(np.exp(1j*ratio*choices)-b[:,None])<1e-5)&(abs(choices)<=40)
    assert np.all(valid.sum(axis=1)==1)
    omega=choices[valid]
    for q,time in [(t,1),(u,ratio)]:
        assert size((v*np.exp(1j*time*omega))@dagger(v)-q)<1e-6
    # Products are represented by transposed right multiplications.
    return herm(-((v*omega)@dagger(v)).T),ratio

def contacts(sites,h):
    return [herm(vacuum(sites,p@(h-twirl(site,h)))) for site in sites for p in site]

def isolate(gs,seed=54):
    """Filter the double bracket. No site count is supplied."""
    rng=np.random.default_rng(seed)
    p,q=[sum(w*a for w,a in zip(rng.normal(size=len(gs)),gs)) for _ in range(2)]
    def L(a):return -bracket(p,bracket(p,a))
    v=bracket(p,q)
    if size(v)<1e-7:return []
    basis=[]
    while size(v)>1e-7:
        basis.append(v/size(v))
        v=L(basis[-1])
        for _ in range(2):
            for b in basis:v=v-dot(b,v).real*b
        if len(basis)>8:raise ArithmeticError("Krylov space outside example tolerances")
    m=np.array([[dot(a,L(b)).real for b in basis] for a in basis])
    _,vec=np.linalg.eigh((m+m.T)/2)
    factors=[]
    for c in vec.T:
        x=sum(w*a for w,a in zip(c,basis))
        y=bracket(p,x)
        if size(y)<1e-7:continue
        y/=size(y)
        if max(size(a@a-np.eye(len(x))) for a in [x,y])>1e-5:continue
        factors.append([x,y,bracket(x,y)])
    return factors

def solve(table):
    (t,u,x,y,z),ranks,depth=learn(table)
    h,ratio=generator(t,u)
    r=len(h)
    sites=[[a.T for a in (x,y,z)]]
    waves=[1]
    while True:
        nxt=isolate(contacts(sites,h))
        if not nxt:break
        waves.append(len(nxt))
        sites.extend(nxt)
        assert 4**len(sites)<=r
    eye=np.eye(r)
    for a,b,c in sites:
        assert max(size(q@q-eye) for q in [a,b,c])<1e-5
        assert size(a@b-1j*c)<1e-5
    for A,B in itertools.combinations(sites,2):
        assert max(size(bracket(a,b)) for a in A for b in B)<1e-5
    active=h-vacuum(sites,h)
    model=np.zeros_like(h)
    n=len(sites)
    fields=np.zeros((n,3))
    pairs={}
    for i,A in enumerate(sites):
        for j,a in enumerate(A):
            fields[i,j]=dot(a,h).real
            model+=fields[i,j]*a
        for k in range(i):
            J=np.array([[dot(b@a,h).real for a in A] for b in sites[k]])
            pairs[k,i]=J
            for l,m in itertools.product(range(3),repeat=2):
                model+=J[l,m]*(sites[k][l]@A[m])
    return ranks,depth,waves,fields,pairs,size(model-active),ratio

def sample(n,edges,rng):
    fields=.27*rng.normal(size=(n,3))
    pairs={edge:.28*rng.normal(size=(3,3)) for edge in edges}
    h=sum(a*op(n,{i:p}) for i,f in enumerate(fields) for p,a in zip(PAULI,f))
    for (i,j),J in pairs.items():
        h+=sum(J[a,b]*op(n,{i:p,j:q}) for a,p in enumerate(PAULI) for b,q in enumerate(PAULI))
    assert 2*np.linalg.norm(h,ord=2)<40
    return h,fields,pairs

def test():
    rng=np.random.default_rng(3670)
    examples=[('bond',2,[(0,1)],[1,1]),('chain',3,[(0,1),(1,2)],[1,1,1]),
        ('two leaves',3,[(0,1),(0,2)],[1,2]),('triangle',3,[(0,1),(1,2),(0,2)],[1,2]),
        ('cycle',4,[(0,1),(1,2),(2,3),(0,3)],[1,2,1]),
        ('star',4,[(0,1),(0,2),(0,3)],[1,3])]
    for name,n,edges,true_waves in examples:
        h,f,J=sample(n,edges,rng)
        duration=rng.uniform(.6,2.9)
        ranks,depth,waves,g,K,loss,estimate=solve(synthetic(h,rng,duration))
        assert abs(estimate-duration)<1e-6
        assert waves==true_waves and ranks[-1]==4**n and loss<2e-5,(name,waves,ranks,loss)
        # Compare in frames fixed by each field and its bond Gram matrices.
        def canon(f,J):
            def gram(i):
                return sum(v@v.T if a==i else v.T@v for (a,b),v in J.items() if i in (a,b))
            frames=[]
            for i,x in enumerate(f):
                u=x/np.linalg.norm(x)
                w=np.cross(u,gram(i)@u)
                w/=np.linalg.norm(w)
                frames.append(np.stack((u,np.cross(w,u),w)))
            return np.linalg.norm(f,axis=1),{(a,b):frames[a]@v@frames[b].T for (a,b),v in J.items()}
        a,b=canon(f,J)
        c,d=canon(g,K)
        perm=np.argmin(abs(c[:,None]-a[None,:]),axis=1)
        assert len(set(perm))==n and perm[0]==0 and max(abs(a[perm]-c))<1e-5
        found=[]
        for (i,j),m in d.items():
            u,v=perm[i],perm[j]
            if u>v:u,v,m=v,u,m.T
            assert np.linalg.norm(b.get((u,v),np.zeros((3,3)))-m)<2e-5,(name,u,v,m,b)
            if np.linalg.norm(m)>1e-5:found.append((int(u),int(v)))
        assert sorted(found)==sorted(edges)
        print(name,'time ratio %.6f'%estimate,'rank',ranks[-1],'layers',waves,'bonds',len(found),'full tensor comparison passed')
    a=[np.kron(p,I)+np.kron(I,p) for p in PAULI]
    assert not isolate(a)
    print('Identical collective contacts correctly withheld.')
if __name__=='__main__':test()
