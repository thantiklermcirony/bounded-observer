"""Checks of incremental phase compatibility, a four-wire memory and the sky identity."""
import numpy as np
from math import pi,sqrt,cos,sin
from scipy.integrate import quad
def integrate(f,lo,hi):
    return quad(f,lo,hi,epsabs=2e-13,epsrel=2e-13,limit=200)[0]
def close(x,y,t=2e-10):
    assert np.allclose(x,y,atol=t,rtol=t),(x,y)
J=np.array([[0.,-1.],[1.,0.]])
I=np.eye(2);I4=np.eye(4)
JA=np.kron(J,I);JB=np.kron(I,J)
minus=(I4+JA@JB)/2
for K in [JA,JB]:close(K@K,-I4)
def rot(K,t):return cos(t)*I4+sin(t)*K
print('single path mismatch by joint phase / pi: aligned, uncorrelated rms, reversed')
for r in (.0,.25,.5,1.,1.5,2.):
    t=r*pi
    # Branch angles a,b for the first increments, a+t,b+t after the other load.
    a=.25;b=-.41
    paths=rot(JB,b+t)@rot(JA,a)-rot(JA,a+t)@rot(JB,b)
    close(paths.T@paths,4*sin(t)**2*minus)
    errs=[np.linalg.norm(paths@p,'fro')/np.linalg.norm(p,'fro') for p in (I4-minus,I4,minus)]
    print('%.2f'%r,*('%.7f'%val for val in errs))
# A family of positive homogeneous loads. A and B share the same profile.
def bump(x):return 64*(x*(1-x))**3 if 0<x<1 else 0.
delta=.001
c=2/sqrt(3.)
def roots(v):
    return [sqrt(1+v+delta*n*bump(v-1)) for n in range(3)]
def second(v):
    a,b,d=roots(v)
    j=delta*bump(v-1)
    return -2*c*j*j/(v*(a+b)*(b+d)*(a+d))
def single(v):
    a,b,d=roots(v)
    return c*delta*bump(v-1)/(v*(a+b))
def direct(v):
    a,b,d=roots(v)
    return c*(a-2*b+d)/v
m=integrate(second,1,2);w=integrate(single,1,2)
close(m,integrate(direct,1,2),1e-15)
print('per unit S: single %.12g joint %.12g'%(w,m))
Z=np.diag([0.,1.])
H=np.array([[1.,1.],[1.,-1.]])/sqrt(2)
def wire(A,j):
    return np.kron(np.kron(np.eye(2**j),A),np.eye(2**(3-j)))
def copy_gate(j,k):
    p=wire(Z,j)
    return np.eye(16)-p+p@wire(np.array([[0.,1.],[1.,0.]]),k)
def gate(psi,P,t):
    close(P@P,P);close(P.T,P)
    return psi+(np.exp(-1j*t)-1)*(P@psi)
def reflection(psi,U):return gate(psi,(np.eye(16)-U)/2,pi)
for scale in (.25,.5,1.,2.):
    S=-pi*scale/m
    phi=S*w
    joint=S*m
    psi=np.eye(16,dtype=complex)[0]
    for i in range(2):psi=reflection(psi,wire(H,i))
    n=np.array([(j>>3)+((j>>2)&1) for j in range(16)])
    psi*=np.exp(-1j*(phi*n+joint*(n==2)))
    for i in range(2):
        psi=gate(psi,wire(Z,i),(-phi)%(2*pi))
    two=psi.reshape(4,4)[:,0].reshape(2,2)
    conc=2*abs(np.linalg.det(two))
    close(conc,abs(sin(joint/2)))
    psi=reflection(psi,wire(H,1))
    for i in range(2):psi=reflection(psi,copy_gate(i,i+2))
    out=abs(psi.reshape(4,4))**2
    close(np.trace(out),1.)
    same=out[:,0].sum()+out[:,3].sum()
    close(same,(1+sin(joint/2)**2)/2)
    print('S %.4f joint/pi %.3f concurrence %.7f equal memories %.7f'%(S,joint/pi,conc,same))
    # Check a calibration gate using its physical load in a disjoint volume interval.
    # Integrated reduced phase is exactly pi via rationalized root difference.
    def pulse(v):
        q=pi*(35/16)*bump((v-.5)*4)*4
        base=S*sqrt(1+v)/v
        inc=2*base*q/c+(q/c)**2
        return c*inc/(sqrt(base**2+inc)+base)
    close(integrate(pulse,.5,.75),pi)
# Separately compute the mixed phase and the transverse slope difference.
# V0=r_d=rho0=1, z = v^(-1/3) - 1. f = 2 sqrt((rho+L)/3).
z0,z1,z2=.510,1.321,2.33
L=2.1
vol=lambda z:(1+z)**(-3)
def tent(z):return max(0.,min((z-z0)/(z1-z0),(z2-z)/(z2-z1)))
def d(z):return sqrt(3/((1+z)**3+L))
def avg(i,j):return integrate(d,i,j)/(j-i)
sky=avg(z1,z2)-avg(z0,z1)
def parts(f):return integrate(f,vol(z2),vol(z1))+integrate(f,vol(z1),vol(z0))
def gh(v):return tent(v**(-1/3)-1)/v**2
def curv(v):return -c/(4*(1/v+L)**1.5)
target=3*parts(lambda v:gh(v)*curv(v))
close(sky,target)
print('model sky %.9f direct derivative %.9f'%(sky,target))
# Smooth hidden-charge counterlaw F=f(rho)+k*(rho-U/V)^2 with U=1 initially.
# Both background history and its single-clock derivatives are unchanged.
k=-target/(6*parts(gh))
for h in (1e-3,1e-4,1e-5):
    def cross(v):
        g=sqrt(gh(v));s=1/v+L
        # integrate all four square-root energies, rationalize twice for small differences
        a,b,e=sqrt(s),sqrt(s+h*g),sqrt(s+2*h*g)
        return -2*c*g*g/((a+b)*(b+e)*(a+e))
    q=3*parts(cross);qalt=3*parts(lambda v:cross(v)+2*k*gh(v))
    assert abs(q-target)<5*h and abs(qalt)<5*h
    print('load %.5f base %.8f hidden %.8f'%(h,q,qalt))
print('hidden coefficient %.10f'%k)
print('mixed sky response with hidden charge %.9f'%abs(3*parts(lambda v:gh(v)*(curv(v)+2*k))))
