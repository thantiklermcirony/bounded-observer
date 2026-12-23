"""R55. Rational checks for finite packets and the free-flight obstruction."""
from fractions import Fraction as F
from math import isqrt

if not __debug__:
    raise RuntimeError("Use Python without -O")
G=10**10
N=2048
q0,q1=F(6,5),F(5,4)
out,ret,end=F(5,16),F(49,16),F(11,2)
width=F(1,10000)
R=F(3465,100000)
assert 3*F(1,50)**2 < R*R

def z(b):
    t=(b-1)/(b+1)
    low=(b**3-1)/3 + 4*sum(t**j/j for j in range(1,32,2))
    return low,low+4*t**33/(33*(1-t*t))

def bracket(x):
    if x==0:
        return G,G
    lo, hi=G,3*G
    while hi-lo>1:
        mid=(hi+lo)//2
        if z(F(mid,G))[0]<=x:
            lo=mid
        else:
            hi=mid
    assert z(F(lo,G))[1] <= x <= z(F(hi,G))[0]
    return lo,hi

B={x:bracket(x) for x in (0,F(1,4),out,1,2,3,ret,5,end)}
def distance(start,stop,q=None):
    # Both b/(b^3+2) and the massive speed decrease for b >= 1.
    D=N*G
    scale=10**14
    a,d=(q.numerator,q.denominator) if q else (1,0)
    def floor(b):
        top=a*b*D**3*scale
        bottom=(b**3+2*D**3)**2*((a*D)**2+(d*b)**2)
        return isqrt(top**2//bottom)
    x,y=B[start][1],B[stop][0]
    lo=F((y-x)*sum(floor(N*x+j*(y-x)) for j in range(1,N+1)),D*scale)
    x,y=B[start][0],B[stop][1]
    hi=F((y-x)*sum(1+floor(N*x+j*(y-x)) for j in range(N)),D*scale)
    assert 0 < lo < hi
    print("conformal" if q is None else f"q={str(q):>3}",
          f"{str(start):>5} to {str(stop):<5}  {float(lo):.9f} .. {float(hi):.9f}")
    return lo,hi

T=F(44,100)
assert F(B[end][1],G) < F(232,100)
time=distance(0,end)
assert F(26,100) < time[0] < time[1] < T
assert distance(F(1,4),out,q0)[0]>10*width
assert distance(out,1,q0)[0]>R+10*width
assert distance(3,ret,q0)[0]>10*width
assert distance(ret,5,q0)[0]>R+10*width
assert distance(0,out,q1)[1]<F(3,100)
assert distance(0,ret,q1)[1]+R<F(21,100)
assert distance(0,end,q1)[1]<F(22,100)
assert F(21,100)+width+T < F(3,4)
assert F(1,400)>20*width
# Both blanks cross away from the site. At z=1 outward is already beyond it.
assert distance(out,1,q1)[1] < distance(1,ret,q0)[0]
assert distance(out,2,q0)[0]>F(10,100)
assert R+distance(2,ret,q1)[1]<F(71,1000)
assert distance(out,3,q0)[0]>R+distance(3,ret,q1)[1]+10*width

def norm_sq(poly):
    return sum(a*b*F(2,i+j+1) for i,a in enumerate(poly)
               for j,b in enumerate(poly) if (i+j)%2==0)
def deriv(poly):
    return [i*x for i,x in enumerate(poly)][1:]
f=[1,0,-3,0,3,0,-1]
assert norm_sq(f)==F(2048,3003)
assert norm_sq(deriv(f)) < 4*norm_sq(f)
assert norm_sq(deriv(deriv(f))) < 49*norm_sq(f)
L1,L2=2/width,7/width**2
# b'=b^2+2/b increases for b>=1. omega>=1.
Bmax=F(232,100)
assert Bmax**2+2/Bmax < 7 and 2*Bmax*7<35
alpha=q1*7/2
dalpha=q1*(35+2*7**2)/2
assert alpha<5 and dalpha<84
assert (dalpha+alpha*7)/2<60
assert F(7,2)+7<11
assert 60+F(25,2)<80 and 11+F(5,2)+5<20

M=10**20
legs=4912
contacts=6*legs
blanks=legs
count=7*legs
assert contacts==29472 and count==contacts+blanks
C=F(5,2)+L1/2
defect=80+20*L1+L2
# Normalize trial packets. Endpoint cost uses positive-band projection at launch.
projection=2*count*(C+L1/2)/M
evolution=2*count*defect*T/M
assert evolution+projection<F(22,10**8)
print("Number of orbital packets",count,"active contacts",contacts,"blank contacts",blanks)
print("Unnormalized one-orbital residual coefficient",defect)
print(f"Initial projection bound {float(projection):.9g}")
print(f"Route error {float(evolution):.9g}   total {float(projection+evolution):.9g}")
print(f"Equivalent average error allowance per active contact {float((projection+evolution)/contacts):.9g}")
print("Leading particle energy cap before extra apparatus, in H0 units",count*2*M)
assert 1+q1**2<F(2)**2
# Obstruction for M0. Phase derivative is monotone, with curvature > 1/10.
M0=10**6
Q=F(1,10)
curv=F(1,10)
assert F(26,100)**2 > (curv*Bmax)**2*(1+Q**2)**3
rho=F(1,2000)
kernel=F(M0,6)*(2*rho/curv+(4+2*Q)/(M0*rho))
aderr=(5+80*T)/M0
assert aderr<F(41,M0)
capture=2*width*kernel+aderr+F(2,100)
assert capture<F(64,100)
print(f"M=10^6 rest orbital: kernel cap {float(kernel):.6g},"
      f" final captured norm < {float(capture):.9f}, probability < {float(capture**2):.9f}")

# Higher orders. Each entry bounds an L2 norm after d normalized time
# derivatives at fixed moving coordinate and m spatial derivatives.
from math import comb
from functools import lru_cache
ORDER=8
P=2*ORDER+2
bump=[0]*(2*P+1)
for i in range(P+1):
    bump[2*i]=(-1)**i*comb(P,i)
nf=norm_sq(bump)
L=[1]
for m in range(1,2*ORDER+2):
    bump=deriv(bump)
    y=norm_sq(bump)/nf
    L.append((1+isqrt(y.numerator//y.denominator))*25000**m)

def conv(A,B,j):
    return sum(A[i]*B[j-i] for i in range(j+1))
def invstep(A,I,j):
    return sum(A[i]*I[j-i] for i in range(1,j+1))
b=[F(3)]
invb=[F(1)]
om=[F(3)]
iv=[F(1)]
for j in range(1,ORDER+3):
    b.append((conv(b,b,j-1)+2*invb[j-1])/j)
    invb.append(invstep(b,invb,j))
    om.append((conv(b,b,j)+sum(om[i]*om[j-i] for i in range(1,j)))/2)
    iv.append(invstep(om,iv,j))
bp=[(j+1)*b[j+1] for j in range(ORDER+2)]
sqiv=[conv(iv,iv,j) for j in range(ORDER+2)]
al=[q1*conv(bp,sqiv,j)/2 for j in range(ORDER+2)]
rh=[conv(b,iv,j) for j in range(ORDER+2)]
v=[q1*u for u in iv]
al[0],rh[0],v[0]=5,1,1

def product(A,f,d,m):
    return sum(A[i]*f(d-i,m) for i in range(d+1))

@lru_cache(None)
def g(j,d,m):
    if j==0:
        return L[m] if d==0 else 0
    k=max(d-1,0)
    fac=T if d==0 else F(1,d)
    return fac*(product(al,lambda s,l:h(j,s,l),k,m)
                + product(rh,lambda s,l:h(j,s,l),k,m+1))

@lru_cache(None)
def h(j,d,m):
    if j==0:
        return 0
    def rr(k,l):
        G=lambda s,i:g(j-1,s,i)
        H=lambda s,i:h(j-1,s,i)
        return ((k+1)*H(k+1,l)+product(al,G,k,l)+product(rh,G,k,l+1)
                +2*product(v,H,k,l+1))
    return product(iv,rr,d,m)/2

def refined(mass):
    normloss=sum((g(j,0,0)+h(j,0,0))/mass**j for j in range(1,ORDER+1))
    evolved=2*T*count*6*h(ORDER+1,0,0)/(1-normloss)/mass**ORDER
    launch=F(5,2*mass)+F(L[2],2*mass**2)
    for j in range(2,ORDER+1):
        launch+=(h(j-1,1,0)+2*h(j-1,0,1))/(2*mass**j)
    launch*=2*count/(1-normloss)
    print("Order",ORDER,"mass",mass,"norm loss, evolution and launch",
          float(normloss),float(evolved),float(launch))
    return normloss,evolved,launch
for mass in (10**13,10**14):
    loss,run,launch=refined(mass)
    assert isinstance(loss,F) and isinstance(run,F) and isinstance(launch,F)
    assert loss<F(46,100000) and run<F(81,10**12)
    assert launch<F(173,10**10) and run+launch<F(174,10**10)
    assert 2*mass*count < 10**5*mass
print('All rational bounds passed. Decimal values rounded for display.')
