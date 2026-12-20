"""Independent finite-ring calculations and timing audit. Requires NumPy."""
from fractions import Fraction as Q
from itertools import product
from math import sin,sqrt,pi
from decimal import Decimal as D, getcontext
import numpy as np
if not __debug__:
    raise SystemExit("Assertions must be enabled.")
def small(x):
    assert np.max(np.abs(x))<2e-11
def comm(x,y):
    return x@y-y@x
# Cell basis first. Unwrap the displacement locally on every bond.
def ring(n,m,a):
    S=np.roll(np.eye(n),1,axis=0)
    I=np.eye(n)
    H=np.kron(I,np.diag([m,-m])) + np.kron(I-S,[[0,1],[0,0]])/a + np.kron(I-S.T,[[0,0],[1,0]])/a
    indices=np.arange(2*n)//2
    dx=a*((indices[None,:]-indices[:,None]+n//2)%n-n//2)
    vel=1j*H*dx
    flux=1j*(H@H)*dx/2
    small((vel@H+H@vel)/2-flux)
    small(comm(H,flux))
    P=np.diag((indices<=n//2).astype(float))
    h=(H@P+P@H)/2
    small(comm(H,h)-comm(H@H,P)/2)
    for j in range(n):
        k=2*pi*j/n
        T=np.kron((np.exp(1j*np.arange(n)*k)/sqrt(n))[:,None],np.eye(2))
        E,U=np.linalg.eigh(T.conj().T@H@T)
        small(E[1]**2-m*m-4*sin(k/2)**2/a**2)
        for s in (0,1):
            w=T@U[:,s]
            small(H@w-E[s]*w)
            small(flux@w-sin(k)/a*w)
            small(E[s]*(w.conj()@vel@w)-sin(k)/a)
    return H,S,flux
cases=0
for n in (7,12,19,32):
    for m,a in ((1,1),(2,.75)):
        ring(n,m,a)
        cases+=2*n
print('Finite eigenstates checked from site matrices:',cases)
M2,E2,F2=1,2,4
assert 4*E2-F2-3*M2==1
# Couple the current to a carried spin. Include both bands, all sites.
n=12
H,S,F=ring(n,1,1)
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
G=np.kron(H,np.eye(2))+np.kron(F,Z)
small(comm(G,np.kron(H,np.eye(2))))
small(comm(G,np.kron(S,np.eye(4))))
lam,U=np.linalg.eigh(G)
t=pi/(2*sqrt(3))
prop=(U*np.exp(-1j*t*lam))@U.conj().T
def leg(k,op):
    T=np.kron((np.exp(1j*k*np.arange(n))/sqrt(n))[:,None],np.eye(2))
    vals,W=np.linalg.eigh(T.conj().T@H@T)
    state=(T@W[:,1])[:,None]
    Y0=prop@np.kron(state,np.eye(2))
    return Y0.conj().T@np.kron(np.eye(2*n),op)@Y0
for sign in (+1,-1):
    k=sign*pi/3
    # GHZ expectation, contraction of the two diagonal and two cross terms.
    w=np.sum(leg(k,Y)*leg(k,X)*leg(-2*k,X))/2
    small(w-sign)
    print('Opposite preparations, YXX mean:',sign)
count=0
for labels in product(range(-3,4),repeat=3):
    for s in product(range(3),repeat=3):
        assert max(map(abs,labels))<=max(abs(2*labels[j]+labels[s[j]]) for j in range(3))
        count+=1
print('Finite current tables and reversal maps:',count)
print('Exact witness at pi/3, squared-energy combination =',4*E2-F2-3*M2)
print('N   drift at p=1     ratio to current at p=1    scaled drift / a^2')
for n in (6,12,24,48,96,192,384,768):
    a=2*pi/n
    drift=(2*sin(a)-sin(2*a))/a
    small(drift-4*sin(a/2)**2*sin(a)/a)
    small(drift/(sin(a)/a)-4*sin(a/2)**2)
    assert 0<drift<a*a
    print('%3d   %.9f       %.9f                 %.9f'%(n,drift,drift*a/sin(a),drift/a**2))
for e in range(1,9):
    j=lambda t:2*t+t**(e+1)
    for k in range(1,11):
        xs=[Q(1,(-2)**i) for i in range(k+1)]
        d=max(abs(2*j(y)+j(x)) for x,y in zip(xs,xs[1:]))
        assert abs(j(xs[0])-2*xs[0])<=(2**k-1)*d+2**k*abs(j(xs[k])-2*xs[k])
print('Dyadic error estimates: 80 exact cases')
# Source and assumptions are recorded in ElectronFlight.md.
getcontext().prec=45
T=list(map(D,['0.5','1','1.5','4.5','15']))
obs=list(map(D,['32.3','30.8','29.2','28.4','28.0']))
def g(t,m):
    return (t*(t+2*m)).sqrt()
def face(t,m):
    return (t+m)/g(t,m)
def avg(x,y,m):
    return (g(y,m)-g(x,m))/(y-x)
def timings(m,A):
    a,b,c,d,e=T
    z=avg(c,d,m)
    return [A*face(x,m) for x in T[:3]]+[A*(z+D('7.4')*v)/D('8.4') for v in (face(d,m),avg(d,e,m))]
A=D('8.4e9')/D(299792458)
fixed=timings(D('0.51099895069'),A)
other=timings(D('.5'),D('28.5'))
print('Bertozzi Table I. MeV, observed ns, fixed ns, fixed minus record, illustrative alternate ns')
for t,x,y,z in zip(T,obs,fixed,other):
    print(f'{t:4} {x:4} {y:.6f} {y-x:+.6f} {z:.6f}')
assert [i for i in range(3) if abs(fixed[i]-obs[i])>D('.7')]==[1]
assert all(abs(x-y)<D('.7') for x,y in zip(other,obs))
# Algebraic certificate. Squared times and squared ratios involve no roots.
def f2(t,m):
    return (t+m)**2/(t*(t+2*m))
a,b,c,d,e=map(Q,T)
x,y,z,u,v=map(Q,obs)
m0=Q('0.51099895069')
a0=Q(8400000000,299792458)
assert a0*a0*f2(b,m0)<(y-Q('.7'))**2
# Low m cannot fit b and high T, high m cannot fit b and low T.
# Upper bound needs just one feasible point for the three nominal times.
def certify(t,w,m,A,lo,hi):
    assert f2(b,m)/f2(t,m)<((y-lo)/(w+lo))**2
    assert f2(a,m)/f2(b,m)>((x+lo)/(y-lo))**2
    for E,o in zip((a,b,t),(x,y,w)):
        assert (o-hi)**2<A*A*f2(E,m)<(o+hi)**2
    print('Three-row extremal certificate ending at',t,'MeV:',float(lo),'< delta (ns) <',float(hi))
certify(c,z,Q('.44898029007'),Q('28.85440883'),Q('.45193'),Q('.45194'))
certify(e,v,Q('.49067937534'),Q('28.550363294'),Q('.56469'),Q('.56470'))
print('Last row used as a lower time envelope only in the second lower bound.')
print('Fixed-constant 1 MeV timing miss survives 0.05 ns rounding.')
assert a0*a0*f2(b,m0)<(y-Q('.75'))**2
print('All checks passed. No direct momentum or three-carrier data in these runs.')
