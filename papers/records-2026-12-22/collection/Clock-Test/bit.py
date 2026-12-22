"""Finite relative rotor pair and a qubit memory triggered by the area."""
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
from register import ETA,per_cell,crossing,KAPPA
from functools import lru_cache
from math import pi,sin,cos,sqrt,ceil

@lru_cache(None)
def track(n,side,k,N):
    z=crossing(n,side,ETA,mean=(10*k)/(2*KAPPA*N))
    return tuple(CubicSpline(z[0],u) for u in z[1:])

def setup(k,N):
    a,b=[track(7,side,k,N) for side in ('left','right')]
    return float((a[0](0)+b[0](0))/2),float((a[1](0)+b[1](0))/2)

X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])
Z=np.diag([1.,-1.])
I=np.eye(2)
free=np.kron(Z,I)
pointer=np.kron(I,X)
def write(n,side,k,N,center=0.,width=1.e-6,reverse=False,blank=False,check=False):
    threshold,ref=setup(k,N)
    phase,dt,dc=track(n,side,k,N)
    angle=2*k*threshold
    B=-sin(angle)*X+cos(angle)*Y
    if reverse:B=-B
    gate=np.kron(B,Y)
    # Initialize at pulse entrance in the exact free solution.
    phi=k*float(phase(center-width))
    z=np.array([np.exp(-1j*phi),0,np.exp(1j*phi),0])/sqrt(2)
    amp=0. if blank else pi/(4*ref*width)
    def rhs(s,z):
        u=center+s*width
        return -1j*width*(k*dc(u)*(free@z)+amp*cos(pi*s/2)**2*dt(u)*(gate@z))
    sol=solve_ivp(rhs,(-1,1),z,method='DOP853',rtol=1.e-11,atol=1.e-13,max_step=.025 if check else .1)
    assert sol.success
    def mean(op):
        return (sol.y.conj()*(op@sol.y)).sum(0).real
    assert np.max(abs(mean(np.eye(4))-1))<1.e-9
    for op in (free,gate,np.kron(X,Y),np.kron(Y,Y)):
        assert np.max(abs(mean(op)))<1.e-10
    value=mean(pointer)[-1]
    return (1+value*(1 if side=='right' else -1))/2

def main():
    N=550000
    k=2*round(N*per_cell(ETA)/20)
    w=10*k/(2*KAPPA*N)
    print('cells k speed energy_per_cell',N,k,f'{w:.10f}',f'{KAPPA*w*w*(1+ETA):.10f}')
    mid,ref=setup(k,N)
    print('reference threshold, dt_dy, peak amplitude',f'{mid:.11f}',f'{ref:.7f}',f'{pi/(4*ref*1.e-6):.4f}')
    for n in (8,9):
        a,b=[track(n,side,k,N)[0](0) for side in ('left','right')]
        delta=b-a
        u=brentq(lambda x:cos(x)-.05*x-.6,0,pi/2)
        floor=ceil(u/(delta*sqrt(ETA)*10*k/N))
        print('cut arrival_left arrival_right phase_gap ideal_binary optimal_given_probe cells_lower_at_adjusted_w')
        print(n,*[f'{z:.11f}' for z in (a,b,delta,.5+.25*(sin(2*k*(b-mid))-sin(2*k*(a-mid))),.5+.5*abs(sin(k*delta)))],floor)
        # Upper bound at the nominal budget uses the nominal gap, not the rounded-pair gap.
        gap=crossing(n,'right',ETA)[2]-crossing(n,'left',ETA)[2]
        print('nominal_phase_gap one_cell_upper necessary_cells_at_90pct',f'{gap:.12f}',
              f'{.5+.5*sqrt(1-(cos(gap*per_cell(ETA)*.1)-.005*gap*per_cell(ETA))**2):.9f}',
              ceil(u/(gap*sqrt(ETA)*per_cell(ETA))))
        print('cut center width p_left p_right equal_prior_success')
        for center,width in [(0.,1.e-6),(-1.e-6,1.e-6),(1.e-6,1.e-6),(-1.e-5,1.e-6),(1.e-5,1.e-6),
                             (0.,1.e-5),(0.,1.e-4)]:
            p=np.array([write(n,side,k,N,center,width) for side in ('left','right')])
            print(n,format(center,'.0e'),format(width,'.0e'),*[f'{v:.8f}' for v in (*p,p.mean())])
            if center==0. and width==1.e-6:
                for i,side in enumerate(('left','right')):
                    assert abs(write(n,side,k,N,reverse=True)+p[i]-1)<2.e-10
                    assert abs(write(n,side,k,N,blank=True)-.5)<1.e-12
                    assert abs(write(n,side,k,N,check=True)-p[i])<2.e-10
                assert abs(p.mean()-(.5+.25*(sin(2*k*(b-mid))-sin(2*k*(a-mid)))))<.0005
            if abs(center)<=1.e-6 and width==1.e-6:assert min(p)>.9
    print('Blank, reversed memory, conservation and pulse accuracy checks passed.')
if __name__=='__main__':main()
