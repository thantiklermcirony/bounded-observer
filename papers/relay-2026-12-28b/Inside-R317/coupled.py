"""R317. Common units, exact split, integration and the control coefficients."""
import numpy as np
from math import pi, sqrt, cos, sin

assert __debug__

def block(a,b,p,Omega):
    U=np.array([[sqrt(p),sqrt(1-p)],[sqrt(1-p),-sqrt(p)]])
    T=U.T@np.diag([a,b])@U
    mu,d,nu=T[0,0],T[0,1],T[1,1]
    assert abs(d*d-(a-mu)*(mu-b))<1.e-13
    assert abs((mu-d*d/nu)-1/(p/a+(1-p)/b))<1.e-13
    assert abs(Omega*nu+Omega*mu-Omega*(a+b))<1.e-13
    for y in (0.,.25,.7):
        f=y*Omega*nu
        q=-nu*d*Omega**2/(nu**2*Omega**2-f*f)
        force=mu+d*q
        assert abs(force-1/(p/a+(1-p)/b)+d*d/nu*y*y/(1-y*y))<1.e-13

def moments(n,trial):
    # Cubic midpoint sums on [0,pi]^3 with n points per full axis.
    d=4*np.sin(pi*(np.arange(n//2)+.5)/n)**2
    r=d[:,None]+d
    h=(d[:,None]-d)**2
    e=J=K=M=T=0.
    table=np.zeros(len(trial))
    for a in d:
        u=np.sqrt(r+a)
        c=1.-a/4
        y=r**2/u**3
        e+=u.sum()
        J+=(y*c/u**2).sum()
        K+=y.sum()
        M+=(y*c*a/u**4).sum()
        T+=(h*c*a/u**7).sum()
        table+=np.array([(u*s/(u+s)).sum() for s in trial])
    vol=(n//2)**3
    return np.array([e,J,K,M,T])/vol,table/vol

for a in (.25,.5,1.,2.):
    for b in (.125,.9,1.,2.):
        for p in (.05,.3,.5,.95):
            for omega in (.03125,.5,2.,8.):
                block(a,b,p,omega)
print("256 two-layer blocks and three frequencies each passed.")
s=np.array([.01,.125,.5,1.,2.,8.,128.])
prev=None
for n in (32,64,128,256):
    c,k=moments(n,s)
    e,J,K,M,T=c
    assert np.all(k>=e*s/(sqrt(12)+s)) and np.all(k<np.minimum(e,s))
    assert np.all(np.diff(k)>0)
    print("grid %3d   e=%.9f   K(1)=%.9f   J=%.9f"%(n,e,k[3],J))
    if prev is not None:
        assert abs(k[3]-prev)<.025/n**2
    prev=k[3]
long=e/12-J/4
xx=-e/12-J/4+(K+10*M)/16
shear=-e/16+5*T/8
assert shear<0 and xx<0 and long>0
print("Scaled leading coefficients. All include the clock ground term.")
print("  gap          PP          PI          II          Px          xx          hh")
for gap,w in zip(s,k):
    pi_term=e/4-3*gap/4
    px_term=long-gap/4
    assert abs(px_term-pi_term/3+J/4)<1.e-13
    print(f"{gap:7.3f}"+"".join(" %11.7f"%v for v in (-w/12,pi_term,-e/8,px_term,xx,shear)))
print("Gap cancelling Px %.8f would give PI %.8f, with II unchanged."%(4*long,e/4-3*long))
print("Clock-independent mixed difference Px - PI/3 = %.8f."%(-J/4))
assert abs((e/4-3*long)-3*J/4)<1.e-13
