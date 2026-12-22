"""Independent physical matrices for a conserved three-contact reader.
All digits are in site order. e=(i,j,s) gives the 0, 2 and spectator positions.
Python 3.12, NumPy. Inside-Answer reader.py through history().
"""
import itertools as it
import numpy as np

if not __debug__:raise RuntimeError('Keep assertions enabled.')
def check(x,y=0):np.testing.assert_allclose(x,y,atol=2e-10,rtol=2e-10)
words=list(it.product(range(3),repeat=3))
addresses=list(it.permutations(range(3)))
states=list(it.product(words,range(2),range(2)))
n=len(states)
N=6*n
I=np.eye(n)
index={k:i for i,k in enumerate(states)}
charge=np.array([sum(w)+b for w,b,t in states])
number=np.array([sum(w) for w,b,t in states])
def basis(x):return I[index[x]]
def a(b=0,t=0):return ((1,1,1),b,t)
def word(e,d,r):
    i,j,s=e
    w=[1]*3;w[s]=r
    if d:w[i],w[j]=0,2
    return tuple(w)
def defect(e,b,t):return (word(e,1,1),b,t)
def generator(e,neg,rev):
    i,j,s=e
    H=np.zeros_like(I)
    for k,(w,b,t) in enumerate(states):
        if (w[i],w[j])!=(1,1):continue
        z=list(w);z[i]=0;z[j]=2
        l=index[(tuple(z),b,t)]
        H[k,l]=H[l,k]=(-1)**(neg+rev*(w[s]==1))
    check(H*charge[:,None],H*charge[None,:])
    check(H@H@H,H)
    return H

def controls():
    enc=np.zeros_like(I)
    dec=np.zeros_like(I)
    for e,b in it.product(addresses,range(2)):
        i,j,s=e
        # Two orientations of an address.
        h=int(i==(s+2)%3)
        tag=h if s==2 else s
        sign=(-1)**(h and s!=2)
        def path(post,outer):
            d=int((s==2)!=post)
            return basis((word(e,d,2*b if outer else 1),b^outer,tag))
        enc[:,index[defect(e,b,0)]]=(path(False,0)+sign*path(False,1))/np.sqrt(2)
        for t in (0,1):
            dec[index[defect(e,b,t)],:]=(path(True,0)+sign*(-1)**t*path(True,1))/np.sqrt(2)
    for x,rank in [(enc,12),(dec,24)]:
        check(x*charge[:,None],x*charge[None,:])
        check(x@x.T@x,x)
        check(np.linalg.matrix_rank(x),rank)
    return enc,dec
S,J=controls()
start=np.stack([basis(a(b,0)) for b in range(2)],axis=1)
ready=start@start.T

def links(e,neg,rev):
    H=generator(e,neg,rev)
    return [H,S,H,J,H]
def complete(F):
    # Orthogonal completion separately in each total charge.
    U=np.zeros_like(I)
    for q in np.unique(charge):
        idx=np.where(charge==q)[0]
        sub=np.ix_(idx,idx)
        M=F[sub]
        x,s,y=np.linalg.svd(M)
        U[sub]=x@y
    check(U.T@U,I)
    check(U@F.T@F,F)
    return U

def history(B):
    path=[start]
    for gate in B:
        path.append(gate@path[-1])
        check(path[-1].T@path[-1],np.eye(2))
        check(gate.T@path[-1],path[-2])
    return np.concatenate(path)/np.sqrt(6)
