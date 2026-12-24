"""Independent 70-decimal matrix and action checks of the leading schedule.
Even-power series through order 14 on the echo. Compare to direct quadrature.
This tests the forward phases. It is not an eigenvalue solver."""
import mpmath as m
from fractions import Fraction as F
from math import factorial as fact
if not __debug__:raise ValueError('enable assertions')
m.mp.dps=70
pi=m.pi
ii=m.j
def b(t):return 64*t**3*(1-t)**3
def moment(n):return F(60*64**n*fact(3*n)**2,fact(6*n+1))
assert moment(2)==F(20480,1001)
def real(x):return m.mpf(x.numerator)/x.denominator
C={n:m.binomial(m.mpf('.5'),n)*real(moment(n)) for n in range(2,15,2)}
counts=range(-8,9)
omega=m.exp(2*pi*ii/17)
X=m.matrix([[omega**(j*k)/m.sqrt(17) for k in counts] for j in counts])
assert m.norm(X.T-X)<1e-60 and m.norm(X.H*X-m.eye(17))<1e-60
assert m.norm(X**4-m.eye(17))<1e-60
# spectral projectors and a real symmetric logarithm
K=m.zeros(17)
for root,t in [(1,0),(-1,pi),(ii,-pi/2),(-ii,pi/2)]:
    proj=(m.eye(17)+X/root+X**2/root**2+X**3/root**3)/4
    assert m.norm(proj-proj.apply(m.re))<1e-60
    K+=t*proj
assert m.norm(m.expm(-ii*K)-X)<1e-59
for j in counts:
    A=X.H*m.diag([omega**(j*k) for k in counts])*X
    for l in counts:
        for k in counts:
            assert abs(A[l+8,k+8]-int((l-k-j)%17==0))<1e-60
    columns=set()
    for k in counts:
        level=(j+k+8)%17-8
        for a in range(-9,9):
            ans=level if a==-9 else (-9 if a==level else a)
            columns.add((level,ans))
            if k==0 and a==-9:assert (level,ans)==(j,j)
    assert len(columns)==306
print('All 17 translations and 5202 full permutation columns passed.')
def ramp(t):return t**4*(35+t*(-84+t*(70-20*t)))
assert all(ramp(F(t,100))+ramp(F(100-t,100))==1 for t in range(101))
assert abs(2*m.quad(lambda t:m.cos(pi*ramp(t)/2)**2,[0,1])-1)<1e-62
print('The symmetric two-unit trigger integrates to one.')
for s in (1,2,100):
    P=2**40*s*s
    eps=1/m.sqrt(P)
    lam=16*pi*m.sqrt(2)/(17*P*eps*real(moment(2)))
    def phi(z,q=0):
        base=1+m.mpf(q)/(2*P)
        return 2*P*m.sqrt(2*base)*sum(v*(z/base)**k for k,v in C.items())
    err=m.mpf(0)
    for q in (-1024,0,1024):
        base=1+m.mpf(q)/(2*P)
        z=eps+8*lam
        direct=60*P*m.sqrt(2)*m.quad(lambda t:m.sqrt(base+b(t)*z)+m.sqrt(base-b(t)*z)-2*m.sqrt(base),[0,1])
        assert abs(phi(z,q)-direct)<1e-47
        for j in counts:
            for l in counts:
                x,y=eps*j/8,lam*l
                err=max(err,abs(phi(x+y,q)-phi(x)-phi(y)+2*pi*j*l/17))
    assert err*s*s<m.mpf('5e-8')
    print('s=%3d    worst sampled echo phase error  %.10g'%(s,float(err)))
print('PASS')
