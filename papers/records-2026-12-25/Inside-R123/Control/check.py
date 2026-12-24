"""Six internal qubits, one expansion constraint. Synthetic dimensionless examples."""
from fractions import Fraction as F
from math import pi, sqrt, exp
from numpy.polynomial.legendre import leggauss
import numpy as np
I1,I2=F(16,35),F(1024,3003)
N=500000
def certificates():
    # Use pi < 22/7 and separate derivative bounds on each type of gate.
    c=F(22,7)
    assert c/(4*N*F(1,20)*I1)<F(7,100000)
    assert c/(16*N*F(1,4)*I2)<F(22,10000)**2
    for label,h,z,b1,b2 in [('local',F(7,100000),38,F(201,100),2),
                            ('paired',F(22,10000),F(32,5),3,1)]:
        p1=h*z
        p2=h*(z/4+3*z*z/2)
        s0=b1*h
        s1=b1*p1
        s2=b1*p2+b2*p1*p1
        assert s0<F(7,1000) and s1<F(43,1000) and s2<F(42,100)
        assert 2*s1+s2 < 3*(1-s0)/4
        print('%-6s  modulation <= %.10f   first <= %.10f   second <= %.10f'%(label,s0,s1,s2))
    V=10**12
    assert F(N*N,2*V)==F(1,8) and F(N,3*V)*10**4==F(1,600)
    # Bang-bang unit acceleration template.
    a=F(1,4)
    integral=2*(a**5/20+a/256-a**3/48+a**5/20)
    assert integral==F(23,15360)
    print('Sharp leading coefficient',integral/16)
    print('Power-law baseline coefficient',integral*F(9,256))
    # Robust example. The ideal score is (2+sqrt(2))/4.
    e=F(1,200)
    win=(2+F(1414,1000))/4
    assert win-13*c*e/4-c*c*e**2/4>F(801,1000)
    assert 1-(F(1,2)-c*e/2)**2<F(758,1000)
    print('Within 0.5 percent scale error: pass > 0.801 vs independent-setting classical < 0.758')
    z=F(38,5)
    h=F(22,10000)
    d1=3*h*z
    d2=3*h*(z/4+3*z*z/2)+(h*z)**2
    assert d1<F(51,1000) and d2<F(59,100) and 2*d1+d2<3*(1-3*h)/4
    k=8192
    gap=(F(801,1000)-F(758,1000))/2
    risk=exp(-2*k*gap**2)
    assert risk<.00052
    print('Serial trials %d   per-hypothesis tail bound %.9f'%(k,risk))

I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1.,-1.])
H=(X+Z)/sqrt(2)
P=[(I+Z)/2,(I-Z)/2]
def product(*parts):
    a=np.array([[1]],complex)
    for z in parts:a=np.kron(a,z)
    return a
def site(place,mat):
    v=[I]*6
    v[place]=mat
    return product(*v)
def read(obs):
    return (Z+obs)/sqrt(2+np.trace(Z@obs).real)
def gate(src,targ,settings):
    return sum(site(src,P[j])@site(targ,read(M)) for j,M in enumerate(settings))
# Signal A, signal B, settings a and b, success register, calibration.
pre=[site(0,H),site(1,H)]
post=[site(2,H),site(3,H),gate(2,0,[X,Z]),gate(3,1,[(X-Y)/sqrt(2),(X+Y)/sqrt(2)])]
flag=np.zeros((64,64),complex)
for n in range(64):
    A,B,a,b=[(n>>k)&1 for k in (5,4,3,2)]
    win=(A^B)==(a&b)
    flag[n^(2*int(win)),n]=1
post.extend([flag,site(5,X)])
E=np.eye(64,dtype=complex)
K=(site(0,Z)+site(1,Z))/2
H0=[(E-M)/2 for M in pre]+[K,-K]+[(E-M)/2 for M in post]
L=[.05,.05,.25,.25]+[.05]*6
for j,T in enumerate(H0):
    assert np.linalg.norm(T.conj().T-T)<1e-14
    if j not in (2,3):assert np.linalg.norm(T@T-T)<1e-14
    else:assert np.linalg.norm(T@T@T-T)<1e-14

def parameters(j,x):
    B=64*x**3*(1-x)**3
    if j in (2,3):
        h=B*sqrt(pi/(16*N*L[j]*float(I2)))
        return 2*(1-h*h)*h*np.sqrt(2-h*h)
    h=B*pi/(4*N*L[j]*float(I1))*(.5 if j==9 else 1)
    return h*(2+h)

# Numerical replay takes matrix square roots via the eigenbasis of each
# material operator, integrates eigenvalues, strips common phases and composes.
def evolution(C=1,nodes=48,affine=False):
    t,w=leggauss(nodes)
    t=(1+t)/2
    w=w/2
    blank=E[:,0].copy()
    state=blank
    for j,T in enumerate(H0):
        x,Q=np.linalg.eigh(T)
        f=parameters(j,t)
        # Rationalize for narrow rotations. A prescribed additive benchmark
        # keeps all controls and only replaces the shared pulse response.
        y=x[:,None]*f[None,:]
        if affine and j in (2,3):d=y/2
        else:d=y/(1+np.sqrt(1+y))
        phases=4*C*N*L[j]*(d@w)
        U=(Q*np.exp(-1j*phases))@Q.conj().T
        assert np.linalg.norm(U.conj().T@U-E)<1e-11
        state=U@state
        if j==3:
            pair=state.reshape(2,2,16)[:,:,0]
            conc=2*abs(np.linalg.det(pair))
            if C==1:
                target=np.ones((2,2),complex)/2 if affine else np.exp(1j*pi/4*np.array([[1,-1],[-1,1]]))/2
                assert abs(np.vdot(pair,target))>1-1e-12
    prob=(abs(state)**2).reshape(2,2,2,2,2,2)
    return np.array([conc,prob[:,:,:,:,1,:].sum(),prob[:,:,:,:,:,1].sum()])

def numerical():
    for C in [.97,.995,1.,1.005,1.03]:
        p=evolution(C)
        assert np.max(abs(p-evolution(C,24)))<1e-10
        assert abs(p[2]-np.sin(pi*C/4)**2)<1e-12
        if C==1:
            assert abs(p[1]-(2+sqrt(2))/4)<1e-12
            assert abs(p[0]-1)<1e-12
        print('C %.3f   concurrence %.9f   pass %.9f   calibration %.9f'%((C,)+tuple(p)))
    alt=evolution(affine=True)
    print('Additive null   concurrence %.9f   pass %.9f   calibration %.9f'%tuple(alt))
    assert alt[0]<1e-10 and alt[1]<.75
    probs=[sum((a[x]^b[y])==(x&y) for x in range(2) for y in range(2))/4
           for a in [(0,0),(0,1),(1,0),(1,1)] for b in [(0,0),(0,1),(1,0),(1,1)]]
    assert max(probs)==.75
    print('All 16 deterministic local answer tables checked')
def template(t):
    return np.where(t<.25,t*t/2,np.where(t>.75,(1-t)**2/2,1/16-(t-.5)**2/2))
def costs():
    # Check clamped extremal kernel. A random feasible piecewise acceleration
    # has its constant and linear projections subtracted and is normalized.
    rng=np.random.default_rng(123)
    t=np.arange(201)/200
    x=np.arange(.5,200,1)/200
    A=np.stack([np.ones(200),x])
    b=rng.normal(size=(200,500))
    b-=A.T@np.linalg.solve(A@A.T,A@b)
    b/=np.max(abs(b),axis=0)
    K=np.maximum(t[:,None]-x[None,:],0)/200
    assert np.max(abs(K@b)-template(t)[:,None])<1e-12
    assert np.max(abs(K@np.sign((x-.25)*(x-.75))-template(t)))<1e-12
    print('500 clamped comparisons and one extremizer checked')
    t,w=leggauss(32)
    x=np.concatenate([a+(b-a)*(t+1)/2 for a,b in [(0,.25),(.25,.75),(.75,1)]])
    weights=np.concatenate([w/8,w/4,w/8])
    for tau in [.01,.001,.0001,.00001]:
        # Unsmooth limiting construction for the general baseline.
        c0=2-sqrt(tau)
        B=2*c0/3
        W=np.exp(tau*x)*np.sqrt(1+B*np.expm1(-1.5*tau*x))
        f=(1-2*sqrt(tau))*tau*tau*template(x)
        phase=W*f*f/(2*(1+np.sqrt(1-f*f))*(2+np.sqrt(1+f)+np.sqrt(1-f)))
        val=weights@phase/tau**4
        print('T %.5f   phase/(S T^5) %.10g   fraction of sharp %.8f'%(tau,val,val/(23/245760)))
        assert 0<val<23/245760
    assert val>.98*23/245760
if __name__=='__main__':
    certificates()
    numerical()
    costs()
