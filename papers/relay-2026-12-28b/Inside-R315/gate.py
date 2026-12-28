"""R315. A finite witness and explicit phase programming.
The operator proof of the converse is given in Gate.md.
"""
from math import sqrt, acos, cos, sin, log, comb, pi
from fractions import Fraction as F
import numpy as np

assert __debug__
R=F(4864,3375)
q=sqrt(R)
r=(q-1)/(q+1)
eps=1e-7
eta=2*eps
alpha=acos(1-eta)
beta=2.5e-7
H=F(6326,10_000_000)
b=F(25,100_000_000)
a=F(63246,100_000_000)
rr=F(91113,1000000)
rr1=F(92,1000)
assert ((1+rr)/(1-rr))**2 < R < ((1+rr1)/(1-rr1))**2
assert a*a/2-a**4/24 > F(2,10000000)
assert 2*(1-rr1**2/8)*(b/2-(b/2)**3/6)>F(2,10000000)
assert a<H and 143*H+a+b<rr
assert 144*a+b<rr
assert F(36547,100000)**2/145**2/64<F(1,10_000_000)
y=F(36547,100000)
assert sum(y**i/F([1,1,2,6,24,120,720][i]) for i in range(7))>R
targets=np.array([-r]+[float((2*i-143)*H) for i in range(144)]+[r])
weights=q*(1-targets)/(1+targets)
assert np.all((1-1e-14<=weights)&(weights<=float(R)+1e-14))
assert np.min(np.diff(targets[1:-1]))>2*alpha
assert targets[-2]+alpha<r-beta and targets[1]-alpha>-r+beta
print('146 settings verified. r %.12f, alpha %.12f, beta %.10f.'%(r,alpha,beta))
print('145-point diameter deficit %.9f'%(r-144*alpha-beta))
print('Upper bound from 146 labels %.11g'%(log(R)**2/(145**2*64)))

def dilation(C):
    d=len(C)
    I=np.eye(d)
    U,t,W=np.linalg.svd(C)
    c=np.diag(np.sqrt(np.maximum(0,1-t*t)))
    A=U@c
    B=c@W
    E=-np.diag(t)
    X=-np.linalg.solve(I+C,A)
    S=B@X+E
    final=np.block([[C,A],[-S.conj().T@B,-S.conj().T@E]])
    assert np.linalg.norm(final.conj().T@final-np.eye(2*d))<2e-11
    assert np.linalg.norm(final@np.vstack((X,I))+np.vstack((X,I)))<2e-11
    assert np.linalg.norm(final[:d,:d]-C)==0
    assert np.count_nonzero(abs(1+np.linalg.eigvals(final))<1e-9)>=d

rng=np.random.default_rng(315)
for d in range(1,11):
    dilation(np.diag(np.ones(d-1),1).astype(complex))
    for _ in range(8):
        C=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
        dilation(C/(np.linalg.norm(C,2)+.03))
print("90 unitary completion checks passed, including nonnormal shifts.")

L=log(R)
grid=np.linspace(0,L,146)
y=np.linspace(0,L,145*32+1)
left=np.minimum(144,np.floor(y/(L/145)).astype(int))
lam=(y-grid[left])/(L/145)
worst=0
for query in np.r_[np.geomspace(1e-4,1e4,101),q]:
    def phase(Y):
        return np.exp(2j*(1+query/(query+np.exp(Y))))
    a=phase(grid)
    measured=(1-lam)*a[left]+lam*a[left+1]
    worst=max(worst,np.max(abs(measured-phase(y)))/2)
assert worst <=L**2/(145**2*64)+1e-15<eps
print('Checked 102 x 4641 inputs. Worst grid error %.8g.'%worst)

# A separate finite test at a longer calibrated duration.
tau=2*pi/(3*r)
w=[1,q,float(R)]
targets=2*tau*(q/(q+np.array(w))-.5)
assert np.max(abs(targets-np.array([2*pi/3,0,-2*pi/3])))<2e-14
print('Three weights at duration %.9f give centered angles +120, 0, -120 degrees.'%tau)
def tail(N,K,p):
    return sum(comb(N,k)*p**k*(1-p)**(N-k) for k in range(K,N+1))
a=tail(37,34,F(3,4))
b=1-tail(37,34,F(99,100))**3
assert a<F(9,1000) and b<F(16,10000)
print('Pass with at least 34 of 37 on EACH of three independent settings.')
print('Dimension <=2 false pass bound %.9f. Error <=0.01 miss bound %.9f.'%(float(a),float(b)))

# A two-level program can attain the three-setting radial threshold exactly.
C=np.array([[0,1],[0,0]],complex)
for phase in targets:
    program=np.array([1,np.exp(1j*phase)])/sqrt(2)
    z=np.vdot(program,C@program)
    assert abs(z-.5*np.exp(1j*phase))<1e-14
print('Two-level boundary example returns probability 3/4 at every setting.')
