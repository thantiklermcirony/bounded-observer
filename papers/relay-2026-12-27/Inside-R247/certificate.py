"""One-sided rational certificate for L=100, mass sqrt(7), c=1/2, v=3/4, k=1.
No floating operations are used for an inequality. Output decimals round outwards.
"""
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from math import isqrt, factorial
def atan_partial(n,m):
    return sum(Q((-1)**a,(2*a+1)*n**(2*a+1)) for a in range(m+1))
# Machin identity, alternating enclosures.
pil=16*atan_partial(5,13)-4*atan_partial(239,4)
pih=16*atan_partial(5,12)-4*atan_partial(239,5)
pi0=Q(3141592653589793,10**15)
pi1=pi0+Q(1,10**15)
assert pi0<pil<pih<pi1
def down(x,d):return x.numerator*d//x.denominator
def up(x,d):return -down(-x,d)
def sin_lower(x):
    return sum((-1)**a*x**(2*a+1)/factorial(2*a+1) for a in range(10))
def expo_lower(x):
    assert 0<=x<1
    return sum((-x)**a/factorial(a) for a in range(12))
def sqrt_upper(x,d):
    return Q(isqrt(down(x,d*d))+1,d)
L=100
N=L**3
g=Q(1,1000)
d=10**12
# sin(pi r/L) is increasing over the grid r=0..L/2, with periodic reflection.
grid=[down(sin_lower(pi0*r/L),d) for r in range(L//2+1)]
assert grid[0]==0 and all(a<b for a,b in zip(grid,grid[1:]))
count=s1=s3=0
for t in combinations_with_replacement(range(L//2+1),3):
    if not any(t):continue
    mult=[0,1,3,6][len(set(t))]*2**sum(0<r<L//2 for r in t)
    count+=mult
    # omega >= h/d, inverse powers rounded up to multiples of 1/d.
    h=2*isqrt(sum(grid[r]**2 for r in t))
    s1+=mult*((d*d+h-1)//h)
    s3+=mult*((d**4+h**3-1)//h**3)
assert count==N-1
V=Q(s1,2*N*d)
lam=sqrt_upper(Q(s3,2*N*d),d)
F=Q(down(expo_lower(V/2),d),d)
T=pi1/(2*g*F)
det=Q(L-1,2*N)*sqrt_upper(Q(1,7),d)
err=g*lam*(2+2*T*(g+det))
q=(det/(2*g*F))**2
assert F>0 and 0<=q<=3 and pi1*q<4
# sqrt(1+q)-1 <= q/2, cos²(t) >= 1-t².
p=(1-(pi1*q/4)**2)/(1+q)-err
D=Q(1,L)+err
switch=2*g*sqrt_upper(1-p,d)
assert p>Q(9978,10000) and D<Q(121,10000) and switch<Q(1,10000)
gain=p*Q(3,4)-switch
assert gain>Q(748,1000)
def show(name,val,upper=True):
    digits=8;s=(up if upper else down)(val,10**digits)
    print(name,'<=' if upper else '>=',str(s//10**digits)+'.'+str(s%10**digits).zfill(digits))
print(count,"relative modes enclosed by integer arithmetic.")
show("Form factor",F,False)
show("Resolvent norm factor",lam)
show("Detuning magnitude",det)
show("Norm error",err)
show("Charge probability",p,False)
show("Body trace distance",D)
show("Absolute mean switching work",switch)
show("Mean kinetic energy spent",gain,False)
