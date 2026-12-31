"""Exact reconstruction from two involution return values, with blind multiplicities."""
from fractions import Fraction as F
from itertools import product
from math import isqrt
import numpy as np

def witness(shape):
    # A direct sum of four sign representations and a two-dimensional one.
    X=np.array([[0,1],[1,0]],object)
    Z=np.diag(np.array([1,-1],object))
    pairs=list(product([1,-1],repeat=2))
    def w(word):
        a=sum(v*p**word.count("x")*q**word.count("z") for v,(p,q) in zip(shape,pairs))
        b=np.eye(2,dtype=object)
        for letter in word:b=b@(X if letter=="x" else Z)
        return a+shape[-1]*np.trace(b)
    return w

def inverse(matrix):
    n=len(matrix)
    a=np.hstack([matrix,np.eye(n,dtype=object)])
    for j in range(n):
        k=next((k for k in range(j,n) if a[k,j]),None)
        if k is None:return None
        a[[k,j]]=a[[j,k]]
        a[j]*=F(1,a[j,j])
        for k in range(n):
            if k!=j:a[k]-=a[k,j]*a[j]
    b=a[:,n:]
    assert np.array_equal(matrix@b,np.eye(n))
    return b

def rank(a):
    cols=[]
    for j in range(len(a)):
        b=a[:,cols+[j]]
        if inverse(b.T@b) is not None:cols.append(j)
    return len(cols)

def recover(w):
    queries=set()
    def val(word):
        queries.add(word)
        return w(word)
    basis=[""]
    n=0
    while True:
        start=len(basis)
        n+=1
        for word in map("".join,product("xz",repeat=n)):
            words=basis+[word]
            gram=np.array([[val(x[::-1]+y) for y in words] for x in words],object)
            if inverse(gram) is not None:basis.append(word)
        if start==len(basis):break
        assert n<=val("")**2
    gram=np.array([[val(x[::-1]+y) for y in basis] for x in basis],object)
    inv=inverse(gram)
    def op(g):
        return inv@np.array([[val(x[::-1]+g+y) for y in basis] for x in basis],object)
    x,z=op("x"),op("z")
    eye=np.eye(len(x),dtype=object)
    c=x@z@x@z
    assert all(np.array_equal(y@y,eye) for y in (x,z,c))
    even=(eye+c)*F(1,2)
    assert not (even@(x@z-z@x)).any()
    ps=[even@(eye+p*x)@(eye+q*z)*F(1,4) for p,q in product([1,-1],repeat=2)]+[eye-even]
    assert np.array_equal(sum(ps),eye)
    sizes=[]
    for j,p in enumerate(ps):
        for k,q in enumerate(ps):
            assert not (p@q-(p if j==k else 0)).any()
        assert not (p@x-x@p).any() and not (p@z-z@p).any()
        r=rank(p)
        d=isqrt(r)
        assert d*d==r
        if j==4 and r:
            assert r==4 and (p@(x@z-z@x)).any()
        else:assert r in (0,1)
        size=F(gram[0]@p[:,0],d) if d else F(0)
        assert size.denominator==1
        sizes.append(int(size))
    costs=[sum(m//d for m in sizes) for d in [1,2,3]]
    print("D",w(""),"span",len(basis),"last independent length",n-1,
          "query cap",max(map(len,queries)),"shape",sizes,"labels d=1,2,3",costs)
    return sizes

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    for shape in [[1,2,3,4,5],[2,1,2,1,7],[0,0,0,0,10],[5,5,5,5,0],[1,1,0,0,0],[0,0,0,0,1]]:
        assert recover(witness(shape))==shape
