"""A finite test of Interval §§3–5 on one ray. No renormalized tensor fit."""
import numpy as np
from math import sqrt, pi
rt=sqrt(2)
K=.01  # kappa r
alpha=1/rt
def bump(s):
    y=np.maximum(0.,np.minimum(1.,2-2*np.abs(s)))
    def f(v):return np.exp(-1/np.maximum(v,1.e-9))
    return f(y)/(f(y)+f(1-y))
def matrix(A,B):
    # Control at L=1. y=a*q, y'=v/sqrt(2)+q/sqrt(2) at zero.
    C=sqrt(A*B-K*K/4)
    M=np.array([[A,(C+A)/rt],[(C+A)/rt,(B+2*C+A)/2]])
    assert abs(np.linalg.det(M)-K*K/8)<2e-15
    d=np.array([-alpha,1.])
    assert abs(2*d@M@d-B)<1e-14
    return M
def run(n,delta):
    # Frequencies 2..n. Sample one period, odd grid avoids Nyquist ambiguity.
    s=np.arange(-n,n+1)*pi/(2*n+1)
    window=bump(s/delta)
    modes=np.array([s*0+1,np.cos(2*s),np.sin(2*s)])
    outside=1-bump(s/.6)
    Q=outside[:,None]*modes.T
    gram=modes@Q
    assert np.linalg.cond(gram)<10
    L=np.arange(2,n+1)
    om=np.sqrt(L**2-.25)
    a0=K*L**2/(2*rt*om)
    b0=K*om/(2*rt)
    d=-alpha/L
    targetA,targetB=.375,.25
    ctrl=matrix(targetA,targetB)
    def phase(t):
        a=np.cos(t[:,None]*om)
        b=np.sin(t[:,None]*om)*L/om
        omega0=sqrt(.75)
        c=np.column_stack([np.cos(t*omega0),np.sin(t*omega0)/omega0])
        return a*a-b*b,2*a*b,a*a+b*b,c
    def trial(v):
        v=v-Q@np.linalg.solve(gram,modes@v)
        assert np.max(abs(modes@v))<2e-12
        c=2*np.fft.rfft(np.fft.ifftshift(v))[2:]/len(v)
        x,y=c.real,-c.imag
        # Rationalized square-root shift for an initial diagonal covariance.
        e=(a0-b0)/2
        m=(a0+b0)/2
        change=2*e*x+x*x+y*y
        lam=change/(np.sqrt(m*m+change)+m)
        assert np.all(a0+x+lam>0)
        assert np.max(abs(((a0+x+lam)*(b0-x+lam)-y*y)/(a0*b0)-1))<5e-14
        A=targetA-np.sum(x+lam)
        B=targetB-2*np.sum(d*d*(x+lam)+2*d*y-x+lam)
        return x,y,lam,matrix(A,B)-ctrl
    def evaluate(P,t,data):
        a,b,c,f=P
        x,y,lam,dc=data
        # Prescribed scaled target = unperturbed control response plus this change.
        return a@x+b@y+c@lam+np.sum((f@dc)*f,axis=1)-(.1*t+.25*t*t)
    mask=window>0
    t=s[mask]
    P=phase(t)
    v=np.zeros_like(s)
    changes=[]
    for _ in range(24):
        error=evaluate(P,t,trial(v))
        assert abs(error[len(t)//2])<4e-14
        nextrow=window[mask]*(v[mask]-error)
        changes.append(np.max(abs(nextrow-v[mask])))
        v[mask]=nextrow
        v[n]=0
    assert changes[-1]<1e-12
    off=np.linspace(-delta/2,delta/2,1202)
    err=max(abs(evaluate(phase(off),off,trial(v))))
    gain=changes[1]/changes[0]
    print("%4d %.3f %.5f %.3e"%(n,delta,gain,err))
    return err
if __name__=="__main__":
    print("max L   width   second/first update   max tested off-grid residual")
    for width in [.12,.06]:
        errors=[run(n,width) for n in (128,256,512,1024)]
        assert errors[-1]<1.e-6 and errors[-1]<errors[0]/100
