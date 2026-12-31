"""R527. Purely numerical cross-check of the elliptic billiard identity."""
from math import cos, sin, pi, sqrt
from scipy.integrate import quad
from scipy.special import ellipk, ellipkm1, ellipe, ellipj
from scipy.optimize import brentq

def check(L,v):
    rho=.5-1/L
    def pars(t):
        g2=(1-v*v)+(v*sin(t))**2
        q=(v*sin(t))**2/g2
        return sqrt(g2),1-q,ellipkm1(q)
    def root(t):
        # F_t(t) after the substitution sin u = sin t sin w.
        g,m,K=pars(t)
        step=quad(lambda w:cos(w)/sqrt((1-sin(t)**2*sin(w)**2)*(v*v+(1-v*v)*sin(w)**2)),
                  0,pi/2,epsabs=1e-12,epsrel=1e-12)[0]
        return g*step-2*K/L
    t=brentq(root,1e-18,pi/2-.01,rtol=2e-15,xtol=1e-20)
    g,m,K=pars(t)
    assert 0<m<1 and abs(K-ellipk(m))<1e-6
    phi=pi/2-t
    F=quad(lambda u:1/sqrt(1-m*sin(u)**2),0,phi,epsabs=1e-12,epsrel=1e-12)[0]
    E=quad(lambda u:sqrt(1-m*sin(u)**2),0,phi,epsabs=1e-12,epsrel=1e-12)[0]
    assert abs(F/K-2*rho)<1e-9
    beta=2*cos(t)-2*g*E+4*rho*g*ellipe(m)
    step=2*K/L
    b=[ellipj(K-j*step,m)[:2] for j in range(L+1)]
    score=sum(x*X+v*y*Y for (x,y),(X,Y) in zip(b,b[1:]))
    assert abs(score-(L/2)*beta)<1e-8
    if L==6:
        H=1+v*v
        d=sqrt(H*H-3*v*v)
        assert abs(score-2*sqrt(3)*(H+d)/sqrt(H+2*d))<1e-9
    return score
if __name__=='__main__':
    for L in (4,6,8,10,12,14,16):
        for v in (.6,.7,.8,.9,.95,.99):
            score=check(L,v)
            if v==.8:print('L',L,'v',v,'score',f'{score:.6f}')
    print('42 comparisons and 6 three-setting checks. No experimental data.')
