"""Control-parity experiment. No laboratory data."""
from math import pi,sqrt,sin,cos,comb
from fractions import Fraction
import numpy as np
from waves import arrays,magnet

def trial(K,C,omega,times,ghz=None):
    d,V=np.linalg.eigh(K)
    assert abs(d[0])<1.e-9 and d[1]>1.e-8
    psi=V[:,0]
    cv=C@psi
    mu=np.linalg.norm(cv)
    nu=sqrt(abs(np.vdot(cv,K@cv)))
    amp=abs(V[:,1:].T@cv)**2
    assert abs(np.vdot(cv,psi))<1.e-8
    s=.1
    def evolve(A,v):
        e,U=np.linalg.eigh(A)
        return U@((U.conj().T@v)[:,None]*np.exp(-1j*e[:,None]*times))
    left=evolve(K-s*C,psi)
    right=evolve(K+s*C,psi)
    odd=(left-right)/2
    prob=np.sum(abs(odd)**2,axis=0)
    for j,t in enumerate(times):
        D=2*np.sum(amp*(1-np.cos(t*d[1:]))/d[1:])
        err=abs(np.vdot(cv,odd[:,j]).real-s*D/2)
        if ghz is not None:
            assert err<=s*s*mu*(t+nu*t*t/(2*sqrt(2)))+1.e-8
        assert prob[j]<=s*s*mu**2*t*t+1.e-9
        assert abs(prob[j]-(1-np.vdot(left[:,j],right[:,j]).real)/2)<1.e-9
    if ghz is not None and len(ghz)==4:
        # Explicit 4 control spins including all syndromes.
        m=len(K)
        n=len(ghz)
        Z=[np.kron(np.eye(2**j),np.kron(np.diag([1.,-1.]),np.eye(2**(n-1-j)))) for j in range(n)]
        full=np.kron(np.eye(2**n),K)-s*sum(np.kron(z,c) for z,c in zip(Z,ghz))
        cat=np.zeros(2**n)
        cat[0]=cat[-1]=1/sqrt(2)
        state=evolve(full,np.kron(cat,psi),).reshape(2**n,m,-1)
        parity=(state.conj()*state[::-1]).real.sum(axis=(0,1))
        assert np.max(abs((1-parity)/2-prob))<1.e-9
    return prob

def test():
    times=np.linspace(2*pi/3,5*pi/6,13)
    for shape,s,pin in [((4,),.5,.15),((6,),.5,.2),((8,),.5,.13),((2,2,2),.5,.14)]:
        n,eta,axes,ops,lap,H=arrays(shape,s)
        X,Y,Z=ops
        Hd=H-pin*magnet(eta,Z)
        p=4*sin(pi/shape[0])**2
        q=4*len(shape)-p
        om=sqrt(s*(s+1)*p*q)
        f=np.cos(2*pi*axes[:,0]/shape[0])
        f/=np.linalg.norm(f)
        controls=(f*eta)[:,None,None]*X*sqrt(p/om)
        K=(Hd-np.linalg.eigvalsh(Hd)[0]*np.eye(len(Hd)))/om
        prob=trial(K,sum(controls),om,times,controls)
        print("Small system %s S=.5 parity range %.7f %.7f"%("x".join(map(str,shape)),prob.min(),prob.max()))
    # Slow exchange paths in charge zero. Evaluate actual finite pulses.
    from itertools import combinations
    for n in (4,6,8,10):
        pos=list(combinations(range(n),n//2))
        z=np.array([[1 if i in subset else -1 for i in range(n)] for subset in pos])
        lut={tuple(a):j for j,a in enumerate(z)}
        H=np.zeros((len(z),len(z)))
        for i in range(n):
            rows=z.copy()
            k=(i+1)%n
            rows[:,[i,k]]=rows[:,[k,i]]
            H+=np.eye(len(z))
            H[np.arange(len(z)),[lut[tuple(a)] for a in rows]]-=1
        p=4*sin(pi/n)**2
        om=sqrt(512*513*p*(12-p))
        f=np.cos(2*pi*np.arange(n)/n)*sqrt(2/n)
        C=np.diag(z@f)*sqrt((n-1)*p/(2*n*om))
        pr=trial(H/om,C,om,times)
        assert pr.max()<.000031
        print("Small slow ring n=%d max %.9f"%(n,pr.max()))

def bounds():
    t=2.62
    k=.981*1.5-.02*t-.0382*t*t/2
    c=.708*t+.708**2*t*t/(2*sqrt(2))
    p=((.05*k-.01*c)/.708)**2
    q=t*t*.01*sqrt(2/10)/1024
    assert p>.00225 and q<.000031
    print("Analytical floor %.9f and ceiling %.9f"%(p,q))
    r=Fraction(225,100000)
    z=Fraction(31,1000000)
    n=3000
    fail=(1-r)**n+n*r*(1-r)**(n-1)
    err=comb(n,2)*z*z
    assert fail<Fraction(1,100) and err<Fraction(1,100)
    print("3000 runs, two-hit decision, upper errors %.8f %.8f"%(float(fail),float(err)))
    print("Verified inequalities and 104 small-graph times. No large cube simulated.")

if __name__=="__main__":
    assert __debug__
    test()
    bounds()
