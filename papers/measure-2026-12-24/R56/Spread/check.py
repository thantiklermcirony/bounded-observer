"""R56. Uniform guide momentum estimates on the R55 compact trial path."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product as triples
from math import comb, isqrt

if not __debug__:
    raise RuntimeError("Use Python without -O")

# Uniform conformal time, scale and central momentum limits from R55 Contact.
T, bmax, q1 = F(44, 100), F(232, 100), F(5, 4)
assert bmax**2 + 2/bmax < 7
assert bmax**2 + q1**2 < 9 and q1*7/2 <= 5

# R55 Contact recursion, here extended to second spatial derivatives of
# the order-eight spinor. Upper square roots are rounded up to 1e-8.
def norm_sq(poly):
    return sum(a*b*F(2,i+j+1) for i,a in enumerate(poly)
               for j,b in enumerate(poly) if (i+j)%2==0)
def deriv(poly):
    return [i*x for i,x in enumerate(poly)][1:]

ORDER=8
P=2*ORDER+2
bump=[0]*(2*P+1)
for i in range(P+1):
    bump[2*i]=(-1)**i*comb(P,i)
nf=norm_sq(bump)
L=[F(1)]
for m in range(1,2*ORDER+3):
    bump=deriv(bump)
    y=norm_sq(bump)/nf
    upper=F(1+isqrt(y.numerator*10**16//y.denominator),10**8)
    assert upper**2 > y
    L.append(upper*25000**m)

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

# Normalize each slot before making the exterior products.
M = 10**13
loss = sum((g(j,0,0)+h(j,0,0))/M**j for j in range(1,ORDER+1))
assert 0 < loss < F(46,100000)
assert len(L) == 19
def bound(r):
    return sum((g(j,0,r)+h(j,0,r))/M**j for j in range(ORDER+1))/(1-loss)
d1, d2 = bound(1), bound(2)
assert all(isinstance(t,F) for t in (loss,d1,d2))
assert d1 < 108468 and d2 < F('2.01e10')
print("One-body normalization loss and centered derivative bounds")
print(*[float(t) for t in (loss,d1,d2)])

# Opposite directions are represented once per lab. The matrix uses
# dyadic products of Euclidean unit vectors, so all entries are rational.
half = [u for u in triples(range(-8,9),repeat=3) if u > (0,0,0)]
n = len(half)
count = 2*n*(3+4)
assert n == 2456 and count == 34384
assert F(1,400) > F(2,25000)  # disjoint stationary slots
def grid(a,b):
    return sum(F(u[a]*u[b],sum(t*t for t in u)) for u in half)
frame = [[grid(a,b) for b in range(3)] for a in range(3)]
assert frame == [[F(n,3)*(a==b) for b in range(3)] for a in range(3)]
print("Pairs per lab, slots in both labs, half-grid diagonal:",n,count,frame[0][0])
overlap = (2*d2+2*d1**2)/(M*q1)**2
assert overlap < F('4.08e-16')
print("Absolute within-guide overlap:",float(overlap))

# Pair first derivative norm squared and norm of second derivative.
def pair(m):
    ell = 2*m*(1+(m-1)**2*overlap)*d1**2
    r = 2*m*d2+2*m*(2*m-1)*d1**2
    return ell, r
pairs = [pair(m) for m in (3,4)]
S = n*sum(ell for ell,r in pairs)
Q = n*sum(ell**2 for ell,r in pairs)
fourth = n*sum(r**2 for ell,r in pairs)+F(5,3)*S**2-3*Q
assert S**2/3 >= Q and fourth > 0
c1, c2 = 20120000, 525000000000000
assert S < c1**2 and fourth < c2**2
print("Upper bounds on ||P Phi||^2 and ||P^2 Phi||^2:",float(S),float(fourth))
print("Certified norm caps:",c1,c2)
assert T*c2/2 == 115500000000000
for mass in [10**22,10**24]:
    print("Recoil vector error, mass",mass,":",float(T*c2/(2*mass)))

# Conditional substitution of separate first and second field bounds.
field1_sq, field2 = 4560*10**9, 5880*10**9
combined = c2**2+field2**2+F(10,3)*c1**2*field1_sq
cap = 531000000000000
assert combined < cap**2
assert T*cap/2 == 116820000000000
print("With field caps, squared-momentum norm <",cap,
      "and integrated recoil <",float(T*cap/(2*10**24)),"at mass 10^24")

# Clip the free Dirac momentum, leaving total translation unmodified.
B = 10**26
assert count*d2 < F('6.91e14')
assert M**2+(M*q1+d1)**2 < (2*M)**2
assert M**2+(M*q1)**2+2*M*q1*d1+d2 < (2*M)**2
print("Sum of centered second-derivative norms:",float(count*d2))
clip = count*d2/(4*(B-M*q1))
assert clip < F('1.73e-12') and T*clip < F('7.61e-13')
print("Clip threshold, summed defect, integrated defect:",B,float(clip),float(T*clip))
print("Squared free guide Hamiltonian norm cap:",(2*M*count)**2)

# Full tail estimates. Bound the total variation of every compact envelope
# derivative including both boundary jumps of the eighteenth derivative.
poly = [0]*(2*P+1)
for i in range(P+1):
    poly[2*i] = (-1)**i*comb(P,i)
variation = []
for order in range(19):
    left = sum((-1)**i*a for i,a in enumerate(poly))
    jump = abs(left)+abs(sum(poly))
    assert (jump > 0) == (order == 18)
    ratio2 = 25000*(2*jump**2+4*norm_sq(deriv(poly)))/norm_sq(poly)
    variation.append(ratio2)
    poly = deriv(poly)
V2 = max(variation)
assert V2 == 636400000
print("Uniform squared variation / squared L2 norm cap:",V2)
for power in [28,30,32]:
    B = 10**power
    t = B-M*q1
    tail = sum(count*(g(j,0,18-2*j)+h(j,0,18-2*j)) /
               ((1-loss)*M**j*t**(18-2*j)) for j in range(ORDER+1))
    projected2 = tail**2 * V2/(3*t)
    bound0 = F(290,10**(73+5*((power-28)//2)))
    assert projected2 < bound0**2
    print("B = 10^%d, summed projection tail < %s, clip or centered weighted tail < %s" %
          (power, float(bound0), float(B*bound0)))
print("All assertions use exact rational arithmetic. Decimals are for display.")
