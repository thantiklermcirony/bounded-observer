"""Analytic margins and numerical checks of the identical-data trial."""
from math import pi, sqrt, sin, cos, fsum
from fractions import Fraction as F
K=10**12
def speed(w,g):
    v=sin(w)**4
    return sqrt(1+g*v/(1+g*v/K))
def table(g,n):
    """Composite trapezoid plus monotone half-gap for each prefix (apart from roundoff)."""
    step=pi/(2*n)
    y=[1/speed(step*i,g) for i in range(n+1)]
    assert all(x>=z for x,z in zip(y,y[1:]))
    t=[0.]
    for i in range(n): t.append(t[-1]+step*(y[i]+y[i+1])/2)
    return t,step*(1-y[-1])/2
def trace(g):
    t,_=table(g,4096)
    return [g,*t[::32]]
def main():
    p=F(314159,100000)
    lam=F(500,K)
    assert F(157,100)<p/2 and F(7,30)*F(22,7)<F(734,1000)
    assert 1+25/(1+lam)>25
    assert 2*400/(1+lam)>799 and K*lam**2*25/4<F(2,10**6)
    assert 20*lam*1601/(2*p)<F(255,10**8)
    assert lam*1601/(2*p)<F(13,10**8)
    assert F(66,100000)+F(255,10**8)+F(1,10**7)<F(67,100000)
    print('K lambda     log area to pi/2    half gap    lower test curvature at mark')
    for g in (0,400,425,450,475,500):
        t,h=table(g,131072)
        print('%8d       %.8f       %.2g       %.6f'%(g,t[-1],h,2*g/(1+g/K)))
        if g:assert t[-1]+h<.734
        else: assert abs(t[-1]-pi/2)<1e-10
    # Independent integration with no quadrature of the separated formula.
    # X_s is transported by its own geodesic equation.
    from scipy.integrate import solve_ivp
    for g in [0,400,440,500]:
        def rhs(s,y):
            w,v,x=y
            a=4*sin(w)**3*cos(w)
            return v,g*a*x*x/2,-(g/K)*a*v*x/(1+g/K*sin(w)**4)
        def cross(s,y):return y[0]-pi/2
        cross.terminal=True
        sol=solve_ivp(rhs,(0,2),[0,1,1],rtol=1e-12,atol=1e-14,events=cross,method='DOP853')
        assert sol.status==1
        t,h=table(g,32768)
        assert abs(sol.t[-1]-t[-1])<h+1e-10
        # x=X_s/sqrt(K), avoiding large subtraction in energy.
        for w,v,x in sol.y.T:
            assert abs((1+g/K*sin(w)**4)*x-1)<1e-13
            assert abs(v-speed(w,g))<1e-8
    print('Rational margins and independent geodesic integrations passed.')
if __name__=='__main__':main()
