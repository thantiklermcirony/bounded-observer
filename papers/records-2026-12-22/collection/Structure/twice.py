"""Algebraic and rational checks. The numerical illustration uses an auxiliary
cold background for both the source and response. The sign proof in Forced.md
uses the actual, oscillating background and is independent of the illustration."""
from fractions import Fraction as F
import numpy as np
from scipy.integrate import solve_ivp
from transfer import C,A,w,Y
from math import sqrt,log

def coeff(n):
    ell=n*(n+2)
    lam=2*n*(2*n+2)
    grad=ell-lam//2
    tf=F(grad*(grad-2))-F(ell**2,3)
    assert grad==-n*n and tf==F(2*n*n*(n-1)**2,3)
    for chi in [F(2,3),F(1),F(5),F((n+3)**2,3)]:
        d=ell+3*(chi-1)
        val=(9*chi**2*tf+2*chi*(ell-3)**2*grad)/d**2
        assert val==2*chi*n*n*(n-1)**2*(3*chi-(n+3)**2)/d**2
    a=F(2*n*n*(n-1)**2*((n+3)**2-3),ell**2)
    assert a>0
    return a,a*ell/lam

def bounds():
    assert coeff(2)[0]==F(11,4)
    for n in [*range(2,101),106,190,191,47433,32104579]:
        coeff(n)
    # e between 2.7 and 2.72 by the exponential series with a geometric tail
    s=sum(F(1,i) for i in (1,1,2,6,24,120))
    assert F('2.7')<s<s+F(1,720)*F(7,6)<F('2.72')
    eps=F('4.4e-7')
    assert (1+F('1.5')*eps)*(1+F('4.6')*eps)-1<7*eps
    d=(F('4.6')+F(500,3))*eps+F('5e-10')
    assert d*(1+7*eps)/(1-d)+7*eps<F('.00009')
    lo,hi=F('.52'),F('.54')
    assert lo**2*Y*(C*(1+F('.00003'))+A/1060**3)<1
    assert hi**2*Y*C*(1-F('.00003'))>1
    assert (hi*15)**2*F('2.72')*F('.001')<F('.43')**2
    assert lo*F('.57')*(1-1/F('2.7'))/2>F('.09')
    assert F('.09')**2/2>F('.001')
    assert hi**2*F('2.72')/4<F('.45')**2
    assert lo*F('.55')*(1-1/F('2.7'))/2>F('.089')
    assert F('.089')**2/2>F('.004')*hi**2*9/4
    assert F(3,2)*C/(C+A/1060**3)>1
    assert F('2.72')**2<10 and (1-1/F('2.7')**2)/2>F('.4')
    assert F('.4')*F('.004')-F('.00009')>F('.0015')
    assert s>F('2.71')
    assert F('2.72')**3*F('.22')**2<1 and F('2.71')**4*F('.02')>1
    assert F('1.71')-F(4,3)*F('.78')+F('.98')/4>F('.91')
    assert F(9)-F(4,3)*F('.96')+F(1,4)<8
    assert (hi/F('2.5'))**2*8<F('.374')
    assert hi**2*F('1.72')*F('.03')<F('.123')**2
    assert (lo/F('2.5'))**2*F('.91')*F('.877')**2>F('.03')
    assert F('.174')**2>F('.03') and F('1.65')**2>F('2.72')
    assert (lo*F('.85')-hi*F('1.65')*F('.03'))*3>2*F('.174')+F('.5')
    assert F('.03')/F('.374')>F('.08')
    assert F('.4')*F('.08')-F('.00009')>F('.0319')
    assert (1+F('4.6')*eps)*30**4*Y/(6*10**22*C)<F('5e-10')
    print('Projection, source budgets and strengthened 0.0319 bound passed.')
    print('n=2: negative coefficient -11/4, beta=11/12.')
    assert coeff(2)[1]==F(11,12)
def illustrative(n):
    k0=sqrt(float(w)*n*(n+2))
    beta=float(coeff(n)[1])
    def rhs(t,U):
        r,z,p,s,I=U
        y=Y*np.exp(-t)
        H2=float(A)+float(C)*y**3
        u=k0*y/np.sqrt(H2)
        rho=1.5*float(C)*y**3/H2
        src=beta*z*z
        return u*z,-2*z-u*r,-p+rho*s,p-rho*s+src,src
    sol=solve_ivp(rhs,[0,log(10)],(1,0,0,0,0),method='DOP853',atol=1e-16,rtol=2e-12,dense_output=True)
    assert sol.success
    r,z,p,s,I=sol.y[:,-1]
    assert abs((1-r*r-z*z)/4-I/beta)<1.e-10
    assert abs((p+s-I)/beta)<1.e-11
    assert p/I>.0319 and sol.sol(1)[4]/I>.08
    return k0,I,p,p/I

if __name__=='__main__':
    bounds()
    print('Illustration only. Cold expansion substituted in both source and response.')
    print('   n      input k      integral I      induced P        P/I')
    for n in (2,315,3161,6323,15810,31621,47433):
        print('%5d %12.7f   %12.6g   %12.6g %10.6f'%((n,)+illustrative(n)))
