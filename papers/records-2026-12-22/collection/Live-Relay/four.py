"""Four simultaneously gravitating channels with a common intrinsic mass.
R=(f,g), A=(closed,g), B=(f,closed), C=(closed,closed).
"""
from math import sqrt
import numpy as np
from scipy.integrate import solve_ivp
from collision import profile

def rhs(y,a,b,p,h,mass):
    r,la,T,z=y[:4]
    E=np.exp(2*la)
    f=np.exp(2*p*z)/r**2
    mag=.5*(f/(2*p))**2
    V=.5*np.sum(mass**2*y[4:8]**2,axis=0)
    out=np.empty_like(y)
    out[0]=-a[0]*b[0]/r+E*r*(f+mag+V)/4
    out[1]=-out[0]/r-np.sum(a[2:8]*b[2:8],axis=0)/2-E*(mag-V)/4
    out[2:8]=-(a[0]*b[2:8]+b[0]*a[2:8])/r
    out[3]-=E*(2*p*f+4*p*mag)/4
    out[4:8]+=h*(a[8:12]*b[12:]-a[12:]*b[8:12])/(2*r*r)-E*mass**2*y[4:8]/4
    out[8:12]=-h*(a[4:8]*b[12:]-a[12:]*b[4:8])/2
    out[12:]=h*(a[4:8]*b[8:12]-a[8:12]*b[4:8])/2
    return out

def diamond(n,L,p=.5,k=.5,H=sqrt(13/12),amp=1.,h=1.,mass=1.,ratio=1.,power=1,loss=0.,fast=None):
    # loss is a deliberate balance error applied to the closed profiles.
    if fast is not None:
        assert loss==0.
        mass=np.array([mass,mass,mass,fast],dtype=float)[:,None]
    def wave(s):
        return amp*profile(s)**power
    y=np.zeros((n+1,n+1,16))
    z=np.linspace(0,1,n+1)
    for sign in [-1,1]:
        length=L if sign==-1 else L*ratio
        def fun(w,y0):
            r,v,flat,closed=y0
            j=wave(w/length)
            c=j*((1 if w<length/2 else -1)+loss)
            return (v,-r/4-(j*j+c*c)/r,j,c)
        x=solve_ivp(fun,(0,length),[1.,(H+sign*k)/2,0.,0.],method='DOP853',
            t_eval=z*length,rtol=2.e-13,atol=1.e-16,max_step=length/36)
        assert x.success
        r,v,flat,closed=x.y
        side=y[:,0] if sign==-1 else y[0,:]
        side[:,0]=r
        side[:,2]=length*z/2
        side[:,3]=sign*length*z/2
        if sign==-1:side[:,8:12]=np.array([flat,closed,flat,closed]).T
        else:side[:,12:]=np.array([flat,flat,closed,closed]).T
        if fast is not None:side[:,11 if sign==-1 else 15]=flat
    du=L/n
    dv=du*ratio
    for line in range(2*n-1):
        i=np.arange(max(0,line-n+1),min(n,line+1))
        j=line-i
        c=y[i,j].T
        l=y[i+1,j].T
        t=y[i,j+1].T
        xu=(l-c)/du
        xv=(t-c)/dv
        mid=(l+t)*.5
        z0=rhs(mid,xu,xv,p,h,mass)
        for _ in range(2):
            z0=rhs(mid+.25*du*dv*z0,xu+.5*dv*z0,xv+.5*du*z0,p,h,mass)
        y[i+1,j+1]=(2*mid-c+du*dv*z0).T
    return y

def residual(y,L,ratio=1.):
    check=[]
    for Z,d in [(y,L/(len(y)-1)),(y.swapaxes(0,1),L*ratio/(len(y)-1))]:
        c=Z[1:-1,1:-1,:]
        der=(Z[2:,1:-1,:]-Z[:-2,1:-1,:])/(2*d)
        r=c[:,:,0]
        d2=(Z[2:,1:-1,0]+Z[:-2,1:-1,0]-2*r)/(d*d)
        C=d2-2*der[:,:,0]*der[:,:,1]+r*np.sum(der[:,:,2:8]**2,axis=2)/2+np.sum(der[:,:,8:]**2,axis=2)/(2*r)
        check.append(np.max(np.abs(C)))
        assert np.min(der[:,:,2])>0
    return max(check)

def decode(D,m=1.):
    R,A,B,C=D
    # Only four output readings and the detector mass are used.
    a,b,c=A/R,B/R,C/R
    W=2*a*b-c
    if W<=0 or m<=0:return np.array([np.nan]*4)
    return np.array([m*(a+b)/(2*sqrt(W)),m*(b-a)/(2*sqrt(W)),m*m*a*b/W,8*sqrt(W)/m])

def main():
    print('Corner H=%.8f, k=0.5, H^2-k^2=%.8f; nominal pulse duration L'%(sqrt(13/12),5/6))
    print('L       grid  H read      k read      invariant    L read        W/L^2     constraint')
    for L in [.1,.05,.025,.0125,.00625]:
        for n in ([48,96,192,384] if L==.1 else [160]):
            y=diamond(n,L)
            D=y[-1,-1,4:8]
            H,k,S,ell=decode(D)
            rr=residual(y,L)
            print('%.5f %4d %10.6f %10.6f %12.7f %12.7f %11.7f %.4g'%(L,n,H,k,S,ell,(ell/(8*L))**2,rr))
            if L==.1 and n==384:assert rr<.001
    assert abs(S-5/6)<.02 and abs(k-.5)<.01
    print('Last four readings',*(float('%.7g'%a) for a in D))
    print('h, amp, mass, ratio, power, imbalance -> H_est, k_est, invariant, W/L^2')
    for h,amp,mass,ratio,power,loss in [(1,1,1,1,1,0),(-.7,.6,2,1,2,0),
              (1.5,1.4,1,.5,1,0),(1.,1.,1.,1.4,2,0),(1,1,0,1,1,0),(1,1,1,1,1,.001)]:
        L=.008
        y=diamond(160,L,h=h,amp=amp,mass=mass,ratio=ratio,power=power,loss=loss)
        D=y[-1,-1,4:8]
        H,k,S,ell=decode(D,mass)
        R,a,b,c=D
        coeff=(2*a*b-R*c)/(R*L)**2
        print(h,amp,mass,ratio,power,loss,'->','% .6f % .6f % .6f % .7f'%(H,k,S,coeff))
        if mass and not loss:
            assert abs(S-5/6)<.05 and abs(coeff-mass**2*ratio/64)<.002
        if not mass:assert abs(coeff)<.001
        if loss:assert not np.isfinite(S) or abs(S-5/6)>.1
if __name__=='__main__':main()
