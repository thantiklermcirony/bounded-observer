"""Sharp feasibility of linear and quadratic responses of a bounded Gaussian selector."""
from shell import state, B
from math import sqrt, pi, exp, log, inf
from scipy.special import ndtri
from scipy.optimize import brentq
import numpy as np
def phi(x):return exp(-x*x/2)/sqrt(2*pi)
def xphi(x):return 0 if abs(x)==inf else x*phi(x)
def ceiling(p):return phi(ndtri(p))
def interval(p,c):
    # lowest second moment at fixed mass p and first moment c
    cap=ceiling(p)
    if c>=cap-1e-13:return -ndtri(p),inf
    if c<=-cap+1e-13:return -inf,ndtri(p)
    def fun(q):return phi(ndtri(q))-phi(ndtri(min(1,q+p)))-c
    a=brentq(fun,0,1-p,xtol=1e-15)
    l,u=ndtri(a),ndtri(min(1,a+p))
    assert abs(phi(l)-phi(u)-c)<2e-10
    return l,u
def limits(p,c):
    assert abs(c)<=ceiling(p)+1e-12
    l,u=interval(p,c)
    a,b=interval(1-p,-c)
    return xphi(l)-xphi(u),xphi(b)-xphi(a)
def threshold(p):
    if p>.5:return threshold(1-p)
    if p==.5:return ceiling(p)
    return brentq(lambda c:limits(p,c)[0],0,ceiling(p),xtol=1.e-14)
def need(p,s,b,c):
    u=p*b/c
    if u*s>=1:return inf
    return u*u/(1-(u*s)**2)
def table(p=.1,s=.2,b=B):
    J=need(p,s,b,ceiling(p))
    rows=[]
    for a in [1,1.025,1.05,1.1,1.2,1.4,1.6,2,2.4,2.8,3.2,4,5,6,8,12,16,24,32,64]:
        score=a*J
        rho=s*sqrt(score/(1+s*s*score))
        c=p*b*s/rho
        lo,hi=limits(p,c)
        rows.append([a,score,rho,c,lo* (rho/s)**2/p,hi*(rho/s)**2/p])
    return rows
def checks():
    print('F rms 0.2, first coefficient %.5f. Gaussian record precision per F.'%B)
    print('p       J min    J for zero quadratic    ratio')
    for p in (.01,.05,.1,.2,.3,.4,.5,.7,.9):
        a=need(p,.2,B,ceiling(p))
        b=need(p,.2,B,threshold(p))
        print('%.2f   %.7g    %.7g   %.7g'%(p,a,b,b/a))
    print('p=.1: J/Jmin     J         rho      first raw      B2min        B2max')
    rows=table()
    for i in (0,3,5,7,9,11,14,19):print('%10.3f   %.7f %.7f  %.7f   %.7f  %.7f'%tuple(rows[i]))
    J=rows[0][1]
    J2=need(.1,.2,B,threshold(.1))
    print('Epoch y      growth    precision in local density for linear, for no quadratic')
    for y in (10600,1060,100,10,3,1.51):
        d=state(-log(y))[0]
        print('%8.2f   %.9f    %.8g   %.8g'%(y,d,J/d**2,J2/d**2))
    # Discrete independent linear programs test the two extremal interval constructions.
    from scipy.optimize import linprog
    g=ndtri((np.arange(800)+.5)/800)
    tested=0
    worst=0.
    for p in (.05,.1,.4,.5,.8):
        for t in (-.9,-.5,0,.5,.9):
            c=ceiling(p)*t
            lo,hi=limits(p,c)
            assert hi>=lo
            for sg,bound in [(1,lo),(-1,hi)]:
                res=linprog(sg*(g*g-1),A_eq=np.vstack([np.ones(len(g)),g]),
                    b_eq=len(g)*np.array([p,c]),bounds=(0,1),method='highs')
                assert res.success
                err=abs(res.fun/len(g)-sg*bound)
                worst=max(err,worst)
                tested+=1
    assert worst<.003
    print('%d discrete optimization checks, maximum raw second moment difference %.7g'%(tested,worst))
if __name__=='__main__':checks()
