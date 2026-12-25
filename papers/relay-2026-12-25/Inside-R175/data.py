"""R175. Exact tests of the symbol and free derivatives in Data.md."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement as cr, product

I = range(3)
pairs = tuple(cr(I, 2))
ij = tuple(product(I, repeat=2))
def mat(f, n=3):
    return tuple(tuple(f(i, j) for j in range(n)) for i in range(n))

def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))

def apply(a, x):
    return tuple(dot(row, x) for row in a)

def trace(a):
    return sum(a[i][i] for i in I)

def diag(a, b, c):
    return mat(lambda i, j: (a,b,c)[i] if i==j else 0)

def cofactor(d, l):
    # Polarization normalized by C(I,I)=I.
    t = trace(d)*trace(l) - sum(d[i][j]*l[i][j] for i,j in ij)
    return mat(lambda i,j: Q(dot(d[i],l[j]) + dot(l[i],d[j])
                              -trace(d)*l[i][j]-trace(l)*d[i][j]+(i==j)*t, 2))

def contracted(d, l, n):
    # Linearized Ricci from the Christoffel formula, then Einstein tensor.
    def dg(i, j, k):
        return Q(n[j]*l[i][k]+n[k]*l[i][j]-n[i]*l[j][k], 2)
    ric = mat(lambda i,j: sum(n[k]*dg(k,i,j)-n[j]*dg(k,i,k) for k in I))
    return sum(d[i][j]*ric[i][j] for i,j in ij) - trace(d)*trace(ric)/2

def rank(rows):
    pivots = {}
    for row in rows:
        row = list(map(Q,row))
        for i in range(len(row)):
            if not row[i]:
                continue
            if i not in pivots:
                pivots[i] = [x/row[i] for x in row]
                break
            row = [x-row[i]*y for x,y in zip(row,pivots[i],strict=True)]
    return len(pivots)

basis = [mat(lambda i,j: int(tuple(sorted((i,j)))==p)) for p in pairs]
directions = [tuple(int(i in p) for i in I) for p in pairs]
for d,l,n in product(basis,basis,directions):
    assert contracted(d,l,n)==dot(n,apply(cofactor(d,l),n))
assert cofactor(diag(-2,-2,-2),diag(-3,1,1)) == diag(-2,2,2)
print('Ricci and Einstein symbols: 216 basis checks. Scalar direction gives (-2, 2, 2).')

# An invertible derivative acts on all six components. Rank two still suffices.
counts=[0]*4
for a,b,c in product((-2,-1,0,1,2),repeat=3):
    d=diag(a,b,c)
    cols=[cofactor(d,l) for l in basis]
    r=sum(v!=0 for v in (a,b,c))
    assert rank([[p[i][j] for i,j in pairs] for p in cols])==(0,3,4,6)[r]
    counts[r]+=1
    if a and b and not c:
        # If a,b have opposite signs take either sign for the last entry.
        z=-b
        l=diag(0,Q(2*z,a),2)
        assert cofactor(d,l)==diag(b,a,z)
        assert min(a,b,z)<0<max(a,b,z)
assert counts==[1,12,48,64]
print('Map L to curvature symbol: ranks 0,3,4,6 for derivative ranks 0,1,2,3. 125 diagonal cases.')

# The first three variables here are the components of dw.
def weighted(p, a):
    def b(i,j):
        if i==j==0: return -2*p[0][a]/p[0][0]
        if i==0: return -p[a][j]/p[0][0]
        return int(j==0 and i==a)
    s=mat(lambda i,j: (-p[0][0] if i==j else 0) if 0 in (i,j) else p[i][j])
    return mat(lambda i,j: sum(s[i][k]*b(k,j) for k in I))

cases=0
for e,f,g in product((-3,0,2),repeat=3):
    p=((-Q(5,2),Q(e),Q(f)),(Q(e),Q(3),Q(g)),(Q(f),Q(g),Q(1+g*g,3)))
    assert p[0][0]<0 and p[1][1]>0 and p[1][1]*p[2][2]-p[1][2]**2==1
    for a in (1,2):
        sb=weighted(p,a)
        assert all(sb[i][j]==sb[j][i] for i,j in ij)
        cases+=1
print('Weighted principal matrices symmetric in',cases,'transverse tests.')

# Free u derivatives. Compare pure directional variations with the whole kernel.
def cross(x,y):
    return tuple(x[i-2]*y[i-1]-x[i-1]*y[i-2] for i in I)

def waves():
    for n in product(range(-2,3),repeat=3):
        if not any(n): continue
        for a,b in pairs:
            x=cross(n,tuple(int(i==a) for i in I))
            y=cross(n,tuple(int(i==b) for i in I))
            u=mat(lambda i,j: x[i]*y[j]+y[i]*x[j])
            assert apply(u,n)==(0,0,0)
            yield n,u

def div_matrix(order):
    dirs = tuple(cr(I,order))
    for alpha in cr(I,order-1):
        for j in I:
            row=[0]*(6*len(dirs))
            for i in I:
                d=dirs.index(tuple(sorted((*alpha,i))))
                row[6*d+pairs.index(tuple(sorted((i,j))))]=1
            yield row

for order in (1,2):
    dirs=tuple(cr(I,order))
    def rows():
        for n,u in waves():
            yield [n[d[0]]*(n[d[-1]] if order==2 else 1)*u[i][j]
                   for d in dirs for i,j in pairs]
    r=rank(div_matrix(order))
    k=rank(rows())
    assert (r,k)==((3,15) if order==1 else (9,27))
    print('Order',order,'divergence rank',r,'directional variations span all',k,'free slots.')

# Smooth, nonflat 2-jets at a point in normal coordinates.
# Coordinate slots in both derivative and tensor indices are symmetric.
def slot(i,j):
    return (min(i,j),max(i,j))

def check_jet(seed):
    def x(*args):
        s=seed
        for j in args:
            s=(s*29 + j*31+j*j+13)%131
        return Q(s-65,19)
    def tensor(index):
        return { (ab,kl): x(index,*ab,*kl) for ab,kl in product(pairs,repeat=2) }
    h2=tensor(3)
    u=mat(lambda i,j:x(4,*slot(i,j)))
    du={(i,ab):x(1,i,*ab) for i in I for ab in pairs}
    ddu=tensor(6)
    phi,q=x(7),x(8)
    dq=tuple(x(9,i) for i in I)
    k=tuple(x(10,i) for i in I)
    hess=mat(lambda i,j:x(11,*slot(i,j)))
    def h(a,b,i,j):
        return h2[slot(a,b),slot(i,j)]
    def curvature():
        return sum(h(i,j,i,j)-h(i,i,j,j) for i,j in ij)
    cost=q*q+phi*phi+dot(k,k)-sum(u[i][j]**2 for i,j in ij)
    h2[(1,1),(0,0)]+=curvature()+cost
    assert curvature()+cost==0
    # Derivative in direction l of Gamma^a_bc
    def dg(l,a,b,c):
        return (h(a,c,l,b)+h(a,b,l,c)-h(b,c,l,a))/2
    def extra(l,j):
        return sum(dg(l,i,i,b)*u[b][j]+dg(l,j,i,b)*u[i][b] for i,b in ij)
    def div(j):
        return sum(du[i,slot(i,j)] for i in I)
    def diff(l,j):
        return sum(ddu[slot(i,j),slot(l,i)] for i in I)+extra(l,j)
    def target(l,j):
        return (dq[l]*k[j]+q*hess[l][j])/2
    for j in I:
        du[j,(j,j)]+=q*k[j]/2-div(j)
    for l,j in ij:
        ddu[(j,j),slot(l,j)]+=target(l,j)-diff(l,j)
    assert all(div(j)==q*k[j]/2 for j in I)
    assert all(diff(l,j)==target(l,j) for l,j in ij)
    # Reconstruct the momentum components from three free functions and
    # the derivatives on x^1=0 of the three evolving components.
    first=du.copy()
    second=ddu.copy()
    for j in I:
        del first[0,(0,j)]
        for l in I:
            del second[(0,j),(0,l)]
    for i in (1,2):
        del first[0,(i,i)]
        for l in I:
            del second[(i,i),(0,l)]
    def recover(d,get,rhs):
        for j in I:
            d[j]=rhs(j)-sum(get(i,slot(i,j)) for i in (1,2))
    got={}
    recover(got,lambda i,p:first[i,p],lambda j:q*k[j]/2)
    for j in I:
        first[0,(0,j)]=got[j]
    for i in (1,2):
        first[0,(i,i)]=got[0]+(du[0,(i,i)]-du[0,(0,0)])
    assert first==du
    for l in (1,2,0):
        got={}
        recover(got,lambda i,p:second[p,slot(l,i)],lambda j:target(l,j)-extra(l,j))
        for j in I:
            second[(0,j),(0,l)]=got[j]
        for i in (1,2):
            second[(i,i),(0,l)]=got[0]+(ddu[(i,i),(0,l)]-ddu[(0,0),(0,l)])
    assert second==ddu
    return any(extra(l,j) for l,j in ij)

assert all(check_jet(i) for i in range(64))
print('64 curved metric jets: scalar, divergence and differentiated divergence constraints met.')
print('The normal derivative reconstruction recovers every chosen slot. Connection terms matter in all 64.')
print('PASS')
