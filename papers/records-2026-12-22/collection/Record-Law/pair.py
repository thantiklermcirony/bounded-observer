"""Checks for Pair.md. Real affine generator vs a separate Hilbert-space model."""
import itertools as it
import numpy as np
from scipy.linalg import expm
rng=np.random.default_rng(123456)
I=np.eye(3)
# On products the unknown bilinear M maps 3x3 matrices to 3x3 matrices.
# Test M(x y^T)y=0 and M(x y^T)^T x=0. 9 skew-skew freedoms remain.
X=[*I,*[I[i]+I[j] for i in range(3) for j in range(i+1,3)]]
def tangency(m):
    out=[]
    for a,b in it.product(X,repeat=2):
        Z=(m@np.outer(a,b).reshape(9)).reshape(3,3)
        out.extend(Z@b)
        out.extend(Z.T@a)
    return out
basis=np.eye(81).reshape(-1,9,9)
A=np.array([tangency(m) for m in basis]).T
B=np.array([(m+m.T).reshape(81) for m in basis]).T
assert np.linalg.matrix_rank(A,tol=1e-9)==72
assert np.linalg.matrix_rank(np.vstack([A,B]),tol=1e-9)==81
print('Tensor-block freedom from product tangency: 9. With covariance: 0.')
def vector(r,s,T):
    return np.r_[r,s,T.ravel()]
def split(x):
    return x[:3],x[3:6],x[6:].reshape(3,3)
def unit():
    x=rng.normal(size=3)
    return x/np.linalg.norm(x)
def generator(u,v,a,b):
    def act(x):
        r,s,T=split(x)
        return vector(a*np.cross(u,T@v),b*np.cross(v,T.T@u),
             a*np.outer(np.cross(u,r),v)+b*np.outer(u,np.cross(v,s)))
    return np.column_stack(list(map(act,np.eye(15))))
# Each candidate direction and all six marginal checks.
for u,v in it.product(I,repeat=2):
    L=generator(u,v,1.,1.)
    assert np.allclose(L+L.T,0)
    for x in np.eye(15):
        r,s,T=split(x)
        dr,ds,dT=split(L@x)
        assert np.isclose(u@dT@v,0)
        for k in I:
            assert np.isclose(k@dr+u@np.cross(k,T@v),0)
            assert np.isclose(k@ds+v@np.cross(k,T.T@u),0)
print('9 paired generators: 6 marginal reciprocity tests each on 15 basis vectors.')
u=v=I[2]
start=vector(I[0],I[0],np.outer(I[0],I[0]))
for a,b in [(1,1),(1,2),(2,1)]:
    r,s,T=split(expm(np.pi/3*generator(u,v,a,b))@start)
    prob=np.array([(1+j*r[0]+k*s[0]+j*k*T[0,0])/4 for j,k in [(1,-1),(-1,1)]])
    prob[abs(prob)<1e-12]=0
    assert np.allclose(prob,np.array([1.,-1.])*(np.cos(a*np.pi/3)-np.cos(b*np.pi/3))/4)
    print('rates %d,%d: two forbidden probabilities %.3f %.3f'%(a,b,*prob))
p=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
def spin(x):
    return sum(j*m for j,m in zip(x,p))
def density(x):
    r,s,T=split(x)
    op=np.eye(4)+np.kron(spin(r),np.eye(2))+np.kron(np.eye(2),spin(s))
    return (op+sum(T[i,j]*np.kron(p[i],p[j]) for i,j in it.product(range(3),repeat=2)))/4
for _ in range(64):
    a,b,u,v=[unit() for _ in range(4)]
    x=vector(a,b,np.outer(a,b))
    time=rng.uniform(-4.,4.)
    L=generator(u,v,1,1)
    U=expm(-.5j*time*np.kron(spin(u),spin(v)))
    assert np.max(abs(density(expm(time*L)@x)-U@density(x)@U.conj().T))<1e-11
print('64 continuous rotations match Pauli evolution within 1e-11 entrywise.')

# Generate only from three axis pulses per site and one shared pulse
# per nearest-neighbour pair. Nonzero commutator gives a new Pauli direction.
def generate(n):
    gens=[tuple(k if j==i else 0 for j in range(n)) for k in (1,2,3) for i in range(n)]
    gens+=[tuple(3 if j in (i,i+1) else 0 for j in range(n)) for i in range(n-1)]
    seen=set(gens)
    todo=gens.copy()
    while todo:
        current=todo.pop()
        for g in gens:
            pairs=list(zip(g,current))
            if sum(bool(i and j and i!=j) for i,j in pairs)%2:
                new=tuple(i^j for i,j in pairs)
                if new not in seen:
                    todo.append(new)
                    seen.add(new)
    return len(seen)
for n in range(1,5):
    dim=generate(n)
    assert dim==4**n-1
    print('sites %d, nontrivial generator directions %d'%(n,dim))
