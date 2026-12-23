"""R74 finite meter. Symbolic identities, outward enclosures, small Fourier diagnostic."""
from flint import arb as A, ctx
import sympy as sp
import numpy as np

ctx.prec = 200
one = A(1)
pi = A.pi()
x, y, z, c, u = sp.symbols("x y z c u", positive=True)
D = lambda x,y:(x-y)/(x+y)
assert sp.simplify(D(x,y) + D(y,z) - D(x,z)*(1 + D(x,y)*D(y,z)))==0
assert sp.simplify(2*c*x/(c*x+c*y)-2*c*y/(c*x+c*y)-2*D(x,y))==0
p, r = 1, u*(1+z)/2
for j in range(1,13):
    assert sp.simplify(r.subs(z,x*x) - x**j*sp.chebyshevt(j,u*(x+1/x)/2))==0
    p,r = r,sp.expand(u*(1+z)*r-z*p)
print("Shares, composition and window recurrence through degree 12 passed.")

def meter(name,J,N,m,P,pang,ea,target,range_bound,smax,expected,limit):
    eps = A('4.75e-7')
    assert range_bound < P/3
    assert smax**2*(P/3)**3/12 < A('1e-9')
    assert 475+24+1 == 500
    assert P/3 + A('5e-7') < P/2
    n=N-m+1
    assert 1<=m<=N<J
    assert 8*(J//8-1)<J
    beta=one/(pi*eps/P).cos()
    peak=(n*beta.acosh()).cosh()
    tail=(N+1)/(m*peak**2)
    assert tail<target
    ang=A(J).sqrt()/((J//8)*(pi*ea/pang).sin())**8
    joint=(2*ang+tail.sqrt())**2
    assert joint<limit
    b=(4*pi*eps/P).cos()
    print(name, "J",J,"N",N,"Chebyshev degree",n,"box size",m)
    for left,imin in zip((-one/2,-one),expected):
        assert left<b and b<1
        argument=(2-left-b)/(b-left)
        threshold=(2/target-3).acosh()/argument.acosh()
        assert imin-1<threshold and threshold<imin
        assert A(N)/imin < (A('2.65') if left>-one else A('2.30'))
        print("  lower real threshold",threshold.str(11),"integer minimum bound",imin)
    gain=2*pi*N/P
    print("  normalized span chi C s",gain.str(12))
    print("  comparison probability ceiling",tail.str(10))
    print("  maximum retained overlap at target failure",(2*(target*(1-target)).sqrt()).str(10))
    print("  joint probability ceiling",joint.str(10))
    return gain

# Original write coefficients and uniform signal guard.
d=2*one/147
e=2*one/161
front=one
for i in range(10,17):
    front*=2*(64+i)*one/(129+2*i)
K=d*(1-front)
H=d*(d/e*front**2-1)/2
assert K>A(".00060") and H>0
record_max=K/4+H/16+A("2.5e-8")
rg=meter("Record",2**16,8192,168,one/2000,one/125,A('1e-5'),
         A('1e-18'),record_max,one,(3108,3588),A('2e-18'))
B=one/1024
print("  required chi at C=B/2",(2*rg/B).str(12))
print("  lower chi for signed calibration",(4*pi*3108/(B*(one/2000))).str(12))
print("  sufficient relative differential gain error allowance",
      (A("2.4e-8")/(one/6000)).str(10))
# Normalized Bridge inequalities are asymptotic input assumptions.
bridge_max=A(".06")/4+A(".01")/32+A("1.8e-6")
bg=meter("Bridge",2**23,860160,20941,one/16,one/1000,A("2e-8"),
         A("1e-15"),bridge_max,one/64,(325766,376162),A("8e-16"))
print("  chi h^4 / a",(2*bg).str(12))
print("  sufficient relative differential gain error allowance",
      (A("2.4e-8")/(one/48)).str(10))
for count in (4048,8096,16192):
    h=one/count
    a=one+one/8+one/253+3*h/2
    scale=h/a
    chi=2*bg*a/h**4
    print("  illustrative 1/h",count,"chi",chi.str(10),
          "absolute noise allowance",(A("2.4e-8")*scale).str(10))
    assert abs(chi*(h**3/2)*scale-bg)<A("1e-45")

# Non-certifying numerical check at small width. Prepare amplitudes by polynomial
# recursion, sense the two positive shares and Fourier-read both occupations.
def demo():
    J,N,m=256,90,11
    tol=.035
    beta=1/np.cos(np.pi*tol)
    p=np.ones(1)
    q=beta*np.ones(2)/2
    for _ in range(1,N-m+1):
        p,q=q,np.convolve(q,[beta,beta])-np.pad(p,(1,1))
    coeff=np.convolve(q,np.ones(m))
    assert len(coeff)==N+1
    coeff=coeff/np.linalg.norm(coeff)
    l=np.arange(N+1)
    chi=2*np.pi*N
    def run(g,response):
        X=2*np.exp(g)/(1+np.exp(g))
        Y=response*(2-X)+(1-response)*X
        phase=chi*(X*l/N+Y*(1-l/N))
        return np.abs(np.fft.ifft(coeff*np.exp(-1j*phase),n=J))**2*J
    ceiling=(N+1)/(m*np.cosh((N-m+1)*np.arccosh(beta))**2)
    for g in [-.17,-.004,0,.03,.23]:
        p=run(g,1)
        assert abs(p.sum()-1)<1e-12
        delta=(np.arange(J)/J-2*np.tanh(g/2)+.5)%1-.5
        assert p[np.abs(delta)>=tol].sum()<ceiling+1e-12
        assert np.max(np.abs(run(g,0)-run(0,0)))<1e-12
    print("Small numerical Fourier test passed, including exact-compensation control.")
demo()
