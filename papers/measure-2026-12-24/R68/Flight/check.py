"""Finite bandwidth on a lifted encounter. Bounds then an independent quadrature."""
from flint import arb as A, ctx
ctx.prec=196
P=A(2**34)
B=A(1024)
q=P+A(-600).union(A(600))
a=A(1).union(A('1.01'))
def h(m): return (m*m+(q/a)**2).sqrt()
for sign in (-1,0,1):
    v=q/a**2*(1/h(P+5*sign)+1/h(2*P-5*sign))
    assert v>1 and v<A('1.17')
def gap(m):
    return 20*m/(h(m+5)+h(m-5))
assert 0<gap(2*P)-gap(P)<2
curv=1/(P-5)+1/(2*P-5)
assert curv<2/P and curv*A(104).sqrt()<16/P
s=16/P
dist=(2*A.pi()/B+s)/(1-s).sqrt()
err=((B/2)**2+25)/P
spread=A.pi()/B+2*((B/2)**2+25).sqrt()/P
loss=dist**2/2+2*err
assert spread<A('0.00307') and loss<A('0.00005')
print("Arb 196 bits. Lifted path, common momentum width",int(float(B)))
print("Individual rms displacement from meeting / L <",spread.str(12))
print("Envelope L2 difference bound",dist.str(12),"single phase remainder",err.str(12))
print("Overlap error bound",loss.str(12),"pointer probability error bound",(loss/2).str(12))
# Numerical comparison from the launch amplitude. Work only with energy
# differences, using (E1^2-E2^2)/(E1+E2) rather than subtraction.
from scipy.integrate import solve_ivp
from numpy.polynomial.legendre import leggauss
import numpy as np
P=float(P)
d0=(np.sqrt(2)+np.sqrt(5))/2**14
def ode(t,y):
    a,b,H,J,X,U,V=y
    f,g=np.hypot(1,1/a),np.hypot(2,1/a)
    rho=(f+g)/(2**14*a*b*b)
    p=(1/f+1/g)/(2**14*a**3*b*b)
    return (a*H,b*J,-H*(H+2*J)+(rho+p)/2,-J*(H+2*J)+(rho-p)/2,
            (1/f+1/g)/a**2,1/f,2/g)
def contact(t,y):return y[4]-1
contact.terminal=True
o=solve_ivp(ode,(0,1),[1.,1.,np.sqrt(d0/3),np.sqrt(d0/3),0.,0.,0.],events=contact,
            method="DOP853",rtol=1e-13,atol=1e-15,dense_output=True)
assert o.status==1
T=o.t[-1]
af=o.y[0,-1]
phi=10*(o.y[5,-1]-o.y[6,-1])
def delta(q,d,a):
    return sum((20*m*j-d*(2*q+d)/a**2)/
        (np.hypot(m+5*j,q/a)+np.hypot(m-5*j,(q+d)/a)) for m,j in [(P,1),(2*P,-1)])
def v(q,j):
    return q/af**2*(1/np.hypot(P+5*j,q/af)+1/np.hypot(2*P-5*j,q/af))
def offset(u):
    q=P+u
    d=0.
    for _ in range(4):d=d+delta(q,d,af)/v(q+d,-1)
    assert np.max(np.abs(delta(q,d,af)))<2e-13
    return d
def overlap(B,n):
    x,w=leggauss(n)
    lower=-B/2
    for _ in range(4): lower=-B/2-offset(lower)
    if lower>=B/2:return 0j
    radius=(B/2-lower)/2
    u=lower+radius*(x+1)
    d=offset(u)
    q=P+u
    jac=v(q,1)/v(q+d,-1)
    a=o.sol((x+1)*T/2)[0]
    phase=d+(delta(q[:,None],d[:,None],a)@w)*T/2
    def g(t):return np.sqrt(2/B)*np.cos(np.pi*t/B)
    return radius*np.dot(w,g(u)*np.sqrt(jac)*g(u+d)*np.exp(1j*phase))
for width in (1,8,64,1024,4096):
    z=overlap(width,64)
    assert abs(z-overlap(width,32))<1e-12
    assert abs(z)<=1+1e-13
    print("width %4d  contrast %.10f  P(-) %.10f"%(width,abs(z),(1-z.real)/2))
    if width==1: assert z==0
    if width==1024:
        assert abs(z-np.exp(1j*phi))<float(loss)
        print("complex overlap %.12f %+.12fi, ideal P(-) %.10f"%(z.real,z.imag,(1-np.cos(phi))/2))
