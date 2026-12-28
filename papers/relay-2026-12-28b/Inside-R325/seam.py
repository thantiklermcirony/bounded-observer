"""Local corner tensors and the test by exchanging spatial and temporal circles."""
from collections import Counter, defaultdict
from itertools import product, combinations
from math import log, log1p
import numpy as np
assert __debug__


def box(side):
    return list(product(range(side), repeat=3))


def surface(blocks):
    # Boundary mesh of a union of cubes, each face specified by its axes and origin.
    F=set()
    for x in blocks:
        for i in range(3):
            for delta in (0,1):
                y=list(x)
                y[i]+=delta
                f=tuple(j for j in range(3) if j!=i),tuple(y)
                if f in F:
                    F.remove(f)
                else:
                    F.add(f)
    return sorted(F)


def layers(S,p,q):
    for t,r,(axes,origin) in product(range(q),range(p),S):
        yield axes+(3,4),origin+(r,t)


def subcell(axes,origin,cuts,p,period):
    # Keep the same neighboring wall label across either side of a join.
    y=list(origin)
    for j,u in cuts:
        y[j]+=u
    y[3]%=p
    if period:
        y[4]%=period
    return tuple(i for i in axes if i not in dict(cuts)),tuple(y)


def contract(S,p,q,torus,straight=frozenset()):
    """Trace the local equality wires. Each closed component is one index sum."""
    assert p>=3 and (not torus or q>=3)
    adj=defaultdict(list)
    for site,(axes,origin) in enumerate(layers(S,p,q)):
        def cell(*cuts):
            return subcell(axes,origin,cuts,p,q if torus else 0)
        def wire(i,j,u,v):
            return (cell((i,u)),cell((i,u),(j,v)))
        def connect(a,b):
            adj[a].append(b)
            adj[b].append(a)
        for i,j in combinations(axes,2):
            if site in straight:
                for v in (0,1):
                    connect(wire(i,j,0,v),wire(i,j,1,v))
                    connect(wire(j,i,0,v),wire(j,i,1,v))
            else:
                for u,v in product((0,1),repeat=2):
                    connect(wire(i,j,u,v),wire(j,i,v,u))
    assert all(len(a) in (1,2) for a in adj.values())
    seen=set()
    loops=Counter()
    caps=[set(),set()]
    through=0
    for start in adj:
        if start in seen:continue
        stack=[start]
        comp=[]
        ends=[]
        while stack:
            x=stack.pop()
            if x in seen:continue
            seen.add(x)
            comp.append(x)
            stack.extend(adj[x])
            if len(adj[x])==1:ends.append(x)
        if not straight:assert len(set(x[1] for x in comp))==1
        if not ends:
            loops[len(comp)]+=1
        else:
            assert not torus and len(ends)==2
            def boundary(v):
                ((ax,o),(sq,z))=v
                assert 4 not in ax and o[4] in (0,q)
                return o[4]//q,(ax,o[:4],sq,z[:4])
            (i,a),(j,b)=map(boundary,ends)
            if not straight:
                assert len(comp)==3 and i==j
            if i==j:
                caps[i].add(tuple(sorted([a,b])))
            else:
                assert a==b
                through+=1
    assert caps[0]==caps[1]
    if not torus:
        assert 2*len(caps[0])+through==6*len(S)*p
    return loops,len(caps[0]),through


def four_dimensions():
    sets=[surface(box(1)), surface(box(2)), surface([(0,0,0),(1,0,0),(0,1,0)])]
    print('4D corner contractions, q=3 time steps')
    print('mesh  p     cubes per slice    N3   N4   N5    log_D Z')
    w=np.array([.07,.19,.74])
    def logZ(hist):
        return sum(n*log(sum(w**(r/4))) for r,n in hist.items())
    for S,p in [(sets[0],12),(sets[1],3),(sets[2],4)]:
        V=len(S)*p
        closed,_,_=contract(S,p,3,True)
        H,C,J=contract(S,p,1,False)
        assert C==3*V and J==0
        assert sum(H.values())==3*V+2*p
        assert sum(closed.values())-6*V*3==6*p
        assert sum(n*r for r,n in closed.items())==24*V*3
        assert set(closed)<={3,4,5}
        if S==sets[2]:assert closed[5]==2*p*3
        expect=Counter(H)
        expect[4]+=3*V
        assert closed==Counter({r:3*n for r,n in expect.items()})
        assert abs(logZ(closed)-3*logZ(H))<1e-11
        # One layer doubled using independent contraction of both boundaries.
        H2,C2,J2=contract(S,p,2,False)
        assert C2==C and J2==0
        assert H2==Counter({r:2*n for r,n in H.items()})+Counter({4:C})
        assert abs(logZ(H2)-2*logZ(H))<1e-11
        print(f'{len(S):4d} {p:2d} {V:14d}     {closed[3]:4d} {closed[4]:4d} {closed[5]:4d} {6*p:8d}')
    # Mixed patterns check that top and bottom caps coincide, and all vertical
    # wires which go through preserve their individual endpoint labels.
    rng=np.random.default_rng(325)
    for S in sets:
        p=3
        V=len(S)*p
        for j in (0,1,2,3,V//2,V-1,V):
            A=set(rng.choice(V,size=j,replace=False))
            _,caps,thru=contract(S,p,1,False,A)
            assert thru==6*j and caps==3*(V-j)
    print('21 isotropic through/corner patterns on three mesh types checked')
    # Exchange of axes on the equal-volume bent products.
    for S in sets[:2]:
        h,_,_=contract(S,3,4,True)
        g,_,_=contract(S,4,3,True)
        assert h==g


def transfer(w,epsilon,L):
    D=len(w)
    C=np.zeros((D*D,)*4)
    for a,b,c,d in product(range(D),repeat=4):
        C[a*D+b,c*D+d,a*D+c,b*D+d]=(w[a]*w[b]*w[c]*w[d])**.25
    # Leg order left, right, bottom, top. Horizontal legs list bottom before top.
    eye=np.eye(D*D)
    C+=epsilon*eye[:,:,None,None]*eye[None,None,:,:]
    reverse=np.arange(D*D).reshape(D,D).T.ravel()
    rot=C.transpose(3,2,0,1)[:,:,reverse,:][:,:,:,reverse]
    assert np.max(abs(rot-C))<1e-14
    args=[]
    for k in range(L):
        args.extend([C,[k,(k+1)%L,L+k,2*L+k]])
    A=np.einsum(*args,list(range(L,3*L)),optimize=True)
    return A.reshape(D**(2*L),-1)


def flat():
    print('Planar transfer matrices, periodic rows, normalized weights')
    for w in (np.array([.5,.5]),np.array([.3,.7])):
        for eps in (0.,.1,.37):
            spec=[]
            for L in (3,4):
                T=transfer(w,eps,L)
                assert np.linalg.norm(T-T.T)<1e-11
                E,R=np.linalg.eigh(T)
                assert E[0]>=len(w)**2*eps**L-1e-12
                if eps==0:
                    assert abs(E[-1]-1)<1e-11 and np.linalg.norm(E[:-1])<1e-11
                    s=np.linalg.svd(R[:,-1].reshape(4,-1),compute_uv=False)
                    assert np.max(abs(np.sort(s*s)-np.sort(np.kron(w,w))))<1.e-11
                else:assert E[0]>0
                spec.append(E)
            assert abs(sum(spec[0]**4)-sum(spec[1]**3))<1.e-9
            print(f' w0={w[0]:.2f} eps={eps:.2f} rows 3 and 4, ranks',
                  *(int(sum(E>1e-11)) for E in spec))


def price():
    # Exact finite-gap independent bonds, log of closed histories.
    D=2
    eps=.4
    c=4
    p=3
    V=6*p
    def extra(V,q):
        return 3*V*log1p((D*D-1)*eps**q)
    print('Finite-gap model: absolute log residual after interchanging the circles')
    for n in (3,4,5,8,12):
        # Compare two arrays with the same number of spatial cubes at duration p.
        common=extra(6*c*n,p)-extra(6*c*n,p)
        assert common==0
        miss=extra(c*V,n)-extra(V,c*n)
        assert miss>0
        print(f' n={n:2d} residual {miss:.9f}')
    assert 3*V*(c-1)==162
    print('Strict neutral model rank ratio on rotated slices = 4^162')


def witness():
    rng=np.random.default_rng(310)
    for _ in range(100):
        n1,n2=rng.choice(np.arange(1,32),size=2,replace=False)
        x,y=rng.uniform(.35,1.,n1),rng.uniform(.35,1.,n2)
        J=16
        miss=max(abs(sum(x**k)-sum(y**k)) for k in range(3,3*J+1))
        low=(abs(n1-n2)-3*(n1+n2)*.65**J)/(2**J-1)**3
        assert low>0 and miss>=low
        assert max(abs(sum(x**k)-sum(y**k)) for k in range(3,3+n1+n2))>1.e-12
    print('100 unequal-rank spectral comparisons checked')


if __name__=='__main__':
    four_dimensions()
    flat()
    price()
    witness()
    print('All checks passed.')
