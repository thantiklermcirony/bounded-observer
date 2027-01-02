"""Regge second variation from bordered squared-distance matrices.

For an embedded simplex list X, local squared edge coordinates are in
lexicographic vertex-pair order. Summing the symmetric blocks on a flat
periodic complex gives the Hessian of sum(hinge measure times deficit).
"""
from itertools import combinations
from math import factorial
import numpy as np


def pairs(d):
    return list(combinations(range(d+1),2))


def geometry(squared):
    """Intrinsic simplex measure and Gram of barycentric gradients."""
    n,m,_=squared.shape
    D=np.ones((n,m+1,m+1))
    D[:,0,0]=0.
    D[:,1:,1:]=squared
    gram=-2*np.linalg.inv(D)[:,1:,1:]
    det=(-1)**m*np.linalg.det(D)/2**(m-1)
    if not np.all(det>0):
        raise ValueError("nonpositive squared simplex volume")
    return np.sqrt(det)/factorial(m-1),gram


def local(squared):
    """Return the unsymmetrized Hessian block, volume and derivative arrays."""
    n,m,_=squared.shape
    V,g=geometry(squared)
    edges=pairs(m-1)
    a,b=np.array(edges).T
    da=np.zeros((n,len(edges),len(edges)))
    dt=np.zeros_like(da)
    for h,(i,j) in enumerate(edges):
        face=[k for k in range(m) if k!=i and k!=j]
        A,r=geometry(squared[:,face,:][:,:,face])
        for e,(u,v) in enumerate(edges):
            if u in face and v in face:
                da[:,h,e]=-A*r[:,face.index(u),face.index(v)]/2
        # d angle = d(normalized g_ij) / sin(angle)
        ii,jj,ij=(g[:,u,v,None] for u,v in [(i,i),(j,j),(i,j)])
        ia,ib,ja,jb=g[:,i,a],g[:,i,b],g[:,j,a],g[:,j,b]
        dt[:,h,:]=(ia*jb+ib*ja-ij*(ia*ib/ii+ja*jb/jj))/(2*np.sqrt(ii*jj-ij*ij))
    return -da.swapaxes(1,2)@dt,V,da,dt


def tables(X):
    delta=X[:,:,None,:]-X[:,None,:,:]
    k,v,_,_=local((delta*delta).sum(axis=-1))
    return .5*(k+k.swapaxes(1,2)),v
