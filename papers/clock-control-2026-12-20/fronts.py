"""Reversible stream interfaces. Standard library, integers throughout.

The symmetry reduction to one coordinate is exact on the specified profiles.
A second implementation evolves whole 3D tori for spot checks.
"""
from itertools import product, combinations, combinations_with_replacement
from math import gcd
from functools import reduce

I=range(4)
SP=range(1,4)
PAIR=tuple(combinations_with_replacement(I,2))
N=((-1,1,0,0),(0,0,1,0),(0,1,0,0),(0,0,0,1))
M=((-1,0,1,0),(0,0,1,0),(0,1,0,0),(0,0,0,1))
CYCLE=((0,1),(1,2),(2,3),(0,3))
FACES=tuple((i,) for i in I)+CYCLE
VEL=((0,0,0),)+tuple(tuple(int(j==i) for j in SP) for i in SP)+tuple(
    tuple(int(k==i)+int(k==j) for k in SP)
    for i,j in combinations_with_replacement(SP,2))
# For each register, which step receives it (0 stays).
DIR=tuple(d for u in VEL for d in
          [i for i in SP for _ in range(u[i-1])] + [0]*(4-sum(u)))
Q=tuple((4,*u) for u in VEL for _ in I)  # four times each lane charge
def tab(f):
    return tuple(tuple(f(i,j) for j in I) for i in I)
def cell(i,j):
    return tab(lambda a,b: int((a,b) in [(i,j),(j,i)]))
def congruence(a,x):
    return tab(lambda i,j: sum(a[i][k]*x[k][l]*a[j][l] for k,l in product(I,I)))
def plus(x,y):
    return tab(lambda i,j:x[i][j]+y[i][j])
def times(c,x):
    return tab(lambda i,j:c*x[i][j])
ZERO=tab(lambda i,j:0)
EYE=tab(lambda i,j:int(i==j))
TESTS=(ZERO,)+tuple(cell(*p) for p in PAIR)+(EYE,)
def normal(J):
    v=tuple(sum(N[i][k] for i in J) for k in I)
    assert v[0] in (0,-1) and all(v[i] in (0,1) for i in SP) and sum(v[1:])>0
    return v
def row(x,J):
    return tuple(sum(x[i][j] for i in J) for j in I)
def labels(X,base=512):
    y=congruence(M,X)
    def weight(u):
        non=[i for i in SP if u[i-1]]
        if not non: return y[0][0]-6*sum(y[0][i] for i in SP)+8*sum(y[i][i] for i in SP)+16*sum(y[i][j] for i,j in combinations(SP,2))
        if len(non)==2:return 16*y[non[0]][non[1]]
        i=non[0]
        if max(u)==2:return 8*y[i][i]-2*y[0][i]
        return 8*y[0][i]-16*sum(y[i][j] for j in SP)
    return tuple(base+weight(u) for u in VEL for _ in I)
def flux(a):
    # Rows are 4 times total charge and 4 times the charges moving along each axis.
    return tab(lambda i,j:sum(x*q[j] for x,q,d in zip(a,Q,DIR) if not i or i==d))
def charge(a):
    return tuple(sum(x*q[j] for x,q in zip(a,Q)) for j in I)
def rank(rows):
    # Rational rank by integer gcd reduction. Input entries are 0, 1 or -1.
    basis={}
    for items in rows:
        r=dict(items)
        while r:
            k=min(r)
            if k not in basis:
                basis[k]=r
                break
            b=basis[k]
            v={i:b[k]*r.get(i,0)-r[k]*b.get(i,0) for i in b.keys()|r.keys()}
            d=reduce(gcd,v.values(),0)
            r={i:y//d for i,y in v.items() if y}
    return len(basis)
def equations(experiments):
    for J,a,b in experiments:
        for j in I:
            row={}
            for i in J:
                for ix,s in ((a,1),(b,-1)):
                    col=(ix, min(i,j),max(i,j))
                    row[col]=row.get(col,0)+s
            yield row
def commands(J,phases):
    # A tag travels with the interface. It selects a transposition of whole
    # lane patterns of equal charge. The four tag tracks are shifted later.
    n=normal(J)
    tau=-n[0]
    k=next(i for i in SP if n[i]) if tau else 0
    L=len(phases)
    flags=[]
    for r,a in enumerate(phases):
        b=phases[(r+1)%L]
        mix=tuple(b[i] if d and n[d] else a[i] for i,d in enumerate(DIR))
        target=(a,b)[tau]
        assert charge(mix)==charge(target)
        flags.append(tuple((mix,target) if i==k and mix!=target else None for i in I))
    return tuple(flags)
def gate(state,tags,reverse=False):
    for tag in (tags[::-1] if reverse else tags):
        if tag:
            a,b=tag
            if state==a:state=b
            elif state==b:state=a
    return state
def run_ring(J,a,b,width):
    n=normal(J)
    tau=-n[0]
    L=2*width
    cells=(a,)*width+(b,)*width
    tags=commands(J,cells)
    active=set()
    for f in tags:
        active.update(tag for tag in f if tag)
    # Each tick is a rotation of the profile. Checking all positions verifies
    # the entire orbit because the fixed update commutes with translations.
    move=[int(d!=0 and n[d]!=0) for d in DIR]
    out=[]
    shifted=[]
    for r in range(L):
        p=tuple(cells[(r+dx)%L][l] for l,dx in enumerate(move))
        y=gate(p,tags[r])
        assert y==cells[(r+tau)%L]
        out.append(y)
        t=tuple(tags[(r+(n[d] if d else 0))%L][d] for d in I)
        assert t==tags[(r+tau)%L]
        shifted.append(t)
    raw=[]
    for r in range(L):
        f=tuple(shifted[(r-(n[d] if d else 0))%L][d] for d in I)
        raw.append(gate(out[r],f,True))
    assert tuple(tuple(raw[(r-dx)%L][l] for l,dx in enumerate(move)) for r in range(L))==cells
    return active
def run_cube(J,a,b,width):
    # Full three-dimensional coordinates, no reduction in the update.
    L=2*width
    n=normal(J)
    line=(a,)*width+(b,)*width
    flags=commands(J,line)
    xyz=list(product(range(L),repeat=3))
    def at(p,t):
        r=(sum(x*y for x,y in zip(p,n[1:]))-t*n[0])%L
        return line[r],flags[r]
    def src(p,d,s=1):
        return tuple((x+s*int(k==d))%L for k,x in enumerate(p,1))
    lookup={(p,d,s):src(p,d,s) for p in xyz for d in I for s in (1,-1)}
    def trans(z,dirs,s):
        return {p:tuple(z[lookup[p,d,s]][l] for l,d in enumerate(dirs)) for p in xyz}
    def step(z,f):
        v=trans(z,DIR,1)
        return {p:gate(v[p],f[p]) for p in xyz},trans(f,I,1)
    def undo(z,f):
        u=trans(f,I,-1)
        return trans({p:gate(z[p],u[p],True) for p in xyz},DIR,-1),u
    z={p:at(p,0)[0] for p in xyz}
    f={p:at(p,0)[1] for p in xyz}
    for t in range(1,L+1):
        new,g=step(z,f)
        assert all((new[p],g[p])==at(p,t) for p in xyz)
        assert undo(new,g)==(z,f)
        z,f=new,g

def run():
    assert tab(lambda a,b:sum(N[a][k]*M[k][b] for k in I))==EYE
    cells=list(map(labels,TESTS))
    assert len(set(cells))==len(TESTS)==12
    for x,a in zip(TESTS,cells):
        assert min(a)>0 and max(a)<1024
        f=flux(a)
        assert f==tab(lambda i,j:f[j][i])
        assert congruence(N,plus(f,times(-1,flux(cells[0]))))==times(16,x)
    exps=[(J,a,b) for J in FACES for a,b in combinations(range(len(TESTS)),2)
          if row(TESTS[a],J)==row(TESTS[b],J)]
    # Test that row matches are exactly the charge-compatible interfaces.
    for J in FACES:
        n=normal(J)
        for a,b in combinations(range(len(TESTS)),2):
            v=plus(flux(cells[a]),times(-1,flux(cells[b])))
            assert (all(sum(n[i]*v[i][j] for i in I)==0 for j in I))==((J,a,b) in exps)
    tags=set()
    for J,a,b in exps:
        tags.update(run_ring(J,cells[a],cells[b],13))
    for J,a,b in exps:
        run_cube(J,cells[a],cells[b],3)
    r=rank(equations(exps))
    assert r==109 and len(exps)==124 and len(tags)==68
    assert all(rank(equations([e for e in exps if e[0]!=J]))==107 for J in FACES)
    assert rank(equations([e for e in exps if normal(e[0])[0]==0]))==90
    print('Test states',len(cells),'lane counts',min(map(min,cells)),max(map(max,cells)))
    print('Orientations',len(FACES),'compatible pairs',len(exps),'ordered tag commands',len(tags))
    print('Reversed all reduced profiles at width 13 and 124 full 6x6x6 tori over six ticks.')
    print('Independent scalar constraints',r,'of',len(cells)*10,'unknowns. Free dimension',120-r)
    print('Ranks after omitting one orientation',[(J,rank(equations([e for e in exps if e[0]!=J]))) for J in FACES])
    print('Rank if only stationary faces are kept',
          rank(equations([e for e in exps if normal(e[0])[0]==0])))
    return exps
if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions.')
    run()
