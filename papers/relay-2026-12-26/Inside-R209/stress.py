"""Numerical checks for Stress.md and Reference.md. No measured data."""
from math import exp, pi, sqrt
from itertools import product
import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm

# Radius-one cutoff moments by radial integration.
def integrate(f):
    return 4*pi*quad(lambda r: r*r*f(r),0,2,points=[1])[0]
def chi(r):
    return min(1.,2-r)
D2=integrate(lambda r:chi(r)**2)
J2=integrate(lambda r:(r*chi(r))**2)
G2=integrate(lambda r:float(r>1))
assert np.allclose([D2,J2,G2],[52*pi/15,32*pi/7,28*pi/3],rtol=1e-13,atol=0)
D,J,G=map(sqrt,[D2,J2,G2])
def amplitude(r,x):
    return sqrt(2*x)*(D+2*r*J)+sqrt(2*D*(G+r*D))+2*r*sqrt(J*D)
def upper(x):
    return min(1.,x*x*amplitude(x,x)**2/(8*pi**2))
for x in np.geomspace(1e-5,4.,160):
    exact=quad(lambda r:r*amplitude(r,x)**2/(4*pi**2),0,x)[0]
    assert 0 < min(1.,exact) <= upper(x)
M,L,R,delta=1.,2.,10.,.001
bound=upper(L*delta*R/(M*M))
achievable=(1-pi**2/((R/2)**2*(L**2-M**2)))/exp(1)
assert bound<.000238 and achievable>.3194
print('Three cutoff moments and 160 radial bounds verified.')
print('M=1 L=2 R=10 delta=0.001')
print('Restricted upper %.10f   full lower %.10f'%(bound,achievable))
for d in (.001,.0005,.00025,.000125):
    print('delta %.6f   fixed R upper %.10f   R=0.01/delta upper %.10f'%
          (d,upper(L*d*R/M**2),upper(L*d*(.01/d)/M**2)))

# A compact radial test g=(1-|y|^2)_+ used just to check the soft leading term.
# Its overall normalization cancels in the following ratio.
def hat(p):
    return sqrt(2/pi)*quad(lambda r:r*r*(1-r*r)*np.sinc(p*r/pi),0,1)[0]
def ratio(z):
    return 2*quad(lambda r:r*hat(r)**2,0,z)[0]/(hat(0)*z)**2
ratios=[ratio(x) for x in [.5,.1,.01,.001]]
assert all(0<u<v<1 for u,v in zip(ratios,ratios[1:])) and ratios[-1]>.999999
print('Soft one-particle integral / leading term',*(f'{x:.8f}' for x in ratios))

# Test momentum inequalities, including off-axis and multiple light quanta.
rng=np.random.default_rng(209)
p=rng.normal(size=(2048,3))
e=np.sqrt(1+(p*p).sum(1))
q1,q2=rng.normal(size=(2,len(p),3))
q=q1+q2
u=np.linalg.norm(q1,axis=1)+np.linalg.norm(q2,axis=1)
total=e+u
ds=total**2-np.sum((p+q)**2,axis=1)-1.
assert np.all(u/total<=ds) and np.all(ds<=4*total*u)
print('2048 relativistic momentum comparisons verified.')

# Finite matrix illustration of parity. The auxiliary mode is a toy oscillator.
# Its frequencies are chosen, not a discretization of the field net.
n=6
I=np.eye(n)
P=np.diag((-1.)**np.arange(n))
V=I[np.arange(n)^1]
parity=np.kron(P,P)
even=np.diag(parity)>0
assert np.allclose(V@V,I) and np.allclose(P@V@P,-V)
def rnd():
    return rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
def herm():
    A=rnd()
    return (A+A.conj().T)/2
def stress():
    A=herm()
    return (A+P@A@P)/2
def enc(A):
    return np.kron((A+P@A@P)/2,I)+np.kron((A-P@A@P)/2,V)
Jcode=np.column_stack([np.kron(I[:,i],I[:,i%2]) for i in range(n)])
def close(A,B):
    np.testing.assert_allclose(A,B,rtol=1e-10,atol=1e-10)
A,B=rnd(),rnd()
close(enc(A@B),enc(A)@enc(B))
close(enc(A.conj().T),enc(A).conj().T)
close(enc(A)@Jcode,Jcode@A)
close(parity@Jcode,Jcode)
close(parity@enc(A),enc(A)@parity)
vac=np.eye(n**2)[:,0]
ops=[np.kron(stress(),I)+np.kron(I,stress()) for _ in range(3)]
ops=[expm(.1j*a) for a in ops]
small=[a[np.ix_(even,even)] for a in ops]
count=0
for length in range(1,6):
    for word in product(range(3),repeat=length):
        y,z=vac,vac[even]
        for j in word:
            y,z=ops[j]@y,small[j]@z
        close(y[even],z)
        close(y[~even],0)
        count+=1
# An unavailable isolated odd operation fails the same comparison.
close((np.kron(V,I)@vac)[even],0)
close(np.linalg.norm(np.kron(V,I)@vac),1)
print('Finite parity model:',count,'even histories, isolated odd control and encoding verified.')
times=np.linspace(.02,.17,14)
gates=[expm(.1j*herm()) for _ in times]
h=np.diag(np.arange(n))
for radius in [1,4,16,64]:
    # On the code the light energy is at most 1/radius in this example.
    H=np.kron(h,I)+np.kron(I,h/radius)
    y,z=Jcode,I
    for g,t in zip(gates,times):
        y=expm(-1j*t*H)@enc(g)@y
        z=expm(-1j*t*h)@g@z
    err=np.linalg.norm(y-Jcode@z,ord=2)
    assert 0<err<=sum(times)/radius+1e-10
    print('Toy radius %2i   gate error %.8f   bound %.8f'%(radius,err,sum(times)/radius))
