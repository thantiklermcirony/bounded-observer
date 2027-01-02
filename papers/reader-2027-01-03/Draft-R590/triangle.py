"""Geodesic triangles in independent exact metrics.
No measured data. Pure NumPy. Echo angles use local slopes, not sampled fits.
"""
from math import exp,sinh,cosh,sin,cos,acosh,sqrt,tan,tanh,atan2
from itertools import combinations,combinations_with_replacement
import numpy as np
g=np.diag([1,-1,-1,-1])
launch=np.array([[6,0,0,0],[6,3,0,1],[6,3,1,-1],[6,0,-3,1],[6,-1,0,3],[6,-2,2,0],[6,0,-2,-2]],float)
launch/=np.sqrt(np.diag(launch@g@launch.T))[:,None]
pairs=list(combinations(range(7),2))
coords=list(combinations(range(4),2))
entries=[t for t in combinations_with_replacement(range(6),2) if t!=(2,3)]
def row(p,q):
    w=np.array([p[i]*q[j]-p[j]*q[i] for i,j in coords])
    z=np.outer(w,w)
    z[1,4]+=z[2,3]
    z[0,5]-=z[2,3]
    return np.array([z[i,j]*(1 if i==j else 2) for i,j in entries])/(1-(p@g@q)**2)
def restore(x,y):
    # Synthetic remote relay slopes on a common sending clock. x and y include unknown factors.
    return .5*np.log(y/x)

def space(K,d,a,b):
    if K==0:
        u=sqrt(a*a+b*b-2*a*b*cosh(d))
        return acosh((b*cosh(d)-a)/u),acosh((b-a*cosh(d))/u)
    S,C=(sin,cos) if K==1 else (sinh,cosh)
    u=C(a)*C(b)+K*S(a)*S(b)*cosh(d)
    w=sqrt(K*(1-u*u))
    return (acosh((cosh(d)*C(a)*S(b)-S(a)*C(b))/w),
            acosh((C(a)*S(b)-cosh(d)*S(a)*C(b))/w))

def sphere(p,t):
    v=p[2:]
    r=np.linalg.norm(v)
    return np.r_[cos(r*t),t*np.sinc(r*t/np.pi)*v],np.r_[-r*sin(r*t),cos(r*t)*v]
def product(p,q,a,b):
    B,V=sphere(p,a)
    C,W=sphere(q,b)
    angle=atan2(np.linalg.norm(np.cross(B,C)),B@C)
    z=b*q[:2]-a*p[:2]
    u=sqrt(z[0]**2-z[1]**2-angle**2)
    scale=1/np.sinc(angle/np.pi)
    return (acosh(((z*g.diagonal()[:2])@p[:2]-scale*(V@C))/u),
            acosh(((z*g.diagonal()[:2])@q[:2]+scale*(W@B))/u))

def main():
    rng=np.random.default_rng(5903)
    for K in (-1,0,1):
        warp=(lambda t:2*tan(t/2)) if K==1 else (lambda t:2*tanh(t/2)) if K==-1 else (lambda t:t)
        d=.65
        # Exact constant-curvature hiding hand used by the common-origin echo counterexample.
        prev=2.
        for a in (.025,.0125,.00625):
            b=3*a
            beta,gamma=space(K,d,a,b)
            est=2*(d+gamma-beta)/(sinh(d)*warp(a)*warp(b))
            print('Hidden space-form curvature %+d, scale %8.6f, inferred % .7f'%(K,a,est))
            assert abs(est-K)<.003 and abs(est-K)<prev+2e-8
            prev=abs(est-K)
    M=np.array([row(launch[i],launch[j]) for i,j in pairs])
    target=np.zeros(20)
    target[-1]=-1.
    assert np.linalg.matrix_rank(M)==20
    def hand(t):return 1.7*t+.31*t*t-.07*t**3
    def radar(p,t):
        u=acosh(max(p[0],1.))
        return sqrt(hand(t*exp(u))*hand(t*exp(-u)))
    def local(angle):
        ratio=rng.uniform(.2,5.)
        return restore(ratio,ratio*exp(2*angle))
    previous=None
    for a in (.02,.01,.005,.0025,.00125):
        obs=[];b=4*a
        for i,j in pairs:
            p,q=launch[i],launch[j]
            d=local(acosh(p@g@q))
            assert b/a>exp(d)
            beta,gamma=product(p,q,a,b)
            obs.append(2*(d+local(gamma)-local(beta))/(sinh(d)*radar(p,a)*radar(q,b)))
        fit=np.linalg.lstsq(M,obs,rcond=None)[0]
        err=max(abs(fit-target/1.7**2))
        print('Product example, 21 triangles, a %.5f, worst component error %.8f'%(a,err))
        if previous is not None:
            better=max(abs(2*fit-previous-target/1.7**2))
            print(' Two-scale extrapolation error %.9f'%better)
        previous=fit
    assert err<.002 and better<.00008
    print('Exact tangent calculations with synthetic unknown slope factors and nonlinear radar display')
if __name__=='__main__':main()
