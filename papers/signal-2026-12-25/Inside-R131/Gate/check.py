"""Gate replay. Bounds first, then finite floating-point controls."""
from fractions import Fraction as F
from math import cos, sin, pi, sqrt, ceil
import cmath
if not __debug__:
    raise RuntimeError("enable assertions")

P = (2**20)**4
cap = F(22,7)*80
norm = ((F(1415,1000)*cap+cap**2/(4*P))/1024)**10
assert F(1415,1000)**2 > 2
assert norm < F(3,100000)
assert 1/(F(1,2)-F(1,2*P)) < 3
neg = F(26,64)*F(1,8)
pos = F(4,64)*F(13,16)
assert neg == pos and neg+pos == F(13,128)
assert F(1,8)+F(13,16)==F(15,16)
assert F(35,64)+2*F(1,128)==F(9,16)
assert F(61,64)-2*F(1,128)==F(15,16)
eps = F(32,P)**2
assert 3*(neg+pos)*F(64,2*P)**2 <= eps
print("Excluded norm < 3e-5. Mask area correction = 0. Error allowance", f"{float(eps):.5g}")

# Angular step pi/2048. Keep the full band. M must be odd.
radius=F(1,10**7)
m = ceil(2048*10/radius)
m += (m+1)%2
assert F(2048,m)**2/radius**2 <= F(1,100)
assert F(2048,m-2)**2/radius**2 > F(1,100)
print("First sufficient odd M",m, "translation / pi",(m-1)//2048)
assert (m-1)%2048==0

# The two scalar-gate second derivative jets, and a counterexample to
# using only the integrated phase without the curvature term.
def jet(k, u, v, t):
    s = k+u
    d = -v/(2*s)
    h = 3*v**2/(4*s**2)-t/(2*s)
    w = s**2 + t/(2*s) - 3*v**2/(4*s**2)
    assert 2*d*s+v==0 and h+w-s**2==0
    return h+s**2-s**2
assert jet(F(3),F(2),F(1),F(1))==F(-7,100)
for k in [F(1),F(1,10),F(2*P),F(3*P)]:
    for u in range(5):
        for v in range(-3,4):
            for t in range(-4,5):
                jet(k,u,v,t)
print("1260 exact amplitude jets passed. Dropping curvature leaves residual -7/100 in control.")

def D(m,x):
    N=m//2
    return sum(cos(j*x) for j in range(-N,N+1))/m

def vector(x):
    return [0,D(3,x),sqrt(2)*(1-cos(x))/3,sqrt(2/3)*sin(x)]

def reflect(v,y):
    u=[1-v[0]]+[-z for z in v[1:]]
    d=sum(a*b for a,b in zip(u,y))
    return [b-d*a for a,b in zip(u,y)]

angles=[pi*j/64 for j in range(-64,65)]
for theta in angles:
    v=vector(theta)
    e=[1,0,0,0]
    assert abs(sum(z*z for z in v)-1)<1e-13
    assert max(abs(a-b) for a,b in zip(reflect(v,e),v))<1e-13
    for x in [e,[.1,.3,.8,-.7]]:
        assert max(abs(a-b) for a,b in zip(reflect(v,reflect(v,x)),x))<1e-13
    for m in (1,3,7,17,31):
        response=[D(m,theta-2*pi*i/m) for i in range(m)]
        assert abs(sum(z*z for z in response)-1)<1e-12
        s=sum((m-abs(j))*cmath.exp(1j*j*theta) for j in range(1-m,m))/m**2
        assert abs(s-response[0]**2)<1e-12
print("129 four-state rotations and 645 finite Fourier scans passed.")

# Positive kernel enclosures at arbitrary target locations in the band.
spectrum=[(-1010,.1),(-10,.15),(1,.2),(2,.02),(510,.18),(930,.35)]
assert abs(sum(p for E,p in spectrum)-1)<1e-15
for m in (3,17,101,401):
    for j in range(-32,33):
        goal=31*j
        value=sum(p*D(m,pi*(E-goal)/2048)**2 for E,p in spectrum)
        inner=sum(p for E,p in spectrum if abs(E-goal)<=2048/m)
        outer=sum(p for E,p in spectrum if abs(E-goal)<=20480/m)
        assert inner*4/pi**2 <= value+1e-12
        assert value-.01 <= outer+1e-12
print("260 finite-band mass enclosures passed.")

# Test arbitrary occupancy contrasts consistent with a flat intensity
# in the known free segment. These are mask controls, not cell solutions.
def mask(Jmass):
    assert 0 <= Jmass <= 1
    exterior=1-Jmass
    # Counting only the exterior biases the two responses.
    weighted=F(1,8)*exterior+(F(1,8)+(pos-neg)*2)*Jmass
    return exterior,weighted
a,b=map(mask,[F(1,10),F(9,10)])
assert a[0]/b[0]==9 and a[1]==b[1]==F(1,8)
print("Equal input weights, exterior only 9:1, position mask 1:1.")
