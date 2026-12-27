"""Use the other inputs to a reversible device. The same row is used throughout."""
import numpy as np
from screen import adj, tr, close, le, L1, effect, check, bounds
from pairs import pair
from scipy.linalg import expm

def unitary(rng,n):
    x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    return np.linalg.qr(x)[0]

def exercise(U,d,sizes):
    n=len(U)
    assert sum(sizes)==n-d
    close(U@adj(U),np.eye(n))
    K=U[:d,:d]
    Y=np.eye(d)-K@adj(K)
    pieces=np.split(U[:d,d:],np.cumsum(sizes)[:-1],axis=1)
    close(Y,sum(a@adj(a) for a in pieces))
    Q=effect(d)
    M,X,_=check([K],Q)
    estimates=[]
    for j in range(4):
        paths=[np.linalg.matrix_power(K,j)@a for a in pieces]
        obs=[tr(adj(x)@Q@x).real for x in paths]
        estimates.append(np.dot(sizes,obs)/d)
        close(estimates[-1],M[j]-M[j+1])
    close(np.dot([2,2,-6,-6],estimates),6*M[4]-8*M[2])
    H=[np.eye(d)-K,K@K-K,np.eye(d)-2*K+K@K]
    probs=[sum(r*tr(adj(L@a)@(L@a)).real for r,a in zip(sizes,pieces))/d/m**2
           for L,m in zip(H,[2,2,4])]
    p=tr(K@Y@adj(K)).real
    r,s,v=probs
    gram,direct=bounds(K)
    close(4*r+4*s+8*np.sqrt(p*v),direct)
    for j in range(3):
        for k in range(3):
            a=np.linalg.matrix_power(K,j)
            b=np.linalg.matrix_power(K,k)
            loop=sum(tr(adj(a@x)@(b@x))*x.shape[1] for x in pieces)
            close(loop/d,tr(adj(a)@b)-tr(adj(a@K)@b@K))
    # Incorrect equal-port sampling, with the total dimension factor retained.
    bad=(n-d)/d*np.mean([tr(adj(x)@Q@x).real for x in pieces])
    return abs(bad-estimates[0])

def main():
    rng=np.random.default_rng(2752)
    errors=[]
    for d,sizes in [(3,[1,2]),(4,[2,1,3]),(7,[1,3,1]),(5,[1,1,2,2]),(6,[1,2,4,1])]:
        for j in range(30):
            errors.append(exercise(unitary(rng,d+sum(sizes)),d,sizes))
    print("Unequal complementary port sizes.",len(errors),"unitaries.")
    print("Equal-port negative control. Max raw first term error %.6f"%max(errors))
    assert max(errors)>0.01
    for sign in [True,False]:
        k=expm(pair(.15,sign)/8)
        a,s,b=np.linalg.svd(k)
        c=np.diag(s)
        t=np.diag(np.sqrt(np.maximum(0,1-s*s)))
        U=np.block([[a@c@b,a@t],[t@b,-c]])
        close(U[:3,:3],k)
        exercise(U,3,[1,2])
    print("Both critical examples pass after reversible completion.")
    print("All four score differences, all three polynomial settings and all nine overlaps checked.")
if __name__=="__main__":main()
