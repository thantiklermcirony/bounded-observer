"""Retimed linear pulses on the changing R243 tilted blank. See Dynamics.md.
Only NumPy is required. The wave evolution is a finite-difference check.
"""
from fractions import Fraction as F
from math import factorial,comb,sqrt
import numpy as np


def certificates():
    # Exact contact response normalization and scalar sign accounting.
    u=F(5,4)
    v=F(4,5)
    gamma=F(11,49)
    z=[]
    for b in (-v/2,v/2):
        d=[(0,-b),(u,0),(0,b),(-u,0)]
        assert sum(x for x,y in d)==sum(y for x,y in d)==0
        phase=gamma*sum(x*w-y*t for i,(x,y) in enumerate(d) for t,w in d[i+1:])/2
        assert phase==gamma*u*b
        z.append(phase)
    assert z[1]-z[0]==gamma
    # Geometry envelope on 0 <= scaled time <= 2.1.
    T=F(21,10)
    ap,qp,dp=F(201,100000),F(202,100000),F(255,100000)
    assert F(101,100)*((F(202,100)+1)/2+F(201,200))/1000<dp
    assert max(ap,qp,dp)*T<F(1,100)
    Bmax=F(201,200)
    Cmin,Cmax=F(397,100),F(5045,1000)
    assert (ap/2+4*dp)/Cmin<F(3,1000)
    assert F(198,100)**2<Cmin/Bmax and Cmax<F(9,4)**2
    # The pulse norm and step costs use a beta(5,5) bump.
    w=F(1,5)
    m=F(630)**2*F(factorial(8)**2,factorial(17))/w
    peak=F(630,256)/w
    M2=m/(1-F(3,2000)*T)**2
    force2=M2*((2*peak*Bmax+ap/2)*T+2*Bmax)**2
    phase_bound=Bmax*T*T*M2*m/2
    assert M2<10 and force2<170**2 and phase_bound<210
    assert F(1,10)+(2-F(1,40))*F(9,4)<F(91,20)
    assert F(1,10)+(F(18,10)-F(1,40))*F(198,100)>F(361,100)
    print("Rational checks on signed branches, geometry, support and costs.")
    print("Unit-source ceilings for L1 L2 drive norm and individual self-phase %.4f %.4f" %
          (sqrt(force2),float(phase_bound)))


def background(n,end):
    # t here is R243 conformal time times 1000.
    def deriv(Y):
        A,Q,D=Y
        return np.array([Q,2*D,D*((2*D+1/A)/Q-Q/(2*A))])/1000
    h=1/n
    y=np.array([1.,2.,1.])
    vals=[y]
    for i in range(end):
        a=deriv(y)
        b=deriv(y+h*a/2)
        c=deriv(y+h*b/2)
        d=deriv(y+h*c)
        y=y+h*(a+2*b+2*c+d)/6
        vals.append(y)
    A,Q,D=np.array(vals).T
    assert A.max()<1.01 and Q.max()<2.01 and abs(D-1).max()<.01
    return (1+A)/2,D


def bump(u):
    x=np.clip(u,0,1)
    return 630*(x*(1-x))**4


def step(u):
    # Integral of bump(x), symmetric evaluation near x=1.
    x=np.clip(u,0,1)
    y=np.minimum(x,1-x)
    t=sum(comb(9,i)*y**i*(1-y)**(9-i) for i in range(5,10))
    return np.where(x<.5,t,1-t)


def lap(q):
    out=-2*q
    out[:,1:]+=q[:,:-1]
    out[:,:-1]+=q[:,1:]
    return out


def run(n,g,wrong=False):
    assert n%40==0
    end=21*n//10
    dt=1/n
    dx=3*dt
    t=np.arange(end+1)*dt
    z=np.arange(-5*n//2,5*n//2+1)*dx
    b,d=background(n,end)
    c=b+8*g*d
    half=(b[1:]+b[:-1])/2
    assert (dt/dx)**2*max(c/b)<1.
    shape=bump((z+.1)*5)*5
    shape/=shape.sum()*dx
    # Generating drives j, k for the compact solutions.
    times=np.array([bump((t-w)*5)*5 for w in (.025,.775)])
    times/=times.sum(axis=1,keepdims=True)*dt
    # Slots (-Y, X, Y, -X). a*b=1 in the two-path comparison.
    a,bhalf=1.25,.4
    X,Y,Z,W=[step(5*(t-w)) for w in (1.05,1.30,1.55,1.80)]
    ramps=np.array((a*(Y-W),bhalf*(Z-X)))
    # One copy for each signed path.
    old=np.zeros((2,len(z)))
    q=old.copy()
    c_probe=b+8*(.875-g)*d if wrong else c
    past=np.zeros_like(q)
    waves=past.copy()
    angle=np.zeros(2)
    self_term=gamma=moment=0.
    peak=0.
    for i in range(1,end):
        low,high=half[i-1],half[i]
        original=times[:,i,None]*shape
        nxt=q+(low*(q-old)+(dt/dx)**2*c[i]*lap(q)+dt**2*original)/high
        gamma+=dx*dt*(original[1]*q[0]).sum()
        if i==n:
            moment=high*dx/dt*(q[0]*nxt[1]-q[1]*nxt[0]).sum()
        # Use the discrete commutator [P,chi] on the freely evolved waves
        # after both generating drives have ceased.
        if i>=n:
            plus=(ramps[:,i+1]-ramps[:,i])[:,None]
            minus=(ramps[:,i-1]-ramps[:,i])[:,None]
            f=(high*plus*nxt+low*minus*old)/dt**2
            # Independent histories for the actual forced drives.
            j=np.stack((f[0]+f[1],f[0]-f[1]))
            after=waves+(low*(waves-past)+(dt/dx)**2*c_probe[i]*lap(waves)+dt**2*j)/high
            angle+=.5*dx*dt*(j*waves).sum(axis=1)
            self_term-=.5*high*(plus**2*nxt*q).sum()*dx/dt
            peak=max(peak,float(abs(waves).max()))
            past,waves=waves,after
        assert not nxt[:,[0,-1]].any()
        old,q=q,nxt
    # Actual residual displacement from independent finite-difference propagation.
    defect=max(float(abs(waves).max()),float(abs(waves-past).max()/dt))
    phase_error=abs(angle[0]-angle[1]-gamma)
    self_error=abs(angle.mean()-self_term)
    if wrong:
        assert peak>.1 and defect>.1
        symplectic=half[-1]*dx/dt*(past[1]*waves[0]-past[0]*waves[1]).sum()
        relative=float(np.sqrt(dx*((waves[0]-waves[1]-past[0]+past[1])**2).sum())/dt)
        assert relative>.1
        return relative,angle[0]-angle[1],angle[0]-angle[1]+symplectic/2,gamma
    assert peak>.1 and defect<1e-8
    assert max(phase_error,self_error,abs(moment-gamma))<1e-8
    assert self_term<0
    return gamma,self_term,defect,phase_error


if __name__=='__main__':
    certificates()
    print("g   steps per unit   original response   common self-phase")
    errors=[]
    for g in (.5,.375):
        results=[]
        for n in (240,480,960):
            r=run(n,g)
            print("%.3f   %3d   %.9f  %.7f"%(g,n,r[0],r[1]))
            errors.extend(r[2:])
            results.append(r)
        assert abs(results[2][0]-results[1][0])<1e-6
        gamma=results[-1][0]
        if g==.5: assert .22342<gamma<.22361
        else: assert .24979<gamma<.25001
    assert max(errors)<1e-8
    print("Both signed histories, symplectic products and self-phases match to 1e-8 on all meshes.")
    print("Misapplied profiles. Input g, differential residual, drive phase, relative scalar part, original response.")
    for g in (.5,.375):
        out=run(960,g,True)
        print("%.3f   %.6f   %.7f   %.7f   %.7f"%(g,*out))
