"""Exact count laws with a common gravitating reader. No downloaded data."""
from fractions import Fraction as Q
from math import comb, log2
import numpy as np

n=16
p=Q(3,4)
product=[comb(n,h)*p**h*(1-p)**(n-h) for h in range(n+1)]
def row(vals):
    z=[Q(0)]*(n+1)
    for h,v in zip([0,9,12,13,14,15,16],vals):z[h]=Q(v)
    return z
laws=[
    row(['1/9360','521/2880','7/12','21/832','9/80','47/480',0]),
    row(['1/18720','107/576','49/96','147/832',0,'61/480',0]),
    row([0,'85/448','15/32','15/64',0,'3/32','3/224']),
    product]
labels=['through five','intermediate','sure majority','independent']
def pattern(P,m,j):
    return sum(px*comb(n-m,h-j)/comb(n,h) for h,px in enumerate(P) if j<=h<=n-m+j)
def conditional(P,m):
    return [pattern(P,m,j) for j in range(m+1)]
def marginal(P,m):
    v=conditional(P,m)
    return [(x+y)/2 for x,y in zip(v,v[::-1])]
def tv(a,b):
    return sum(comb(len(a)-1,j)*abs(x-y) for j,(x,y) in enumerate(zip(a,b)))/2
def entropy(P):
    return -sum(float(a)*log2(float(a/comb(n,h))) for h,a in enumerate(P) if a)
def cost(P):
    x=max(a/comb(n,h) for h,a in enumerate(P))
    return next(i for i in range(n+1) if 2**i>=2**n*x)

for i,(name,P) in enumerate(zip(labels,laws)):
    assert sum(P)==1 and min(P)>=0
    for m in range(5):
        assert conditional(P,m)==conditional(product,m)
    assert marginal(P,5)==marginal(product,5)
    d=pattern(P,5,5)-p**5
    assert d==[Q(0),Q(1,33280),Q(3,46592),Q(0)][i]
    assert tv(conditional(P,5),conditional(product,5))==16*d
    e=sum(P[:9])
    assert e==[Q(1,9360),Q(1,18720),Q(0),sum(product[:9])][i]
    if i<3:
        assert P[8]==0 and all(x*y==0 for x,y in zip(P,P[::-1]))
        assert tv(marginal(P,6),marginal(product,6))>0
    print('%-13s  strict failure %s   active %s   deficit %.8f bits   clean %d'%
          (name,e,1-P[8],n-entropy(P),cost(P)))
print("Exact conditional agreement through four. Raw outputs at fair sign agree through five.")
for m in (5,6):
    print("First versus third, m=%d: conditional TV %s   fair-sign raw TV %s"%
          (m,tv(conditional(laws[0],m),conditional(laws[2],m)),
           tv(marginal(laws[0],m),marginal(laws[2],m))))
assert all(tv(marginal(laws[i],6),marginal(laws[j],6))>0
           for i in range(4) for j in range(i))
f=conditional(product,4)
assert (1+tv(f,f[::-1]))/2==Q(27,32)
a,b=laws[0][0],laws[2][-1]
s=a/(a+b)
worst=[P[0]*(1-s)+P[-1]*s for P in laws[:3]]
assert worst[0]==worst[-1]==max(worst)==Q(3,28304)
print("With four final pointers the best fair-sign success is 27/32.")
print("Unknown one of the three tables. Override unanimity with probability",s,
      "for minimax sign error",worst[0])
print("Product active versus full-load action ratio %.10f"%float(1-product[8])**.5)
leaks=[(P[9]+P[7])*Q(9,16) for P in laws[:3]]
assert len(set(leaks))==3
print("Original middle-sector shortcut after a one-bit toggle, zero-eigenvalue probabilities:",
      *leaks)

# Joint accessible state of a selected subset and the hidden flip eigenvalue.
# Check directly on the full 65536 labels. No dense 65536-by-65536 matrix.
# If any hidden coordinate remains, complementation has zero diagonal.
idx=np.arange(2**n,dtype=np.int64)
hw=np.array([x.bit_count() for x in range(2**n)])
for m in range(1,7):
    fmask=(1<<m)-1
    hidden=(2**n-1)^fmask
    assert not np.any((idx^hidden)==idx)
    for P in laws:
        atom=np.array([float(v/comb(n,h)) for h,v in enumerate(P)])[n-hw]
        per=np.bincount(idx&fmask,weights=atom,minlength=2**m)
        target=np.array([float(pattern(P,m,m-k.bit_count())) for k in range(2**m)])
        assert np.max(abs(per-target))<1e-12
        assert np.max(abs(np.bincount((idx^hidden)&fmask,weights=atom)-per))<1e-12
print("24 full-word enumerations passed. Traced hidden complement has zero diagonal.")

# Exact compression of the hidden operation to one orientation bit:
# write hidden bits as (b, b XOR u1,...). A global hidden flip changes
# only b. The u bits are spectators and may be summed out at the start.
rng=np.random.default_rng(2194)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]])
I=np.eye(2)
P0=np.diag([1.,0.])
P1=I-P0
logical=np.array([1.,1j])/np.sqrt(2.)
LH=np.kron(np.outer(logical,logical.conj()),I/2)
for m in [4,5]:
    D=2**m
    A=4*D
    K=np.kron(np.kron(P0,X),np.eye(2*D))+np.kron(np.kron(P1,Y),np.eye(2*D)[::-1])
    assert np.max(abs(K@K-np.eye(2*A)))<1e-13
    U=np.eye(2*A)
    for angle in [.31,.12,.46,.43]:
        V=np.linalg.qr(rng.normal(size=(A,A))+1j*rng.normal(size=(A,A)))[0]
        U=np.kron(V,I)@(np.cos(angle)*np.eye(2*A)-1j*np.sin(angle)*K)@U
    outputs=[]
    for P in laws:
        init=np.diag([float(pattern(P,m+1,m+1-k.bit_count())) for k in range(2*D)])
        R=U@np.kron(LH,init)@U.conj().T
        outputs.append(np.trace(R.reshape(A,2,A,2),axis1=1,axis2=3))
    def gap(i,j):
        return np.linalg.norm(outputs[i]-outputs[j])
    assert gap(0,3)<1e-12
    if m==4:assert max(gap(0,i) for i in range(4))<1e-12
    if m==5:assert gap(0,2)>1e-7
print("Four coherent interventions matched on all four-pointer inputs. A and C separated at five.")
