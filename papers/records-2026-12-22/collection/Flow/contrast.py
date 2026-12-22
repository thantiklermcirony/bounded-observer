"""Input laws frozen before evaluating high-redshift small-scale matter contrast."""
from lensing import *
from transport import init
from functools import lru_cache
getdictionary=lru_cache(None)(dictionary)
def evaluate(b,n=24,step=.34,tol=1.e-7):
    e=compact(np.array([b]),getdictionary())[0]
    t=init(b,n,e,10)
    f=np.r_[X[X< -log(4.)],-log(4.)]
    d,g=matrix(b,W,n)
    def tr(st,Ystart):
        cnt=0
        def call(*args):
            nonlocal cnt
            cnt+=1
            if cnt>50000: raise RuntimeError((b,n,Ystart,"step budget"))
            return rhs(*args)
        sol=solve_ivp(call,(-log(Ystart),f[0]),st,method='LSODA',t_eval=[f[0]],args=(b,W,d,g,opacity,True),
                      rtol=tol,atol=tol*1.e-3)
        assert sol.success
        out,end=late(f,b,sol.y[:,-1].copy(),n,d,g,opacity,W,step)
        return check(4.,b,n,end)[1]
    v=np.array([tr(prepare(b,n,z),Y) for z in np.eye(7)])
    vectors=np.vstack([states(np.array([b]))[0],fresh(np.array([b]))[0],
                       values(np.array([b]))[0]@np.eye(7)[[0,4,5]]])
    return np.r_[vectors@v,tr(seed(1.e6,b,n),1.e6),tr(t,Y)]
def calc():
    print('z=3 linear comoving density, Delta^2 per natural logarithmic interval')
    print('b k_Mpc early   nu10/early rest4/early joint3/early cos4/early cos6/early   tighter_step_max_drift')
    for b in [5.,10.,12.,15.,18.,20.,22.,24.,25.,26.,28.,30.,32.,35.,37.,40.]:
        a=evaluate(b)
        p=a*a*AS*(b/(.05*RD))**(NS-1)
        z=p[[13,7,9,10,11]]/p[12]
        u=evaluate(b,28,.17,5.e-8)
        drift=abs(u-a).max()/abs(a[12])
        print('%2d'%b,' '.join('%.8g'%d for d in [b/RD,p[12],*z,drift]))
        assert drift<.0002
if __name__=='__main__':calc()
