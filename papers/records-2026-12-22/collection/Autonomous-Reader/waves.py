"""An autonomous spherical scalar reader. Units R=c=hbar=1. Incoming plateau amplitude x."""
from math import pi,sqrt
import numpy as np
from scipy.fft import dst,idst,rfft,irfft,next_fast_len
from scipy.special import expit
from scipy.integrate import cumulative_simpson
from scipy.interpolate import RectBivariateSpline

GAIN=216*pi

def step(z):
    y=np.clip(z,1.e-8,1-1.e-8)
    w=expit(1/(1-y)-1/y)
    return w,w*(1-w)*(1/(1-y)**2+1/y**2)

def gate(t):
    a,ap=step(t*20)
    b,bp=step((.5-t)*20)
    return a*b/.45,(ap*b-a*bp)*(20/.45)

def slope(u,h,axis=-1):
    a=np.moveaxis(u,axis,-1)
    b=np.gradient(a,h,axis=-1,edge_order=2)
    b[...,2:-2]=(a[...,:-4]-a[...,4:]+8*(a[...,3:-1]-a[...,1:-3]))/(12*h)
    return np.moveaxis(b,-1,axis)

class World:
    def __init__(self,n,m=2/3,nt=None,B=GAIN,radius=.25,square=True):
        if nt is None:nt=2*n
        assert n%8==nt%8==0 and radius<=.45
        self.n=n
        self.nt=nt
        self.m=m
        self.B=B
        self.radius=radius
        self.beta=(1./m**2 if square else 0.)
        dr=self.dr=1/n
        dt=self.dt=1/nt
        r=self.r=np.arange(1,9*n//8+1)*dr
        t=self.t=np.arange(13*nt//8+1)*dt
        self.shape=(len(t),len(r))
        self.nr=3*n-1
        k=self.k=np.arange(1,self.nr+1)*(pi/3)
        wm=self.wm=np.hypot(k,m)
        self.pad=next_fast_len(2*len(t))
        self.kernel=[rfft(dt*np.sin(t[:,None]*om)/om,self.pad,axis=0) for om in (k,wm)]
        z=(r/radius)**2
        h=np.exp(-z/np.maximum(1-z,1.e-12))
        h=h/(4*pi*dr*(h@r**2))
        self.h=h
        v=-B*idst((np.sin((3-t[:,None])*wm)/wm)*self.sine(h),type=1,axis=1)[:,:len(r)]/r
        self.v=v
        norm=self.norm=4*pi*dr*step((1-r)*10)[0]@r**2
        rho=step((1-r)*10)[0]/norm
        f=self.f=np.array([gate(t)[0],gate(t-1)[0]])[:,:,None]*rho
        assert np.max(f)<.73 and max(abs(self.integral(f)-1))<1.e-11
        self.core=(t[:,None]<=1.5)&(r<=1)
        assert min(v[self.core])>0
        u=self.u=np.array([self.green(q,back=True) for q in f])
        g=np.zeros_like(f)
        for _ in range(14):
            # D[j,i] = advanced(g_i u_j) - beta*u_j*g_i + delta_ij v
            D=np.array([[self.green(gi*uj,mass=True,back=True)-self.beta*gi*uj
                         for gi in g] for uj in u])
            a,d=D[0,0]+v,D[1,1]+v
            b,c=D[0,1],D[1,0]
            den=np.where(self.core,a*d-b*c,1.)
            W=np.array([[d,-b],[-c,a]])/den
            new=np.einsum('ijtr,jtr->itr',W,f)
            diff=np.max(abs(g-new))
            g=new
            if diff<2.e-14:break
        assert diff<1.e-11
        self.g=g
        self.C=self.integral(f[0]*u[1])
        self.inverse_error=diff
        # Fit only the smooth weights. The support factors and their derivatives
        # are evaluated analytically in moving material coordinates.
        self.spl=[]
        for j in (0,1):
            sl=slice(j*nt,j*nt+nt//2+1)
            rr=np.r_[-r[5::-1],r[:n]]
            self.spl.append([RectBivariateSpline(t[sl],rr,
                     np.concatenate([a[sl,5::-1],a[sl,:n]],axis=1)) for a in W[:,j]])

    def sine(self,x):
        return dst(x*self.r,type=1,n=self.nr,axis=-1)

    def green(self,x,mass=False,back=False):
        if back:x=x[::-1]
        y=rfft(self.sine(x),self.pad,axis=0)
        a=irfft(y*self.kernel[int(mass)],self.pad,axis=0)[:len(self.t)]
        z=idst(a,type=1,axis=-1)[:,:len(self.r)]/self.r+self.dt**2*x/12
        return z[::-1] if back else z

    def integral(self,x):
        return 4*pi*self.dr*self.dt*np.sum(x*self.r**2,axis=(-2,-1))

    def material(self,A,H):
        s=self.t[:,None]+A
        z=self.r+H
        if np.min(z)<0:raise ArithmeticError("radial fold")
        g=np.zeros_like(self.g)
        gt=np.zeros_like(g)
        gr=np.zeros_like(g)
        for j in (0,1):
            mask=(s>j)&(s<j+.5)&(z<1)
            x,y=s[mask],z[mask]
            st,ds=gate(x-j)
            sr,dz=step((1-y)*10)
            w=st*sr/self.norm
            for i in (0,1):
                S=self.spl[j][i].ev
                M=S(x,y)
                g[i][mask]=w*M
                gt[i][mask]=(ds*sr/self.norm)*M+w*S(x,y,dx=1)
                gr[i][mask]=(-10*st*dz/self.norm)*M+w*S(x,y,dy=1)
        return g,gt,gr

    def vector(self,force):
        prim=-cumulative_simpson(force[:,::-1],dx=self.dr,axis=-1,initial=0.)[:,::-1]
        val=self.green(prim)
        v=slope(val,self.dr)
        # Even reflection at the origin, reconstruct missing centre to sixth order.
        h0=1.5*val[:,0]-.6*val[:,1]+.1*val[:,2]
        v[:,0]=(val[:,0]-8*h0+8*val[:,1]-val[:,2])/(12*self.dr)
        v[:,1]=(h0-8*val[:,0]+8*val[:,2]-val[:,3])/(12*self.dr)
        return v,prim

    def energy(self,J,mass=False,vector=False):
        om=self.wm if mass else self.k
        a=self.dt*np.sum(self.sine(J)*np.exp(1j*self.t[:,None]*om),axis=0)
        if vector:a=a*om
        return pi*self.dr**2/3*np.vdot(a,a).real

    def measure(self,probe_source):
        return self.integral(self.v*probe_source)

    def solve(self,lt,lr,diagnose=True,maxiter=32,tol=2.e-11,seed=None):
        # Integrate the coupled RETARDED equations on a strip extending past closure.
        # lt=x^2/t_s^2 and lr=x^2/b_s^2. psi and chi are divided by x.
        psi=np.ones(self.shape)
        chi=np.zeros_like(self.g)
        A=np.zeros(self.shape)
        H=np.zeros(self.shape)
        if seed is not None:psi,chi,A,H=seed
        for it in range(1,maxiter+1):
            g,gt,gr=self.material(A,H)
            residue=chi-self.beta*g*psi
            J=np.sum(g*residue,axis=0)
            F=g*psi
            U=np.sum(gt*residue,axis=0)*psi
            W=np.sum(gr*residue,axis=0)*psi
            at=self.green(U)
            hr,prim=self.vector(W)
            new=(1+self.green(J),np.array([self.green(y,True) for y in F]),lt*at,lr*hr)
            diff=max(np.max(abs(x-y)) for x,y in zip(new,(psi,chi,A,H)))
            psi,chi,A,H=new
            if max(np.max(abs(A)),np.max(abs(H)))>=.124:
                raise ArithmeticError("outside support guard")
            if diff<tol:break
        if diff>=tol:raise ArithmeticError("iteration tolerance missed %.3g"%diff)
        out=self.measure(F)
        if not diagnose:return out
        # Times large enough that free continuation after the last source is justified
        # must be checked independently of the numerical support mask.
        st=1+slope(A,self.dt,0)
        sr=slope(A,self.dr)
        zr=1+slope(H,self.dr)
        zt=slope(H,self.dt,0)
        metrics=np.array([np.min(st-abs(sr)),np.min(zr-abs(zt)),
                          np.min(1+H/self.r),np.min(st*zr-sr*zt)])
        energy=np.array([self.energy(J),sum(self.energy(f,True) for f in F),
                         self.integral(U),lt*self.energy(U),lr*self.energy(prim,vector=True)])
        return dict(out=out,energy=energy,shift=[np.max(abs(A)),np.max(abs(H))],
                    margins=metrics,it=it,diff=diff,seed=new,coefs=(g,gt,gr,U,W,at,hr))

    def sensitivity(self,base):
        psi,chi,_,_=base['seed']
        g,gt,gr,_,_,at,hr=base['coefs']
        resp=np.empty((2,2,*self.shape))
        for i in range(2):
            for j in range(2):
                adv=self.green(self.g[i]*self.u[j],mass=True,back=True)
                resp[j,i]=psi*(adv+(self.v if i==j else 0))
                resp[j,i]+=self.u[j]*(chi[i]-2*self.beta*g[i]*psi)
        M=np.stack([np.sum(self.integral(resp*(d*shift)),axis=1)
                    for d,shift in ((gt,at),(gr,hr))],axis=1)
        return M,resp

    def identity(self,base,actual,resp):
        psi,chi,_,_=base['seed']
        P,C,_,_=actual['seed']
        dg=actual['coefs'][0]-self.g
        weight=resp*(P/psi)+self.u[:,None]*(C-chi*P/psi-self.beta*dg*P)
        return np.sum(self.integral(weight*dg),axis=1)
