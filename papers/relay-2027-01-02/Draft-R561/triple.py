"""Direct hexagon, channel moment and three-copy permutation comparisons."""
import os
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[k]='1'
from fractions import Fraction as F
import numpy as np
from itertools import combinations,product
if not __debug__:raise RuntimeError('Enable assertions')

def dag(a):return a.conj().swapaxes(-1,-2)
def direct(U):
    D,q,_=U.shape
    return sum(q-np.trace(U[i]@dag(U[j])@U[k]@dag(U[i])@U[j]@dag(U[k])).real
               for i,j,k in combinations(range(D),3))

def width(U):
    x=np.mean([np.kron(v,v.conj()) for v in U],axis=0)
    return np.eye(len(x))-x@dag(x),np.eye(len(x))-dag(x)@x

def density(U):
    D,q,_=U.shape
    v=U.reshape(D,-1)
    return v.T@v.conj()/(D*q)

def moment(U):
    D,q,_=U.shape
    t=density(U).reshape(q,q,q,q).transpose(0,3,2,1).reshape(q*q,q*q)
    return np.trace(t@t@t).real

def from_moment(U,p):
    D,q,_=U.shape
    return D**3*(q-q**3*p)/6

def permute(U):
    # Trace of a right shift on the first halves and a left shift on the others.
    D,q,_=U.shape
    a=np.array(list(product(range(q),repeat=6)))
    encode=lambda z: z@np.array([q**5,q**4,q**3,q**2,q,1])
    b=encode(a[:,[4,3,0,5,2,1]])
    rho=density(U)
    state=np.kron(np.kron(rho,rho),rho)
    return state[encode(a),b].sum().real

pauli=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],np.diag([1.,-1.])])
def family(x):
    axes=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/np.sqrt(3)
    return np.stack([np.eye(2)]+[np.sqrt(x)*np.eye(2)+1j*np.sqrt(1-x)*np.einsum('k,kij->ij',n,pauli)
                           for n in axes])
def rival():
    t=np.arange(5)*2*np.pi/5
    axes=np.stack([np.sqrt(2)*np.cos(t),np.sqrt(2)*np.sin(t),np.ones(5)],1)/np.sqrt(3)
    return 1j*np.einsum('nk,kij->nij',axes,pauli)

def scalar(b):
    a=5-3*b
    # Choi eigenvalues of random qubit-unitary channel in Bell basis are a/5,b/5,b/5,b/5.
    m=(F(1,2)-a/5)**3+3*(F(1,2)-b/5)**3
    return F(125,6)*(2-8*m)
def main():
    rng=np.random.default_rng(1561)
    count=0
    for D,q in product((3,4,5,6),(2,3,4,6,8)):
        for _ in range(10):
            def unitary():
                return np.linalg.qr(rng.normal(size=(q,q))+1j*rng.normal(size=(q,q)))[0]
            U=np.stack([unitary() for _ in range(D)])
            x=direct(U)
            assert abs(x-from_moment(U,moment(U)))<1e-10
            g,h=unitary(),unitary()
            V=g@U@h*np.exp(2j*np.pi*rng.uniform(size=D))[:,None,None]
            assert abs(x-from_moment(V,moment(V)))<1e-10
            if q<=3:
                assert abs(x-from_moment(U,permute(U)))<1e-10
                count+=1
    print('200 random channel comparisons and independent phase and frame tests passed.')
    print(count,'explicit three-copy permutation matrices checked by index contraction.')
    A,B=family(3/8),rival()
    for b in (F(5,6),F(5,3)):
        print('qubit cost for b =',b,'is',scalar(b))
    for n in (1,2,3,4):
        U,V=[np.stack([np.kron(a,np.eye(n)) for a in T]) for T in (A,B)]
        for x,y in zip(width(U),width(V)):
            assert np.linalg.norm(x-y)<1e-12
        assert np.allclose([direct(U),direct(V)],[float(n*scalar(b)) for b in (F(5,6),F(5,3))])
        print('q',2*n,'same two widths, distinct ring deficits %.9f %.9f'%(direct(U),direct(V)))
    assert abs(np.linalg.norm(density(family(.4))-.6*density(family(0))-.4*density(family(1))))<1e-12
    v=[scalar(F(k,3)) for k in range(4)]
    cubic=v[3]-3*v[2]+3*v[1]-v[0]
    assert cubic!=0
    print('Third forward difference for b=0,1/3,2/3,1:',cubic)
if __name__=='__main__':main()
