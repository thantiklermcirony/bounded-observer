"""R196. Curved energy shells at a single momentum. Requires only NumPy."""
import numpy as np
from itertools import product
from math import sqrt

E=sqrt(37.)
def parts(q,u):
    return np.hypot(1,2*q),np.hypot(1,(3-q)/2+u),np.hypot(1,(3-q)/2-u)

def shell(q,x):
    lo=0*q
    hi=lo+3
    assert (sum(parts(q,lo))<x).all() and (sum(parts(q,hi))>x).all()
    for _ in range(56):
        t=(lo+hi)/2
        under=sum(parts(q,t))<x
        lo=np.where(under,t,lo)
        hi=np.where(under,hi,t)
    u=(lo+hi)/2
    a,b,c=parts(q,u)
    assert abs(a+b+c-x).max()<1e-13
    d=((3-q)/2+u)/b-((3-q)/2-u)/c
    assert (d>0).all() and (d<2).all()
    return u,d
sites=np.array([[0,0],[2.7,.1],[.4,.6],[1.3,-.9],[1.7,1.5]])
def patch(x,n=100):
    z,w=np.polynomial.legendre.leggauss(n)
    q=1+.25*z
    u,d=shell(q,x)
    k=np.column_stack((np.tile(q,2),np.r_[u,-u]))
    return k,.09*.25*np.tile(w/d,2)
def gram(k,wt,scale=1):
    F=np.exp(1j*scale*k@sites.T)*np.sqrt(wt[:,None])
    return F.conj().T@F
k,wt=patch(E)
for s in (1,.2,.04):
    eig=np.linalg.eigvalsh(gram(k,wt,s))
    assert eig[0]>0
    print("Site scale %.2f. Estimated patch eigenvalues %.4e to %.4e."%(s,eig[0],eig[-1]))
for x in np.linspace(E-.2,E+.08,29):
    k,wt=patch(x,40)
    B=gram(k,wt)
    k2,wt2=patch(x,75)
    assert np.linalg.norm(B-gram(k2,wt2))<1.e-12
    assert np.linalg.eigvalsh(B)[0]>1.e-7
print("29 regular levels. Two quadratures agree on the patch Gram matrix.")

# Independent check of the finite inequality in a weighted discretization.
rng=np.random.default_rng(1963)
n=7
levels=np.linspace(E-.08,E+.08,n)
M=[patch(x,n) for x in levels]
U=np.vstack([np.exp(1j*k@sites.T)*np.sqrt(w[:,None]*.16/n) for k,w in M])
K0=np.repeat(levels,2*n)
for eta in (.08,.02,.001):
    z=E+1j*eta
    R=U/(z-K0[:,None])
    B=R.conj().T@R
    b=np.linalg.eigvalsh(B)[0]
    assert b>0
    for scale in (0.,.01,.5,3.,100.):
        for j in range(4):
            L=rng.normal(size=(5,5))+1j*rng.normal(size=(5,5))
            C=scale*(L+L.conj().T)
            c=rng.normal(size=5)+1j*rng.normal(size=5)
            y=np.linalg.solve(np.diag(z-K0)-U@C@U.conj().T,U@c)
            d=c+C@U.conj().T@y
            assert np.linalg.norm(y-R@d)<1e-8
            q=1+np.linalg.norm(C,2)*np.linalg.norm(U.conj().T@R,2)
            assert np.vdot(y,y).real>=b*np.vdot(c,c).real/q**2
print("60 finite scattering tests. Direct solves, effective source and score ceiling agree.")

# Algebraic zero on all outgoing paths. Example on a finite momentum grid.
def poly(q,u):
    a,b,c=parts(q,u)
    # Expand the radical-free polynomial independently by pairing signs.
    A,B,C=a*a,b*b,c*c
    D=E*E+A-B-C
    return (D*D+4*E*E*A-4*B*C)**2-16*D*D*E*E*A
def remaining(q,u):
    abc=parts(q,u)
    return np.prod([E-sum(t*r for t,r in zip(s,abc))
                    for s in product((-1,1),repeat=3) if s!=(1,1,1)],axis=0)
k,wt=patch(E,40)
q,u=k.T
assert abs(poly(q,u)).max()<1.e-7
q,u=rng.normal(size=(2,199))
K=sum(parts(q,u))
assert np.allclose(poly(q,u),(E-K)*remaining(q,u),rtol=1.e-9,atol=1.e-7)
g=np.exp(-.5*((q-1)**2+u*u))/1.e6
v=poly(q,u)*g
y=remaining(q,u)*g
e=E-v@y
H=np.diag(np.r_[e,K])
H[0,1:]=v
H[1:,0]=v
psi=np.r_[1.,y]
assert np.linalg.norm(H@psi-E*psi)<1.e-11
print("Polynomial cancellation verified on both arcs and in a 200-state Hamiltonian.")
