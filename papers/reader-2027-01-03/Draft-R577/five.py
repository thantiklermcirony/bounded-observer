"""Five forward calls for R577, from the eight marks in site coordinates.
Only NumPy is required. The record is passive, tested on all spin columns.
"""
import numpy as np
from itertools import product
def kron(*ms):
    r=ms[0]
    for v in ms[1:]: r=np.kron(r,v)
    return r
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1]).astype(complex)
plus=np.array([1,1])/np.sqrt(2)
def proj(P,s):
    return (I+s*P)/2
def sigma(i,j,k):
    A=proj(X,i)@proj(Y,j)@proj(Z,k)
    return kron(np.array([[0,1],[0,0]]),A)+kron(np.array([[0,0],[1,0]]),A.conj().T)
def C(D):
    return kron(proj(X,1),I)+kron(proj(X,-1),D)
tags=list(product((-1,1),repeat=3))
marks={r:kron(np.roll(np.eye(3),r[0],axis=0),sigma(*r)) for r in tags}
start=kron(np.eye(3)[:,:1],plus[:,None],I)
om=np.exp(2j*np.pi/3)

if not __debug__:
    raise RuntimeError("Enable assertions")
def close(a,b):
    assert np.max(abs(a-b))<1e-12

# Translation by s conditioned on spin X=s. The detector below uses no R gate.
R=sum(kron(np.roll(np.eye(3),s,axis=0),I,proj(X,s)) for s in [-1,1])
L=kron(np.eye(3),proj(Z,1),I)+sum(
    kron(np.roll(np.eye(3),-s,axis=0),proj(Z,-1),proj(X,s)) for s in [-1,1])
Q=np.ones((3,1))/np.sqrt(3)
Q0=np.diag([1,0,0])
Q1=np.eye(3)-Q0

def test(o,d1,d2):
    orig=np.eye(3)[:,[o]]
    launch=kron(orig,plus[:,None],I)
    D=proj(X,1)*d1+proj(X,-1)*d2
    hidden=kron(np.eye(3),C(D))
    B=sum(b*v for (a,b,c),v in marks.items())@hidden
    E=sum(marks.values())@hidden
    J=kron(np.eye(3)[:,[(2*o-i)%3 for i in range(3)]],I,Y)
    G=L@L@J
    T00=L@E@E
    T11=J@B@J@B
    close(B@launch,R@G@launch)
    close(T00@R,R@T00)
    close(T11@R,R@T11)

    # Two controlled calls and the correction in each round.
    T=kron(Q0,T00)+kron(Q1,T11)
    close(T.conj().T@T,np.eye(36))
    home=kron(Q@Q.T,orig@orig.T,np.eye(4))
    first=T@kron(Q,B@launch)
    accepted=home@first
    K=((I+D+D@D)/3)@Y
    close(accepted,kron(Q,launch@K))

    # No B in this second launch. Apply the known G directly.
    second=T@kron(np.eye(3),G)@accepted
    dest=sum(kron(np.eye(3)[:,[(o-s)%3]]@np.eye(3)[[(o-s)%3]],I,proj(X,s))
             for s in [-1,1])
    joint=kron(Q@Q.T,dest)
    close(joint@joint,joint)
    close(joint.conj().T,joint)
    detected=joint@second
    expected=(1+d1+d1*d1)*(1+d2+d2*d2)/9
    # R occurs only in the verification of the translated output identity.
    close(kron(np.eye(3),R)@detected,kron(Q,launch*expected))
    close(detected.conj().T@detected,abs(expected)**2*I)
    bell=np.array([1.,0,0,1])/np.sqrt(2)
    v=kron(detected,I)@bell
    prob=np.vdot(v,v).real
    close(prob,abs(expected)**2)
    return prob

for i,j in product(range(3),repeat=2):
    ps=np.array([test(o,om**i,om**j) for o in range(3)])
    close(ps,float(i==0 and j==0))
    print('Exponents %d %d, probability of both successes at three origins'% (i,j),
          ' '.join('%.1f'%p for p in ps))
rng=np.random.default_rng(135)
for _ in range(128):
    test(rng.integers(3),*np.exp(2j*np.pi*rng.random(2)))
print('27 discrete origin and label checks and 128 continuous phase pairs matched.')
print('All spin columns, an untouched Bell record and the direct joint projector passed.')
