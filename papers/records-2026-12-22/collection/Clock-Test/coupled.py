"""Finite Einstein + quantum two-rotor model. The phase is the independent variable.
No endpoint free energies or trace responses enter the evolution.
"""
import numpy as np
from rotor import blocks,multiplicity,matrix,temporal,levels,partition
from stretch import final
from math import log,exp,sqrt
from scipy.integrate import solve_ivp
K=.65
F0=4*K
r=log(2)/(F0-final(47.11578))
T=3.
def coupling(x,y):
    return F0*exp(y)-x/r
def launch(n,q,x,side):
    F=coupling(x,0.)
    t=temporal(n,F)
    sys=[]
    total=0.
    for g in blocks(n):
        m=multiplicity(g,q)
        if not m:continue
        j,U,d=matrix(g,F,t,side)
        p=m*np.exp(-T*j)
        sys.append((g,j,U,d,p))
        total+=p.sum()
    return [(g,j,U,d,p/total) for g,j,U,d,p in sys],log(total)
def gibbs(n,q,x,side):
    sys,logZ=launch(n,q,x,side)
    a=exp(x)
    E=tr=var=W=0.
    for g,j,U,d,p in sys:
        D=-d/(a*r)
        E+=p@j/a
        tr+=p@D.diagonal()
        var+=p@(D.diagonal()**2)
        gaps=(j[None,:]-j[:,None])/a
        # Remove exactly degenerate eigenspaces from the cross-energy term.
        inv=np.divide(p[:,None]-p[None,:],gaps,out=np.zeros_like(gaps),where=abs(gaps)>1.e-8)
        W+=(inv*D**2).sum()
        var+=(p[:,None]*(D-np.diag(D.diagonal()))**2*(abs(gaps)<=1.e-8)).sum()
    return np.array([logZ,E,tr,T*a*(var-tr*tr),W])

class History:
    def __init__(self,n,q,side,x0,w0):
        self.n=n
        self.side=side
        self.P=2*exp(x0)*w0
        sys,_=launch(n,q,x0,side)
        self.groups=[g for g,*_ in sys]
        self.initial=np.concatenate([((U*p)@U.T).ravel() for g,j,U,d,p in sys]).astype(complex)
        self.weights=np.concatenate([np.full(g.X.size,1./multiplicity(g,q)) for g in self.groups])
        self.h0=w0
        V=2*exp(x0)
        e=sum(p@j for g,j,U,d,p in sys)/exp(x0)
        self.initialE=e
        H=(e/V)/(4*K*w0)
        self.z=np.r_[np.array([x0,0.,H/w0,2.]),self.initial]
    def field(self,x,y,state,comm=True):
        F=coupling(x,y)
        a=exp(x)
        assert .6<F<6
        tf=temporal(self.n,F)
        V=2*a*exp(y)
        E=long=trans=0.
        velocity=np.empty_like(state) if comm else None
        start=0
        for g in self.groups:
            z=len(g.X)
            sub=slice(start,start+z*z)
            rho=state[sub].reshape(z,z)
            j,U,d=matrix(g,F,tf,self.side)
            e=j/a
            # Stress from two separate derivatives of the full matrix on a fixed frame.
            S=U.T@rho@U
            E+=e@S.real.diagonal()
            px=np.diag(e)+d/(r*a)
            py=-d*(F0*exp(y))/a
            long+=np.sum(px*S.real)
            trans+=np.sum(py*S.real)
            if comm:
                velocity[sub]=(-1j*U@((e[:,None]-e[None,:])*S)@U.T).ravel()
            start+=z*z
        return E/V,long/V,trans/V,velocity
    def rate(self,phase,z,diagnostic=False):
        x,y,u,v=z[:4].real
        V=2*exp(x+y)
        w=self.P/V
        H=u*w; h=.5*v*w
        en,px,py,dr=self.field(x,y,z[4:],not diagnostic)
        en+=2*K*w*w;px+=2*K*w*w;py+=2*K*w*w
        if diagnostic:return np.array([h*h+2*H*h-en/(2*K),en,px,py])
        dh=-(3*h*h+px/(2*K))/2
        dH=-py/(2*K)-dh-H*H-h*h-H*h
        return np.concatenate(([u,v,dH/w**2+(u+v)*u,2*dh/w**2+(u+v)*v],dr/w))
    def follow(self,times,tol=2.e-10):
        sol=solve_ivp(self.rate,(0,times[-1]),self.z,t_eval=times,rtol=tol,atol=tol*1.e-3,method='DOP853')
        assert sol.success
        obs=[]
        for t,z in zip(times,sol.y.T):
            x,y,u,v=z[:4].real
            res,en,px,py=self.rate(t,z,True)
            b=F0*r*exp(y)
            w=self.P/(2*exp(x+y))
            assert abs(py-2*K*w*w-b*(en-px))<1.e-10
            purity=abs(self.weights@(abs(z[4:])**2-abs(self.initial)**2))
            assert max(abs(res),purity)<max(1.e-8,200*tol)
            obs.append([t,y-2*t,x,y,u,v,res,purity,en,px,py])
        return np.array(obs)

def slopes(n,q):
    left=gibbs(n,q,0,'left')
    right=gibbs(n,q,0,'right')
    assert np.allclose(left[:4],right[:4],atol=1.e-10,rtol=0.)
    E=left[1]
    wstar=sqrt(E/(8*K*2*F0*r))
    return wstar,left,right

def jerk(n,q,w):
    wstar,a,b=slopes(n,q)
    return (a[1]/(8*K*w*w)-2*F0*r)*(a[-1]-b[-1])/(4*K*w*w)
