"""Self-gravitating double pulse, dimensionless 8*pi*G=1.
Characteristic integration by second-order midpoint iteration on antidiagonals.
Storage variables r,lambda,T,z,chi1,chi2,X1,Y1,X2,Y2. Unit transverse torus.
"""
import numpy as np
from scipy.integrate import solve_ivp
from math import sqrt

A=16/35
def profile(x):
    y=np.where(x<.5,2*x,2*x-1)
    return np.where((x>=0)&(x<=1),64*y**3*(1-y)**3,0.)

def rhs(y,a,b,p,h,mass):
    r,la,T,z,chi,eta,x,y1,x2,y2=y
    E=np.exp(2*la)
    f=np.exp(2*p*z)/r**2
    mag=.5*(f/(2*p))**2
    V=.5*mass**2*(chi**2+eta**2)
    W=f+mag+V
    def wave(i):return -(a[0]*b[i]+b[0]*a[i])/r
    out=np.empty_like(y)
    out[0]=-a[0]*b[0]/r+E*r*W/4
    out[1]=-out[0]/r-np.sum(a[2:6]*b[2:6],axis=0)/2-E*(mag-V)/4
    out[2]=wave(2)
    out[3]=wave(3)-E*(2*p*f+4*p*mag)/4
    for i,j in ((4,6),(5,8)):
        out[i]=wave(i)+h*(a[j]*b[j+1]-a[j+1]*b[j])/(2*r*r)-E*mass**2*y[i]/4
        out[j]=-h*(a[i]*b[j+1]-a[j+1]*b[i])/2
        out[j+1]=h*(a[i]*b[j]-a[j]*b[i])/2
    return out

def diamond(n,L,p=.5,k=.5,amp=1.,h=1.,mass=1.,bit=1.,tail=1.):
    """k is the independent signed launch r_v-r_u. p is target rate.
    Only the matching case k=p has the homogeneous reference connection.
    H is corner transverse rate. General characteristic data need no homogeneous extension.
    """
    H=sqrt((2+1/(8*p*p))/3+p*p)
    y=np.zeros((n+1,n+1,10))
    s=np.linspace(0,L*tail,n+1)
    def initial(i):
        def fun(w,y0):
            r,v,flat,closed=y0
            j=amp*profile(w/L)
            return (v,-r/4-j*j/r,j,j if w<L/2 else -j)
        x=solve_ivp(fun,(0,L*tail),[1.,(H+i*k)/2,0.,0.],method='DOP853',
            t_eval=s,rtol=1.e-12,atol=2.e-15,max_step=L/24)
        assert x.success
        return x.y
    for sign in [-1,1]:
        r,v,flat,closed=initial(sign)
        side=y[:,0] if sign==-1 else y[0,:]
        side[:,0]=r
        side[:,2]=s/2
        side[:,3]=sign*s/2
        if sign==-1:side[:,6],side[:,8]=bit*closed,flat
        else:side[:,7],side[:,9]=flat,closed
    d=s[1]
    for line in range(2*n-1):
        i=np.arange(max(0,line-n+1),min(n,line+1))
        j=line-i
        c=y[i,j].T
        l=y[i+1,j].T
        t=y[i,j+1].T
        xu=(l-c)/d
        xv=(t-c)/d
        mid=(l+t)*.5
        z=rhs(mid,xu,xv,p,h,mass)
        for _ in range(2):
            z=rhs(mid+(.25*d*d)*z,xu+(.5*d)*z,xv+(.5*d)*z,p,h,mass)
        y[i+1,j+1]=(2*mid-c+(d*d)*z).T
    return s,y

def residual(s,y):
    # Centered constraint checks separately on each family. Omit four boundary rows.
    step=s[1]
    defects=[]
    for Y in (y,y.swapaxes(0,1)):
        c=Y[1:-1,1:-1,:]
        der=(Y[2:,1:-1,:]-Y[:-2,1:-1,:])/(2*step)
        r=c[:,:,0]
        d2=(Y[2:,1:-1,0]+Y[:-2,1:-1,0]-2*r)/(step*step)
        C=d2-2*der[:,:,0]*der[:,:,1]+r*np.sum(der[:,:,2:6]**2,axis=2)/2+np.sum(der[:,:,6:]**2,axis=2)/(2*r)
        defects.append(np.max(np.abs(C)))
        assert np.min(der[:,:,2])>0
    return max(defects)

def estimate(y,L,amp=1.,h=1.):
    return 8*y[-1,-1,4:6]/(h*amp**2*A**2*L**3)

def main():
    print('Fully coupled characteristic evolution, p=0.5, h=m=1, two arms')
    print('L       n       first       second        k read    max constraint    r at read')
    residuals=[]
    for L in [.1,.05,.025,.0125,.00625]:
        for n in ([64,128,256,512] if L==.1 else [192]):
            s,y=diamond(n,L)
            c=residual(s,y)
            x,z=estimate(y,L)
            print('%7.5f %4d   %10.7f  %10.7f  %10.7f    %.4g       %.7f'%(L,n,x,z,z-x,c,y[-1,-1,0]))
            if L==.1:residuals.append(c)
    assert residuals[-1]<residuals[0]/40 and residuals[-1]<.001
    assert abs(z-x-.5)<.012
    for k in [-.5,0.,.5]:
        s,y=diamond(160,.02,k=k)
        x,z=estimate(y,.02)
        print('corner k=% .1f estimated % .7f'%(k,z-x))
        assert abs(z-x-k)<.04
    print('Response versus focusing at fixed L=0.08')
    for amp in [.25,.5,1.,2.]:
        s,y=diamond(144,.08,amp=amp)
        s,y0=diamond(144,.08,amp=0.)
        r=y[:,0,0]
        delta=2*np.trapezoid((amp*profile(s/.08))**2/(2*r),s)
        print('amplitude %4.2f   record % .7g  slope loss %.7g   delta r % .7g'%
            (amp,y[-1,-1,5]-y[-1,-1,4],delta,y[-1,-1,0]-y0[-1,-1,0]))
    s,plus=diamond(192,.08,tail=2.)
    s,minus=diamond(192,.08,bit=-1.,tail=2.)
    s,none=diamond(192,.08,h=0.,tail=2.)
    assert np.max(abs(plus[:,:,:4]-minus[:,:,:4]))<1.e-13
    assert np.max(abs(plus[:,:,4]+minus[:,:,4]))<1.e-13
    assert np.max(abs(none[:,:,4:6]))==0.
    print('Bit reversal max metric difference %.3g, record at L %.8g, 2L %.8g'%
          (np.max(abs(plus[:,:,:2]-minus[:,:,:2])),plus[96,96,4],plus[-1,-1,4]))
    print('Zero coupling control %.3g, difference of coupled/uncoupled radius %.5g'%
          (np.max(abs(none[:,:,4:6])),plus[-1,-1,0]-none[-1,-1,0]))
    assert plus[96,96,4]>0 and plus[-1,-1,4]>0
if __name__=='__main__':main()
