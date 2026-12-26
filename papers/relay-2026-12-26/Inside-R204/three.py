"""R204. Binary optima vs mixed comparisons. Synthetic pure-state data."""
import numpy as np
from itertools import combinations
from math import pi,cos,sqrt
rng=np.random.default_rng(204)

def ray(v):
    v=np.array(v,dtype=complex)
    v=v/np.linalg.norm(v)
    return np.outer(v,v.conj())

def nine(theta):
    return np.array([ray(np.roll([0,1,-np.exp(1j*(theta+2*k*pi/3))],r))
                     for r in range(3) for k in range(3)])

def gram(states):
    return np.einsum('aij,bji->ab',states,states).real

def score(a,b,p=.5):
    z=np.linalg.eigvalsh(p*a-(1-p)*b)
    return (1-p)+np.maximum(z,0.).sum(axis=-1)

def root(theta):
    a,b=.75,1.
    for _ in range(60):
        u=(a+b)/2
        if 16*u**3-9*u<1-cos(3*theta):a=u
        else:b=u
    return (1+(a+b)/2)/2

def infer(x,y,z,q):
    w=2*q-1
    t=1.5-x-y+z/2
    return (4*w**3-2*t*w-1+x+y+z)/2

def near(x,y,tol=1.e-10):
    assert np.max(np.abs(np.asarray(x)-y))<tol

def verify(states):
    n,d,_=states.shape
    assert n==d*d
    f=gram(states)
    assert np.linalg.matrix_rank(f)==n
    a,b,c=states[:,None,None],states[None,:,None],states[None,None,:]
    pairs=score(states[:,None],states[None,:])
    near(1-(2*pairs-1)**2,f)
    mix=score(a,(b+c)/2)
    triple=infer(f[:,:,None],f[:,None,:],f[None,:,:],mix)
    actual=np.trace(a@b@c,axis1=-2,axis2=-1).real
    near(triple,actual)
    # Recover every symmetrized basis product, then arbitrary products of that kind.
    coeff=np.linalg.solve(f,triple.reshape(n,-1)).reshape(n,n,n)
    prod=np.einsum('kij,kab->ijab',coeff,states)
    wanted=(states[:,None]@states[None,:]+states[None,:]@states[:,None])/2
    near(prod,wanted,1e-7)
    x,y=rng.normal(size=(2,n))
    X,Y=x@states.reshape(n,-1),y@states.reshape(n,-1)
    X,Y=X.reshape(d,d),Y.reshape(d,d)
    near(np.einsum('i,j,ijab->ab',x,y,prod),(X@Y+Y@X)/2,1e-7)
    return n**3

total=0
for d in range(2,6):
    # Well-conditioned bases made from d single states and two superpositions per pair.
    base=np.eye(d,dtype=complex)
    states=[ray(x) for x in base]+[ray(x+t*y) for x,y in combinations(base,2) for t in (1,1j)]
    total+=verify(np.asarray(states))
    for _ in range(4):
        Q,_=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))
        isos=np.array([Q@a.conj()@Q.conj().T for a in states])
        total+=verify(isos)
print(total,'ordered three-label scores tested on 20 bases across dimensions 2 to 5.')
for degree in [0,15,30,45,60]:
    E=nine(degree*pi/180)
    near(gram(E),np.eye(9)*.75+.25)
    for p in np.linspace(0,1,21):
        probs=score(E[:,None],E[None,:],p)
        near(probs[np.triu_indices(9,1)],(1+sqrt(1-p*(1-p)))/2)
    q=score(E[0],(E[3]+E[6])/2)
    near(q,root(degree*pi/180))
    print('phase %2d   common pair %.9f   mixed %.9f'%(degree,(2+sqrt(3))/4,q))
near(root(0),7/8)
near(root(pi/3),(9+sqrt(33))/16)
print('Gap %.9f'%((sqrt(33)-5)/16))
for d in range(601):
    E=nine(d*pi/1800)
    near(score(E[0],(E[3]+E[6])/2),root(d*pi/1800))
print('601 phase settings matched the positive-root formula.')

from fractions import Fraction as F
from math import comb

def accept(a,b):
    return F(sum(comb(1000,k)*a**k*(b-a)**(1000-k) for k in range(900,1001)),b**1000)
false=accept(7,8)
power=accept(9215,10000)
assert false<F(82,10000) and power>F(9938,10000)
print('At least 900 correct in 1000: null upper %.9f, ideal power lower %.9f'%(false,power))

E=nine(pi/3)
D=E[0]-(E[3]+E[6])/2
lam,vec=np.linalg.eigh(D)
A=ray(vec[:,-1])
q=(1+np.trace(A@D).real)/2
near(q,(9+sqrt(33))/16)
critical=(.875-.5)/(q-.5)
print('Visibility above %.8f needed to beat 7/8 in expectation with ideal readout.'%critical)
