"""Decode the clock from eight position readings. No spectral data enter the fit."""
import numpy as np
def weights(n,degree,k):
    t=np.arange(1,n+1)/n
    return np.linalg.pinv(np.vander(t,degree+1,increasing=True))[k]
def decoded(obs,bits=None,degree=5):
    t=obs[:8,0]
    x=obs[:8,2].copy()
    y=obs[:8,3].copy()
    if bits is not None:
        x=np.rint(x*2.**bits)/2.**bits
        y=np.rint(y*2.**bits)/2.**bits
    d=y-2*t
    assert max(abs(t-np.arange(1,9)*t[0]))<1.e-14
    u=weights(8,degree,0)@(x/t)
    acc=2*(weights(8,degree,0)@(d/t**2))
    jerk=6*(weights(8,degree,1)@(d/t**2))/t[-1]
    return np.array([u,jerk/acc-2,acc,jerk])
def fit(a,b,c):
    m=(b[1]-a[1])/(b[0]-a[0])
    zero=a[0]-a[1]/m
    pred=m*(c[0]-zero)
    return np.array([m,zero,pred,c[1],pred-c[1]])
def maxerr(h,bits,degree=5):
    t=h*np.arange(1,9)
    half=2.**(-bits-1)
    return np.array([np.abs(weights(8,degree,0)/t).sum(),2*np.abs(weights(8,degree,0)/t**2).sum(),
        6*np.abs(weights(8,degree,1)/t**2).sum()/t[-1]])*half
