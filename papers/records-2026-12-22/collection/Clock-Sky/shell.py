"""Constraint-preserving local changes of lapse and a transverse screen test."""
import numpy as np
from numpy import sin,cos,sqrt,pi
def check(a,b,tol=1.e-9):
    assert np.max(abs(np.asarray(a)-np.asarray(b)))<tol,(a,b)
# Flat periodic slice, 3 spatial directions. All quantities depend on coordinate 1 only.
# Fields with constant gradients use winding or local charts. Clock momentum solves H=0.
for size in (64,128,256):
    x=np.arange(size)*2*pi/size
    def deriv(a):
        return np.fft.ifft(1j*np.fft.fftfreq(size,1/size)*np.fft.fft(a)).real
    p=.35+.13*sin(x);t=.2+.07*cos(2*x);u=.1+.04*sin(3*x)
    Q=p*p+t*t+u*u-(p+t+u)**2/2
    N=sin(x);M=np.ones_like(N)
    v=N*deriv(M)-M*deriv(N)
    # One additional scalar with constant gradient 1, Y=1/2.
    q=.7+.15*cos(x)
    rod=2*deriv(p)-q
    for name,eta,k in [('quadratic',0,0),('quartic',.8,0),('hidden',0,.6),('nonlinear',0,0)]:
        matter=.5*(q*q+1)+k*(q-.7)**2
        vel=q+2*k*(q-.7)
        hy=M
        if name=='nonlinear':
            matter=sqrt(2*(1+q*q))-1
            vel=q*sqrt(2/(1+q*q))
            hy=sqrt((1+q*q)/2)
        pure=2*Q-6+eta*Q*Q
        used=pure+matter+1.5+.5*rod**2
        assert max(used)<0
        clock=sqrt(-2*used)
        check(used+.5*clock**2,0)
        check(-2*deriv(p)+rod+q,0)
        # Variation of scalar curvature wrt h gives only the two transverse diagonal entries.
        # T = F_R = -1/2. Explicitly evaluate both Poisson variations before integration by parts.
        T=-.5
        d2=lambda a:deriv(deriv(a))
        Ft=(2+2*eta*Q)*(2*t-p-t-u)
        Fu=(2+2*eta*Q)*(2*u-p-t-u)
        grav=(-d2(T*N)*M+d2(T*M)*N)*(Ft+Fu)
        mat=(-deriv(N*hy)*M+deriv(M*hy)*N)*vel+v*rod
        pb=np.mean(grav+mat)
        B=-(Ft+Fu)
        flow=np.mean(v*(T*deriv(B)+hy*vel+rod))
        check(pb,flow)
        if name in ('quadratic','nonlinear'):check(pb,0)
        if name=='quartic':assert abs(pb)>1e-4
        if name=='hidden':check(pb,-.09)
        print(size,name,'mean bracket %.10f'%(0 if abs(pb)<1e-12 else pb))
# Unit common speed, an electromagnetic Hamiltonian and characteristic screens
I=np.eye(3)
def bi(D,B):
    z=D@B; a=1+D@D;b=1+B@B
    R=sqrt(a*b-z*z)
    g=np.r_[b*D-z*B,a*B-z*D]/R
    C=2*np.outer(D,B)-np.outer(B,D)-z*I
    h=(np.block([[b*I-np.outer(B,B),C],[C.T,a*I-np.outer(D,D)]])-np.outer(g,g))/R
    return R-1,g,h
J=np.array([[0.,-1.],[1.,0.]])
def speeds(h,i):
    sl=[(i+1)%3,(i+2)%3]
    sl=sl+[s+3 for s in sl]
    j=np.zeros_like(J)
    L=np.block([[j,J],[-J,j]])@h[np.ix_(sl,sl)]
    ev=np.linalg.eigvals(L)
    assert max(abs(ev.imag))<1e-7
    return np.sort(ev.real)
rng=np.random.default_rng(8531)
for _ in range(160):
    D,B=rng.standard_normal((2,3))*.25
    val,g,h=bi(D,B)
    check(np.cross(g[:3],g[3:]),np.cross(D,B))
    for i in range(6):
        e=1.e-5*np.eye(6)[i]
        lo=bi(D-e[:3],B-e[3:])[1];hi=bi(D+e[:3],B+e[3:])[1]
        check((hi-lo)/2e-5,h[:,i],1e-8)
    a=rng.uniform(.3,3);c=rng.uniform(-.4,.4)
    canonical=np.block([[a*I,c*I],[c*I,(1+c*c)*I/a]])
    for i in range(3):check(speeds(canonical,i),[-1,-1,1,1],1.e-7)
print('160 nonlinear flux identities, Hessian checks and 480 quadratic screens passed')
for d in (0,.1,.5,1):
    H=bi(d*I[0],np.zeros(3))[2]
    along=speeds(H,0);across=speeds(H,1)
    check(along,[-1,-1,1,1])
    check(across,np.array([-1,-1,1,1])/sqrt(1+d*d))
    print('D %.2f parallel %.9f transverse %.9f'%(d,along[-1],across[-1]))
