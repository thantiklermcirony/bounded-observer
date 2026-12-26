"""Reproducible complex mode integration. No fitting parameters."""
import numpy as np
from scipy.integrate import quad, solve_ivp
from math import sin,cos,pi,sqrt,exp
import cmath

def profile(name,t):
    if name=='square':return 1.
    if name=='bump':
        if t<=0 or t>=1:return 0.
        return exp(8-2/(t*(1-t)))
    if name=='sine':return 8/3*sin(pi*t)**4
    if name=='skew':return (1-cos(2*pi*t))*(1+.7*sin(2*pi*t))
    raise ValueError(name)

def transfer(nu,T,M,name='sine'):
    area=quad(lambda t:profile(name,t),0,1,epsabs=1.e-13)[0]
    def ode(t,y):
        V=M*profile(name,t/T)/(area*T)
        return [y[1],-(nu**2+V)*y[0]]
    result=solve_ivp(ode,(0.,T),[1+0j,-1j*nu],method='DOP853',rtol=2.e-12,atol=2.e-14,max_step=T/60.)
    assert result.success
    f,g=result.y[:,-1]
    a,b=(f+1j*g/nu)/2,(f-1j*g/nu)/2
    assert abs(abs(a)**2-abs(b)**2-1)<1e-9
    return a,b # endpoints, phases chosen locally

def lab(x,y,z,L,m,R,delta):
    s=delta/(2*R*L)
    area=delta*m/(2*L)
    d=(x-y)*(x+z)
    T=L/sqrt(d)
    M=area/sqrt(d)
    nu=s*sqrt(d)*(y+z)/(2*(x-y))
    return s,area,T,M,nu,s*(x+z)/(x-y)

if __name__=='__main__':
    for j in range(1,9):
        k=sqrt((j*pi)**2-1.)
        a,b=transfer(k,1,1,'square')
        assert abs(b)<1e-10
    print('8 exact blind frequencies, unit square potential.')
    s,I,T,M,nu,h=lab(1.5,1.,1.,1.,1.,2.,.25)
    print('s %.6f, area %.6f, companion %.6f, TM %.6f, nu T %.6f'%(s,I,h,T*M,nu*T))
    for name in ['square','sine','bump','skew']:
        a,b=transfer(nu,T,M,name)
        area=quad(lambda t:profile(name,t),0,1)[0]
        first=quad(lambda t:profile(name,t)*np.exp(-2j*nu*T*t),0,1,complex_func=True)[0]*M/area
        exact=-2j*nu*b*cmath.exp(-1j*nu*T)
        assert abs(exact-first)<=M*T*M/(1-T*M)
        assert abs(b)>M/(4*nu)>1/16
        print('%-6s |beta| %.8f   first %.8f   sign/phase residual %.8f   bound %.8f'%
              (name,abs(b),abs(first)/(2*nu),abs(exact-first),M*T*M/(1-T*M)))
    for a in [.5,1.,3.]:
        for k in [.2,.5,1.,1.5,2.]:
            T=1.25
            ref=a*abs(sin(T*sqrt(k*k+a)))/(2*k*sqrt(k*k+a))
            assert abs(abs(transfer(k,T,T*a,'square')[1])-ref)<1.e-10
    print('15 square-pulse comparisons passed.')
    for D in [2,4,8,12]:
        def step(t,y):
            return [y[1],-(1.+2/np.cosh(t)**2)*y[0]]
        sol=solve_ivp(step,[-D,D],[1+0j,-1j],method='DOP853',rtol=1e-12,atol=1e-14)
        assert sol.success
        f,g=sol.y[:,-1]
        print('truncated transparent pulse, half-width %2d  |beta| %.4e'%(D,abs(f-1j*g)/2))
    assert abs(f-1j*g)<1e-8
