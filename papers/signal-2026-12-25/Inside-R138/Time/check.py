"""First variation about the rest clock. A finite-time test. Requires NumPy."""
import numpy as np
from math import pi
def run(n,box,cycles,kappa=0):
    x=np.arange(-n*box,n*box,dtype=float)/n
    shape=1/np.cosh(2*x)
    dt=pi/(12*n)
    q=np.array([np.exp(-(x/.6)**2),0*x])
    p=q*0
    def accel(t,q):
        z=shape*np.sin(2*t)
        s=4*z*(1-z*z)/(1+z*z)**2
        u,w=q
        out=(np.roll(q,1,axis=1)+np.roll(q,-1,axis=1)-2*q)*n*n
        out[0]-=(2*u+w)*s+kappa*(8*z*z/(1+z*z)**2)*u
        out[1]-=4*w+u*s
        return out
    a=accel(0,q)
    res=[]
    for j in range(cycles):
        for step in range(12*n):
            p+=dt*.5*a
            q+=dt*p
            a=accel((step+1)*dt,q)
            p+=dt*.5*a
        res.append((q[0,n*box],q[1,n*box],np.max(np.abs(q))))
    return np.array(res)

def finite(n,kappa,cycles=20,box=72):
    # Fully nonlinear clock, initially crossed by one incoming r pulse.
    x=np.arange(-n*box,n*box,dtype=float)/n
    eps=.005
    pulses=np.array([0.,eps,eps])[:,None]
    clocks=np.array([1.,1.,-1.])[:,None]
    r=pulses*np.exp(-((x+3)/.45)**2)
    q=np.stack([r,0*r,0*r])
    p=np.stack([r*2*(x+3)/.45**2,0*r,clocks*8/np.cosh(2*x)])
    def force(q):
        r,a,h=q
        b=8*np.sin(h+.125*r*(r+a))
        d=a+.125*r*r
        f=n*n*(np.roll(q,1,axis=2)+np.roll(q,-1,axis=2)-2*q)
        f[0]-=r*d+.125*(2*r+a)*b+kappa*r*(1-np.cos(h))
        f[1]-=4*d+.125*r*b
        f[2]-=b+.5*kappa*r*r*np.sin(h)
        return f
    def total():
        r,a,h=q
        u=n*(np.roll(q,-1,axis=2)-q)
        w=(p*p+u*u).sum(axis=0)/2
        w+=2*(a+r*r/8)**2+8*(1-np.cos(h+r*(r+a)/8))+.5*kappa*r*r*(1-np.cos(h))
        return w.sum(axis=1)/n
    dt=pi/(12*n)
    initial=total()
    f=force(q)
    ans=[]
    for j in range(1,cycles*12*n+1):
        p+=.5*dt*f
        q+=dt*p
        f=force(q)
        p+=.5*dt*f
        if j==round(7/dt):
            read=(q[1,1,(box+2)*n]-q[1,2,(box+2)*n])/2
        if j%(4*12*n)==0:
            ans.append(max(abs(q[2,1]-q[2,0])))
    return read,ans,max(abs(total()/initial-1))
if __name__=='__main__':
    print('Linearized r at centre after 4, 8, 12, 16, 20 and 24 periods')
    for n in (8,16,32):
        for k in (0,2):
            res=run(n,90,24,k)
            if k==0:assert 5000<res[-1,0]<5300
            else:assert .009<res[-1,0]<.011
            print(n,k,' '.join('%+.6f'%f for f in res[3::4,0]))
    print('One pulse 0.005. Signed read near t=7, max clock change at 4,8,12,16,20 periods, max relative final energy drift')
    for n in (8,16,32):
        for k in (0,2):
            f,y,d=finite(n,k)
            print(n,k,'%+.8f'%f,' '.join('%.7f'%v for v in y),'%.7f'%d)
            assert d<.002 and .00004<f<.00012
            if k==0:assert y[3]>1
            else:assert max(y)<.00012
