"""Independent checks of the paired test on graphs without a clock ladder."""
import numpy as np
from scipy.linalg import expm
from fractions import Fraction as F
from math import exp
rng=np.random.default_rng(760017)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1.])
I=np.eye(2)
kron=np.kron
A=kron(Y,I)
B=kron(I,Y)
P=np.outer([1.,0,0,1],[1.,0,0,1])/2
S=kron(X,X)-kron(Y,Y)+kron(Z,Z)
assert np.allclose(4*P,S+np.eye(4))
def tr(M):return np.trace(M).real
def amp(H,t,first):
    return expm(-1j*t*H)[-1,first]
def draw(d):
    P=rng.standard_normal((d,d))+1j*rng.standard_normal((d,d))
    H=(P+P.conj().T)/(2*np.sqrt(d))
    H[-1,:-2]=0
    H[:-2,-1]=0
    H[-2,-1]=H[-1,-2]=.8
    return H

def direct(H,L,t,i):
    D=np.kron(H,np.eye(4))
    D[-4:,-8:-4]=H[-1,-2]*L
    D[-8:-4,-4:]=H[-2,-1]*L.conj().T
    v=expm(-1j*t*D)[-4:,4*i]
    return np.outer(v,v.conj())

def test(H,s,t,i):
    p=abs(amp(H,t,i))**2
    slow=H.copy()
    slow[-2,-1]=slow[-1,-2]=H[-1,-2].real/np.sqrt(1+s*s)
    q=abs(amp(slow,t,i))**2
    save=[]
    for a,b in [(1,1),(-1,-1),(1,-1),(-1,1)]:
        M=s*(a*A+b*B)/2
        L=np.linalg.inv(np.eye(4)+1j*M)
        R=direct(H,L,t,i)
        save.append(R)
        assert abs(2*tr(R)-p-q)<2e-12
        if a==b:
            assert abs(tr(P@R)*2-p)<2e-12
            assert abs(tr(S@R)-tr(R)-p+q)<2e-12
    common=(save[0]+save[1])/2
    split=sum(save)/4
    assert abs(tr(S@common)+tr(common)-2*p)<2e-12
    assert np.max(abs(split-np.diag(np.diag(common))))<2e-12
    assert tr(S@split)<=tr(split)+2e-12
    # Product of calibrated rotations with unchanged hop cannot cause loss.
    tag=expm(-1j*(A+B)*np.arctan(s/2))
    rot=direct(H,tag,t,i)
    assert abs(tr(rot)-p)<2e-12 and abs(tr(S@rot)-p)<2e-12
    # Explicit direct parity filter and local rotations give the identical hop.
    par=(np.eye(4)+A@B)/2
    gain=np.eye(4)+(1/np.sqrt(1+s*s)-1)*par
    rot=expm(-1j*(A+B)*np.arctan(s)/2)
    assert np.max(abs(rot@gain-np.linalg.inv(np.eye(4)+1j*s*(A+B)/2)))<1e-13
    return (p,q,tr(common),tr(P@common),tr(S@common),tr(S@split))

rows=[]
for d in (3,5,8):
    for _ in range(12):
        H=draw(d)
        for s in (0.,.2,1.,2.5):
            rows.append(test(H,s,rng.uniform(.2,7),int(rng.integers(d-1))))
means=np.mean(rows,axis=0)
assert abs(means[4]+means[2]-2*means[0])<1e-12
assert any(row[1]>row[0]+.005 for row in rows)
print(len(rows),'complex graph trials. Both signs, independent flips, matched averaging, pure tag and exact mimic passed.')
print('Times where slowing the last exchange increased readiness:',sum(q>p+1e-8 for p,q,*_ in rows))
for n in (1,2,4,8,64,1024):
    L=(1+1j/n)**(-n)
    assert abs(L-np.exp(-1j))<=.5/n+1/n**2
    print('pieces %4d: squared modulus %.9f phase lag %.9f'%(n,abs(L)**2,-np.angle(L)))
# Plan based on the conservative bounds from Meter. No observed data.
p=F(999933,1000000)
q=F(8336,10000)
assert p-q>F(1663,10000)
assert p/(p+q)>F(5453,10000)
n=20000
a=.083
assert exp(-2*n*a*a/36)<.000474
print('Ideal conditional test, sample size',n,'one-tail bound %.8f'%exp(-2*n*a*a/36))
n=100000
a=.08
assert 2*exp(-2*n*a*a/144)<.00028
print('Matched balance test, sample size',n,'two-tail bound %.8f'%(2*exp(-2*n*a*a/144)))
