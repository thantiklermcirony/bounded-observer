"""Check the observables directly on 16x16 scattering matrices."""
import numpy as np
from math import pi,sqrt,cosh
from itertools import product
if not __debug__:raise RuntimeError("Enable assertions")
kron=np.kron
I=np.eye(2)
Z=np.diag([1.,-1.])
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])
z,x,y=kron(Z,Z),kron(I,X),kron(Z,Y)
id4,id16=np.eye(4),np.eye(16)
def swap(i,j):
    return id16.reshape([2]*8).swapaxes(i,j).reshape(16,16)
P,Q=swap(0,2),swap(1,3)
def matrix(theta):
    return (theta*id16-1j*pi*P)@(theta*id16-1j*pi*Q)/(theta**2+pi**2)
def state(c):
    return (id4+c*z)/4
def traceout(b):
    return np.trace(b.reshape((4,4,4,4)),axis1=1,axis2=3)
def mean(o,b):
    return np.trace(o@b).real
def check(a,b):
    assert np.max(np.abs(a-b))<3e-12,(a,b)
def bell(b,q):
    ops=[(-z+q*y)/sqrt(1+q*q),(-z-q*y)/sqrt(1+q*q)]
    return mean(kron(z,ops[0]+ops[1])+kron(x,ops[0]-ops[1]),b)
def run():
    rng=np.random.default_rng(512)
    print("r  memory_factor  D  CHSH  dephased_same_axes  energy/m")
    for r in (0.01,.25,.5,sqrt(.6),.95):
        theta=pi*sqrt(r/(1-r))
        u=matrix(theta)
        check(u.conj().T@u,id16)
        contracted=(id16-P)@(id16-Q)
        vector=id16-1j*pi/theta*(P@Q)+1j*pi/(theta-1j*pi)*contracted
        check(u,vector*theta*(theta-1j*pi)/(theta**2+pi**2))
        for s in (-1,1):
            for _ in range(24):
                a=rng.standard_normal((4,4))+1j*rng.standard_normal((4,4))
                b=a@a.conj().T
                b/=np.trace(b)
                c=mean(z,b)
                out=u@kron(b,state(s))@u.conj().T
                q=1-r
                check(mean(kron(z,id4),out),r*r*c+q*q*s)
                check(mean(kron(id4,z),out),q*q*c+r*r*s)
                for l,t in ((0,3),(1,2)):
                    op=np.diag([(-1.)**(bits[l]+bits[t]) for bits in product([0,1],repeat=4)])
                    check(mean(op,out),q*r*(c+s))
        for a,b in product(range(4),repeat=2):
            vec=u[:,4*a+b]
            slow=traceout(np.outer(vec,vec.conj()))
            distribution=np.zeros(4)
            for i,j in product([0,1],repeat=2):
                new=((a if i else b)&2)+((a if j else b)&1)
                distribution[new]+=(r if i else 1-r)*(r if j else 1-r)
            check(slow,np.diag(distribution))
        b=state(0.)
        g=0.
        for s in [1]*40+[-1]*40+[1,-1]*20:
            b=traceout(u@kron(b,state(s))@u.conj().T)
            g=r*r*g+(1-r*r)*s
            check(b,state(g*(1-r)/(1+r)))
        oldfresh=kron(state(1),state(-1))
        out=u@oldfresh@u.conj().T
        k=sqrt(r*(1-r))
        D=mean(kron(z,id4),out)
        S=bell(out,k)
        diag=np.diag(np.diag(out))
        check(D,2*r-1)
        check(mean(kron(z,z),out),-1.)
        check(mean(kron(x,y),out),k)
        check(S*S+D*D,5.)
        check(bell(diag,k),2/sqrt(1+k*k))
        check(traceout(out),traceout(diag))
        print(*(f"{v:.8f}" for v in (r,r*r,D,S,bell(diag,k),cosh(theta))))
    t=sqrt(.6)
    h=32/75
    g=0.
    fast=thin=state(0)
    for s in rng.choice([-1,1],200):
        def send(b,r):
            u=matrix(pi*sqrt(r/(1-r)))
            return traceout(u@kron(b,state(s))@u.conj().T)
        fast=send(fast,t)
        thin=(1-h)*thin+h*send(thin,.25)
        g=.6*g+.4*s
        check(fast,state(g*(1-t)/(1+t)))
        check(thin,state(g*.6))
    print("visibility (continuous, intermittent)",format((1-t)/(1+t),".9f"),"0.600000000")
    print("mean energy per slot/m (incident particles only)",format(cosh(pi*sqrt(t/(1-t))),".6f"),format(h*cosh(pi/sqrt(3)),".6f"))
    mixed=0.
    mk=md=0.
    for d,w in [(pi/2,.35),(pi,.65)]:
        u=matrix(d)
        mixed+=w*(u@oldfresh@u.conj().T)
        mk+=w*pi*d/(pi*pi+d*d)
        md+=w*(d*d-pi*pi)/(d*d+pi*pi)
    mixedS=bell(mixed,mk)
    check(mixedS,2*sqrt(1+mk*mk))
    check(mean(kron(z,id4),mixed),md)
    assert 4<mixedS*mixedS+md*md<5
    print("two gaps  CHSH, D, CHSH^2+D^2",*(format(v,".9f") for v in (mixedS,md,mixedS**2+md**2)))
    print("All matrix comparisons passed.")
if __name__=="__main__":run()
