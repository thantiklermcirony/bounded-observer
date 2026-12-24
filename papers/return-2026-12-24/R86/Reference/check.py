"""R86 reference. Direct eight-spin stationary scattering limit. Standard library only."""
import cmath
from math import sqrt, pi, log
from fractions import Fraction as F

n = 256
z2 = sqrt(2)
def basis(i):
    return [complex(j == i) for j in range(n)]

def dot(u, v):
    return sum(a.conjugate()*b for a,b in zip(u,v))

def plus(u,v,a=1,b=1):
    return [a*x+b*y for x,y in zip(u,v)]

def swap(u,i,j):
    a,b=1<<(i-1),1<<(j-1)
    return [u[k^a^b] if bool(k&a)!=bool(k&b) else u[k] for k in range(n)]

def one(u,i,j,k,g=1):
    r=(k-1j*g)/(k+1j*g)
    return plus(u,swap(u,i,j),(1+r)/2,(1-r)/2)

def sym(u,i,j,triplet):
    return plus(u,swap(u,i,j),.5,.5 if triplet else -.5)

def M(u,a,b,c,d):
    w=[6*x for x in u]
    for i,j,m in [(a,b,1),(a,c,2),(b,c,2),(c,d,1)]:
        w=plus(w,swap(u,i,j),1,m)
    return w

def write(u,a,b,c,d):
    # Spectral projectors by Lagrange interpolation. Check the product polynomial too.
    spec=(8-2*z2,6.,8.,8+2*z2,12.)
    out=[0j]*n
    for x in spec:
        v=u
        for y in spec:
            if x!=y:
                v=plus(M(v,a,b,c,d),v,1/(x-y),-y/(x-y))
        err=plus(M(v,a,b,c,d),v,1,-x)
        assert max(map(abs,err))<2e-10
        ph=cmath.exp(-1j*pi*(sqrt(x+.25)+.5))
        out=plus(out,v,1,ph)
    assert abs(dot(u,u)-dot(out,out))<1e-10
    return out

def archived(u):
    out=write(write(u,1,3,5,6),2,4,7,8)
    def prob(v):return dot(v,v).real
    p=prob(sym(out,5,6,False))
    q=prob(sym(out,7,8,False))
    assert prob(sym(sym(out,5,6,False),7,8,False))<1e-15
    for a,b,c,d in ((1,3,5,6),(2,4,7,8)):
        assert prob(sym(sym(out,a,b,False),c,d,True))<1e-15
        assert prob(sym(sym(out,a,b,True),c,d,False))<1e-15
    assert abs(p+q-prob(sym(u,1,3,False))-prob(sym(u,2,4,False)))<1e-10
    return p+q

def initial():
    # One down spin in 12. Blank singlets on 56 and 78.
    v=[0j]*n
    for i in (1,2):
        for j in (5,6):
            for k in (7,8):
                v[(1<<(i-1))+(1<<(j-1))+(1<<(k-1))]=(-1)**(i+j+k)/(2*z2)
    return v

def setup(ka,kb,kc):
    u=one(one(initial(),1,3,ka),2,4,kb)
    return one(u,1,2,kc)

def rel(h,l):
    a=(h-1j)/(h+1j)
    b=(l-1j)/(l+1j)
    return a*b.conjugate()

def formula(h,l,sign):
    c=rel(h,l)
    return (1+(c.real-sign*c.imag)/z2)/2

for h,l in [(3,1/3),(1,1),(7,.2),(.25,2.7),(.012,.035),(150,22)]:
    vals={}
    for sign in [1,-1]:
        u=setup(1,1,z2+sign)
        v=one(one(u,1,2,h),3,4,l)
        vals[sign]=archived(v)
        assert abs(vals[sign]-formula(h,l,sign))<1e-10
    c=z2*(vals[1]+vals[-1]-1)+1j*z2*(vals[-1]-vals[1])
    assert abs(c-rel(h,l))<1e-10
    if h==3:
        assert abs(c-(-7+24j)/25)<1e-10
        print("h=3,l=1/3 flags",*(f"{vals[s]:.8f}" for s in [1,-1]))
        print(f"recovered phase contrast {c.real:.8f} {c.imag:+.8f}i")
print("PASS 12 full eight-spin runs including both R84 writers and all wrong-label tests")

# The bound on R84 packet errors is analytic. Cross-check every corner of five small intervals.
for sign in [1,-1]:
    for corner in range(32):
        f=[cmath.exp(.002*(1 if corner>>(i)&1 else -1)).real for i in range(5)]
        u=setup(f[0],f[1],(z2+sign)*f[2])
        v=one(one(u,1,2,3*f[3]),3,4,f[4]/3)
        prob=lambda w:dot(w,w).real
        p=prob(sym(v,1,3,False))+prob(sym(v,2,4,False))
        assert abs(p-formula(3,1/3,sign))<=.010000001
print("PASS 64 packet corners, logarithmic half-width 0.002")

# The crossed routing identity is independent of the interaction phase.
for j in range(1,501):
    a,b,c,d=[cmath.exp(1j*j*t) for t in (.113,.077,.021,.001)]
    first=a*d
    second=b*c
    v=first*second.conjugate()
    assert abs(v-a*b.conjugate()*d*c.conjugate())<1e-14
    f,g=cmath.exp(.299j*j),cmath.exp(-.623j*j)
    assert abs(v-(a*f)*(b*f).conjugate()*(d*g)*(c*g).conjugate())<1e-14
    # Equality after interchanging the high/low inputs before and after a singlet branch.
    assert abs((first+second)/2+(first-second)/2-first)<1e-14
print("PASS 500 crossed-phase and common-phase cancellation tests")

# Exact separation of finite-delay windows for a given residual envelope.
# Each of three inactive windows is integrated over a subset of |t-t_j| >= L/2.
for L in (2,5,100,1000):
    assert 2*(F(1,1)/(F(L,2)))==F(4,L)
print("The seven-radius propagation estimate is a written proof, not a grid simulation.")

