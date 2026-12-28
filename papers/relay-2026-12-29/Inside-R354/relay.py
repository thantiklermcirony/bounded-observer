"""Full microscopic reachable component. No shell reduction in the propagation."""
from itertools import product,combinations
from math import pi,sin,cos,comb,sqrt
from collections import Counter
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import expm_multiply

def device(n,k):
    # S is occupied tags. w[e] is the layer in which marker e was moved.
    states=[(s,w) for j in range(n+1) for s in combinations(range(n),j)
            for w in product(range(k),repeat=j)]
    N=len(states)
    assert N==(k+1)**n
    index={key:i for i,key in enumerate(states)}
    pairs=[]
    for i,(s,w) in enumerate(states):
        for h in range(n):
            if h not in s:
                for a in range(k):
                    key=tuple(sorted((*s,h))),w+(a,)
                    pairs.append((i,index[key]))
    r,c=zip(*pairs)
    H=csr_matrix((np.ones(2*len(pairs)),(r+c,c+r)),shape=(N,N))
    assert H.max()==1 and (H-H.T).nnz==0
    return states,H

def clos(a,b):
    assert np.max(np.abs(a-b))<2.e-10,(np.max(np.abs(a-b)),a.shape)
def evolution(n,k):
    states,H=device(n,k)
    N=len(states)
    top=pi/(2*sqrt(k))
    basis=np.zeros(N,complex);basis[0]=1.
    power=np.array([sqrt(k)**(-len(w)) for s,w in states])
    clos(H@power,n*sqrt(k)*power)
    for theta in (pi/7,pi/4,pi/2):
        psi=expm_multiply((-1j*theta/sqrt(k))*H,basis)
        prediction=np.array([cos(theta)**(n-len(w))*(-1j*sin(theta)/sqrt(k))**len(w) for s,w in states])
        clos(psi,prediction)
        for j in range(n):
            tail=sum(comb(n,r)*sin(theta)**(2*r)*cos(theta)**(2*(n-r)) for r in range(j+1,n+1))
            for layer in range(k):
                hit=np.array([int(len(w)>j and w[j]==layer) for s,w in states])
                clos(np.dot(hit,abs(psi)**2),tail/k)
    # Rows of the actual backward propagator. The first coordinate is the launch.
    echo=expm_multiply((1j*top)*H,basis)
    clos(np.dot(echo,psi),1)
    for h in range(n+1):
        for full in (True,False):
            table=Counter()
            for i,(s,w) in enumerate(states):
                if len(w)<n:continue
                key=w[:h] if full else tuple(int(a==0) for a in w[:h])
                table[key]+=echo[i]*psi[i]
            p=sum(abs(x)**2 for x in table.values())
            expected=(1/k if full else (1-1/k)**2+1/k**2)**h
            clos(np.float64(p),expected)
    # A transported planar direction records a pi/3 turn on a selected layer.
    joint=np.zeros((N,2**n),complex)
    for j,(s,w) in enumerate(states):
        a=np.array([1.])
        for i in range(n):
            a=np.kron(a,[.5,sqrt(3)/2] if i<len(w) and w[i]==0 else [1.,0.])
        joint[j]=psi[j]*a
    if n<=4:
        restored=expm_multiply((1j*top)*H,joint)[0,:]
    else:
        restored=echo@joint
    clos(np.vdot(restored,restored),(1-1/k+1/k**2)**n)
    print(f"L={n}, k={k}, states={N}, edges={H.nnz//2}, full={k**(-n):.9f}, one={((1-1/k)**2+1/k**2)**n:.9f}, frame={(1-1/k+1/k**2)**n:.9f}")
for n,k in ((1,2),(2,3),(3,2),(4,3),(4,4),(6,2),(5,4)):
    evolution(n,k)
print("All unweighted motions, every shell, per-layer responses, inverse pulses and three records passed.")
