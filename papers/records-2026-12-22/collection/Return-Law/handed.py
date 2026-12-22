"""Direct transport in both directions and exact bounds on a coupled finite pulse."""
from fractions import Fraction as F
from math import sin, cos, pi, sqrt, exp, log
import numpy as np
from scipy.integrate import solve_ivp

J=np.array([[0.,-1.],[1.,0.]])
def Q(a):return np.array([[cos(a),-sin(a)],[sin(a),cos(a)]])
def length(a):return sqrt(abs(a)*(4*pi+abs(a)))

def Gcircle(area,t):
    # t ranges from zero to one. Derivative with respect to t.
    h=1+abs(area)/(2*pi)
    d=sqrt(h*h-1)
    D=np.diag([h+d,h-d])
    P=np.diag([sqrt(h-d),sqrt(h+d)])
    rate=pi*(1 if area>=0 else -1)
    U=Q(t*rate)
    B=U@D@U.T
    return P@B@P,rate*P@(J@B-B@J)@P

def Hcircle(area,t):
    # beta+i*m for the circle and its derivative.
    h=1+abs(area)/(2*pi)
    q=sqrt((h-1)/(h+1))
    y=(1+q)/(1-q)
    rate=2*pi*(1 if area>=0 else -1)
    v=q*complex(cos(t*rate),sin(t*rate))
    return 1j*y*(1-v)/(1+v), 2*y*rate*v/(1+v)**2

def transport(A,B,offset=False):
    S=length(A)+(abs(B) if offset else length(B))
    def data(s):
        t=s/S
        G,dG=Gcircle(A,t)
        if offset:w,dw=t*B+1j,B+0j
        else:w,dw=Hcircle(B,t)
        m,dm=w.imag,dw.imag
        return m*G,(dm*G+m*dG)/S,dw.real*J/S
    angles=[]
    for e in [1,-1]:
        def rhs(s,U):
            M,dM,dB=data(s)
            return -.5*np.linalg.solve(M,(dM-e*dB)@U.reshape((2,2))).ravel()
        out=solve_ivp(rhs,(0,S),np.eye(2).ravel(),t_eval=np.linspace(0,S,129),
                      method='DOP853',max_step=S/100,rtol=1.e-12,atol=1.e-14)
        assert out.success
        for s,Fv in zip(out.t,out.y.T):
            M,dM,dB=data(s)
            U=Fv.reshape(2,2)
            assert np.linalg.norm(U.T@M@U-np.eye(2))<1e-10
            speeds=np.linalg.svd(U.T@(dM-e*dB)@U,compute_uv=False)
            assert abs(speeds[0]-1)<1e-10
            assert abs(speeds[1]-abs(2*length(A)/S-1))<1e-10
        ang=(-A+e*B)/2
        assert np.linalg.norm(U-Q(ang))<1e-10
        angles.append(ang/pi)
    print('offset' if offset else 'closed','S/pi %.8f angle/pi %.5f %.5f'%(S/pi,*angles))

def characteristics():
    # Check the local energy balances independently for arbitrary gradients.
    rng=np.random.default_rng(25613)
    for _ in range(200):
        a,b,u,v,vx,ux=rng.normal(size=(6,2))
        m,t,k=rng.uniform(.3,5,size=3)
        d,beta=a
        q,p=b
        # Temporal and spatial derivatives of the scalar derivatives
        px,qx=rng.normal(size=2)
        P=.5*d*(u@u-v@v)+beta*(u@J@v)
        qt=px-q/t+P/(k*t)
        ut=vx-(d*(q*u-p*v)+beta*J@(q*v-p*u))/m
        for e in [1,-1]:
            z=sqrt(m)*(u-e*v)
            zz=sqrt(m)*(u+e*v)
            D=q-e*p
            Dp=q+e*p
            dz=sqrt(m)*(ut-vx)+.5*d*Dp*z/m
            dd=qt-px
            assert np.linalg.norm(dz-e*beta*Dp*J@z/(2*m)+D*(d*np.eye(2)+e*beta*J)@zz/(2*m))<1e-10
            assert abs(k/2*D**2+k*t*D*dd+z@dz+k/2*D*Dp)<1e-10
    print('400 local null transport and energy comparisons passed')

def bounds():
    # Rational enclosures for the proof. Use pi < 355/113, atanh(1/3) series.
    sqrt5=F(22361,10000)
    assert sqrt5**2>5
    log2lo=2*sum(F(1,3)**(2*j+1)/(2*j+1) for j in range(6))
    H=F(1014,100)
    assert F(355,113)*sqrt5 < H*log2lo
    w,t=F(1,10000),F(2001,1000)
    d,Z=F(1415,1000),F(2001,1000)
    assert d**2>2 and Z**2>2*t
    zm,dc,dm,dp=F(72,100000),F(121,10**6),F(12,10000),F(8,1000)
    assert w*d*H*Z/4 < zm
    assert w*(d+1)/2 < dc
    assert w/2*(d+1+H*Z**2/2) < dm
    assert (t-1)/2*(dm+H*Z*zm) < dp
    assert max(dm,dp)<1/t
    # log(2/1.999), log(2.001/2) both exceed .001/2.001.
    assert dc<F(1,2001)
    assert w*dp/2==F(4,10**7)<F(1,2000001)
    assert F(3,16)-F(1,10**6)/w>F(1,8)
    assert F(5,16)+F(1,10**6)/w<F(3,8)
    err=(t-1)*d*H*zm/2
    grav=(t-1)*((2+t*dm)*dm+zm**2)/4
    assert err<F(52,10000) and grav<F(61,100000)
    print('coupling speed <',H)
    print('opposite calibrated norm <',zm,'clock offset <',dc)
    print('left and right clock derivative errors below',dm,dp)
    print('preselected receiver, return within 1e-6 of t=2')
    print('amplitude error <',err,'< 0.0052')
    print('K times additional log-lapse error <',grav,'< 0.00061')
    print('full area-law factor %.8f, scalar-clock factor 2, homogeneous K*cost %.8f'
          %(exp(pi*sqrt(5)),log(2)/4))

if __name__=='__main__':
    for offset in [False,True]:
        for A,B in [(-pi,0.),(0.,pi),(-pi/2,pi/2),(.4*pi,-.75*pi)]:
            transport(A,B,offset)
    characteristics()
    bounds()
