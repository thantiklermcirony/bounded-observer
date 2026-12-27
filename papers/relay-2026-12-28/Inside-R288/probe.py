"""R288. All inputs probed with a complementary reference.
Choi transfer, support length and controlled query witness. NumPy only.
"""
import numpy as np
from math import sqrt,cos,pi

def sectors(S):
    d=S+1
    eta=2+2*cos(pi/(S+2))
    v=np.sin(pi*np.arange(1,S+2)/(S+2))*sqrt(2/(S+2))
    U=np.eye(4*d)
    # h,k,u,d in this order
    e=[0,0,-1,1]
    for i in range(d):
        a=np.zeros(4*d);a[4*i]=1
        for p,g in enumerate(e):
            if 0<=i-g<d:a[4*(i-g)+p]-=sqrt(v[i-g]/(eta*v[i]))
        U-=2*np.outer(a,a)/(a@a)
    assert np.allclose(U.T@U,np.eye(4*d))
    return U.reshape(d,4,d,4).transpose(1,3,0,2)

def superop(K):return sum(np.kron(a,a.conj()) for a in K)
def realign(T,d):return T.reshape(d,d,d,d).transpose(0,2,1,3).reshape(d*d,d*d)
def norm_overlap(H,K,d,n):
    def root(T):
        x,u=np.linalg.eigh(realign(np.linalg.matrix_power(T,n),d)/d)
        assert min(x)>-1.e-12
        return (u*np.sqrt(np.maximum(x,0)))@u.T
    return np.linalg.svd(root(H)@root(K),compute_uv=False).sum()

def check(S):
    d=S+1
    u=sectors(S)
    H,K=[superop(u[:,j]) for j in range(2)]
    t=1/sqrt(2+2*cos(pi/(S+2)))
    c=t/(1-t)
    assert np.allclose(K,(1-c*c)*np.eye(d*d)+c*c*H)
    T=superop(u.reshape(16,d,d)/2)
    assert np.allclose(T,T.T)
    assert np.allclose((T@np.eye(d).flatten()).reshape(d,d),np.eye(d))
    assert max(np.abs(np.linalg.eigvalsh(T)[:-1]))<1-1.e-8
    for n in range(1,S+2):
        x=np.linalg.eigvalsh(realign(np.linalg.matrix_power(T,n),d))
        if min(x)>1.e-11:break
    assert min(x)>1.e-11
    data=[norm_overlap(H,K,d,j) for j in [1,2,5,20,100]]
    assert min(data)>0 and max(data)<1+1.e-9
    # Compare with literal retained-output cross terms at n=2.
    for j in range(2):
        w=np.stack([a@b for a in u[:,j] for b in u[:,j]]).reshape(16,d*d)/sqrt(d)
        if j==0:old=w
        else:assert abs(np.linalg.svd(old@w.T,compute_uv=False).sum()-data[1])<1.e-7
    return n,min(x),data

if __name__=='__main__':
    print("S  first numerical span    min Gram    coherence after 1, 2, 5, 20, 100 uses")
    for s in range(1,13):
        n,x,f=check(s)
        print("%2d %5d %21.7g   "%(s,n,x)+" ".join("%.6f"%q for q in f))
