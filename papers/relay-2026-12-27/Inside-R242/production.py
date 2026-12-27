"""Four rods/signal zero modes. Feynman graphs vs reduced formulae.
Pure Python 3. No integrals require network or external files.
"""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from functools import lru_cache
from math import pi, sqrt, prod

T, H = F(3, 2), F(5, 2)
species = range(4)
two = range(2)
def iso(eta, eps=0):
    alt = ((0,1),(-1,0))
    return tuple(tuple(eta*(i==j) + eps*alt[i//2][j//2]*alt[i%2][j%2]
        for j in species) for i in species)

# Coefficients of the covariant quartic action L4 in paired gradient slots.
# Labels 0,1 material and 2,3 signal. C, M and J are longitudinal.
@lru_cache(None)
def slots(hessian,fields):
    out = {}
    for ordered in permutations(species):
        i,j,k,l = (fields[m] for m in ordered)
        coeff = F(0)
        if all(s < 2 for s in fields) or all(s >= 2 for s in fields):
            c = T/H**2 if i<2 else 1/T
            coeff += c*(2*(i==l and j==k) - (i==j and k==l))/8
        if i==j and k==l and i<2<=k:
            coeff -= 1/(4*H)
        if i<2<=j and k<2<=l:
            coeff += hessian[2*i+j-2][2*k+l-2]/(2*H)
        if coeff:
            key = tuple(sorted([tuple(sorted(ordered[:2])),tuple(sorted(ordered[2:]))]))
            out[key] = out.get(key,0)+coeff
    return tuple((a,b,c,d,e) for ((a,b),(c,d)),e in out.items() if e)

def dot(p,q):
    return 2*(p[0]*q[1]+p[1]*q[0])
def vertex(hessian,legs):
    labels,p = zip(*legs)
    return sum(e*dot(p[a],p[b])*dot(p[c],p[d]) for a,b,c,d,e in slots(hessian,labels))
def exchange(hessian,legs,mass2=0):
    value = 0
    collinear = 0
    for pair in combinations(range(1,6),2):
        left = [legs[i] for i in (0,)+pair]
        right = [legs[i] for i in range(1,6) if i not in pair]
        q = tuple(sum(p[a] for _,p in left) for a in two)
        den = dot(q,q)-mass2
        num = sum(vertex(hessian,left+[(i,(-q[0],-q[1]))])*
            vertex(hessian,right+[(i,q)]) for i in species)
        if den==0:
            assert not mass2 and num==0
        else:
            term = -num/den
            value += term
            if abs(den)<.01:
                collinear += abs(term)
    return value,collinear

def legs31(i,j,a,b,x,y,k=F(1),p=F(1),mass2=0):
    # Incoming R j, L 0. Outgoing R i, a+2, b+2 and L 1.
    z = 1-x-y
    assert min(x,y,z)>0
    if mass2:
        m = mass2/4
        A = k+m/p
        B = p+m/k*(1/x+1/y+1/z)
        t = (1+sqrt(1-4*m/(A*B)))/2
        u = (A*t,B*(1-t))
        v = (A*(1-t),B*t)
    else:
        m = 0
        u,v=(k,0),(0,p)
    legs=[(j,u),(0,v),(i,(-z*k,-m/(z*k))),(a+2,(-x*k,-m/(x*k))),
          (b+2,(-y*k,-m/(y*k))),(1,(-m/p,-p))]
    assert all(abs(sum(q[d] for _,q in legs))<1e-11 for d in two)
    assert all(abs(dot(q,q)-mass2)<1e-11 for _,q in legs)
    return legs

def w(hessian,i,a,j,b):
    return hessian[2*i+b][2*j+a]-int(i==j and a==b)
def omega(hessian,i,a,j,b):
    return sum(w(hessian,i,a,0,c)*w(hessian,j,b,1,c)
              -w(hessian,i,a,1,c)*w(hessian,j,b,0,c) for c in two)

def predicted(h,i,j,a,b,x,y,k=F(1),p=F(1)):
    return -(4*k*p)**3*x*y*(1-x-y)/(16*H*H)*(
        omega(h,i,a,j,b)/(1-y)+omega(h,i,b,j,a)/(1-x))

tests = [iso(x) for x in [F(0),F(1,3),F(2,3),F(1)]]
tests += [iso(F(2,3), F(1,4)),tuple(tuple(F(x,30) for x in row) for row in
    [[10,2,-1,1],[2,14,1,2],[-1,1,17,4],[1,2,4,18]])]
points = [(F(1,7),F(2,7)),(F(2,9),F(5,9)),(F(1,3),F(1,3))]
count=0
for hess in tests:
    for (x,y),(i,j,a,b) in product(points,product(two,repeat=4)):
        args=(i,j,a,b,x,y,F(5,4),F(2,3))
        v,_=exchange(hess,legs31(*args))
        guess=predicted(hess,*args)
        assert v==guess,(args,v,guess)
        count+=1
print(count,"exact RRR/L six-leg graph comparisons.")
for eta,eps in [(F(1,2),F(1,8)),(F(3,4),F(-3,5)),(F(1),F(0))]:
    h=iso(eta,eps)
    for i,a,j,b in product(two,repeat=4):
        assert omega(h,i,a,j,b)==((eta-1)**2+eps*eps)*(int(i==0 and j==1)-int(j==0 and i==1))*int(a==b)+2*(eta-1)*eps*int(i==j)*(b-a)
print("Isotropic and hidden determinant couplings verified.")

# Every term in the determinant action through order six.
# For a three-cycle of two internal directions its correlation product
# is 1 on one species group or eta if it crosses both groups.
@lru_cache(None)
def contact_terms(labels,eta):
    out={}
    for p in permutations(range(6)):
        i,j,l,m,n,o=(labels[u] for u in p)
        c=F(0)
        if j==l and m==n and o==i:
            c+=(F(1) if (i<2)==(j<2)==(m<2) else eta)/6
        if i==j and m==n and o==l:
            c-=(F(1) if (l<2)==(m<2) else eta)/8
        if i==j and l==m and n==o:
            c+=F(1,48)
        if c:
            rho=lambda i:1/H if i<2 else 1/T
            key=tuple(sorted(tuple(sorted(p[u:u+2])) for u in (0,2,4)))
            out[key]=out.get(key,0)-c*T*rho(i)*rho(l)*rho(n)
    return out
def contact(legs,eta):
    labels,p=zip(*legs)
    return sum(v*prod(dot(p[i],p[j]) for i,j in entries)
        for entries,v in contact_terms(labels,eta).items())

count=0
for eta in [F(0),F(2,5),F(3,4),F(1)]:
    h=iso(eta)
    for x,y in points:
        # Incoming rod R and signal L to two signals R and a rod + signal L
        legs=[(0,(1,0)),(2,(0,1)),(2,(-x,0)),(3,(x-1,0)),
              (0,(0,-y)),(3,(0,y-1))]
        value,_=exchange(h,legs)
        direct=contact(legs,eta)
        expected=8*(1-eta)**2/H**2*x*y*(1-x)*(1-y)
        assert direct==0 and value+direct==expected,(direct,value,expected)
        count+=1
print(count,"exact RR/LL graph and contact comparisons.")
print("Common-mass on-shell test. Errors are absolute.")
for eta in [F(1,7),F(3,5),F(6,7)]:
    args=(0,1,0,0,F(1,7),F(2,7))
    pred=float(predicted(iso(eta),*args))
    assert contact(legs31(*args),eta)==0
    prev=1e6
    for mass2 in [1.e-4,1.e-6,1.e-8]:
        legs=legs31(*args,mass2=mass2)
        v,col=exchange(iso(eta),legs,mass2)
        direct=contact(legs,eta)
        err=abs(v+direct-pred)
        assert err<prev/40 and col<100*mass2 and abs(direct)<100*mass2
        print("eta %s, m^2 %.0e, error %.3g, collinear %.3g"%(eta,mass2,err,col))
        prev=err
    assert err<5.e-7

# Interchange the material and signal species. A measured cancellation has
# to coincide with equality of transverse signal and material shear speeds.
n=0
for eta in [F(0),F(1,3),T/H,F(4,5),F(1)]:
    for (x,y),(a,b,c) in product(points,[(0,1,2),(1,0,3),(2,3,0),(3,2,1)]):
        d=T/H if a<2 else H/T
        z=1-x-y
        legs=[(c,(1,0)),(b,(0,1)),(a,(-x,0)),(a,(-y,0)),
              (b,(-z,0)),(c,(0,-1))]
        val,_=exchange(iso(eta),legs)
        assert contact(legs,eta)==0
        assert val==8*(1-eta)*(d-eta)*x*y*z/(H**2*(x+y))
        n+=1
print(n,"mixed-beam tests. Rod-rich final state has interior zero at eta =",T/H)

# Check a lower speed certificate on a collection of anisotropic actions.
# H_J=(1-mu)I-Q^T Q implies stiffness >= mu for every product direction.
from random import Random
rng=Random(242)
for it in range(101):
    mu=F(1,3)
    Q=[[F(rng.randint(-3,3),20) if it else F(0) for _ in species] for _ in species]
    assert sum(value*value for row in Q for value in row)<1-mu
    h=tuple(tuple((1-mu)*(i==j)-sum(q[i]*q[j] for q in Q)
        for j in species) for i in species)
    gap=sum(omega(h,*idx)**2 for idx in product(two,repeat=4))-4*mu**4
    assert gap>=0 and ((gap==0)==(it==0))
print("101 calibrated Hessians pass the norm floor, including equality.")

# Quadrature of the two independent phase-space shapes. Midpoint rule
# on the simplex x=u, y=(1-u)v, integrating the exact x,y Jacobian.
def phase(n):
    plus=minus=0.
    for i in range(n):
        x=(i+.5)/n
        for j in range(n):
            y=(1-x)*(j+.5)/n
            z=1-x-y
            a,b=1/(1-x),1/(1-y)
            p=x*y*z*(1-x)
            plus+=p*(a+b)**2
            minus+=p*(a-b)**2
    return plus/n**2,minus/n**2
Ip=61/18-pi**2/3
Im=pi**2/3-59/18
num=phase(500)
assert max(abs(num[0]-Ip),abs(num[1]-Im))<1e-5
print("Phase shapes %.9f %.9f. Ordered isotropic ratio %.9f."%(Ip,Im,Ip/(8*pi*pi)))
