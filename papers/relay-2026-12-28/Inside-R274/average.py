"""Causal weighted mass estimate. No second numerical derivatives of separation."""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):os.environ[key]='1'
from rain import fall,make,mass
import numpy as np
from scipy.signal import savgol_filter

def weighted(J,dt,anchors,initial_h,duration=4.,smooth=True):
    # Each history ends at the target date. No future measurements.
    if smooth:J=savgol_filter(J,2*round(.5/dt)+1,3,axis=0,mode='interp')
    if np.any(J<=0):raise ValueError("positive spacings required")
    r0,p0=anchors
    P=r0/p0
    B=(1-1/p0**2)/2+initial_h*P/2
    H=np.diff(np.log(J),axis=0)/dt
    sums=0.
    norm=0.
    bad=False
    for i,h in enumerate(H):
        # Piecewise constant h, exact matrix exponential on each subinterval.
        phase=h*dt/np.sqrt(2.)
        C=np.cos(phase)
        S=dt*np.sinc(phase/np.pi)
        dP=B-h*P/2
        dB=h*B/2-.75*h*h*P
        Q=C*P+S*dP
        D=C*B+S*dB
        x=1-(len(H)-i-.5)*dt/duration
        bad=np.logical_or(bad,Q<=0)
        if x>0:
            mid=(P+Q)/2
            slope=(B+D)/2-h*mid/2
            z=1-2*slope
            bad|=z<=0
            w=x*x*(1-x)**2
            left=x-.5*dt/duration
            right=x+.5*dt/duration
            diff=(right**2*(1-right)**2*Q**2-left**2*(1-left)**2*P**2)/dt
            sums+=diff/np.sqrt(np.maximum(z,1.e-12))
            norm+=w
        P,B=Q,D
    return np.where(bad,np.nan,sums/norm)

def truth(label,t,dt,duration):
    r=(1.5*np.sqrt(12.)*label)**(2/3)
    x=np.sqrt(r/12.)
    w=24*(x*x/2-x+np.log1p(x))
    y=np.array([w,x/(1+x),r,1/x,6/r**2])
    sums=norm=0.
    for i in range(round(t/dt)):
        a=fall(y)
        b=fall(y+dt*a/2)
        c=fall(y+dt*b/2)
        d=fall(y+dt*c)
        x=1-(t-(i+.5)*dt)/duration
        if x>0:
            weight=x*x*(1-x)**2
            sums+=mass(y[0]+dt*b[0]/2)*weight
            norm+=weight
        y=y+dt*(a+2*b+2*c+d)/6
    return sums/norm

def main():
    duration=4.
    rng=np.random.default_rng(274)
    print("Four-tick tapered mean. Supplied initial radius, p and logarithmic growth.")
    print("Time  step    actual mean  noise-free   smoothed     error at 1e-4 noise (median, p90, invalid)")
    for t,label in [(20,28),(45,52),(75,75)]:
        answer=truth(label,t,1/128,duration)
        for dt in [1/8,1/16,1/32]:
            J,base,_=make([label],t,dt)
            r0,p0=base
            h0=6/(r0*r0*J[0])
            raw=weighted(J,dt,base,h0,duration,False)[0]
            filtered=weighted(J,dt,base,h0,duration)[0]
            traces=J*(1+1.e-4*rng.normal(size=(len(J),300)))
            trial=weighted(traces,dt,base,h0,duration)
            valid=np.isfinite(trial)
            err=abs(trial[valid]/answer-1)
            print('%d %.5f %13.6f %11.6f %11.6f %12.7f %12.7f %3d'%(
                t,dt,answer,raw,filtered,np.median(err),np.quantile(err,.9),sum(~valid)))
            assert abs(raw/answer-1)<.02
    print("300 histories per configuration. Error fractions exclude invalid estimates.")
    print("The averaged target can differ from the instantaneous mass.")
if __name__=='__main__':main()
