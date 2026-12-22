"""Linear symplectic check of a before/after momentum comparison on a free chain."""
import numpy as np
from scipy.linalg import eigh
from math import pi,sqrt
from numpy.polynomial.legendre import leggauss

n=16
d=np.diff(np.eye(n+1),axis=0)[:,:-1]
A=d.T@np.diag(np.linspace(1,2,n))@d
B=np.linspace(1,1.8,n)
om2,V=eigh(np.sqrt(B[:,None]*B)*A)
om=np.sqrt(om2)
w=np.r_[np.ones(7),np.linspace(.8,0.,6),np.zeros(3)]
h=V.T@(w/np.sqrt(B))
C=w@A@w
T=3.
def advance(t):
    c,s=np.diag(np.cos(om*t)),np.diag(np.sin(om*t))
    return np.block([[c,s/om],[-s*om,c]])
zero=np.zeros(n)
p=np.r_[zero,h]
R=advance(T)
symp=np.kron(np.array([[0,1],[-1,0]]),np.eye(n))
D=np.diag(np.r_[om2,np.ones(n)])
assert np.linalg.norm(R.T@D@R-D)<1.e-12
incoming=R.T@p
displacement=symp@incoming
assert np.linalg.norm(R@displacement-symp@p)<1.e-12
assert abs(displacement@D@displacement-C)<1.e-12
def source(k):
    x,u=leggauss(k)
    return sum(advance(T*(1-t)/2)@np.r_[zero,(1-t*t)**3*V[2,:]]*b*T/2 for t,b in zip(x,u))
v=source(32)
assert max(abs(v-source(64)))<1.e-12
print("Chain size",n,"D form %.9f   source offset %.9f"%(C,p@v))
kappa=1.75
worst=0
for j in range(11):
    X=np.sin(np.arange(2*n)+.5*j)
    q0=.7*j
    pc=-1.+.2*j
    x1=X-kappa*pc*displacement
    q1=q0-kappa*(incoming@X)
    x2=R@x1+v
    q2=q1+kappa*(p@x2)
    x3=x2+kappa*pc*symp@p
    worst=max(worst,np.max(abs(x3-(R@X+v))),abs((q2-q0)/kappa-p@v))
assert worst<1.e-12
print("Eleven displacements, field and pointer errors below 1e-12")
for sigma in [.1,.01,.0001]:
    paid=.5*(1/(2*sigma))**2*(displacement@D@displacement)
    assert abs(paid*sigma**2-C/8)<1.e-11
    print("sigma %.4g   intermediate energy %.7g   scaled %.9f"%(sigma,paid,paid*sigma**2))
t=sqrt(4747)
sig=2.e-5*(.001*t*(1-.000096))**2/t
cost=4*pi/(1/4.1-1/4.25)
print("clock example: peak increment lower %.8g   time displacement SD lower %.8g"%
      (cost/(8*sig**2),1/(2*sig*t)))
