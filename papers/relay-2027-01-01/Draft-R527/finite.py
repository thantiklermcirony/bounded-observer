"""Binary chain optimum via the integral coordinate and independent optimization."""
from math import sqrt, pi, sin, cos, tanh, atanh
import numpy as np
from scipy.optimize import brentq, minimize
from scipy.integrate import quad
from scipy.special import ellipkm1
from scipy.stats import binom

def optimum(V,L):
    if V==0: return np.r_[np.zeros(L),pi]
    if V==1: return np.linspace(0,pi,L+1)
    D=sqrt(1-V*V)
    def integral(t):
        st=sin(t)
        step=quad(lambda w: cos(w)/sqrt((V**2+D**2*sin(w)**2)*
                    (1-st**2*sin(w)**2)),0,pi/2,epsabs=1e-12,epsrel=1e-12)[0]
        a=V*st
        b=sqrt(a*a+D*D)
        return L*step-2*ellipkm1((a/b)**2)/b
    t=brentq(integral,1e-23,pi/2-1e-4,xtol=1e-26,rtol=1e-14)
    h=lambda z: 1/sqrt((V*sin(t))**2+(D*sin(z))**2)
    half=quad(h,0,pi/2,epsabs=1e-12,epsrel=1e-12)[0]
    arc=lambda u: quad(h,0,u,epsabs=1e-12,epsrel=1e-12)[0]
    left=[0.]+[brentq(lambda u: arc(u)-2*half*j/L,0,pi/2,
                        xtol=1e-18) for j in range(1,L//2)]
    assert abs(left[1]-t)<1e-11
    return np.array(left+[pi/2]+[pi-x for x in reversed(left)])

def cost(x,v):
    z=np.cos(x)
    s=np.sin(x)
    return np.sum(1-z[1:]*z[:-1]-v*s[1:]*s[:-1])/2

def check(x,v):
    L=len(x)-1
    z,s=np.cos(x),np.sin(x)
    key=s[1:]*s[:-1]+v*z[1:]*z[:-1]
    assert max(key)-min(key)<1e-9
    assert min(np.diff(x))>0
    D=sqrt(1-v*v)
    upper=L*sin(pi/(2*L))**2+(1-v)*L*cos(pi/L)/4
    if D:
        upper=min(upper,D+(1-D)*(1-tanh((L//2-1)*atanh(D))))
    r=(1+D)/(1-D)
    floor=D+(1-D)/(2*sum(r**k for k in range(L//2)))
    assert floor-1e-10<=cost(x,v)<=upper+1e-10
    def fun(t):
        y=np.r_[0,t,pi]
        c,s=np.cos(y),np.sin(y)
        g=(s[1:-1]*(c[:-2]+c[2:])-v*c[1:-1]*(s[:-2]+s[2:]))/2
        return cost(y,v),g
    assert max(abs(fun(x[1:-1])[1]))<1e-9
    best=10**9
    for t in [np.linspace(0,pi,L+1)[1:-1],*[rng.uniform(0,pi,L-1) for _ in range(3)]]:
        result=minimize(fun,t,jac=True,bounds=[(0,pi)]*(L-1),method='L-BFGS-B',
                        options={'ftol':1e-15,'gtol':1e-10,'maxiter':3000})
        assert result.fun>=cost(x,v)-1e-9
        best=min(best,result.fun)
    assert abs(best-cost(x,v))<1e-8,(v,L,best,cost(x,v))

rng=np.random.default_rng(526)
count=0
for L in (4,6,8,10,12,16):
    for V in (.2,.45,.6,.8,.91,.96,.99,.999,1.):
        check(optimum(V,L),V)
        count+=1
print(count,'binary cases with 4 independent direct searches each')
print('V, L, floor D, finite minimum, first polar angle (degrees)')
for V in (0.,.6,.8,.96,.999,1.):
    for L in (4,8,16):
        x=optimum(V,L)
        print(f'{V:.3f} {L:2d} {sqrt(1-V*V):.6f} {cost(x,V):.8f} {np.degrees(x[1]):.8f}')
        if L==8 and V==.8:
            print('all angles',' '.join(f'{z:.5f}' for z in np.degrees(x)))

# Single fixed L for a prospectively chosen equal-angle design, no optimization over observed trials.
L=8
p0=.6/L
p1=sin(pi/(2*L))**2
n=np.arange(1,5001)
k=binom.ppf(.01,n,p0).astype(int)-1
idx=np.flatnonzero(binom.cdf(k,n,p1)>=.95)[0]
N=int(n[idx]); K=int(k[idx])
print(f'At L=8 reject D >= 0.6 if at most {K} mismatches in {N} raw trials.')
print(f'False rejection <= {binom.cdf(K,N,p0):.8f} power at ideal {binom.cdf(K,N,p1):.8f}')
print('No trials performed.')
