"""Self-gravitating write, hold, reset and safety margin. L=1, r(0)=1."""
import numpy as np
from math import log,exp,sqrt
from scipy.integrate import solve_ivp
from scipy.optimize import root,brentq

def evolve(L,state,ode,tol):
    res=solve_ivp(ode,(0,L),state,dense_output=True,method='DOP853',rtol=tol,atol=.02*tol)
    if not res.success:raise RuntimeError(res.message)
    return res.sol

def profile(lam,b,d,w,g,tol,plain=None):
    u,v=b*g,b
    parts=[]
    for length,c,index in [(w,1-lam,1),(d,0,2),(1.,lam,0)]:
        z=evolve(length,[u,v],lambda t,y:[y[1],c*c/y[0]],tol)
        u,v=z(length)
        parts.append((length,c,index,z))
    y0=np.array([1.,0.,0.,0.,0.])
    track=[]
    for length,c,index,z in reversed(parts):
        def fun(t,y):
            f=c*y[0]/z(length-t)[0] if plain is None else [plain,plain/w,0][index]
            return [y[1],-f*f/max(y[0],.001),f*(index==0),f*(index==1),f*f]
        sol=evolve(length,y0,fun,tol)
        y0=sol(length)
        track.append((length,c,index,z,sol))
    return track,y0[0]+g*y0[1],y0,v

def optimize(d=1.,w=1.,g=1.,eta=.5,tol=1.e-11):
    assert min(d,w,g,eta)>0 and .002<eta<1.
    def solve(x):
        lam,b=1/(1+exp(-x[0])),exp(x[1])
        t,end,y,zp=profile(lam,b,d,w,g,tol)
        return lam,b,t,end,y,zp
    def eq(x):
        _,_,_,end,y,_=solve(x)
        return (end-eta,y[2]-y[3])
    x=root(eq,[log((d+g+w)/g*w)*.7,log(.5/sqrt(g*(1-eta)))],tol=1.e-10)
    lam,b,t,end,y,zp=solve(x.x)
    assert max(abs(i) for i in eq(x.x))<max(1e-8,100*tol)
    value=(zp-b*eta)/2.
    assert abs(value-y[2])<max(1e-8,80*tol)
    assert min(a[4](a[0])[0] for a in t)>eta-.00001
    return value,lam,b,t,end,y

def match_const(d,w,g,eta):
    def err(x):return profile(.5,1.,d,w,g,2.e-11,x)[1]-eta
    return brentq(err,0.,.95)

def measures(t):
    y,v=t[0][4](1.)[:2]
    return y,y+v*t[1][0],v

if __name__=='__main__':
    print('Write duration 1. Normalized potential change sqrt(4 pi G)*Delta X / initial radius.')
    print('hold reset grace floor    shift   constant  multiplier    b       energy    y1      y2')
    for d,w,g,eta in [(.25,1.,1.,.5),(1.,1.,1.,.5),(2.,1.,1.,.5),(5.,1.,1.,.5),
                      (1.,.25,1.,.5),(1.,2.,1.,.5),(1.,1.,.1,.5),(1.,1.,1.,.9),(1.,1.,1.,.1)]:
        value,lam,b,t,end,y=optimize(d,w,g,eta)
        c=match_const(d,w,g,eta)
        low=optimize(d,w,g,eta,2.e-9)[0]
        assert 0<c<value and abs(low-value)<1.e-7
        print('%4.2f %4.2f %4.2f  %.2f  %.7f %.7f %.7f %.7f %.6f %.6f %.6f'%(
            d,w,g,eta,value,c,lam,b,y[4],*measures(t)[:2]))
    value,lam,b,t,end,y=optimize()
    for length,c,i,z,sol in t:
        u=np.linspace(0,length,1001)
        qs=sol(u)
        f=c*qs[0]/z(length-u)[0]
        assert min(qs[0])>0 and max(qs[1])<1.e-10
        print(['write','reset','hold'][i],
              'start end flow %.8f %.8f, final radius %.8f'%(f[0],f[-1],qs[0,-1]))
    print('Area mismatch %.3g, survival error %.3g, dual gap %.3g'%(
        abs(y[2]-y[3]),abs(end-.5),abs(value-y[2])))
