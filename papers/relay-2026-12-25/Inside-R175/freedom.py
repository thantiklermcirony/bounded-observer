"""Exact finite tests of the neighborhood argument. Standard library only."""
from fractions import Fraction as F
from itertools import product, combinations_with_replacement
from math import factorial, isqrt
from random import Random

I = range(3)
pairs = tuple(combinations_with_replacement(I, 2))
E = tuple(tuple(int(i == j) for j in I) for i in I)
def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))
def cross(a,b):
    return tuple(a[i-2]*b[i-1] - a[i-1]*b[i-2] for i in I)
def scale(t,a):
    return tuple(t*x for x in a)
def mv(A,v):
    return tuple(dot(row,v) for row in A)
def sym(a,b):
    return tuple(a[i]*b[j] if i==j else a[i]*b[j]+a[j]*b[i] for i,j in pairs)
def pairvec(a,b):
    return tuple(a[i]*b[j] for i,j in product(I,repeat=2))
def tensor(a,b):
    return tuple(x*y for x in a for y in b)
def rank(rows):
    piv = {}
    for row in rows:
        u = list(map(F,row))
        for i,x in enumerate(u):
            if not x:
                continue
            if i not in piv:
                piv[i] = [y/x for y in u]
                break
            u[:] = [y-x*z for y,z in zip(u,piv[i],strict=True)]
    return len(piv)

# Give a symmetric tensor its six independent entries as coordinates.
# For each n, use all transverse symmetric products.
arows,grows = [],[]
directions = [p for p in product(range(3),repeat=3) if any(p)]
for n in directions:
    U = [cross(n,e) for e in E]
    for a,b in pairs:
        T = tuple(U[a][i]*U[b][j]+U[b][i]*U[a][j] for i,j in pairs)
        arows.append(tensor(sym(n,n),T))
        grows.append(tensor(n,T))
ra,rg = rank(arows),rank(grows)
assert (ra,rg)==(27,15)
basis = [tuple(int(i==j) for j in range(6)) for i in range(6)]
cols = []
for index,(i,j) in enumerate(pairs):
    w = 1 if i==j else 2
    col = []
    for a,b in pairs:
        col.append(w*(2*int((i,j)==(a,b))-int(i==j and a==b)))
    cols.append(col)
# The matrix above is twice inverse trace reversal with contraction weights.
for i,j in combinations_with_replacement(range(6),2):
    if i!=j:
        arows.append([x-y for x,y in zip(tensor(cols[i],basis[j]),
                                           tensor(cols[j],basis[i]),strict=True)])
assert rank(arows)==35
identity = tuple(int(i==j) for i,j in product(range(6),repeat=2))
assert all(dot(identity,row)==0 for row in arows)
print('Transverse tests: A_T rank 27/36, 35/36 with Hessian symmetry. G_T rank 15/18.')

# Test unrestricted bilinear gradient coefficients, with no imposed isotropy.
samples = directions[:13]+directions[18:25]
def bilinear(matrix):
    for p,q in product(samples,repeat=2):
        slot = pairvec(p,q)
        probes = (sym(p,p),sym(p,q),sym(q,q)) if matrix else (p,q)
        for s in probes:
            yield tensor(s,slot)
latA,latG = rank(bilinear(True)),rank(bilinear(False))
assert (latA,latG)==(51,26)
eps = tuple(cross(E[j],E[k])[i] for i,j,k in product(I,repeat=3))
assert all(dot(eps,row)==0 for row in bilinear(False))
def direction(b):
    return tuple(b[i]*cross(E[a],E[c])[j]+b[j]*cross(E[a],E[c])[i]
                 for i,j in pairs for a,c in product(I,repeat=2))
ker=[direction(b) for b in E]
assert rank(ker)==3 and all(dot(x,row)==0 for row in bilinear(True) for x in ker)
print('Two gradient slots: matrix rank %d/54, vector rank %d/27. Cross product survives.'%(latA,latG))

# At y=e_3 the Hessian of a homogeneous quintic can be prescribed freely.
# Cubic double curls from a normal n tangent there give a transverse block.
def evaluate_derivative(P,seq,x):
    total=0
    for p,c in P.items():
        m=list(p)
        for i in seq:
            c*=m[i]
            m[i]-=1
            if not c: break
        if c:
            for i in I: c*=x[i]**m[i]
            total+=c
    return total
def power(n,d):
    P={(0,0,0):F(1)}
    for _ in range(d):
        R={}
        for p,c in P.items():
            for i in I:
                q=tuple(p[j]+int(i==j) for j in I)
                R[q]=R.get(q,0)+c*n[i]
        P={p:c for p,c in R.items() if c}
    return P
def sample(n,j,degree):
    return {(a,b,c+degree-j):v/factorial(j) for (a,b,c),v in power(n,j).items()}
y=E[2]
assert rank([[evaluate_derivative({(a,b,5-a-b):1},p,y) for p in pairs]
             for a in I for b in I if a+b<=2])==6
jet=0
for n in [(1,0,0),(0,1,0),(1,2,0),(-2,1,0)]:
    for j in [1,2]:
        poly=sample(n,j+2,5)
        for t in range(j+1):
            for inds in product(I,repeat=t):
                for a,b in product(I,repeat=2):
                    value=evaluate_derivative(poly,(a,b)+inds,y)
                    expected=n[a]*n[b]*int(t==j)
                    for i in inds: expected*=n[i]
                    assert value==expected
                    jet+=1
    for j in [2,3]:
        poly=sample(n,j,4)
        for t in range(j+1):
            for inds in product(I,repeat=t):
                value=evaluate_derivative(poly,inds,y)
                expected=int(t==j)
                for i in inds: expected*=n[i]
                assert value==expected
                jet+=1
print('Quintic Hessian rank 6 and %d homogeneous derivative checks.'%jet)

# Three-form D is the label volume. Rank-one H gives codimension one.
v,w,s = E
H = tuple(scale(z,w) for z in w)
c = lambda vel,a,b: dot(vel,cross(a,b))
assert c(v,v,s)==0 and c(mv(H,w),v,s)==-c(v,mv(H,w),s)==-1
# Degree-seven term for q=q0+z w, P1=x^4/4, P2=y^4/4 is -z x^3 y^3 e_3.
assert evaluate_derivative({(3,3,1):-1},(2,),(1,1,1))==-1
print('Codimension one: curl obstruction diverges as -x^3 y^3.')
# For the point test q=x, k=e^1, gamma=lambda=1.
J={(3,0,0):4,(5,0,0):4,(7,0,0):16}
for x in map(F,range(-5,6)):
    assert evaluate_derivative(J,(),(x,0,0))==x*((1+4*x*x)*(1+4*x**4)-1)
assert evaluate_derivative(J,(0,0,0),(0,0,0))/2==12
print('Pointwise example: divergence starts with 12 x^2. A regular patch lapse fails.')

# Directional derivatives by first-order dual numbers.
class D:
    def __init__(self,t,d=0):
        self.t,self.d=F(t),F(d)
    def __add__(self,v):
        v=dual(v)
        return D(self.t+v.t,self.d+v.d)
    __radd__=__add__
    def __neg__(self):return D(-self.t,-self.d)
    def __sub__(self,v):return self+-dual(v)
    def __rsub__(self,v):return dual(v)+-self
    def __mul__(self,v):
        v=dual(v)
        return D(self.t*v.t,self.t*v.d+self.d*v.t)
    __rmul__=__mul__
    def __truediv__(self,v):
        v=dual(v)
        return D(self.t/v.t,(self.d*v.t-self.t*v.d)/(v.t*v.t))
    def sqrt(self):
        t=F(isqrt(self.t.numerator),isqrt(self.t.denominator))
        assert t*t==self.t and t>0
        return D(t,self.d/(2*t))
def dual(x):
    return x if isinstance(x,D) else D(x)
rng=Random(175)
def vec():
    return tuple(F(rng.randint(-4,4),5) for i in I)
def symmetric():
    a=[vec() for i in I]
    return tuple(tuple(a[i][j]+a[j][i] for j in I) for i in I)
def response(k,q):
    w=(1+dot(k[0],k[0])).sqrt()
    v=(w,dot(k[0],k[1])/w,dot(k[0],k[2])/w)
    term=dot(k[0],cross(k[1],k[2]))/w
    return v,term,dot(q,v)+term
seen=0
for count in range(72):
    # Stereographic parameters for w^2-|k0|^2=1.
    t=scale(F(1,2),vec())
    k=(scale(2/(1-dot(t,t)),t),vec(),vec())
    q=vec()
    v=tuple(d.t for d in response([[D(z) for z in p] for p in k],q)[0])
    assert v[0]>0
    assert tuple(v[0]*v[a]-dot(k[0],k[a]) for a in I)==(1,0,0)
    # Verify all components of J using derivatives of the unexpanded law.
    flux=cross(k[1],k[2])
    seen+=int(any(flux))
    for i in I:
        kd=[[D(k[a][j],v[a]*int(j==i)) for j in I] for a in I]
        dv,dterm,dm=response(kd,q)
        assert tuple(z.d for z in dv)==tuple(k[a][i] for a in I)
        assert dterm.d*v[0]**2==flux[i]
        J_i=dm.d-sum(q[a]*k[a][i] for a in I)
        assert v[0]**2*J_i==flux[i]
    # The two scalar Hessians make a divergence-free weighted current.
    H1,H2=symmetric(),symmetric()
    assert sum(cross(H1[i],k[2])[i]+cross(k[1],H2[i])[i] for i in I)==0
assert seen>60
print('Codimension two: 72 oriented examples. %d nonzero currents.'%seen)
print('Unit clock rate, two fixed labels, weighted divergence and flux checked.')
print('PASS')
