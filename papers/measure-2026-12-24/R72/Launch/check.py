"""Two arriving geodesic pulses. Arb inequalities and characteristic diagnostics."""
from flint import arb as A,ctx
import numpy as np
from scipy.integrate import cumulative_trapezoid
ctx.prec=192
a=lambda x:A(str(x))
w=A(1)/32768
L=a(1.1)
H=a(1.8)
assert (1+A.pi()-a(3.35)*w)/a(2.75)>a(1.4)
assert (1+A.pi())/a(2.75)<a(1.61)
assert a(.85)*(1+A.pi()).sqrt()<H
assert a(3.35)-2>L
assert 8*a(2.75)*a(.85)**2/(w*4096**2)<a(.032)
assert a(2)*A.pi()<a(6.3)
z=w/4
e=z*(2*a(.85)+(a(6.3)/w+L)*z*L*H+L*H)
eps=a(.00007)
assert e<eps
clock=eps*L+a(.35)**2*z*H
assert clock<a(.00015)
assert a(.85)*a(.25)+a(.00015)<a(.228)
assert a(.75)*a(.50)-a(.00015)>a(.362)
dt=(a(.358)-a(.232))/(a(.85)+eps)
rise=(a(.75)-eps)*dt
assert rise>a(.11)
# Compare A2 B2-A1 B1 using the smaller observed component at the first trigger.
diff=((a(.358)-a(.232))*a(.358)+a(.11)*a(.228))/a(1.61)-L*w/a(1.4)**2
assert diff>a(.043)
assert a(.85)**2<a(.724)
upper=a(.362)*a(.724)/a(1.4)
assert upper<a(.188)
geom=L**2*2*H*eps/a(1.4)+2*a(.724)*a(.00015)/a(1.4)+L*w/a(1.4)**2
assert geom<a(.0005)
assert 2*(upper+a(.0005))+a(.10)<a(.48)
assert a(.48)**2/2<a(.12)
angle=2*(eps/a(.75)).asin()
assert angle<a(.00030)
print("Arb 192. End ray error",e.str(10),"integrated ray error",clock.str(10))
print("True area increment lower",diff.str(10),"maximum area",upper.str(10))
print("Per rectangle weight error",geom.str(10),"angle error",angle.str(10))
# Weighted leading curvature minus a signed phase contrast.
Dmin=a(.043)
base=2*(a(.001)+a(.12)*(Dmin+a(.001)))+2*a(.00030)
score=(base+2*a(.001)+2*a(.0002))/(Dmin-a(.0002))
assert score<a(.37)
print("Uniform score error including instrument tolerances",score.str(10))
print("Guaranteed distance to nearest wrong rounding boundary exceeds 0.13.")
# Gravitational local invariants. Direct check of all three inverse quantities.
import sympy as sp
t=sp.Symbol("t",positive=True)
gtt,gxx,gtx=sp.symbols("gtt gxx gtx")
st=1/(4*t)+t*(gtt+gxx)/2
sx=t*gtx
tid=-1/(4*t**2)+(gxx-gtt)/2
for j in (-1,1):
    assert sp.simplify(2*(st-1/(4*t)+j*sx)/t-gtt-gxx-2*j*gtx)==0
assert sp.simplify(-2*(tid+1/(4*t**2))-gtt+gxx)==0
print("Gravity-to-ray inversion algebra passed.")
def ramp(a):
    z=np.minimum(1,np.maximum(0,np.minimum(a,2-a)*2))
    return z**3*(10+z*(-15+6*z))
def integrate(z,d,ax):
    return cumulative_trapezoid(z,dx=d,axis=ax,initial=0.)
def run(q,v1,v2,skew,offset,n):
    # Solve in a parallel frame on padded characteristic data. Shifted arrivals
    # are read along b=a+offset. These are diagnostics, not interval proofs.
    d=1/n
    r=np.arange(-n//2,round(1.15*n)+1)*d
    a1,b1=r[:,None],r[None,:]
    t=1+np.pi+((a1+b1)/2-3.175)*float(w)
    eta=float(w)/4/t
    P0=v1*ramp(a1)
    Q0=v2*ramp(b1)*np.exp(1j*(np.pi/2+skew))
    P,Q=P0,Q0
    for _ in range(12):
        omega=integrate(2.75*q*np.imag(np.conj(P)*Q)/t,d,1)
        gamma=integrate(omega,d,0)
        rot=np.exp(1j*gamma)
        P,Q=P0-integrate(eta*Q,d,1),np.conj(rot)*(Q0-integrate(eta*P*rot,d,0))
    assert np.max(abs(integrate(2.75*q*np.imag(np.conj(P)*Q)/t,d,1)-omega))<2e-10
    offsetint=int(round(offset*n))
    assert abs(offsetint*d-offset)<1e-8
    p,beta,td=[np.diagonal(array,offsetint) for array in (P,Q,t)]
    i,j=(integrate(abs(y),d,0) for y in (p,beta))
    low=np.minimum(i,j)
    indices=np.where((low>.21)&(low<.38))[0]
    assert low[-1]>.36
    area=2.75*i*j/td
    dot=np.real(np.conj(p[indices])*beta[indices])/abs(p[indices]*beta[indices])
    angle=np.arcsin(dot)
    I=np.interp([.23,.36],low[indices],area[indices])
    C=np.interp([.23,.36],low[indices],angle)
    return (C[1]-C[0])/(I[1]-I[0])
tests=[(.8,.8,0.,0.),(.75,.85,-.10,.35),(.85,.75,.10,-.35),(.83,.76,.09,.15)]
for q in (1,0,-1,-2):
    row=[]
    for vals in tests:
        coarse=run(q,*vals,80)
        fine=run(q,*vals,160)
        assert abs(coarse-fine)<.001 and abs(fine-q)<.37
        row.append(fine)
    print("Curvature %+d   estimated"%q,*["%+.5f"%v for v in row])
print("Two resolutions, four arrival settings and four curvatures passed.")

# The polarization counterfeit. A signed dot product supplied at launch.
assert a(.25)+a(.36215)/a(.8)<a(.71)
assert (a(.8)*(a(.73)-a(.25)))**2/a(1.4)<a(.11)
assert 2*a(.724)*a(.00015)/a(1.4)<a(.00016)
fake=(2*(a(.00030)+a(.00016)+a(.001))+a(.0002))/(Dmin-a(.0002))
assert fake<a(.08)
print("Flat hidden-polarization counterfeit. Error from false unit label below",fake.str(9))
