"""A small reversible verifier. No laboratory observations in this file."""
from math import pi,sqrt
from itertools import permutations
import numpy as np
from scipy.linalg import block_diag,expm
from numpy.linalg import svd

W=2
K=.5*(np.eye(W)+np.eye(W,k=-1))
def dilate(T,D,axes):
    L,s,V=svd(T)
    U=np.eye(W+D)
    for j,k in enumerate(axes):
        l=k+W
        U[j,j],U[l,l]=s[j],-s[j]
        U[j,l]=U[l,j]=sqrt(1-s[j]**2)
    A=block_diag(L,np.eye(D))@U@block_diag(V,np.eye(D))
    assert np.max(abs(A[:W,:W]-T))<1e-14
    assert np.max(abs(A.T@A-np.eye(W+D)))<1e-14
    return A

def flight(U,V,D):
    # Three clock positions. Swap the first visible output with empty dump modes.
    size=D+2*W
    exchange=np.eye(size)
    for i in range(W):
        j=W+D+i
        exchange[[i,j]]=exchange[[j,i]]
    A=exchange@block_diag(U,np.eye(W))
    B=block_diag(V,np.eye(W))
    H=np.zeros((3*size,3*size))
    H[size:2*size,:size]=-A
    H[2*size:,size:2*size]=-B
    H=H+H.T
    final=expm(-1j*pi/sqrt(2)*H)[:,:W]
    assert np.max(abs(final[:2*size]))<1e-13
    assert np.max(abs(final[2*size:]+B@A[:,:W]))<1e-13
    # Late injection (one hop, last step) cannot return by definition.
    return np.linalg.norm(final[2*size:2*size+W])**2/(2*W)

if __name__=='__main__':
    for D in [2,3,4]:
        U=dilate(K,D,[0,1])
        returns=[flight(U,dilate(K.T,D,axes),D) for axes in permutations(range(D),2)]
        want={2:5/32,3:((5-sqrt(5))/8)**2/4,4:0}[D]
        assert abs(min(returns)-want)<1e-13
        print(f'{D} hidden modes. {len(returns)} assignments. Exact transfer to numerical tolerance. Minimum {min(returns):.9f}.')
