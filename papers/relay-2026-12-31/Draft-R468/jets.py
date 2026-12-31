"""R468. Same-dimension local interpolation using conjugated physical shifts."""
from itertools import product
import numpy as np
from scipy.linalg import qr
from scipy.optimize import root
from tick import I,S,g,su
nodes=np.array([[0.,0.,0.],[1.2,.44,-.86]])

def normalize(q,d):
    n=np.linalg.norm(q,axis=-1)
    Q=q/n[:,None]
    D=(d-Q[:,None,:]*np.einsum('pi,pji->pj',Q,d)[:,:,None])/n[:,None,None]
    return Q,D

def target(k,halves):
    n=len(k)
    q=np.column_stack((np.cos(k).sum(1)-2,np.sin(k)))
    dq=np.zeros((n,3,4))
    dq[:,:,0]=-np.sin(k)
    dq[:,:,1:]=np.cos(k)[:,:,None]*np.eye(3)
    q,dq=normalize(q,dq)
    for _ in range(halves):
        q,dq=normalize(q+[1.,0,0,0],dq)
    return su(q),su(dq)

def direction(k,w,i,j):
    t=k@w
    A=np.cos(t)[:,None]*np.eye(3)[i]+np.sin(t)[:,None]*np.eye(3)[j]
    dA=-np.sin(t)[:,None]*np.eye(3)[i]+np.cos(t)[:,None]*np.eye(3)[j]
    return np.concatenate([A[:,None,:],w[None,:,None]*dA[:,None,:]],axis=1)

# The derivative at zero of the word-to-data map in Lie coordinates.
pool=[(np.array(w),i,j) for w in product(range(-2,3),repeat=3)
      for i in range(3) for j in range(3) if i!=j]
A=np.stack([direction(nodes,*op).ravel() for op in pool],axis=1)
_,_,pivot=qr(A,mode='economic',pivoting=True)
n=A.shape[0]
ops=[pool[i] for i in pivot[:n]]
assert np.linalg.matrix_rank(A[:,pivot[:n]])==n

def gates(k):
    return 1j*np.einsum('npja,aik->npjik',np.array([direction(k,*a) for a in ops]),S)
def word(G,t,rounds=0):
    u=np.tile(I,(G.shape[1],1,1))
    d=np.zeros_like(G[0,:,1:])
    for a,v in zip(G,t):
        h=np.cos(v)*I+np.sin(v)*a[:,0]
        d=d@h[:,None]+u[:,None]@(np.sin(v)*a[:,1:])
        u=u@h
    for _ in range(rounds):
        d=d@u[:,None]+u[:,None]@d
        u=u@u
    return u,d

G=gates(nodes)
def coordinates(u,d):
    return np.einsum('aij,pkji->pka',S,np.concatenate([u[:,None],d],axis=1)).imag.ravel()/2
goal=coordinates(*target(nodes,5))
sol=root(lambda t:coordinates(*word(G,t))-goal,np.zeros(n),tol=1.e-11)
U,D=word(G,sol.x,5)
V,E=target(nodes,0)
assert np.max(abs(U-V))<1.e-10 and np.max(abs(D-E))<1.e-10
assert np.max(abs(g(nodes)-V))<1.e-13
print(n,"independent tangent parameters, two nodes, values and all first derivatives within 1e-10")
grid=np.moveaxis(np.indices((9,9,9)),0,-1).reshape(-1,3)*2*np.pi/9
pred=word(gates(grid),sol.x,5)[0]
miss=np.linalg.norm(pred-g(grid),axis=(1,2))/np.sqrt(2)
assert miss.max()>1.
print("Held-out grid includes discrepancy above one in normalized matrix distance.")
print("Numerical fitting checks the construction. Exact existence is a separate proof.")
