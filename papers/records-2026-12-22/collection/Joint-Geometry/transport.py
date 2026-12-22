"""Adversarial checks for Blank, Four and Circuit. Numerical examples, no external data."""
import numpy as np
from scipy.integrate import solve_ivp
from math import sqrt,pi
a=.4
def bad(q,W):
    return (q+a*W)*(1+a*(q+a*W))-q
def good(q,W):
    return q*np.sqrt((1+2*W)/(1+q*q))
def goodW(q,W):
    return np.sqrt((1+q*q)/(1+2*W))
# Flat x-line. X=t=0, c=-1, active q=0 and no other spatial currents.
x=np.array([1.,.1,.01,.001])
W=x*x/2
energy=.5*(a*W)**2+W
q0=np.sqrt(2*(1-energy))
assert min(q0)>0 and np.allclose(q0*q0/2+energy,1)
L=x*bad(0,W)
N=np.sqrt(L[0]/L)
assert max(abs(L*N*N-L[0]))<1e-12 and bad(0,0)==0
print('Flat line, x and required normalized lapse for the failed example')
for i,j in zip(x,N):
    print('%.3f %.6f'%(i,j))
# Equal spatial loads at the tetrahedral centre.
k=np.array([[1.,1,1],[1.,-1,-1],[-1.,1,-1],[-1.,-1,1]])/sqrt(3)
n=np.array([1.,-1,0])/sqrt(2)
q=.3
assert np.linalg.norm(k.sum(axis=0))<1e-12 and abs(n@k[0])<1e-12
assert abs(np.linalg.det(k[:3]-k[3])-16/3**1.5)<1e-12
assert abs(np.linalg.det(np.column_stack([np.full(4,good(q,.5)),k])))>.1
def flux(t,fn):
    grad=k.copy()
    grad[0]+=t*n
    w=(grad**2).sum(axis=1)/2
    return fn(q,w)@grad
def ok(q,w):
    return good(q,w)*goodW(q,w)-q
step=1e-5
for fn in (bad,ok):
    val=n@(flux(step,fn)-flux(-step,fn))/(2*step)
    assert np.linalg.norm(flux(0,fn))<1e-12
    assert abs(val-fn(q,.5))<1e-9
    print('Tetrahedron, %s, divergence change %.8f'%(fn.__name__,abs(val)))
def T(d):
    return (good(d,9/32)+good(-d,1/8)+2*good(.3,.5))/4
dT=(T(step)-T(-step))/(2*step)
assert abs(dT-(1.25-sqrt(1.25))/4)<1e-10
print('Nonlinear law, transfer derivative %.8f. Free law 0.'%dT)
# Circle with E(0,W)=a W + a^3 W^2. Test both transverse derivatives of L
# by central differences of the actual constructed gradient fields at q_i=0.
Ngrid=512
s=np.arange(Ngrid)*2*pi/Ngrid
amp=.35
delta=.05
def data(y):
    p=amp*np.cos(y[:,None]+2*pi*np.arange(3)/3)
    E=bad(0,.5)+delta*p
    w=2*E/(a+np.sqrt(a*a+4*a**3*E))
    sides=E*np.sqrt(2*w-p*p)
    A,B,C=sides.T
    ux=(C*C-A*A-B*B)/(2*A)
    uy=np.sqrt(B*B-ux*ux)
    v=np.stack([np.stack([A,ux,-A-ux],axis=1),
                np.stack([0*A,uy,-uy],axis=1)],axis=2)/E[:,:,None]
    perp=v[:,0,::-1]*np.array([1.,-1.])
    perp/=np.linalg.norm(perp,axis=1)[:,None]
    H=perp[:,:,None]*perp[:,None,:]/E[:,0,None,None]
    return p,v,H
p,v,H=data(s)
L0=1.5*amp**2*delta
J=np.concatenate([p[:,:,None],v],axis=2)
assert min(abs(np.linalg.det(J)))>1e-3
_,plus,Hp=data(s+step)
_,minus,Hm=data(s-step)
dv=(plus-minus)/(2*step)
dH=(Hp-Hm)/(2*step)
def ring(r,bent):
    u=J.copy()
    u[:,:,0]+=dv@r
    if bent:
        u[:,0,0]+=.5*((dH@r)*r).sum(axis=1)
        u[:,0,1:]+=H@r
    e=bad(0,(u*u).sum(axis=2)/2)
    return (e[:,:,None]*u).sum(axis=1)
assert np.max(abs(ring(np.zeros(2),False)-np.array([L0,0,0])))<1e-12
def div(bent):
    # L^s is constant on the loop, so its longitudinal derivative vanishes.
    return sum((ring(r,bent)-ring(-r,bent))[:,j+1]/(2*step)
        for j,r in enumerate(step*np.eye(2)))
d=div(True)-div(False)
assert max(abs(d-1))<1e-7
print('Loop: %d points, circulating flux %.8f, divergence shift %.7f.'%(Ngrid,L0,d.mean()))
print('Required log-return difference %.5f. Single-valued return requires zero.'%(-pi*d.mean()/L0))
# Fixed-load clock ratio. beta=gamma=1, q=.2, 2W=1, q0=1, c=-2.
q=.2
c=-2
H=.5+3*(.5*(q+a/2)**2+.5)
def geom(x):
    g=.01+.24*x
    b=1/np.sqrt(1-g*g)
    L=g*.24/(1-g*g)
    R=-4*.24**2*(1+2*g*g)/(1-g*g)**2-2*L*L
    return g,b,L,R
def rhs(x,p):
    g,b,L,R=geom(x)
    z=p/4+(-R+c+H)/(2*p)
    return 1.5*q*g-2*L*(p-z)
x=np.linspace(0,1,401)
sol=solve_ivp(rhs,(0.,1.),[1.2],t_eval=x,rtol=1e-11,atol=1e-13)
p=sol.y[0]
assert sol.success and min(p)>1
g,b,L,R=geom(x)
z=p/4+(-R+c+H)/(2*p)
assert max(abs(p*p/2-2*p*z-R+c+H))<1e-12
assert max(abs(np.gradient(p,x,edge_order=2)-rhs(x,p)))<1e-5
lapse=1/(b*np.sqrt(g))
assert max(abs(b*b*lapse*lapse*g-1))<1e-12
assert abs((lapse[0]/lapse[-1])**2-26.664)<1e-10
print('Fixed load, finite segment, required clock rate ratio %.7f.'%(lapse[0]/lapse[-1]))
