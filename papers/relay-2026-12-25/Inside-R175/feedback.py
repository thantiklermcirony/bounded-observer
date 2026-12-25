"""R175 slope and mechanical readout tests. Standard library only."""
from fractions import Fraction as Q
from math import fsum
from itertools import product
from random import Random

r=Random(175)
def pos():
    return Q(r.randrange(1,10),r.randrange(1,10))
def signed():
    return Q(r.randrange(-12,13),r.randrange(1,12))
def dot(x,y):
    return sum(a*b for a,b in zip(x,y,strict=True))
def apply(A,x):
    return tuple(dot(u,x) for u in A)
def minor(a,b):
    return a[0]*b[1]-a[1]*b[0]

# Check directly W=n^-2, U=A K cross C and the two controller formulas.
for j in range(500):
    s,n,c,g=pos(),pos(),pos(),pos()
    x,y=signed(),signed()
    w=n**(-2)
    a=(g*(-2*x/n**3)+2*s*(-2*y/n**3))/(2*w)
    assert (g+s*a)*n==g*n-g*s*x-2*s*s*y
    for p in (-3,-1,0,1,2,4):
        N=s**p
        A=-g*p/s
        dU=-g*c
        dKcrossC=s*c
        assert (dU-A*dKcrossC==0)==(p==1)
    # General slopes n=s*(1+(r-s^2/g)^2) at fixed field values.
    h=signed()-s*s/g
    N=s*(1+h*h)
    ns=1+h*h-4*s*s*h/g
    nr=2*s*h
    assert g*s*ns+2*s*s*nr==g*N
print('500 feedback slopes, 3000 power law comparisons, 500 laws with a tilt term.')

# The derivative matrix sI + v t^T has explicit inverse, without dividing by |t|.
for n in range(1,9):
    for j in range(32):
        v,t,y=([signed() for _ in range(n)] for _ in range(3))
        while not dot(t,v):
            v[0]=t[0]=pos()
        s=dot(t,v)
        A=[[s*int(i==k)+v[i]*t[k] for k in range(n)] for i in range(n)]
        x=[(y[i]-dot(t,y)*v[i]/(2*s))/s for i in range(n)]
        assert apply(A,x)==tuple(y)
        if n>=2:
            a,b=[signed() for _ in range(n)],[signed() for _ in range(n)]
            a[0],a[1],b[0],b[1]=1,0,0,1
            assert minor(a,b)**2==1
            assert minor(a,a)*minor(b,b)-minor(a,b)*minor(b,a)==1
print('256 inverse checks, 224 nonzero alternating minors.')

def profile(h,b,p):
    return 2*(p-1)*h*b/(1+h*h)**2
assert [profile(Q(1),Q(1),p) for p in (-1,0,1)]==[-1,Q(-1,2),0]
print('h=b=1. Defects for unit advance, constant lapse, matching rate: -1 -1/2 0.')
# Central difference of N^2 F with exact rational h, b and integer powers.
for i,j,p in product(range(-8,9),range(-3,4),(-2,-1,0,1,2,3)):
    h,b=Q(i,4),Q(j,3)
    e=Q(1,10**7)
    f=lambda z:(1+(h+b*z)**2)**(p-1)
    numerical=(f(e)-f(-e))/(2*e*(1+h*h)**p)
    assert abs(numerical-profile(h,b,p))<Q(1,10**10)
print('714 direct difference checks.')

# C^5 profile in z. Integrate the other two normalized bump factors analytically.
# For x=4z in [-1,1], int (1-x^2)^6 dx = 2*12!!/13!!.
mass=Q(1,2)
for k in range(1,7):
    mass*=Q(2*k,2*k+1)
def density(z):
    return (1-16*z*z)**6/float(mass)
def derivative(z):
    return -192*z*(1-16*z*z)**5/float(mass)
def w(z):
    return 1/(1+(1+z)**2)
def wp(z):
    return -2*(1+z)*w(z)**2
lo,hi=Q(640,1681),Q(384,625)
assert -wp(Q(1,4))==lo and -wp(Q(-1,4))==hi
for n in (512,2048,8192):
    dz=.5/n
    xs=[-.25+(i+.5)*dz for i in range(n)]
    m=dz*fsum(density(z) for z in xs)
    observed=dz*fsum(w(z)*derivative(z) for z in xs)
    second=-dz*fsum(wp(z)*density(z) for z in xs)
    weighted=dz*fsum(derivative(z) for z in xs)
    assert max(abs(m-1),abs(observed-second),abs(weighted))<1e-11
    assert lo < observed < hi
    print(f'{n:4} cells. Mechanical rate {observed:.10f}, independent integral {second:.10f}, weighted magnitude {abs(weighted):.10f}.')
print('PASS')
