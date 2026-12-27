"""R239 independent local internal propagation, clock, and geometry checks."""
import itertools, math
import numpy as np
from math import pi, sin, cos, exp, sqrt
S=np.array([0,1,-1,0])/sqrt(2)
T=np.array([0,1,1,0])/sqrt(2)
id2=np.eye(2)
G=np.kron(np.diag([1,1,-1,-1]),id2)
Q=np.kron(np.eye(4)-np.outer(S,S),np.array([[0,-1j],[1j,0]]))
port=np.kron(np.eye(4),np.diag([0,1]))
assert np.allclose(port@G,G@port) and not np.allclose(Q@G,G@Q)
assert np.allclose(np.diag([1,1,-1,-1])@S,T)
def turn(t,start,width):
    x=np.clip((t-start)/width,0,1)
    return 2*pi*(x**3*(10+x*(-15+6*x))) # C2 endpoints
def deriv(t,start,width):
    x=np.clip((t-start)/width,0,1)
    return 60*pi*(x*(1-x))**2/width
def flow(m,n,first,second,copy,gain=1,N=320,extra=False):
    t=np.linspace(1.,6.,N+1)
    alpha=(m*turn(t,*first)+n*turn(t,*second))*gain/8
    if extra:
        alpha+=turn(t,5.2,.45)/8
    beta=turn(t,*copy)/4
    state=np.kron(S,np.array([1.,0.])).astype(complex)
    # independent eight-state evolution, including noncommuting, concurrent drives
    largest=0.
    for da,db in zip(np.diff(alpha),np.diff(beta)):
        if da==db==0:continue
        eig,M=np.linalg.eigh(da*G+db*Q)
        state=M@(np.exp(-1j*eig)*(M.conj().T@state))
        largest=max(largest,abs(state.conj()@G@state),
                    abs(state.conj()@Q@state),abs(np.linalg.norm(state)-1))
    assert largest<2e-11
    return (state.conj()@port@state).real
print("Local internal evolution | both orderings, overlap, slabs and gain")
slab=[-.25,0,.25]
checks=0
for m,n in itertools.product((-1,1),repeat=2):
    for z in slab:
        for timing in ((1.8,1.05,2.0,.7),(2.7,.8,1.5,.5),(1.8,.6,2.9,.6)):
            u,w,v,h=timing
            for gain in (.7,1,1.05,1.3):
                for extra in (False,True):
                    x=flow(m,n,(u+z,w),(v-z,h),(4.1,.55),gain,extra=extra)
                    assert abs(x-sin((m+n)*pi*gain/4)**2)<3e-11
                    checks+=1
print(checks,"late flag checks passed, including an extra turn after storage")
for start in (1.1,2.1,2.5,2.8,3.5,4.1):
    pairs=[]
    for m in (1,-1):
        row=[flow(1,m,(1.8,.6),(3.1,.6),(start,.55),N=N) for N in (1600,3200,6400)]
        assert abs(row[2]-row[1])<6e-6
        pairs.append(row[2])
    print("copy %.1f, agree %.6f, differ %.6f"%(start,*[abs(x) for x in pairs]))
print("gain 1.05, failure for like signs %.8f"%cos(1.05*pi/2)**2)
def cum(v,h):
    return np.r_[0.,np.cumsum(v[1:]+v[:-1])*h/2]
# B=1/4, e=1/8 give A=0. sigma starts at zero at the station.
print("Equal radii f=.06, unit width, relative arrival offset, duration, loss, ratio")
f=.06
L2=2*(2*pi*f)**2
for gap in (0,.25,.5,.75,1,1.25):
    t=np.linspace(2,3+gap,32769)
    h=t[1]-t[0]
    x=deriv(t,2,1)*f
    y=deriv(t,2+gap,1)*f
    s=cum(x*x+y*y,h)
    dtau=np.exp(s)
    K=cum(dtau,h)[-1]
    drop=1-exp(-s[-1])
    assert abs(s[-1] - L2*10/7)<1e-10
    rest=cum(dtau*((x/dtau-2*pi*f/K)**2+(y/dtau-2*pi*f/K)**2),h)[-1]
    assert abs(rest*K+L2-K*drop)<1e-9
    print("%5.2f %.7f %.7f %.7f"%(gap,K,drop,K*drop/L2))
print("Saturation in weighted time")
for K in (.5,1,2):
    speed=1-L2/K
    assert speed>0
    area=1+K-L2/2
    assert abs(K*(1-speed)-L2)<1e-14
    print("K %.2f  end speed %.6f  end area %.6f"%(K,speed,area))
print("Flat embeddings at y=0, f=.06 | k, separation at pi, residual, minimum residual")
for k in (1,2,8,32,128,512):
    n=np.arange(k,k+2)
    radii=f/(sqrt(2)*n)
    def data(y,p,q):
        u=radii*np.exp(1j*n*p-y/2)
        v=radii*np.exp(1j*n*q-y/2)
        c=sqrt(.25-2*sum(radii*radii)/4)
        return np.r_[c*y,u,v]
    def norm(x):return np.linalg.norm(x)
    d=norm(data(0,0,0)-data(0,pi,0))
    h=.7
    r=exp(-h/2)
    delta=norm(np.tile(radii,2))/4
    floor=(1-r)**2*d/(2*h*h+(3-r)*pi*(1-r))
    assert 0<floor<=delta
    for a in (-1,0,1):
        for y in (0,h,2*h):
            p,q=.75,.1
            H=1e-4
            F=lambda x,z:data(y+x,p+z,q)
            residual=(F(H,0)+F(-H,0)-2*F(0,0))/(H*H)
            J=np.r_[0,1j*n*F(0,0)[1:3],0,0]
            Jp=np.r_[0,1j*n*F(H,0)[1:3],0,0]
            Jm=np.r_[0,1j*n*F(-H,0)[1:3],0,0]
            residual+=a*(J+(Jp-Jm)/H)
            assert abs(norm(residual)-delta*exp(-y/2))<3e-8
    print("%4d  %.9f %.9f %.9f"%(k,d,delta,floor))
