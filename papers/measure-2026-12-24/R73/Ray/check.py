"""Uniform bounds for a finite smooth leading turn. No trajectory fit or PDE grid."""
import sympy as sp
from flint import arb as A, ctx
ctx.prec = 192

# Null contractions and polar connection in the orthonormal target frame.
t, r0, p, j, c, k = sp.symbols("t r0 p j c k", positive=True)
# Components P=(p,j), Q=(c,-k).
p2, q2, dot = p*p+j*j, c*c+k*k, p*c-j*k
ut = ((p+c)**2+(j-k)**2)/t
ux = ((p-c)**2+(j+k)**2)/t
st = 1/(4*t)+r0**2*t*(ut+ux)/2
sx = r0**2*(p2-q2)
tidal = -1/(4*t**2)-r0**2*(ut-ux)/2
assert sp.simplify((st-1/(4*t)+sx)/(2*r0**2)-p2)==0
assert sp.simplify((st-1/(4*t)-sx)/(2*r0**2)-q2)==0
assert sp.simplify(-t*(tidal+1/(4*t**2))/(2*r0**2)-dot)==0
assert sp.expand(p2*q2-dot**2-(j*c+p*k)**2)==0
m, f = 1/(4*t), sp.Symbol("f")
pb, jb = -m*c-f*j*k, (m+f*p)*k
ca, ka = -m*p-f*j*k, (m+f*c)*j
assert sp.expand(p*pb+j*jb+m*dot)==0
assert sp.expand(c*ca+k*ka+m*dot)==0
print("Null constraints, frame signs, Gram identity and flux compatibility passed.")

def sc(q,x):
    if q == 1:
        return x.sin_cos()
    if q == 0:
        return x, A(1)
    z = A(-q).sqrt()
    return (z*x).sinh()/z, (z*x).cosh()

def report(label, z):
    print(label, z.str(12))

w, W, end = A(1)/256, A(".004"), A(".505")
x0, vm, vp, cap = map(A, (".15","5.94","6.06","3.43"))
offset = A(1)/65536
assert A(".00393")-offset > w and A(".00398")+offset < W
assert 2*offset < A(".0001")
assert ((1+(W+end)/2)*(vp**2+A(".456")**2)/4).sqrt() < cap
umax = x0 + vp*(1+end/2).log()+cap*W
assert umax < A("1.529") and A("1.529") < A.pi()/2
assert x0+vp*(1+A(1)/8+W/2).log()+cap*W < x0+vm*(1+A(1)/4+w/2).log()
report("Upper chart bound",umax)
# Independent proper-time targeting on a synchronized initial slice.
duration=(end+W)/2
dsigma = duration*2*cap**2/4096**2
delay = duration*(1+duration).sqrt().sqrt()*(dsigma.exp()-1)
assert dsigma<A("3.6e-7") and delay<A("1e-7")
report("Maximum proper clock delay relative to reference",delay)
assert A(".003955")-A(".000020")-delay>A(".00393")
assert A(".003955")+A(".000020")+delay<A(".00398")
for q in (1,0,-1,-2):
    s0,_ = sc(q,x0)
    assert s0 > A(".149") and s0 < A(".152")

def coeff(b):
    # max S'/S for the four models, decreasing in b
    z = A(2).sqrt()
    return z/(z*(x0+vm*(1+b/2).log())).tanh()
def mmax(b):
    return A(1)/4+cap*coeff(b)

assert coeff(A(0)) < A("6.77")
m0, m1 = A(24), A("6.2")
assert mmax(A(0))<m0 and mmax(A(".2499"))<m1
dy = A(1)/1000
areas = [mmax(i*dy)**2*dy for i in range(505)]
assert sum(areas)<36 and sum(areas[249:])<8
report("Integral majorant from 0",sum(areas))
report("Integral majorant from 0.249",sum(areas[249:]))
assert W*m0**2+36<39
mass = (1+W*m0)/(1-39*W)
assert mass < A("1.30")
report("Total angular mass factor",mass)
assert m0+39*A("1.30")<75
Mlo,Mhi = A(".149")*A(".7")*w/2,A(".152")*A("1.3")*w/2
peak=A(".152")*3/2
assert peak + 75*Mhi < A(".26")
assert peak + m0*A("1.30")*Mhi < A(".25")
lower = vm/2-(end+W)*(cap/4+A("6.77")*A(".26")*A(".25"))
report("Lower radial component",lower)
assert lower>A("2.30")
assert (W-w)*75<A(".008")
assert 1/(1-W*8)<A("1.034")

# Single station integration along the actual time direction b=a+constant.
kmax=m1*A("1.30")*Mhi
assert 1/(1+(kmax/A("2.30"))**2).sqrt()>A(".999")
assert A(".999")*(1-W**2*m1**2)>A(".998")
assert 1+W*m1*A("1.30")*cap/A("2.30")<A("1.05")
assert Mlo*A(".998")>A(".0002")
report("Minimum accumulated transverse signal",Mlo*A(".998"))

def gain(q,d,upper):
    # t=1+d+delta, b in 2d+[w,W].
    if upper:
        u = x0+vp*(1+d+W/2).log()+cap*W
        return (1+d+W).sqrt()*sc(q,u)[0]
    u = x0+vm*(1+d+w/2).log()
    return (1+d+w/2).sqrt()*sc(q,u)[0]

phimin=A("5e-5")
err=A("2e-8")/phimin
je=A("1e-6")/A(".0002")
assert (1-err)/(1+err)>A(".999") and (1+err)/(1-err)<A("1.001")
assert (1-je)/(1+err)>A(".994") and (1+je)/(1-err)<A("1.006")
table = [(1,(".71",".78"),("1.10","1.19")),
         (0,(".52",".60"),("1.64","1.81")),
         (-1,(".41",".48"),("2.32","2.60")),
         (-2,(".33",".40"),("3.15","3.58"))]
print("q  two stations (rounded)    one station (rounded)    certified bands")
for q,turn,grav in table:
    g1,G1,g2,G2=[gain(q,d,b) for d in [A(1)/8,A(1)/4] for b in [False,True]]
    assert Mlo/G2>phimin and Mlo/G1>phimin
    lo=g1/G2/A("1.008")*A(".999")
    hi=G1/g2*A("1.042")*A("1.001")
    single_lo=g2*A(".998")*A(".994")
    single_hi=G2*A("1.05")*A("1.006")
    assert lo>A(turn[0]) and hi<A(turn[1])
    assert single_lo>A(grav[0]) and single_hi<A(grav[1])
    print("%2d  %.6f .. %.6f      %.6f .. %.6f   "%(
        q,float(lo),float(hi),float(single_lo),float(single_hi)),turn,grav)
for i in range(3):
    assert A(table[i][1][0])>A(table[i+1][1][1])
    assert A(table[i][2][1])<A(table[i+1][2][0])
print("Both tests separate all four models with the stated measurement budgets.")
lowMax=A("1.05")*A("1.30")*A(".152")*A(".7")*w/2
highMin=A(".998")*A(".149")*A("1.3")*w/2
assert lowMax<A(".00033") and highMin>A(".00033")
report("J upper bound at amplitude 0.7",lowMax)
report("J lower bound at amplitude 1.3",highMin)
print("J = 0.00033 occurs in every model by continuity.")

# One finite quadrature implementation with an additional ramp derivative cap.
assert A(2)*A.pi()*A("1.3")/w < 5000
assert sc(-2,x0)[1]<A("1.03")
assert cap*(A(1)/8+A(1)/16)+2*cap**3<82
derivative=A(".076")*5000+A("1.03")*3*cap+cap/4+(end+W)*82+cap/4
assert derivative <435
assert 435*(1+cap/A("2.3"))<1100
assert cap**2+A("1e-9")<12 and A("2.3")**2-A("1e-9")>5
lipschitz=A(1)+2*A(12)/5+A(144)/25
assert lipschitz<12
assert A("1e-17")*4096**2<A("1e-9")
length=A(".0041")
assert length>W
meter=length*(12*A("1e-9")).sqrt()
quad=1100*length**2/(2*32768)
assert meter<A("4.5e-7") and meter+quad<A("8e-7")
report("Error of one finite quadrature including raw noise",meter+quad)
