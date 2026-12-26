"""Energy-only reconstruction, finite errors and weak participation controls."""
from itertools import combinations
import numpy as np
from numpy.linalg import norm,svd
rng = np.random.default_rng(661)
def map_boost(b,sign):
    c = np.hypot(1,norm(b))
    T = np.eye(4)
    T[0,0] = c
    T[0,1:] = T[1:,0] = sign*b
    T[1:,1:] += np.outer(b,b)/(1+c)
    return T

def audit(E,P,B):
    n = E.shape[1]
    labels = np.concatenate([E[:,:,None],P],axis=2)
    c = np.sqrt(1+np.sum(B*B,axis=2))
    g = B@B.transpose(0,2,1)
    def observe(word,sign):
        per_sector = []
        for s in range(n):
            L = labels[:,s,:]
            for i in word:
                L = L@map_boost(B[s,i],sign).T
            per_sector.append(L[:,0])
        return np.column_stack(per_sector)
    eps = norm(E.sum(axis=1))
    for word in [(0,),(1,),(2,),*combinations(range(3),2)]:
        pos,neg = [observe(word,h) for h in [1,-1]]
        eps = max(eps,norm(pos.sum(axis=1)),norm(neg.sum(axis=1)))
        if len(word)==1:
            i = word[0]
            even = c[:,i]
            odd = np.einsum('xsa,sa->xs',P,B[:,i])
            assert norm((pos-neg)/2-odd)<1e-10
        else:
            i,j = word
            even = c[:,i]*c[:,j]+g[:,i,j]
        assert norm((pos+neg)/2-E*even)<1e-10
    return eps,c,g

count = 0
for n in range(2,8):
    for _ in range(40):
        # Every row has zero total. The first n-1 exchanges span that hyperplane.
        E = np.vstack([np.diff(np.eye(n),axis=0),rng.normal(size=(3,n))])
        E[-3:,-1] = -E[-3:,:-1].sum(axis=1)
        P = rng.normal(size=(*E.shape,3))
        P[:,-1,:] = -P[:,:-1,:].sum(axis=1)
        basis = rng.normal(size=(3,3))*.4
        local = np.array([np.linalg.qr(rng.normal(size=(3,3)))[0] for _ in range(n)])
        B = basis@local
        P = np.einsum('xsi,sij->xsj',P,local)
        eps,c,g = audit(E,P,B)
        assert eps<1e-10 and norm(g-g[0])<1e-10
        B += rng.normal(size=B.shape)*10**rng.uniform(-4,-.5)
        eps,c,g = audit(E,P,B)
        sigma = svd(E,compute_uv=False)[n-2]
        bound = np.sqrt(2)*eps/sigma
        for a,b in combinations(range(n),2):
            assert np.max(abs(c[a]-c[b]))<=bound+1e-11
            assert np.max(abs(g[a]-g[b]))<=(1+2*np.max(c))*bound+1e-11
        count+=1
print(f"{count} full-rank exchange tables in 2 to 7 sectors. 13 frame readings each.")
print("Sector basis changes, common laws, perturbed laws and Gram error bounds passed.")
# Two independent active pairs carry different cones. No cross-pair energy flow.
E=np.array([[1.,-1.,0,0],[0,0,1.,-1.]])
P=np.zeros((2,4,3))
Q=np.eye(3)
R=np.array([[1.,0,0],[.5,np.sqrt(.75),0],[0,0,1.]])
B=.75*np.stack([Q,Q,R,R])
eps,c,g = audit(E,P,B)
assert eps<1e-12 and abs(g[2,0,1]-g[0,0,1]-9/32)<1e-12
print("Disconnected pairs pass all 13 balances despite a Gram mismatch of 9/32.")
for w in [1.,.01,.0001]:
    e=np.vstack([E,[0,w,-w,0]])
    eps,_,_=audit(e,np.zeros((3,4,3)),B)
    assert abs(eps-w*9/32)<1e-12
    print(f"Bridging exchange {w:.4f}, largest imbalance {eps:.9f}.")
