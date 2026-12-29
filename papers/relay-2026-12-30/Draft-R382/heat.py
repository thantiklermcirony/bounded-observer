"""Closed finite models of passive first response, work and loss of passivity."""
from math import pi, cos, sqrt, sin
import numpy as np

def bracket(a,b):
    return a@b-b@a

def norm(a):
    return np.linalg.norm(a,ord=2)

def solve(n):
    def site(i,m):
        return np.kron(np.eye(2**i),np.kron(m,np.eye(2**(n-1-i))))
    x=[site(i,np.array([[0.,1.],[1.,0.]])) for i in range(n)]
    z=[site(i,np.diag([1.,-1.])) for i in range(n)]
    e=[.6*x[i]+.24*z[i]+.19*((z[i-1]+z[(i+1)%n])@z[i]) for i in range(n)]
    h=sum(e)
    assert norm(bracket(e[0],e[1]))>.1
    levels,U=np.linalg.eigh(h)
    p=np.exp(-.83*(levels-levels.min()))
    p/=sum(p)
    rho=(U*p)@U.T
    gaps=levels[None,:]-levels[:,None]
    mass=p[:,None]-p[None,:]
    w=np.divide(mass,gaps,out=np.zeros_like(gaps),where=abs(gaps)>1e-10)
    assert w.min()>=0
    def measure(a):
        return np.trace(rho@a).real
    def step(a,b,t):
        ha,haU=np.linalg.eigh(h-b*a)
        op=(haU*np.exp(-1j*t*ha))@haU.T
        state=op@rho@op.conj().T
        return state, np.trace((state-rho)@h).real
    def curv(a):
        return norm(bracket(a,bracket(h,a)))
    def forms(ops):
        k=np.array([[measure(bracket(a,bracket(h,b))) for b in ops] for a in ops])
        m=np.array([U.T@a@U for a in ops])
        assert np.max(abs(k-np.einsum('iab,ab,jab->ij',m,w*gaps**2,m)))<1e-9
        assert np.linalg.eigvalsh(k).min()>-1e-9
        return k
    u=np.ones(n)/sqrt(n)
    angle=2*pi*np.arange(n)/n
    for name,ops in (("energy",e),("spin",z)):
        K=forms(ops)
        if name=="energy":
            assert np.max(abs(K@u))<1.e-10
        C=sum(ops)
        b=.4
        t0=.075
        W=step(C,b,t0)[1]/n
        M=norm(bracket(h-b*C,bracket(h-b*C,bracket(h-b*C,h))))/(b*b*n)
        assert abs(W-b*b*t0**2*(u@K@u)/2)<=b*b*t0**3*M/6+1.e-12
        print("%d %6s  cost %.8f  pulse work per site %.9f"%(n,name,abs(u@K@u),abs(W)))
        for mode in (1,2):
            v=np.cos(mode*angle)/sqrt(n)
            y=np.sin(mode*angle)/sqrt(n)
            L=(v[:,None]-v)**2+(y[:,None]-y)**2
            loss=(abs(K)*L).sum()/2
            assert v@K@v+y@K@y<=u@K@u+loss+1.e-10
            a=sum(t*r for t,r in zip(v,ops))
            am=U.T@a@U
            chi=(w*am**2).sum()
            F=v@K@v
            assert F>0 and chi>0
            bound=(pi/3)*sqrt(chi/F)
            for t in np.linspace(.02,2.3,35)*bound:
                R=(w*am**2*(1-np.cos(t*gaps))).sum()
                assert R<.5*chi+1.e-9 or t>=bound
                assert R<=(t*t/2)*F+1.e-9
            B=sum(t*r for t,r in zip(y,z))
            Ka,Kb=curv(a),curv(B)
            cab=norm(bracket(a,B))
            for strength in (-1.,.1,.8):
                for t in (.12,.7,2.):
                    state,E=step(a,strength,t)
                    dA=np.trace((state-rho)@a).real
                    dB=np.trace((state-rho)@B).real
                    J=np.trace(state@(1j*bracket(h,a))).real
                    assert abs(E-strength*dA)<1.e-10
                    assert J**2<=2*Ka*E+1.e-10
                    assert -1e-10<=E<=Ka*strength**2*t*t/2+1e-10
                    assert abs(dB)<=abs(strength)*(cab*t+sqrt(Ka*Kb)*t*t/2)+1.e-10

def sharp():
    # Unit gap, unit transverse probe, one ground-state spin at each site.
    chi,F=2.,2.
    t=pi/3
    assert abs(2*(1-cos(t))-chi/2)<1e-12
    need=(pi/3)**2*chi/t**2
    assert abs(need-F)<1.e-12
    h,tau=.4,.3
    work=4*h*h/(1+4*h*h)*sin(sqrt(1+4*h*h)*tau/2)**2
    M=2*sqrt(1+4*h*h)
    assert M*tau<1.5*need
    cert=h*h*tau*tau*need/4
    assert work>=cert
    print("Sharp example: required %.6f actual %.6f work >=%.6f observed in model %.6f"%
          (need,F,cert,work))
    # Finite opposite settings on four independent spins, no slope supplied.
    s=.05
    v=np.array([1.,-1.,1.,-1.])/2
    x=np.array([[0.,1.],[1.,0.]])
    def read(field):
        y=0.
        for vi in v:
            d,U=np.linalg.eigh(np.diag([0.,1.])-field*vi*x)
            state=(U*np.exp(-1j*d))@U[0,:]
            y+=vi*np.vdot(state,x@state).real
        return y
    Q=(read(s)-read(-s))/(2*s)
    assert abs(Q-2*(1-cos(sqrt(1+s*s)))/(1+s*s))<1e-12
    allowance=(4/3)*s*s*sum(abs(v))**4
    assert abs(Q-2*(1-cos(1.)))<=allowance
    for loss,minimum in [(0.,.00623),(.01,.00616)]:
        lower=2*(Q-allowance-loss)
        assert M*tau<=1.5*lower
        floor=h*h*tau*tau*lower/4
        assert minimum<floor<=work
        print("Finite quotient %.8f allowance %.8f extra loss %.2f floor %.8f"%
              (Q,allowance,loss,floor))
    # Direct sum of a normal unit-gap and inverted double-gap pair.
    w=np.array([4/3,-1/3])
    g=np.array([1.,2.])
    assert abs(sum(w*g*g))<1.e-12 and abs(sum(w)-1)<1.e-12
    assert abs(sum(w*(1-np.cos(pi*g)))-8/3)<1.e-12
    print("Nonpassive example: curvature 0, static 1, response at pi = 8/3.")

if __name__=='__main__':
    assert __debug__
    for n in [4,5,6]:
        solve(n)
    sharp()
    print("Spectral and local costs, 420 time checks and 108 nonlinear drives passed.")
    print("Synthetic finite Hamiltonians only.")
