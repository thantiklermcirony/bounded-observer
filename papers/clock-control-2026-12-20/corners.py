"""Single-scale zero-face tests for compact balanced tables.

Sparse maps store unsigned T = diag(-1,1,1,1) S diag(-1,1,1,1)
in increments (one unit = 16 in the integer flux used by fronts.py).
A scalar component has key (site, row, column), all signed integers.
Run from this directory with Python 3.10+, assertions enabled.
"""
from itertools import combinations, product
from collections import defaultdict
import fronts as f
from functools import lru_cache
from FaceGeometry import geometry, s

I=range(4)
pairs=list(combinations(I,2))
O=(0,)*4
R=1
Q=12*(R+2)

def add(x,i,c=1):
    return x[:i]+(x[i]+c,)+x[i+1:]
def clean(a):
    return {k:v for k,v in a.items() if v}
def combine(*xs):
    r=defaultdict(int)
    for x in xs:
        for k,v in x.items():
            r[k]+=v
    return clean(r)
def scale(b,x):
    return clean({k:b*v for k,v in x.items()})
def move(x,h):
    return {(tuple(a+b for a,b in zip(z,h)),i,j):v for (z,i,j),v in x.items()}

def check(x,sym=True):
    d=defaultdict(int)
    for (z,i,j),v in x.items():
        assert v and (not sym or x.get((z,j,i))==v)
        d[add(z,i,-1),j]+=v
        d[z,j]-=v
    assert not clean(d)

def faces(x,offset=O,q=Q):
    r=defaultdict(int)
    for (z,i,j),v in x.items():
        if (z[i]-offset[i])%q==0:
            r[tuple((z[k]-offset[k])//q for k in I),i,j]+=v
    return clean(r)

def curl(i,j):
    return ((i,j,1),(j,i,-1))
def twice(i,j,k,l,z):
    # u_ij u_kl^T acting on the scalar impulse at z.
    a=defaultdict(int)
    for b,m,c in curl(i,j):
        for e,n,d in curl(k,l):
            for s,t in product((0,1),repeat=2):
                a[add(add(z,m,-s),n,-t),b,e]+=(-1)**(s+t)*c*d
    return clean(a)

def square(i,j,z,k):
    return {(add(z,j,-1),i,k):1,(z,i,k):-1,(add(z,i,-1),j,k):-1,(z,j,k):1}

def lift(i,j,z,k,slot=2):
    # anchor z is in coarse coordinates. Free directions sit inside the cell.
    p=tuple(Q*z[a]+(0 if a in (i,j) else slot*(Q//4)) for a in I)
    p=add(p,j if k==i else i)
    if k in (i,j):
        u=scale(1 if k==i else -1,twice(i,j,i,j,p))
    else:
        u=scale(-1,combine(twice(i,j,i,k,p),twice(i,k,i,j,p)))
    check(u)
    assert faces(u)==square(i,j,z,k),(i,j,z,k,faces(u),square(i,j,z,k))
    return u


def positions(x):return {p for p,i,j in x}
def separated(components):
    spans=[]
    for u in components:
        pts=positions(u)
        if pts:
            spans.append([(min(xs),max(xs)) for xs in zip(*pts)])
    for a,b in combinations(spans,2):
        assert any(c-h>2*R or l-d>2*R for (l,h),(c,d) in zip(a,b))

def circulation_basis():
    # Boundary loops on the 4-cube centred at an intersection of cuts.
    basis={}
    for i,j in pairs:
        for sides in product((-1,0),repeat=2):
            z=[0]*4
            for d,v in zip([a for a in I if a not in (i,j)],sides): z[d]=v
            z=tuple(z)
            p=(i,j,z)
            row=square(*p,0)
            coeff={p:1}
            while row:
                e=min(row)
                if e not in basis:break
                r,c=basis[e]
                factor=row[e]
                row=combine(row,scale(-factor,r))
                coeff=combine(coeff,scale(-factor,c))
            if row:
                e=min(row)
                a=row[e]
                assert abs(a)==1
                basis[e]=(scale(a,row),scale(a,coeff))
    assert len(basis)==17
    return basis

def decompose(y,basis):
    check(y,False)
    terms={}
    for k in I:
        row={(z,r,0):v for (z,r,j),v in y.items() if j==k}
        coeff={}
        while row:
            e=min(row)
            r,c=basis[e]
            factor=row[e]
            row=combine(row,scale(-factor,r))
            coeff=combine(coeff,scale(factor,c))
        for p,a in coeff.items():
            terms.setdefault(p,[0]*4)[k]=a
    assert y==combine(*(scale(a,square(*p,k)) for p,v in terms.items()
                        for k,a in enumerate(v) if a))
    return terms

@lru_cache(maxsize=None)
def kernel(i,j):
    # The full response to a unit symmetric step at zero, computed
    # with the original gap, loop and signed contractions.
    def h(x,a,b):
        return int(x==O and (a,b) in ((i,j),(j,i)))
    G=geometry(h)[2]
    halo={O}
    for _ in range(2):
        halo|={add(z,k,-1) for z in halo for k in I}
    x=clean({(z,a,b):s[a]*s[b]*G(z,a,b) for z in halo for a in I for b in I})
    check(x)
    return x

def step(i,j,p,c=1):
    return move(scale(c,kernel(i,j)),p)

def glift(i,j,z,k,slot=2):
    p=tuple(Q*z[a]+(0 if a in (i,j) else slot*(Q//4)) for a in I)
    if k in (i,j):
        r=next(a for a in I if a not in (i,j))
        u=step(r,r,add(p,j if k==i else i),s[i]*s[j]*s[r]*(1 if k==i else -1))
    else:
        u=step(i,k,add(p,j),-s[i]*s[j]*s[k])
    assert faces(u)==square(i,j,z,k)
    return u

def gcenter(i,j):
    if i!=j:
        r=next(a for a in I if a not in (i,j))
        return step(r,r,add(add(O,i),j),-s[i]*s[j]*s[r])
    def diagonal(a,b):
        r,t=[k for k in I if k not in (a,b)]
        return step(r,r,add(O,t,2),s[r]*s[t])
    a,b=[k for k in I if k!=i][:2]
    return scale(s[i],combine(diagonal(i,a),diagonal(i,b),scale(-1,diagonal(a,b))))

def obstruction():
    a=twice(0,2,0,2,O)
    def contrast(x):
        return sum(v*(-1)**((z[0]+z[1])%2)*((i==j==2)-(i==j==3))
                   for (z,i,j),v in x.items())
    assert contrast(a)==4
    assert all(contrast(kernel(i,j))==0 for i,j in f.PAIR)
    print("Alternating transverse contrast: bare packet 4, 10 compact step generators 0.")

def packet(p,v,slot,build):
    return combine(*(scale(a,build(*p,k,slot)) for k,a in enumerate(v) if a))
def cube(i,j,k,t,build):
    # Six faces of an oriented cube. Their coarse boundaries cancel.
    out=[]
    for u,v,w,sgn in ((j,k,i,1),(i,k,j,-1),(i,j,k,1)):
        out+=[scale(sgn,build(u,v,add(O,w,-1),t)),scale(-sgn,build(u,v,O,t))]
    separated(out)
    z=combine(*out)
    check(z)
    assert faces(z)=={}
    return z

def cancel(x,offset,basis,build):
    terms=decompose(faces(x,offset),basis)
    c=[move(packet(p,v,2,build),offset) for p,v in terms.items()]
    separated([x]+c)
    y=combine(x,scale(-1,combine(*c)))
    check(y)
    assert not faces(y,offset)
    return y,len(c)


def scan(x,basis,build):
    # Recover each scalar at the origin by eight differences of face sums.
    hit=defaultdict(int)
    cases=[]
    counts=[]
    for h in product((0,1),repeat=4):
        if h==(1,1,1,1): continue
        y=faces(x,h)
        for (z,i,j),v in y.items():
            if z==O and h[i]==0:
                hit[i,j]+=(-1)**sum(h)*v
        a,c=cancel(x,h,basis,build)
        cases.append(a)
        counts.append(c)
    assert clean(hit)=={(i,j):v for (z,i,j),v in x.items() if z==O}
    return cases,counts

def stream(histories):
    # Exact sparse updates. Each site's transposition is selected by
    # a prepared command. Blank sites cost no change in the stress table.
    s=(-1,1,1,1)
    base=4096
    ref=f.labels(f.ZERO,base=base)
    memo={}
    count=0
    smallest=largest=base
    for x in histories:
        check(x)
        zstates={}
        for z in positions(x):
            y=f.tab(lambda i,j:s[i]*s[j]*x.get((z,i,j),0))
            if y not in memo:
                a=f.labels(f.congruence(f.N,y),base=base)
                assert min(a)>0 and max(a)<2*base
                assert f.flux(a)==f.plus(f.flux(ref),f.times(16,y))
                smallest=min(smallest,min(a))
                largest=max(largest,max(a))
                memo[y]=a
            zstates[z]=memo[y]
        # Gates indexed by their OUTPUT events. Include all sites that
        # differ either after streaming, before reversal or in the target.
        gates=set(zstates)
        for z in zstates:
            for i in I:
                gates.add(add(add(z,0),i,-1) if i else add(z,0))
        mixed={}
        for z in gates:
            old=add(z,0,-1)
            arrivals=[zstates.get(old if not i else add(old,i),ref) for i in I]
            a=tuple(arrivals[i][l] for l,i in enumerate(f.DIR))
            b=zstates.get(z,ref)
            assert f.charge(a)==f.charge(b)
            tags=((a,b),) if a!=b else ()
            assert f.gate(a,tags)==b
            mixed[z]=f.gate(b,tags,True)
            assert mixed[z]==a
            count+=int(a!=b)
        # Undo the lane permutation as well, including vacuum sites.
        inputs={add(add(z,0,-1),i) if i else add(z,0,-1) for z in gates for i in I}
        for z in inputs:
            dest=[mixed.get(add(add(z,0),i,-1) if i else add(z,0),ref) for i in I]
            assert tuple(dest[i][l] for l,i in enumerate(f.DIR))==zstates.get(z,ref)
    print("Prepared histories",len(histories),"lane range",smallest,largest,
          "nontrivial controlled swaps reversed",count)


def run(build):
    print("Compact geometric steps" if build==glift else "Bare conserved packets")
    basis=circulation_basis()
    print("Side",Q,"4-cube: 16 cells, 32 shared faces, 24 squares, independent cycles",len(basis))
    tests=[]
    for i,j in pairs:
        for k in I:
            u=build(i,j,O,k)
            tests.append(u)
            for (z,r,c),a in faces(u).items():
                assert c==k and a in (-1,1)
        p=i,j,O
        v,w=(1,-1,0,2),(0,1,1,-1)
        vs=v,w,tuple(-a-b for a,b in zip(v,w))
        pieces=[packet(p,x,i,build) for i,x in enumerate(vs,1)]
        separated(pieces)
        x=combine(*pieces)
        assert not faces(x)
        tests.append(x)
    for ijk in combinations(I,3):
        for k in I:
            tests.append(cube(*ijk,k,build))
    print("24 column lifts, 6 three-packet cancellations and 16 cube relations.")
    centers=[]
    for i,j in f.PAIR:
        if build==glift:
            target=gcenter(i,j)
        elif i==j:
            k=(i+1)%4
            target=twice(i,k,i,k,add(O,k,2))
        else:
            target=scale(-1,twice(i,j,i,j,add(add(O,i),j)))
        assert f.tab(lambda a,b:target.get((O,a,b),0))==f.times(2 if i==j and build==glift else 1,f.cell(i,j))
        centers.append(target)
    probe=combine(*[scale(1+(a%2),x) for a,x in enumerate(centers)])
    counts=[]
    for x in centers+[probe]:
        check(x)
        cases,sizes=scan(x,basis,build)
        tests.extend(cases)
        counts+=sizes
    print("10 central basis tables and 1 mixed target, 15 origins each.")
    if build==glift: print("Diagonal inputs doubled to use integer steps.")
    print("Zero-register completions",len(counts),"largest number of correcting packets",max(counts))
    invisible=twice(0,1,0,1,(-1,1,0,0))
    if build==glift:
        invisible=move(glift(0,1,O,0),(-1,0,0,0))
    lagged=move(invisible,(1,0,0,0))
    check(invisible)
    assert not faces(invisible) and faces(lagged)==square(0,1,O,0)
    tests.extend([invisible,lagged])
    print("Delay witness: occupied events",len(positions(invisible)),"face entries now and delayed",
          len(faces(invisible)),len(faces(lagged)))
    print("Delayed register",sorted(faces(lagged).items()))
    stream(tests)

if __name__=="__main__":
    if not __debug__:raise SystemExit("Enable assertions.")
    obstruction()
    run(lift)
    run(glift)
