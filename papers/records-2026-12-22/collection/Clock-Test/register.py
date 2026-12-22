"""A free quantum clock with finite inertia. Evolve in log area, using no exact phase readout."""
from coupled import History,K,exp,sqrt,np,solve_ivp
from scipy.special import ndtr
from functools import lru_cache
from math import ceil
TARGET=.12
W0=.16
KAPPA=4*K
ETA=.01
def speed(eta):
    return W0/sqrt(1+eta)
def per_cell(eta):
    return 2*KAPPA*speed(eta)
@lru_cache(None)
def crossing(n,side,eta,tol=2.e-11,mean=None):
    w=speed(eta) if mean is None else mean
    init=History(n,2,side,0.,w)
    u0=init.initialE/(8*K*w*w)+eta/2
    state=np.r_[0.,u0*w,w,0.,init.initial]
    # independent variable y=log area. w=P_mean/(kappa V).
    def rhs(y,z,check=False):
        x,H,h,chi=z[:4].real
        assert h>0
        V=2*exp(x+y)
        clock=2*K*w*w*(1+eta)*(2/V)**2
        en,px,py,dr=init.field(x,y,z[4:],not check)
        if check:
            purity=abs(init.weights@(abs(z[4:])**2-abs(init.initial)**2))
            assert purity<2.e-8 and abs(h*h+2*H*h-(en+clock)/(2*K))<2.e-8
            return en,px,py
        dh=-(3*h*h+(px+clock)/(2*K))/2
        dH=-(py+clock)/(2*K)-dh-H*H-h*h-H*h
        return np.concatenate(([H,dH,dh,2*w/V],dr))/(2*h)
    ys=TARGET+np.array([-.0001,-.000001,0.,.000001,.0001])
    if mean is not None:ys=TARGET+np.linspace(-.00011,.00011,23)
    out=solve_ivp(rhs,(0,ys[-1]),state,t_eval=ys,method='DOP853',rtol=tol,atol=tol*.001)
    assert out.success
    for y,z in zip(ys,out.y.T):rhs(y,z,True)
    if mean is not None:
        x=out.y[0].real
        h=out.y[2].real
        return (ys-TARGET,out.y[3].real,1/(2*h),w*np.exp(-x-ys)/(2*h))
    return out.y[3].real
def analytic(eta,N,delta):
    mu=N*per_cell(eta)
    z=abs(delta)*mu*(1+eta)/2
    upper=(1+sqrt(1-max(1-z,0.)**2))/2
    fidelity=exp(-(mu*delta)**2*eta/(1+(delta*mu*eta)**2))/sqrt(1+(delta*mu*eta)**2)
    return upper,(1+sqrt(1-fidelity))/2
def success(chi,mid,eta,N,focus):
    mu=N*per_cell(eta)
    sd=np.sqrt(1/(4*mu*mu*eta)+(chi-focus)**2*eta)
    # The receiver trained on n=7 says left below mid and right above it.
    z=(mid-chi)/sd
    return ndtr(np.array([1.,-1.])[:,None]*z)
def arrivals(n,eta):
    return np.array([crossing(n,side,eta) for side in ('left','right')])
def main():
    print("cut eta chi_left chi_right delta fixed_energy_upper gaussian_optimal")
    for eta in (0.,ETA):
        for n in (6,7,8,9):
            chi=arrivals(n,eta)
            delta=chi[1,2]-chi[0,2]
            assert delta>0
            a,b=analytic(eta,1,delta) if eta else (0,0)
            print(n,eta,*[f'{z:.11f}' for z in (*chi[:,2],delta)],*[f'{z:.8f}' for z in (a,b)] if eta else ['classical'])
    chi=arrivals(8,ETA)
    diff=chi[1,2]-chi[0,2]
    for i,side in enumerate(('left','right')):
        assert max(abs(chi[i]-crossing(8,side,ETA,2.e-12)))<1.e-10
    nmin=ceil(.8/(per_cell(ETA)*(1+ETA)*diff))
    print('necessary_cells_90pct_from_trace_bound',nmin)
    mid=arrivals(7,ETA)[:,2].mean()
    print('n7_threshold',f'{mid:.11f}')
    print('cells upper gaussian_optimal unfocused_avg focused_avg worst_at_1e-6 worst_at_1e-4')
    for N in (1,10000,100000,500000,1000000,2000000,5000000):
        a,b=analytic(ETA,N,diff)
        p=success(chi,mid,ETA,N,mid)
        unf=success(chi,mid,ETA,N,0.)
        assert max(b-a,p[:,2].mean()-b,unf[:,2].mean()-b)<1.e-10
        narrow=min(success(arrivals(n,ETA),mid,ETA,N,mid)[:,1:4].min() for n in (8,9))
        wide=min(success(arrivals(n,ETA),mid,ETA,N,mid).min() for n in (8,9))
        print(N,*[f'{x:.9f}' for x in (a,b,unf[:,2].mean(),p[:,2].mean(),narrow,wide)])
    print('at one million cells per-clock mean momentum, rms spread, total initial energy')
    mu=1.e6*per_cell(ETA)
    print(*[f'{x:.6f}' for x in (mu,mu*sqrt(ETA),mu**2*(1+ETA)/(4*KAPPA*1.e6))])
if __name__=='__main__':main()
