"""Synthetic spacing histories in the 6-to-4 ingoing Vaidya example.
Only a time series of J and two initial anchors are passed to the estimator.
No stored matter, mass or radius history is passed into it.
"""
import os
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ[key]='1'
import numpy as np
from scipy.signal import savgol_filter

def mass(w):
    u=np.clip((w-30)/40,0.,1.)
    return 6.-2*u*u*(3-2*u)

def fall(y):
    w,p,r,J,dJ=y
    if np.min(r)<.5:raise ValueError("trajectory too close to singularity")
    M=mass(w)
    return np.array([p,-M*p*p/r**2,((1-2*M/r)*p*p-1)/(2*p),dJ,2*M*J/r**3])

def make(ends,t,dt):
    r=(1.5*np.sqrt(12.)*np.asarray(ends))**(2/3)
    x=np.sqrt(r/12.)
    w=24*(x*x/2-x+np.log1p(x))
    y=np.array([w,x/(1+x),r,1/x,6/r**2])
    anchor=(y[2].copy(),y[1].copy())
    raw=[y[3]]
    for _ in range(round(t/dt)):
        a=fall(y)
        b=fall(y+dt*a/2)
        c=fall(y+dt*b/2)
        d=fall(y+dt*c)
        y=y+dt*(a+2*b+2*c+d)/6
        raw.append(y[3])
    return np.array(raw),anchor,y

def invert(J,dt,anchor,smooth=False):
    # Independent recurrence for P=r/p. Only J and two initial data.
    if smooth:
        J=savgol_filter(J,2*round(3/dt)+1,5,axis=0,mode='interp')
    r0,p0=anchor
    K=np.empty_like(J)
    K[1:-1]=(J[2:]-2*J[1:-1]+J[:-2])/(2*J[1:-1]*dt**2)
    stencil=np.array([35,-104,114,-56,11])/12
    K[0]=stencil@J[:5]/(2*J[0]*dt**2)
    K[-1]=stencil@J[:-6:-1]/(2*J[-1]*dt**2)
    P=np.empty_like(J)
    P[0]=r0/p0
    dP0=(1-1/p0**2)/2
    P[1]=P[0]*(1-.5*K[0]*dt**2)+dt*dP0
    for i in range(1,len(J)-1):
        P[i+1]=(2-K[i]*dt**2)*P[i]-P[i-1]
    dP=np.array([25,-48,36,-16,3])@P[:-6:-1]/(12*dt)
    z2=1-2*dP
    valid=(z2>0)&(P[-1]>0)&(K[-1]>0)
    r=np.where(valid,P[-1]/np.sqrt(np.maximum(1.e-12,z2)),np.nan)
    return K[-1]*r**3,r

def edge(x,y):return np.interp(1.,x,y)

def main():
    rng=np.random.default_rng(2174)
    print('Estimator inputs: J(t), step, initial radius and initial advanced clock rate.')
    print('t   dt      true   static    recovered   largest relative mass error')
    for t in [20,45,75]:
        # Use one-unit label separation. Choose labels spanning r=2M.
        labels=t+np.arange(4.,22.)
        if t==75:labels=t+np.arange(-2.,8.)
        for dt in [.25,.125,.0625,.03125]:
            J,anchors,y=make(labels,t,dt)
            w,p,r,spacing,growth=y
            M=mass(w)
            index=r/(2*M)
            assert index[1]<1.<index[-2] and min(np.diff(index))>0
            static=(spacing[2:]*spacing[:-2])**1.5/(2*np.log(spacing[:-2]/spacing[2:]))
            est,R=invert(J,dt,anchors)
            err=max(abs(est/M-1))
            print('%2d %7.5f %7.4f %8.4f %10.6f %12.7f'%(t,dt,edge(index,M),
                  edge(index[1:-1],static),edge(index,est),err))
            assert np.all(np.isfinite(est))
            if dt==.03125:assert err<.001
    # Replicate readout noise at the nearest tested late worldline.
    j=np.argmin(abs(index-1))
    print('Late reading. Fixed initial anchors, nearest sampled r/(2M) %.5f.'%index[j])
    print('spacing noise, raw median error, smoothed median error, invalid raw/smoothed out of 300')
    for eps in (0.,1.e-7,1.e-6,1.e-5,1.e-4):
        traces=J[:,j,None]*(1+eps*rng.normal(size=(len(J),300)))
        answers=[]
        invalid=[]
        for smooth in [False,True]:
            est,_=invert(traces,dt,tuple(x[j] for x in anchors),smooth)
            valid=np.isfinite(est)
            answers.append(np.median(abs(est[valid]/M[j]-1)) if valid.any() else np.nan)
            invalid.append(sum(~valid))
        print('%.0e %13.6g %13.6g %d %d'%(eps,*answers,*invalid))
    print('Only valid estimates enter medians. No shared-light signal was used.')
if __name__=='__main__':main()
