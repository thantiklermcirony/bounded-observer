"""Short-time Einstein-scalar evolution in the physical clock gauge. No spatial boundary fill."""
import numpy as np
import uniform
import target
from numpy.polynomial.legendre import leggauss
np.seterr(divide='raise',invalid='raise',over='raise')
# Model values a=w=1, g=s. x is initial volume radius for flat/minimum,
# proper radius for the initially stationary data. Fields are even at zero.
def shape(x,s,model):
    z2=(s*x/3)**2
    d0=np.zeros_like(x)
    if model=='minimum':
        for _ in range(8):
            tm=d0*(3+d0*(3+d0))
            d0-=((1+d0)*tm-z2)/(3+4*tm)
    y=1+d0
    tm=d0*(3+d0*(3+d0))
    t=1+tm
    d=2*tm/(3+4*tm)
    p=t**0.5*(1+d/2)
    r=x*np.sqrt(y)
    rx=p/y
    rho=0.5*(1+y*y+2/y+z2/y**2)
    return y,p,r,rx,rho,tm

def initial(n,s,model,sign):
    dx=1/n
    x=np.arange(n+1,dtype=float)*dx
    if model=='rest':
        args=(1.,1.,s)
        # Integrate the steady constraint ODE in proper radius at a finer spacing.
        u=uniform.start(*args,dx)
        B=0*x
        h=np.ones_like(x)
        for i in range(1,n+1):
            if x[i]<=1/32:
                u=uniform.start(*args,x[i])
            else:
                for _ in range(16):u=uniform.step(u,dx/16,args)
            B[i]=np.log(u.r/x[i])
            h[i]=u.chi/x[i]
        return np.array([0*x,B,0*x,0*x,h,0*x])
    y,p,r,rx,rho,tm=shape(x,s,model)
    B=np.log(y)/2
    v0=s*s*5/27 if model=='minimum' else 0.
    k=np.zeros_like(x)
    v=np.zeros_like(x)
    v[0]=k[0]=sign*np.sqrt(2/3+v0)
    nodes,weights=leggauss(16)
    X=x[1:,None]*(nodes+1)/2
    _,_,R,Rx,E,_=shape(X,s,model)
    M=np.sum(R**2*Rx*E*weights,axis=1)*x[1:]/(2*r[1:]**3)
    d=tm[1:]/(3+4*tm[1:])
    pm=tm[1:]+(1+tm[1:])*d*(2+d)
    v[1:]=sign*np.sqrt(pm/r[1:]**2+M)
    t=y[1:]**3
    px=(0.5*(5*t-2)/((4*t-1)*np.sqrt(t))+3*np.sqrt(t)/(4*t-1)**2)
    px*=3*t*2*tm[1:]/((4*t-1)*x[1:])
    k[1:]=(p[1:]*px/(r[1:]*rx[1:])+(rho[1:]-M)/2)/v[1:]
    return np.array([-2*B,B,k,v,np.ones_like(x),0*x])

def terms(state,n,base,s,diagnostics=False,curvature=0.):
    # Fourth-order centered spatial derivatives, exact even reflection at the centre.
    t=np.concatenate([state[:,2:0:-1],state],axis=1)
    f=t[:,2:-2]
    first=(8*(t[:,3:-1]-t[:,1:-3])-(t[:,4:]-t[:,:-4]))*(n/12)
    second=(16*(t[:,3:-1]+t[:,1:-3])-30*f-t[:,4:]-t[:,:-4])*(n*n/12)
    A,B,k,v,h,q=f
    x=np.arange(len(A),dtype=float)/n
    xi=np.zeros_like(x)
    xi[1:]=1/x[1:]
    first[:,0]=0
    axial=first*xi
    axial[:,0]=second[:,0]
    ax,bx,_,vx,hx,_=first
    aa,bb,_,_,hh,_=second
    ar,br,_,_,hr,_=axial
    # The clock wave equation fixes N=sqrt(h_geom)/sqrt(h_geom at launch).
    N=np.exp(A+2*B-base[0,:len(A)])
    nx=ax+2*bx-base[1,:len(A)]
    nr=ar+2*br-base[2,:len(A)]
    nxx=aa+2*bb-base[3,:len(A)]
    l=np.exp(-2*A)
    m=np.exp(-2*B)
    diff=l*np.expm1(2*(A-B))*xi**2
    diff[0]=l[0]*(aa[0]-bb[0])
    rr=l*(bb+bx**2+2*br-ar-ax*bx)
    kt=diff-l*(2*br+bx**2)
    # r_ll/r and (1-r_l^2)/r^2. Radial Ricci=-2rr, angular=kt-rr.
    if curvature:
        Sh,W=target.chart(curvature*x*h)
    else:Sh,W=1.,1/3
    V=s*s*h**6*x*x*m*m*W**2/2
    df=h+x*hx
    theta=k+2*v
    if diagnostics:
        rho=(N**-2+(x*q)**2+l*df**2+2*h*h*m*Sh**2)/2+V
        ham=kt-2*rr+v*v+2*v*k-rho
        mom=2*((k-v)*(xi+bx)-vx)-x*q*df
        J=h*h*Sh**2*df*np.exp(-A-2*B)
        return ham,mom,J
    Kdot=l*(nxx+nx**2-ax*nx)+2*rr-theta*k+l*df**2-V
    Vdot=l*(nr+bx*nx)+rr-kt-theta*v+m*h**2*Sh**2+V
    Qdot=l*(hh+4*hr+(2*br+nr-ar)*h+(2*bx+nx-ax)*hx)
    Qdot-=2*diff*h+4*curvature**2*m*h**3*W+s*s*h**5*m*m*W*Sh**2+theta*q
    return N*np.array([k,v,Kdot,Vdot,q,Qdot])

def clockBase(state,n):
    logv=state[0]+2*state[1]
    t=np.r_[logv[2:0:-1],logv]
    first=(8*(t[3:-1]-t[1:-3])-(t[4:]-t[:-4]))*(n/12)
    second=(16*(t[3:-1]+t[1:-3])-30*t[2:-2]-t[4:]-t[:-4])*(n*n/12)
    first[0]=0
    ar=first.copy()
    ar[0]=second[0]
    ar[1:]*=n/np.arange(1,len(ar))
    return np.array([t[2:-2],first,ar,second])

def launch(n,s,model,sign,stop=1/32):
    b=model if isinstance(model,(float,int)) else 0.
    y=target.initial(n,b,s,sign) if b else initial(n,s,model,sign)
    base=clockBase(y,n)
    def rhs(u):return terms(u,n,base,s,False,b)
    def read(u):
        a,mom,J=terms(u,n,base,s,True,b)
        k=n//8+1
        assert len(a)>=k and np.all(J[:k]>0)
        return np.log(J[0]),max(np.abs(a[:k])),max(np.abs(mom[:k])),J[k-1]
    steps=round(3*n*stop)
    dt=stop/steps
    history=[read(y)]
    for _ in range(steps):
        u=rhs(y)
        v=rhs(y[:,:-2]+dt*u/2)
        w=rhs(y[:,:-4]+dt*v/2)
        z=rhs(y[:,:-6]+dt*w)
        y=y[:,:-8]+dt*(u[:,:-6]+2*v[:,:-4]+2*w[:,:-2]+z)/6
        history.append(read(y))
    return np.array(history)

def compare(n,s,model):
    left,right=[launch(n,s,model,sign) for sign in (-1,1)]
    # Time symmetry of the rest case. Opposite K at launch runs the same
    # motion backward with the free clock sign reversed.
    log=np.r_[left[:0:-1,0],right[:,0]]
    mid=len(log)//2
    step=1/32/mid
    def derive(k):
        a,b,c,d,e=log[mid+k*np.arange(-2,3)]
        h=step*k
        return ((a-8*b+8*d-e)/(12*h),(-a+16*b-30*c+16*d-e)/(12*h*h))
    slope,curv=derive(max(1,mid//8))
    coarse=derive(max(1,mid//4))[1]
    h=mid//8
    a,b,c,d,e=np.exp(log[mid+h*np.arange(-2,3)])
    raw=(-a+16*b-30*c+16*d-e)/(12*(step*h)**2)
    return np.array((slope,curv,coarse,raw,max(left[:,1].max(),right[:,1].max()),
                     max(left[:,2].max(),right[:,2].max()),right[-1,0],right[-1,3]))
if __name__=='__main__':
    for kind,s in [('minimum',1),('rest',1),('flat',1),('minimum',0),('minimum',2)]:
        data=np.array([compare(n,s,kind) for n in (128,256,512)])
        slope=0 if kind=='rest' else -np.sqrt(6+(5*s*s/3 if kind=='minimum' else 0))
        curv=-3-s*s
        assert np.isfinite(data).all()
        assert np.max(abs(data[:,0]-slope))<1e-7
        assert np.max(abs(data[:,1]-curv))<2e-7
        assert np.max(abs(data[:,2]-curv))<1e-6
        assert np.max(abs(data[:,3]-curv-slope**2))<2e-7
        assert np.max(abs(data[:,4:6]))<1e-6
        assert np.max(np.ptp(data[:,6:],axis=0))<1e-8
        a,c,_,q,_,_,logj,edge=data[-1]
        print('%-7s s=%d slope=%+.6f log second=%+.6f raw second=%+.6f  J(end,0)=%.7f  J(end,1/8)=%.7f'%(
            kind,s,a+0.0 if abs(a)>1e-9 else 0,c,q,np.exp(logj),edge))
    print('Three meshes 128, 256, 512. Two launch directions. Clock times up to 1/32.')
    print('Constraint errors below 1e-6 in monitored region. Endpoint spreads below 1e-8.')
