"""Exact arithmetic for R189. No simulation of a continuum apparatus."""
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise RuntimeError("Assertions required")
eps,E,N = F(1,4096),F(15,4),64
H = sum(F(1,j) for j in range(1,N))
assert H < 5
for j in range(N):
    t = F(j,128)
    m,n,b = F(3,4)+t/5,3+4*t/5,1-2*t/5
    assert 0 < m < E and 0 < n < E and m*n>b*b
    assert (E-m)*(E-n)-b*b == F(5,4)-7*t/4 >= F(3,8)
    assert n-E == -F(3,4)*b+t/2
    assert 2*m+b == F(5,2) and 2*b+n == 5
    assert n-E == F(5,4)-2*b
    assert m-F(5,4)+n-5 == t-F(5,2) < -eps
    assert b >= F(4,5)
    assert sum(2*eps*128/abs(j-i) for i in range(N) if i!=j) <= 4*eps*128*H
assert 1+4*eps*128*H < F(13,8)
assert F(65,512) < F(357,1000)**2
assert (F(4,5)*(eps+F(357,1000)))**2 < F(82,1000)
assert (F(5,3)+F(3,4)-E)*3+4==0 and 3+(3-E)*4==0
assert F((2*3+4)**2,25*5) == F(4,5)
assert F(15,4)+F(3,4)+F(1,2) == 5
print("Ring: 64 exact zero modes in their two-mode sectors. Weight 1/5 in each.")
print("Comparison: positive complement, row identity, Gram sums and ceiling < 0.082.")
print("Sharp record 4/5 at 15/4. Exact score one can be copied at 5.")

# Density extension. Avoid rounding away all the small energies.
k,L = 2**60,2**22
X = L+2
m0,m1=F((k+2)**2,2*k)-F(1,2),F((k+6)**2,2*k)-2
assert m0==F(k,2)+F(3,2)+F(2,k) and m1==F(k,2)+4+F(18,k)
assert m1+F(3,4)-m0==F(13,4)+F(16,k)
assert F(k,2)>4*X and 2*k>16*X+22*X*X and 4*k>4*X+22*X*X
assert eps/F(k,2)==F(1,2**71)
pi_max=F(22,7)
sqrt3_min=F(17,10)
assert sqrt3_min**2 < 3
r=F(k+6,k)*2*pi_max/(sqrt3_min*L)+4*pi_max**2/(sqrt3_min*L**2*2*k)
assert r<F(1,10**6)
assert F(447,1000)**2<F(1,5) and (F(447,1000)-r/eps)**2>F(19,100)
assert 1-(r/eps)**2>F(99998,100000)
assert F(9,10)+F(5,2)*eps<F(901,1000)
print("Half-line: exact offset, stress bounds and envelope residual < 1e-6.")
print("Projected plus probability > 0.99998. Comparison < 0.901.")

# Reflection. Endpoints suffice by monotonicity of K+1024/K on [32,34].
lo,hi=F(16,5),F(320)
for K in (F(32),F(34)):
    gain2=(hi-lo)**2*K**2/((lo**2+K**2)*(hi**2+K**2))
    assert gain2==1/(1+((K+1024/K)/(hi-lo))**2)
    assert F(980,1000)**2<gain2<=F(99,101)**2
assert 32*lo>10**2
assert (F(1,2)+2*eps)/(32*10)+(F(1,2)+eps)/32**2<F(21,10000)
assert eps/32**2<F(1,10**6)
assert F(95,100)**2>F(901,1000)
upper=((F(99,101)*F(95,100)+F(21,10000))/(1-F(1,10**6)))**2
lower=((F(98,100)*F(99998,100000)-F(21,10000))/(1+F(1,10**6)))**2
assert upper<F(875,1000) and lower>F(955,1000)
print("Memory flip: conservative lower > 0.955 and upper < 0.875.")

# Positive.md. A noncommuting finite witness for the kernel and graph norm.
# A=1, D=diag(1,2), M=D*D/2 + [[1,-1],[-1,1]], kernel u=(1,1).
def mv(a,x):
    return tuple(sum(i*j for i,j in zip(r,x)) for r in a)
M=((F(3,2),-1),(-1,3))
D=((1,0),(0,2))
assert mv(M,mv(D,(1,1))) != mv(D,mv(M,(1,1)))
T=((3,-1,1,0),(-1,6,0,2),(1,0,2,0),(0,2,0,2))
z=(1,1,-1,-2)
assert mv(T,z)==z
for z in product(range(-2,3),repeat=4):
    x,y,r,s=z
    norm=sum(a*b for a,b in zip(z,mv(T,z)))
    assert 2*norm==(x+2*r)**2+(2*y+2*s)**2+5*x*x-4*x*y+8*y*y>=0
print("Positive extension: noncommuting kernel and 625 quadratic forms checked.")

# Three.md. Check squared off-diagonal entries, gaps and ground projections.
for j in range(2,66):
    lam=F(j)
    e,c,l=F(1),F(1,2),F(1,8)
    d=l+c*c/(4*e)
    assert lam*F(5,8)>e
    for u in (-1,1):
        y=e-l-u*c
        g=1-c*u/(2*e)
        q=F(5,8)-F(u,2)+F(u*u,4)
        assert q==y
        a=e*g*g
        v2=(lam-1)*e*d
        b2=v2*g*g
        f=v2/e+lam*q
        assert a-y==d and (a-y)*(f-y)==b2
        gap=a+f-2*y
        assert gap==d+(lam-1)*(y+d)
        assert (1-(f-y)/gap)*gap==d
        if lam==2:
            assert d/gap==(F(1,4) if u==1 else F(3,28))
print("Three lines: 128 exact endpoint cases saturate the weighted bound.")
