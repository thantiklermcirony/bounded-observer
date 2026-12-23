"""R66 local deterministic signal and global controlled-velocity calibration."""
from fractions import Fraction as Fr
from math import pi, sin, sinh
import numpy as np
from scipy.integrate import solve_ivp

if not __debug__:
    raise RuntimeError("Assertions required")

# Exact arithmetic for the elementary estimates. Trigonometric bounds are analytic.
Q=Fr
eps=Q(1,8)
T=Q(35,100)
a=Q(101,100)
cap=Q(64,10)
lo=Q(99,100)
assert Q(15,16)-(3*eps**4/2)**2/(4*Q(3,512))>Q(937,1000)
assert Q(707,1000)**2<Q(1,2)
assert 4*(1-Q(707,1000))**2 < T*T*3*Q(937,1000)
assert 2**8<cap**3
assert Q(11,10)*eps*T<Q(1,20)
assert cap*a*Q(11,10)*T*T/2<Q(44,100)
assert Q(44,100)*eps**2<Q(1,100)
assert Q(174,100)**2>3
S=6*(Q(1,16)+Q(1,256))
force=Q(174,100)*eps**2*cap*a+S*Q(57,100)+eps**4*3
assert force<Q(42,100) and force*T<Q(15,100)
Dmax=((Q(15,100)**2+(Q(11,10)*eps)**2)/2+2*(1+Q(1,256))
      +S*Q(57,100)**2/2+3*eps**4*Q(57,100)+3*cap*a*eps**2/2)
assert Dmax<Q(24,10) and 3*Dmax<Q(27,10)**2
assert Q(4,10)/Q(27,10)>Q(14,100) and Q(69,100)/Q(27,10)>Q(24,100)
assert lo**2*Q(14,100)**2/2>Q(9,1000)
assert lo**2*Q(24,100)**2/2>Q(28,1000)
assert Q(9,1000)/Q(54,10)>Q(16,10000)
assert 2*lo*Q(16,10000)>Q(3,1000)
assert Q(63,100)/Q(27,10)>Q(23,100)
assert lo**3*Q(23,100)**2-Q(3,1000)>Q(48,1000)
print('Rational bounds passed: local |P-e| / e^3 > 0.009 throughout the window, > 0.028 at doubling for curved laws.')

def E(v): return 15/16+(2-v)**3/16+(v-1)**2/256
def trial(K,beta,e):
    t=np.array([2.,-1.,-1.])/3
    def rhs(v,y):
        x,p,s,U=y[:3],y[3:6],y[6],y[7]
        # x,p scaled by e^4.  sigma=e*s and P=e+e^3*U.
        S=3*v*((2-v)**3/16+1/256)
        b=1.5*v*(2-v)**3*(v-1)**2
        f=(sin(e*s)/e if K==1 else sinh(e*s)/e if K==-1 else s)
        G=(sin(2*e*s)/(2*e) if K==1 else sinh(2*e*s)/(2*e) if K==-1 else s)
        V4=v**(4/3)
        X=V4*np.exp(-2*x*e**4)
        P=e+e**3*U
        D=v*E(v)+((e**8)*(p@p+S*(x@x)+2*beta*b*x[0])+P**2+
             e**2*(X.sum()-K*e**2*f*f*X[0]))/2
        W=np.sqrt(3*D)
        q=V4*np.expm1(-2*x*e**4)/e**2
        accel=q-q.mean()-S*x-t*(K*f*f*X[0]+beta*b)
        return np.r_[p,accel,1+e**2*U,K*X[0]*G,1]/(v*W)
    y=np.zeros(9)
    sol=solve_ivp(rhs,(1,2),y,rtol=5.e-13,atol=2.e-15,dense_output=True,
                  method='DOP853',max_step=1/40)
    assert sol.success and .24<sol.y[-1,-1]<.35
    U=sol.sol(np.linspace(1.5,2,64))[7]
    if K==0:
        assert np.max(np.abs(U))==0
    else:
        assert np.min(K*U)>.009 and np.max(K*U)<.44 and K*U[-1]>.028
    for v in np.linspace(1.9,2.,16):
        u=sol.sol(v)
        s,m=u[6],u[:3]
        theta=(sin(e*s)/e if K==1 else sinh(e*s)/e if K==-1 else s)
        J=3*v*((2-v)**3/16+1/256)
        B=1.5*v*(2-v)**3*(v-1)**2
        b=v**(4/3)*np.exp(-2*m*e**4)
        grad=v**(4/3)*np.expm1(-2*m*e**4)/e**2
        pressure=-J*m-beta*B*t
        ricci=grad+pressure
        ricci[0]-=K*b[0]*theta**2
        corrected=(ricci[0]-ricci[1])+J*(m[0]-m[1])-(grad[0]-grad[1])
        assert abs(corrected+K*b[0]*theta**2+beta*B)<1.e-12
        if K: assert -K*corrected>.048
        else: assert abs(corrected)<=.003
    return U[-1]

print('Nonlinear Einstein background, (P(2)-e)/e^3 for K = -1, 0, +1 and three biases.')
for r in (3,5,9):
    for beta in (-1,0,1):
        vals=[trial(K,beta,2.**(-r)) for K in (-1,0,1)]
        print('e = 2^-%d  beta = %2d     '%(r,beta)+' '.join('%.9f'%x for x in vals))

print('Corrected Ricci readings reconstructed at 16 events in each trial. Thresholds passed.')

def shells(R):
    # Count exact integer triples by squared radius without allocating a cubic mesh.
    freq=np.zeros(4*R*R+1)
    freq[np.arange(1,2*R+1)**2]=2
    freq[0]=1
    N=1<<(int(12*R**2+1).bit_length())
    poly=np.fft.irfft(np.fft.rfft(freq,n=N)**3,n=N)
    count=np.rint(poly)
    assert abs(count-poly).max()<1.e-5 and count.sum()==(4*R+1)**3
    ix=np.flatnonzero(count)
    I=ix[(ix>=R**2)&(ix<=4*R**2)]
    k=np.sqrt(I)/R
    return k,count[I]*k/(2*pi*R)**3,int(count[I].sum())

def calibration(R):
    k,m,n=shells(R)
    e=1/R
    h=(e/(2*pi))**3
    def rhs(v,y):
        tau=y[0]
        A,B,C=y[6:].reshape(3,-1)
        b=v**(4/3)
        D=v*E(v)+.5*e**2*(1+3*b)+m@(C+b*A)/2
        z=(4*(v-1)*(2-v))**4
        return np.r_[1,b*z*z,b*z*tau,b*z*tau*(v-1),b*z*z*(v-1),b*z*z*(v-1)**2,
                     2*k*B,k*(C-b*A),-2*k*b*B]/(v*np.sqrt(3*D))
    y=np.zeros((3,len(k)))
    y[0]=y[2]=.5
    sol=solve_ivp(rhs,(1,2),np.r_[np.zeros(6),y.ravel()],rtol=2.e-12,atol=1.e-15,
                  method='DOP853',dense_output=True,max_step=1/36)
    assert sol.success
    tau,Z0,cross,moment,Z1,Z2=sol.y[:6,-1]
    c=moment/cross
    Z=64*(Z2-2*c*Z1+c*c*Z0)
    assert 0<c<1 and Z>0
    A,B,C=sol.y[6:,-1].reshape(3,-1)
    assert np.max(abs(A*C-B*B-.25))<1.e-11
    a=np.sqrt(4*pi*h/(3*e**2*Z))
    assert abs(e**2*a*a*Z/(2*h)-2*pi/3)<1.e-13
    nodes,wt=np.polynomial.legendre.leggauss(64)
    v=(3+nodes)/2
    states=sol.sol(v)
    rho=np.array([rhs(s,u)[0] for s,u in zip(v,states.T)])
    z=8*(4*(v-1)*(2-v))**4*(v-1-c)
    b=v**(4/3)
    assert abs(np.dot(wt/2,b*z*states[0]*rho))<1.e-11
    assert abs(np.dot(wt/2,b*z*z*rho)-Z)<1.e-11
    err=[]
    for K,fn in [(-1,np.sinh),(1,np.sin)]:
        for j in [1,2]:
            u=states[0]*e+a*np.sqrt(j)*z
            full=np.dot(wt/2,rho*b*(fn(u)**2-fn(states[0]*e)**2))*K*e**2/(2*h)
            err.append(abs(full-2*pi*K*j/3))
    return n,a,Z,max(err),max(err)/e

print('One winding with signed pulse, free band. Reference-path angles only, no finite quantum probability inferred.')
print('1/e   modes        a            Z        max angle residual   residual/e')
runs=[calibration(r) for r in (8,16,32)]
for r,(n,a,Z,err,scale) in zip((8,16,32),runs):
    print('%3d   %8d   %.8f   %.8f   %.8f   %.8f'%(r,n,a,Z,err,scale))
assert runs[0][3]>runs[1][3]>runs[2][3]>0
assert max(r[4] for r in runs)<20
print('Scalar-band calibration and reference potential checked using floating point.')
