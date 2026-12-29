"""Local response in the two models of Delay.md. No empirical data."""
from math import sin,pi,log,log1p,exp,ceil
import numpy as np

TAU=1/256

def half(x,fast):
    # Residual times returned as exact steps up to numerical rounding of logs.
    assert 0<x<1
    def ratio(t):
        return exp(t*log1p(-x))*(1+t*x/(1-x) if fast else 1)
    a,b=0,ceil(2/x)
    while ratio(b)>.5: b*=2
    while a+1<b:
        t=(a+b)//2
        if ratio(t)>.5:a=t
        else:b=t
    assert ratio(a)>.5>=ratio(b)
    return b

def times():
    old=None
    for L in (8,16,32,64,128,256,512):
        p=4*sin(pi/L)**2
        ts,tf=half(TAU*p**2,False),half(TAU*p,True)
        assert ts*TAU*p*p>=.5
        assert tf<ts or L==8
        if old:
            print("%4d  %16d   %12d     %8.4f      %8.4f"%(L,ts,tf,ts/old[0],tf/old[1]))
        else:
            print("%4d  %16d   %12d"%(L,ts,tf))
        if old: ps,pf=old
        old=(ts,tf)
    assert abs(ts/ps-16)<.01 and abs(tf/pf-4)<.01

def grad(x):
    return np.stack([np.roll(x,-1,d)-x for d in range(3)])

def adj(j):
    return sum(np.roll(j[d],1,d)-j[d] for d in range(3))

def B(x):
    return adj(grad(x))

def real_test(L=8):
    h=np.zeros((L,)*3)
    h[0,0,0]=.6
    x,y=h*0,h*0
    j=grad(y)
    a=4*np.sin(np.pi*np.arange(L)/L)**2
    p=a[:,None,None]+a[None,:,None]+a[None,None,:]
    mask=p>0
    f=np.fft.fftn(h)
    eq=np.zeros_like(f)
    eq[mask]=f[mask]/p[mask]
    assert abs(B(np.fft.ifftn(eq).real)-h+h.mean()).max()<1e-12
    for n in range(1025):
        if n in (0,1,2,8,32,128,512,1024):
            for field,fast in ((x,False),(y,True)):
                assert abs(field.sum())<1e-11
                rate=TAU*(p if fast else p**2)
                remain=(1-rate)**n
                if fast:remain*=1+n*rate/(1-rate)
                err=abs(np.fft.fftn(field)-eq*(1-remain))
                assert err.max()<1.e-11
        x=x-TAU*B(B(x)-h)
        # Oriented edge current j, y changes only through its divergence.
        v=adj(j)
        y,j=y+TAU*v,j+TAU*grad(h-B(y)-2*v)
    print("Local updates and closed formulas agreed on all 512 modes at eight times.")
    print("Starting from zero, both totals stayed zero at every checked time.")
    print("Common equilibrium solved the point forcing with its mean removed.")

if __name__=='__main__':
    assert __debug__
    print("   L         slow half      flux half       ratio S       ratio F")
    times()
    real_test()
    print("Local deterministic models. The formulas share a static response only.")
