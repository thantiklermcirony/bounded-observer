"""Equal initial expansion rates. Only the dust density varies within a run."""
from world import W,ETA,History,exp,np,solve_ivp,K,U
import json
from numpy.polynomial import chebyshev as cheb
H=1.e-4
KFAST=100_000_000_000
def launch(n,side):
    init=History(n,2,side,0.,W)
    en,px,py,_=init.field(0.,0.,init.initial,False)
    clock=2*K*W*W*(1+ETA)
    return init,en+clock+U,px+clock-U
def release(model,mass,tol=2.e-12):
    init,base,p=model
    h0=np.sqrt((base+mass)/(6*K))
    vector=np.r_[0.,h0,h0,0.,init.initial]
    def rhs(y,z,check=False):
        x,L,h,chi=z[:4].real
        w=W*exp(-x-y)
        clock=2*K*w*w*(1+ETA)
        en,px,py,dr=init.field(x,y,z[4:],not check)
        flux=U*exp(-2*y)
        dust=mass*exp(-x-y)
        if check:
            purity=abs(init.weights@(abs(z[4:])**2-abs(init.initial)**2))
            residual=abs(h*h+2*L*h-(en+clock+flux+dust)/(2*K))
            assert max(purity,residual)<1e-10 and h>0
            return w/(2*h)
        dh=-(3*h*h+(px+clock-flux)/(2*K))/2
        dL=-(py+clock+flux)/(2*K)-dh-L*L-h*h-L*h
        return np.concatenate(([L,dL,dh,w],dr))/(2*h)
    y=H*np.arange(1.,5.)
    sol=solve_ivp(rhs,(0.,y[-1]),vector,t_eval=y,rtol=tol,atol=tol*.001,method='DOP853')
    assert sol.success
    speed=np.array([rhs(yj,z,True) for yj,z in zip(y,sol.y.T)])
    return np.r_[sol.y[3].real,speed]
def main():
    print('cut transport rho_without_dust p_x max_phase_check max_speed_check')
    with open('release-data.txt','w',encoding='ascii') as file:
        for n,side in [(8,'left'),(8,'right'),(9,'left'),(9,'right')]:
            model=launch(n,side)
            nodes=cheb.chebpts2(17)
            samples=np.array([release(model,.501+.5*t) for t in nodes])
            coef=cheb.chebfit(nodes,samples,16)
            residual=[]
            for t in cheb.chebpts1(10):
                val=release(model,.501+.5*t,3.e-13)
                residual.append(abs(cheb.chebval(t,coef)-val))
            error=np.max(residual,axis=0)
            e1,e2=2*KFAST*max(error[:4]),max(error[4:])
            print(n,side,*[f'{x:.12f}' for x in model[1:]],f'{e1:.3e}',f'{e2:.3e}',flush=True)
            assert e1<1.e-5 and e2<1.e-9
            print(json.dumps([n,side,samples.tolist()],separators=(',',':')),file=file,flush=True)
if __name__=='__main__':main()
