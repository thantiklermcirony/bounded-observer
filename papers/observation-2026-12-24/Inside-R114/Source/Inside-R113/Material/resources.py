"""R113 material resources. Exact checks of the implications of the stated slope bounds."""
from fractions import Fraction as Q
from math import factorial

if not __debug__:
    raise RuntimeError("Enable assertions")


def atan_inv(q,n):
    return sum(Q((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(n))


# Machin identity and alternating bounds. tan(4 atan(1/5)-atan(1/239))=1.
x = Q(1,5)
for _ in range(2):
    x = 2*x/(1-x*x)
assert (x-Q(1,239))/(1+x/239)==1
lo = 16*atan_inv(5,10)-4*atan_inv(239,11)
hi = 16*atan_inv(5,11)-4*atan_inv(239,10)
assert Q('3.14159') < lo < hi < Q('3.14160')

# These four interval hypotheses come from Trigger/check.py for full load.
a,b = Q('1.09e-8'),Q('1.23e-8')
c,d = Q('2.00e-7'),Q('3.00e-7')
e,f = Q('.0714'),Q('.0716')
g,h = Q('.164'),Q('.165')
assert 0<a<b and 0<c<d and 0<e<f and 0<g<h
assert 12*max(d/g,b/e) < Q('5e-5')
rise1,drop2 = 12*(e*c/h-b),12*(c-h*b/e)
assert rise1 > Q('8.9e-7') and drop2 > Q('2.05e-6')
delta = Q('1e-10')
M = 4000
assert 2*delta*(M-1)<min(rise1,drop2)
print("Full-load level curves: J1 span > 8.9e-7, J2 span > 2.05e-6")
print("4000 disjoint accuracy windows fit with the other label held fixed")

# The sawtooth inequality uses a strictly positive shift and a finite Fejer sum.
eps = Q('1e-8')
root_bound = Q('0.000058')
assert root_bound**2>eps/3
def floor(samples,shift):
    assert 0<shift<lo
    loss = hi*(2*root_bound+eps)+shift+4/(samples*shift)
    return (lo-loss)/(2*delta)


Gmin = floor(M,Q(1,32))
assert Gmin > 15380000000
assert Gmin/hi>4890000000>2**32
assert 2*delta*(10**9-1)<Q('.31')
assert floor(10**9,Q(1,16000))>15705000000
print("Mean generator > 1.538e10 on the level curves, > 1.5705e10 on [0,0.31]")
print("Each consecutive ladder needs D > 4.89e9, at least 33 binary degrees of freedom")

# Mechanical and spectral checks for the three-register split.
mu,B = Q(1,1000),Q(1,4096)
A = 1-2*B
h1,h2 = Q(20),Q(200,23)
J = h1*h1+h2*h2
assert A+2*B*(Q(1,4)-h1-J)>0
assert 3*A+2*B*(Q(3,4)-2*h1-34*J/3)>0
assert 4*B*(J+h1+h2)/A < Q('.493')
# Polynomial coefficients (constant, linear, quadratic) on the first interval.
first = (Q(3,4),-h1,0)
third = (Q(1,4),-h1,h1*h1)
whole = (1,-2*h1,h1*h1)
assert tuple(a+b for a,b in zip(first,third)) == whole
assert first[0]+first[1]/40==Q(1,4)
assert whole[1]+2*whole[2]/40==first[1]
assert third[0]+third[1]/40+third[2]/1600==third[1]+2*third[2]/40==0
D = 2**36
assert 4*Q(D-1,2)+Q(3,2)==Q(4*D-1,2)
assert 3*Q('1.5e-11')<eps
assert delta/4==Q('2.5e-11') and Q('2.5e-11')/4==Q('6.25e-12')
print("Three-register split preserves mean rates, pressures, sound bounds and mirror levels")

# Independent geometric bounds on the entire range of launch shears.
def upper_exp(z):
    assert 0<=z<9
    return sum(z**i/factorial(i) for i in range(8))+z**8/factorial(8)/(1-z/9)


theta = Q(309,640)
assert Q('.482')<theta-Q('.00005')<theta+Q('.00005')<Q('.484')
w2 = Q(23,200)
assert (upper_exp(w2)-1)/Q('.482') < Q('.26')
Imax = w2*upper_exp(w2)/(3*Q('.482'))
assert 4*Imax < Q('.36')
assert upper_exp(Q('.484')*Q('.6')) < Q('1.34')
assert Q('1.34')*Q('.1')/Q('.3')<1

# At full load a readable element has at least Gmin in one generator.
nmax = mu*B/Gmin
assert nmax < Q('1.59e-17')
assert nmax*2*hi*Q('.6')**3/9 < Q('2.4e-18')
print("Count in the launch part of a t=0.60 cone < 2.4e-18 chi for full-load readable pairs")


def count(d,active_scale):
    # chi times active fraction is active_scale. pi cancels in the volume product.
    return active_scale*mu*B*2*Q('.1')**3/(9*(d-1))


for levels,active_scale in [(D,10**30),(4*D,10**30),(2**60,10**36)]:
    q=count(levels,active_scale)
    print(f"D={levels}, chi times active fraction={active_scale}, launch ball count > {int(q)}")
    assert q>47*10**6
print("PASS")
