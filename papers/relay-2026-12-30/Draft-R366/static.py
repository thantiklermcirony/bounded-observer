"""R366. Check signed derivative formula by dense evolution of nested commutators."""
from itertools import product
from functools import reduce
from math import sqrt
import numpy as np
I=np.eye(2,dtype=complex)
xyz=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
cart=np.eye(3)
phi=(1+sqrt(5))/2
axes=np.array([(0,1,phi),(0,1,-phi),(1,phi,0),(1,-phi,0),
               (phi,0,1),(-phi,0,1)])/sqrt(1+phi*phi)
proj=[cart-np.outer(f,f) for f in axes]
def kron(v): return reduce(np.kron,v)
def pauli(a):return np.einsum('i,ijk->jk',a,xyz)
def op(n,d):return kron([d.get(i,I) for i in range(n)])
def pure(a):return (I+pauli(a))/2
def norm(a):return np.linalg.norm(a,ord=2)
g=.7
rng=np.random.default_rng(366)

def verify_moments():
    assert np.allclose(axes.T@axes/6,cart/3)
    for i,j,k,l in product(range(3),repeat=4):
        a=axes[:,i]*axes[:,j]*axes[:,k]*axes[:,l]
        b=((i==j and k==l)+(i==k and j==l)+(i==l and j==k))/15
        assert abs(a.mean()-b)<1e-14
    print('All 81 fourth moments and all second moments agree.')

def signed(H,d,frames,reader,writer,m):
    n=d+1
    fields=[g*op(n,{i+1:pauli(f)}) for i,f in enumerate(frames)]
    a,b=reader
    delta=kron([pure(a)]+[pure(f) for f in frames]+
               [pure(cart[2])]*(d-len(frames)-1)+[pauli(writer)/2])
    out=np.zeros(m+1)
    for signs in product([-1,1],repeat=len(fields)):
        h=H+sum(s*F for s,F in zip(signs,fields))
        o=op(n,{0:pauli(b)})
        for r in range(m+1):
            v=np.trace(delta@o)
            assert abs(v.imag)<1e-5
            out[r]+=np.prod(signs)*v.real
            o=1j*(h@o-o@h)
    return out/2**len(fields)

def verify(bonds,drift=True,other=False):
    # Path sites are 0..d-1 and the final site, optionally with a second path
    # through one additional unmarked site.
    d=len(bonds)
    n=d+1+int(other)
    m=2*d-1
    path=list(range(d))+[n-1]
    h=np.zeros((2**n,2**n),complex)
    def edge(i,j,J):
        return sum(J[a,b]*op(n,{i:xyz[a],j:xyz[b]})
                   for a,b in product(range(3),repeat=2))
    for i,j,J in zip(path,path[1:],bonds):
        h+=edge(i,j,J)
    if other:
        assert d>=2
        h+=edge(d-2,d,cart*.4)+edge(d,d+1,cart*.3)
    if drift:
        for i in range(n):
            h+=op(n,{i:pauli(rng.normal(size=3)*.15)})
    r=np.argmax(np.linalg.norm(bonds[0],axis=1))
    reader=(cart[(r+1)%3],cart[(r+2)%3])
    p=bonds[0][r,:]
    F=[]
    for J in bonds[1:]:
        u=max(range(6),key=lambda i:norm(J.T@proj[i]@p))
        F.append(axes[u])
        p=J.T@proj[u]@p
    j=np.argmax(abs(p))
    measured=signed(h,n-1,F,reader,cart[j],m)
    expected=abs(p[j])*2**m*g**(d-1)
    gamma=min(map(norm,bonds))
    guarantee=2**m*g**(d-1)*gamma**d/(3*15**((d-1)/2))
    assert expected>=guarantee-1e-13 and expected>0
    assert max(abs(measured[:m]))<1e-7
    assert abs(abs(measured[m])-expected)<1e-7,(measured,expected)
    if d>=2:
        earlier=signed(h,n-1,F[:-1],reader,cart[j],m-2)
        assert max(abs(earlier))<1e-7
    return expected

verify_moments()
for d in range(1,5):
    zz=np.outer(cart[2],cart[2])
    x=verify([zz]*d,False)
    for i in range(12):
        js=[]
        for j in range(d):
            J=(np.outer(rng.normal(size=3),rng.normal(size=3)) if i%2
               else rng.normal(size=(3,3)))
            js.append(J/norm(J))
        verify(js,other=(2<=d<=3 and i%3==0))
    print('distance %d: ZZ order %d, magnitude %.6f, 12 random chains passed'
          %(d,2*d-1,x))
print('Includes 8 cases with extra competing shortest paths.')
