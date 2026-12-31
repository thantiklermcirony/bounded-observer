"""Exact three-letter comparator and explicit two-stage qubit examples."""
from fractions import Fraction as F
from itertools import product
from math import log,ceil
import numpy as np
if not __debug__:
    raise RuntimeError('Enable assertions.')

def lin(*args):
    return tuple(sum(k*v[i] for k,v in args) for i in range(3))

def avg(a,b):return lin((F(1,2),a),(F(1,2),b))
w=(F(1),F(0),F(0));v=(F(1),F(2),F(0));u=(F(1),F(1),F(1,2))
basis=[w,v,u]

def coordinates(p):
    t,x,y=p
    return t-x/2-y,x/2-y,2*y

def N(p,q):
    a,x,y=p
    b,r,s=q
    return (a*b,(a*r+b*x)/2+y*s/4,(a*s+b*y)/2-(x*s+y*r)/8)

def J(p,q):
    a,x,y=p
    b,r,s=q
    return (a*b+x*r+y*s)/64,(a*r+b*x+3*x*r/2)/64,(a*s+b*y)/64

def G(p,q):return J(p,q)[0]

def err(p,q):
    return G(N(p,q),p)-(G(p,p)+G(p,q))/2

def D(p,q,z):
    return G(N(p,q),z)-(G(p,z)+G(q,z))/2

def jordan(p,q):
    return lin((1,J(J(p,p),J(p,q))),(-1,J(p,J(J(p,p),q))))

for p,q in product(basis,repeat=2):
    for sign in [-1,1]:
        r=lin((F(1,2),N(p,q)),(F(sign,2),J(p,q)))
        assert min(coordinates(r))>=0,(p,q,sign,r,coordinates(r))
    assert N(p,q)==N(q,p) and J(p,q)==J(q,p)
    assert 2*G(p,q)<=G(p,p)+G(q,q)
    for z in basis:
        assert G(J(p,q),z)==G(p,J(q,z))
        S=lambda a,b,c:4*err(avg(a,c),b)-err(a,b)-err(c,b)
        assert 2*D(p,q,z)==S(p,q,z)+S(q,p,z)-S(p,z,q)
        assert (G(N(p,q),z)-G(avg(p,q),z))==D(p,q,z)
        assert abs(D(p,q,z))<=9*max(abs(err(a,b)) for a,b in
            [(avg(p,z),q),(avg(q,z),p),(avg(p,q),z),(p,q),(q,p),(z,p),(z,q),(p,z),(q,z)])
for i in range(31):
    for j in range(31-i):
        p=lin((F(i,30),w),(F(j,30),v),(F(30-i-j,30),u))
        assert err(p,p)==0
print('18 branch images, 27 triple identities and 496 diagonal scores passed.')
print('Fresh first input error for u,v:',err(u,v),'  v,u:',err(v,u))
print('Nonzero Jordan defect on u,v:',*[str(x) for x in jordan(u,v)])
assert err(u,v)==-F(1,1024) and err(v,u)==0
assert any(jordan(u,v))
for p in basis:
    q=N(p,p)
    assert G(q,q)-G(p,p)==4*err(avg(p,q),p)-2*err(p,p)-err(p,q)-err(q,p)

# Explicit projective swap comparator retaining the first qubit. A rotation
# acts on the returned qubit after the first result and before the next join.
I=np.eye(2)
X=I[::-1]
Z=np.diag([1.,-1.])
R=np.array([[0.,-1.],[1.,0.]])
SWAP=np.eye(4)[[0,2,1,3]]
P=[(np.eye(4)+s*SWAP)/2 for s in [1,-1]]
def out(a,b,idx):
    p=P[idx]@np.kron(a,b)@P[idx]
    return np.trace(p.reshape(2,2,2,2),axis1=1,axis2=3)

def first(a,b):
    return np.trace(out(a,b,0))

def histories(a,b,ref,U):
    result=np.zeros((2,2))
    for i,j in product(range(2),repeat=2):
        result[i,j]=np.trace(out(U@out(a,b,i)@U.T,ref,j))
    assert np.isclose(result.sum(),1)
    return result

a=(I+Z)/2
b=(I+X)/2
print('Rotation in degrees | first plus | next plus with Z+ | next plus with X+')
for angle in [0,15,30,45,90,180,270,360]:
    t=angle*np.pi/180
    Q=I*np.cos(t/2)+R*np.sin(t/2)
    h=histories(a,b,a,Q)
    h2=histories(a,b,b,Q)
    assert np.allclose(h.sum(axis=1),[.75,.25])
    z=h[:,0].sum()
    x=h2[:,0].sum()
    assert abs(z-(.75+(np.cos(t)-np.sin(t))/8))<1e-12
    assert abs(x-(.75+(np.cos(t)+np.sin(t))/8))<1e-12
    assert np.allclose(histories(a,b,a,Q.T@Q).sum(axis=0),[.875,.125])
    print(f'{angle:3d} {h[0].sum():.6f} {z:.6f} {x:.6f}')
print('Known 0 vs 90 degree hypotheses, midpoint 3/4, 5 percent per side:',ceil(32*log(20)))
print('Noiseless spectator X comparison at 90 degrees misses the change.')
# One sharply invisible direction when strictly positive self-sign is removed.
G0=np.diag([1.,0.])
assert np.linalg.det(G0)==0 and np.allclose(G0@[0,1],[0,0])
assert np.array([1,-1])@G0@np.array([1,-1])==1
print('Zero-self control has positive difference but singular full Gram.')
