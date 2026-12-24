"""Two rate combinations. Direct four-spin computation plus certified scalar bounds."""
import sympy as sp
from itertools import combinations
from fractions import Fraction as Q
from math import factorial, isqrt
import numpy as np
from scipy.sparse import diags
from scipy.sparse.linalg import expm_multiply
I=sp.eye(16)
edges=list(combinations(range(4),2))
weights=[0,9,3,9,3,6]
def P(a,b):
    h,k=8>>a,8>>b
    return I[:,[i^h^k if bool(i&h)!=bool(i&k) else i for i in range(16)]]
M=sum((w*(I+P(a,b))/2 for w,(a,b) in zip(weights,edges)),sp.zeros(16))
singlet=(sp.eye(4)[:,1]-sp.eye(4)[:,2])/sp.sqrt(2)
ss=sp.kronecker_product(singlet,singlet)
probeA=sp.kronecker_product(singlet,sp.eye(4)[:,1])
probeR=P(1,2)*ss
# A counts flipped signs on 34. R counts equal signs on 13.
EA=sp.diag(*[int(i%4==2) for i in range(16)])
ER=sp.diag(*[int(bool(i&8)==bool(i&2)) for i in range(16)])
def split(ket,E,a,b,target):
    v1=(M-b*I)*ket/(a-b)
    v2=ket-v1
    assert M*v1==a*v1 and M*v2==b*v2
    V=sp.Matrix.hstack(v1,v2)
    assert V.T*E*V==target*sp.Matrix([[1,-1],[-1,1]])
    return V
VA=split(probeA,EA,18,24,sp.Rational(1,4))
VR=split(probeR,ER,12,18,sp.Rational(1,8))
print("PASS exact four-spin amplitudes A=[18,24], R=[12,18]. Same gap, relative rate factor two.")
# Rational brackets for pi by Machin and alternating series for atan and cos.
def atan_bracket(x):
    f=sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(20))
    return f,f+x**41/41
a,b=atan_bracket(Q(1,5))
c,d=atan_bracket(Q(1,239))
lo,hi=16*a-4*d,16*b-4*c
assert 3<lo<hi<4
def root(n):
    k=10**16
    p=isqrt(n*k*k)
    return Q(p,k),Q(p+1,k)
def cos_bounds(t):
    f=sum((-1)**k*t**(2*k)/factorial(2*k) for k in range(16))
    return f,f+t**32/factorial(32)
def witness(low,high):
    x=(root(high)[0]-root(low)[1])/2
    y=(root(high)[1]-root(low)[0])/2
    assert 0<x<y<1
    return (1-cos_bounds(lo*x)[1])/2,(1-cos_bounds(hi*y)[0])/2
AL,AU=witness(73,97)
RL,RU=witness(49,73)
assert Q(73038546,10**8)<AL<AU<Q(73038547,10**8)
assert Q(87712762,10**8)<RL<RU<Q(87712763,10**8)
def n2(l):
    return Q(4*l*l,99)-Q(68*l,33)+Q(703,22)
assert all(n2(l)<16 for l in (12,18,24))
assert RL-AU-Q(8,1024)>Q(138,1000)
print("Scattering values fA in (0.73038546,0.73038547), 2 fR in (0.87712762,0.87712763)")
print("2 fR - fA > 0.138 for launch T=1024, all single reads t>=1024")
# Same a priori sample size per group. exp(-2*n*threshold^2/(1+4)).
assert 2*2500*Q(69,1000)**2/5>Q(461,100)
assert sum(Q(461,100)**i/factorial(i) for i in range(30))>100
print("2500 launches per directly prepared test suffice for each one-sided error < 1%")
# Evaluate the full 16-state model, without assuming the two-probe reduction.
spec,V=np.linalg.eigh(np.array(M,float))
F=(np.eye(4)-np.eye(4)[:,[0,2,1,3]])/2
def check_angle(ph):
    U=(V*np.exp(-1j*ph))@V.T
    def rate(v,E):
        return np.linalg.norm(np.array(E,float)@U@np.array(v,float))**2
    return np.array([rate(probeA,EA),2*rate(probeR,ER)])
for alpha in [0,.019,.43,1.53,7.4,151.45]:
    a,r=check_angle(alpha*spec)
    assert abs(2*a-1+np.cos(6*alpha))<1e-11 and abs(a-r)<1e-11
np.testing.assert_allclose(check_angle(np.pi*np.sqrt(spec+.25)),[float(AL),float(RL)],rtol=0,atol=1e-12)
# Finite separation. Reconstruct outgoing spin states from 16 propagated modes.
def solve(h,u):
    x=np.arange(h,9,h)
    f=x**6*np.exp(-x*x/2)
    f/=np.linalg.norm(f)
    states=[]
    for l in spec:
        H=diags([-np.ones(len(x)-1)/h**2,2/h**2+l/x**2,-np.ones(len(x)-1)/h**2],[-1,0,1],format='csr')
        states.append(np.exp(-1j*np.pi*np.sqrt(l+.25))*expm_multiply(.5j*u*H,f))
    states=np.stack(states)
    def rate(v,E):
        z=V@((V.T@np.array(v,float))*states)
        assert abs(np.linalg.norm(z)-1)<5e-11
        return np.linalg.norm(np.array(E,float)@z)**2
    e=np.eye(16)
    Mx=np.array([[1,1],[1,-1]])/np.sqrt(2)
    Had=np.kron(np.kron(Mx,Mx),np.kron(Mx,Mx))
    mz=np.diag([int(n in (0,3,12,15)) for n in range(16)])
    mx=Had.T@mz@Had
    def avg(ids,E):
        return np.mean([rate(e[:,[i]],E) for i in ids])
    l,r,z=avg([8,4],mx),avg([2,1],mx),avg([5,6,9,10],mz)
    miss=1-rate((e[:,[2]]-e[:,[1]])/np.sqrt(2),np.kron(np.eye(4)-F,np.eye(4)-F))
    assert abs(l-1/8-miss/8)<1e-11 and abs(r-3/8+miss/8)<1e-11
    return np.array([rate(probeA,EA),2*rate(probeR,ER),miss,1+6*z-10*(r-l)])
for j,(m0,m1,d0,d1) in zip([2,1.5,1],[(6839781,7032515,48132783,48970521),
    (3860846,3942156,27133357,27486779),(1721928,1746021,12085374,12190092)]):
    x,y=[solve(h,j/1024) for h in (.04,.02)]
    assert max(abs(x-y))<5e-10
    for a,r,m,z in (x,y):
        assert m0*1e-13<m<m1*1e-13 and d0*1e-13<z<d1*1e-13 and r-a>.138
    print("u*T=%g: fA=%.7f 2*fR=%.7f miss=%.9f D=%.9f"%(j,*y))
print("PASS both meshes inside analytic intervals. Mesh agreement is a numerical check.")
