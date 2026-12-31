"""Independent numerical check of the common-density criterion, using SciPy HiGHS."""
import numpy as np
import scipy
from scipy.optimize import linprog
from itertools import product

# Explicit separate enumeration, relabel by cycle positions, no import of construction code.
order=np.array([0,2,5,1,6,4,3,7])
rules=[]
for code in range(256):
    bits=[(code>>j)&1 for j in range(8)]
    error=[bits[4+2*bits[x]+q] != ((x>>(1-q))&1) for x,q in product(range(4),range(2))]
    if sum(error)==2:rules.append(tuple(np.flatnonzero(np.asarray(error)[order])))
edges=sorted(set(rules))
assert len(edges)==12
M=np.array([[int(i in e) for e in edges] for i in range(8)])
def solve(tags,truth):
    # Each row is a unit tag. Linear equalities impose identical density across arms.
    assert np.allclose(np.linalg.norm(tags,axis=1),1,atol=1e-12,rtol=0)
    E=tags[:,:,None]*tags[:,None,:].conj()
    a=np.concatenate([E.real,E.imag],axis=1).reshape(12,-1).T
    A=np.concatenate([np.kron(np.eye(8),np.ones((1,12))),
                      np.kron(np.eye(8)[1:]-np.eye(8)[0],a)])
    target=np.r_[np.ones(8),np.zeros(A.shape[0]-8)]
    res=linprog(M.flatten()/8,A_eq=A,b_eq=target,bounds=(0,None),method='highs')
    assert res.success,res.message
    assert abs(res.fun-truth)<1e-8
    assert np.max(np.abs(A@res.x-target))<1e-7 and np.min(res.x)>-1e-8
    return res.x.reshape(8,12), E

def test_qubit(seed):
    rng=np.random.default_rng(seed)
    v=rng.normal(size=(12,2))+1j*rng.normal(size=(12,2))
    v=v/np.linalg.norm(v,axis=1)[:,None]
    pi,E=solve(v,0.)
    # Before live rotations, form the 2 x 12 matrix of each purification.
    X=np.sqrt(np.maximum(0,pi))[:,None,:]*v.T[None,:,:]
    common=np.einsum('ie,eab->iab',pi,E)
    assert np.max(abs(common-common[0]))<1e-7
    total=0
    for i in range(8):
        # Right-unitary Procrustes, mapping each work system to the first.
        u,_,vh=np.linalg.svd(X[i].conj().T@X[0],full_matrices=True)
        rotation=u@vh
        assert np.linalg.norm(rotation.conj().T@rotation-np.eye(12))<1e-9
        # Use hit-only score, maximum possible attenuation.
        total=total+((X[i]*(1-M[i]))@rotation)/8
    assert abs(np.linalg.norm(total)**2-1)<1e-7

for k in range(64):
    test_qubit(k+3535)
print("64 complex qubit codes: LP mean miss 0, coherent false returns 1 within 1e-7.")
r=np.array([[3,0,0],[0,3,0],[1,2,2],[2,1,-2]],dtype=complex)/3
def tag(e):
    i,j=e
    if j-i==4:return r[i]
    if j-i==7:i=7
    m=i%4
    w=(1 if i<4 else -1)*(1 if m==0 else 1j)
    return (r[m]+w*r[(m+1)%4])/np.sqrt(2)
codes=np.array([tag(e) for e in edges])
solve(codes,.25)
solve(np.eye(12),.25)
print("Twelve orthogonal tags and the qutrit construction: LP mean miss 1/4.")
F=np.array([[20,0,-17,10,8,-3,-10,10,-5],[0,20,-17,10,3,-8,10,5,-10],
[0,0,19,0,4,11,20,10,-5],[0,0,19,0,-11,-4,20,-5,10],
[20,0,-1,-10,4,1,10,-10,5],[0,20,-1,-10,-1,-4,-10,-5,10],
[0,0,19,0,4,11,-20,-10,5],[0,0,19,0,-11,-4,-20,5,-10]],dtype=float)/20
W=np.zeros((8,3,3),dtype=complex)
W[:,range(3),range(3)]=F[:,:3]
i,j=np.triu_indices(3,1)
W[:,i,j]=F[:,3:6]+1j*F[:,6:]
W[:,j,i]=W[:,i,j].conj()
H=np.eye(3)*(1+1/2250)-(1-(124/125)**2)*W
C=np.mean(H,axis=0)
assert np.max(abs(C-(560509/562500)*np.eye(3)))<1e-12
E=codes[:,:,None]*codes[:,None,:].conj()
eig=np.linalg.eigvalsh(H[:,None,:,:]-((124/125)**(2*M))[:,:,None,None]*E[None,:,:])
assert np.min(eig)>0
print("Independent Hermitian eigensystems 96/96 positive, minimum",f"{np.min(eig):.10f}")
