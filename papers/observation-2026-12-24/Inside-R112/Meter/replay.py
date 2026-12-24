"""Separate floating-point replay with scale factors and an adaptive solver."""
import numpy as np, math
from scipy.integrate import solve_ivp
from math import comb,sqrt,pi
def weights(n):
 return np.array([comb(2*n,n+i)*(1 if i==0 else 2)/4**n for i in range(n+1)])
def evolve(n=6,eta=12,mu=.001,vel=.10,final=.6,k0=10,xi=0.):
 d=weights(n);k=np.arange(n+1)*k0
 def rhs(t,y):
    a,b,c,h,i,j,F,P0=y[:8]
    u=y[8:8+n+1];v=y[8+n+1:]
    V=a*b*c; T=h+i+j
    K=d@(v*v); W=d@((k*u/b)**2)
    D=eta*W/a**2;P=P0/(1+D);Y2=1/(96*(V*F)**2);Z=1/(96*a**2)
    force=.75*mu/V
    return np.r_[a*h,b*i,c*j, -T*h+1.5*(F*Z+.2/a**2)+force,-T*i+1.5*F*W+force,
                 -T*j+1.5*D*P**2+force,-P*F,-T*P0-.5*F*(Y2+K-Z-W),v,
                 (P-T)*v-(1-eta*P**2/F/a**2)*(k/b)**2*u]
 data=np.r_[2.,sqrt(3),sqrt(3),(1/6+9/20+1/64)/2,1/12,1/12+xi,1/3,sqrt(1/36-(vel*vel+mu)/3+(4/3)*(607/1920+1/12)*xi),np.zeros(n+1),np.full(n+1,vel)]
 sol=solve_ivp(rhs,[0,final],data,method='DOP853',dense_output=True,rtol=1e-12,atol=1e-14)
 assert sol.success
 return sol.sol
def obs(sol,t,n=6,y=pi/10,k0=10):
 return (weights(n)*np.cos(np.arange(n+1)*k0*y))@sol(t)[8:8+n+1]

from scipy.integrate import quad
from scipy.optimize import brentq
def logc(sol,t):
    return np.log(sol(t)[2]/sqrt(3))
def contrast(sol):
    R=[]; S=[]
    for i in range(6):
        def rate(t):return 1/np.prod(sol(t)[:3])
        a,b=i/10,(i+1)/10
        r=quad(rate,a,b)[0]
        R.append(quad(lambda t:t*rate(t),a,b)[0]/r)
        S.append((logc(sol,b)-logc(sol,a))/r)
    def slope(j):return (S[j+1]-S[j])/(R[j+1]-R[j])
    return slope(1)-slope(4)
def residual(sol,eta,ts):
    y=sol(ts)
    a,b,c,h,i,j,F,m=y[:8]
    u,v=y[8:15],y[15:]
    K=weights(6)@(v*v); W=weights(6)@((np.arange(7)[:,None]*10*u/b)**2)
    D=eta*W/a**2; P=m/(1+D)
    V=a*b*c
    rho=.001/V+.5*(P*m+F*(1/(96*(V*F)**2)+K+W+1/(96*a*a))+.2/a**2)
    return np.max(abs(h*i+i*j+j*h-1.5*rho))
if __name__=='__main__':
    ts=np.linspace(.555,.565,101)
    for e in (0,6,12):
        sol=evolve(eta=e)
        p=contrast(sol)
        print('eta %d   l1 %.11f   l2 %.11f   contrast %.10f'%(e,logc(sol,.1),logc(sol,.24),p))
        assert residual(sol,e,np.linspace(0,.6,601))<2e-13
        if e in (0,12):
            X=np.array([obs(sol,ts,y=pi/10+shift) for shift in np.linspace(-.003,.003,31)])
            L,U=(.0112,.0126) if e==0 else (.0080,.0094)
            assert L<X.min() and X.max()<U
            assert abs(p-(0 if e==0 else .0014559895))<1e-10
            print('field samples %.9f to %.9f'%(X.min(),X.max()))
    true=evolve(eta=12)
    def match(xi):return logc(evolve(eta=0,xi=xi,final=.24),.24)-logc(true,.24)
    xi=brentq(match,0,.00005,xtol=1e-15)
    twin=evolve(eta=0,xi=xi,final=.24)
    print('other launch %.11f   earlier difference %.11f'%(xi,logc(twin,.10)-logc(true,.10)))
    assert abs(match(xi))<2e-14 and logc(twin,.10)-logc(true,.10)>2e-6
    for e in (1,5,11):
        for x in (-4e-5,0,4e-5):
            for t,A,B in [(.1,(4.6e-8,5.3e-8),(.097,.098)),(.24,(5.1e-7,8.2e-7),(.224,.226))]:
                def mark(m,y):return logc(evolve(eta=m,xi=y,final=t),t)
                a=(mark(e+.01,x)-mark(e-.01,x))/.02
                b=(mark(e,x+1e-6)-mark(e,x-1e-6))/2e-6
                assert A[0]<a<A[1] and B[0]<b<B[1]
    print('36 independent central differences inside directed bounds')
    print('PASS')
