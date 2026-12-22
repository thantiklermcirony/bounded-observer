"""Check the spectral reflection for sign graphs with uniform activation.
Exact unnormalized weights for the gauge test. NumPy for eigenvalues.
"""
from itertools import combinations, product
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions.")

def close(A,B):
    assert np.max(np.abs(A-B))<5e-11

def symm(n,w,c):
    m=len(w)
    p=w.astype(float)/sum(w)
    M=np.eye(m)*(1-c)
    K=np.eye(m)*(1-c)
    for i in range(n):
        for x in range(m):
            y=x^(1<<i)
            M[x,x]+=c/n*p[x]/(p[x]+p[y])
            M[x,y]+=c/n*np.sqrt(p[x]*p[y])/(p[x]+p[y])
            K[x,x]+=c/n*p[x]/(p[x]+p[y])
            K[y,x]+=c/n*p[y]/(p[x]+p[y])
    q=np.sqrt(p)
    close(M*q[:,None],K*q[None,:])
    close(M@q,q)
    close(M,M.T)
    return M,q

def check(n,edges,describe=False):
    words=np.arange(1<<n)
    signs=1-2*((words[:,None]>>np.arange(n))&1)
    parity=np.prod(signs,axis=1)
    score=sum((signs[:,i]*signs[:,j] for i,j in edges),start=np.zeros(len(words),dtype=int))
    # J=log(3), v=4/5, center 2-C, idle 1-C.
    m=len(edges)
    assert m<=15
    w1=3**(m+score)
    w2=3**(m-score)
    c=2993/5000
    A,p=symm(n,w1,c)
    B,q=symm(n,w2,c)
    y=parity*q
    close(p@y,0)
    close(A@y,(1-c)*y)
    close(parity[:,None]*A*parity[None,:]+B,(2-c)*np.eye(len(p)))
    val=np.linalg.eigvalsh(A)
    alt=np.linalg.eigvalsh(B)
    close(val+alt[::-1],2-c)
    close(val[0],1-c)
    # A fixed spin flip is a bitwise XOR on the configuration labels.
    # A normalized equality implies raw score equality by zero average score.
    flips=[g for g in words if np.all(score[words^g]==-score)]
    color=[g for g in words if all(((g>>i)^(g>>j))&1 for i,j in edges)]
    assert flips==color
    if flips:
        g=flips[0]
        close(A[np.ix_(words^g,words^g)],B)
        close(p[words^g],q)
        close(val+val[::-1],2-c)
    paired=np.max(abs(val+val[::-1]-(2-c)))
    if describe:
        print('sites=%d edges=%d flips=%d smallest=%.7f self-pair defect=%.7f'%
              (n,m,len(flips),val[0],paired))
    return bool(flips),paired

if __name__=='__main__':
    count=0
    bip=0
    for n in range(1,5):
        pairs=list(combinations(range(n),2))
        for keep in product((False,True),repeat=len(pairs)):
            ok,_=check(n,[p for p,k in zip(pairs,keep) if k])
            count+=1
            bip+=int(ok)
    print(count,'labelled graphs on 1..4 sites;',bip,'admit the flip.')
    for n in (3,4,5,6,7):
        check(n,[(i,(i+1)%n) for i in range(n)],True)
    check(6,[(0,i) for i in range(1,6)],True)
    check(6,list(combinations(range(6),2)),True)
    # Independent positive weights, outside the zero-field pair model.
    x=np.arange(32)
    parity=np.array([(-1)**int(i).bit_count() for i in x])
    for j in range(1,10):
        w=1+(x**2+j*x+3*j)%71
        c=j/10
        A,p=symm(5,w,c)
        B,q=symm(5,1/w,c)
        close(parity[:,None]*A*parity[None,:]+B,(2-c)*np.eye(32))
        close(A@(parity*q),(1-c)*(parity*q))
    print('Nine non-Ising positive weight tests passed. Tolerance 5e-11.')
