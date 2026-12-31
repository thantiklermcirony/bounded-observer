"""Finite polynomial check on integer Pauli structure constants, plus numerical identities."""
from itertools import product
import numpy as np

I,X,Y,Z=map(np.array,([[1,0],[0,1]],[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]))
B=np.array([np.kron(a,b) for a,b in product([I,X,Y,Z],repeat=2)])
T=B/2
tr=np.trace
dag=lambda a:a.conj().T
norm=np.linalg.norm
close=lambda x,y:np.testing.assert_allclose(x,y,rtol=1e-10,atol=2e-10)
triples=np.einsum('aij,bjk,cki->abc',B[1:],B[1:],B[1:],optimize=True)/4
D2=triples.real.astype(np.int64)
F2=triples.imag.astype(np.int64)
assert np.array_equal(triples,D2+1j*F2)
D,F=D2/2,F2/2

def table():
    # Every real and imaginary entry of an unscaled Pauli matrix is 0,1 or -1.
    # All raw traces here are small Gaussian integers divisible by 4.
    eye=np.eye(15,dtype=np.int64)
    flat=lambda G:G.reshape(225,15)
    d,f=map(flat,(D2,F2))
    assert np.array_equal(d.T@d,6*eye)
    assert np.array_equal(f.T@f,8*eye)
    assert np.array_equal(d.T@f,0*eye)
    assert np.array_equal(F2.transpose(1,2,0),F2)
    assert np.array_equal(D2.transpose(1,2,0),D2)
    assert np.array_equal(F2.transpose(1,0,2),-F2)
    assert np.array_equal(D2.transpose(1,0,2),D2)
    h=(d@d.T).reshape((15,)*4)+np.einsum('ab,cd->abcd',eye,eye)
    assert np.array_equal((f@f.T).reshape((15,)*4),h.transpose(0,2,1,3)-h.transpose(0,2,3,1))
    # p_abc=sum_i F_abi L_ic. Pair it with p_bca=sum_j F_bcj L_ja.
    K4=np.einsum('abi,bcj->icja',F2,F2).reshape(225,225)
    assert np.array_equal(K4,K4.T)
    u=eye.ravel()
    assert np.array_equal(K4@u,8*u)
    diag=np.flatnonzero(u)
    off=np.flatnonzero(1-u)
    H=K4[diag][:,diag]
    assert np.array_equal(H@H,4*eye+4*np.ones_like(eye))
    assert not K4[off][:,diag].any()
    assert np.all(np.abs(K4[off]).sum(axis=1)==4)
    poly=np.eye(225,dtype=np.int64)
    for v in [-4,-2,0,2,4]:
        poly=poly@(K4-v*np.eye(225,dtype=np.int64))
    assert np.array_equal(poly,1536*np.outer(u,u))
    print('Integer Pauli checks passed. (4K+4)(4K+2)(4K)(4K-2)(4K-4) = 1536 vec(I) vec(I)^T.')
    return K4
if __name__=='__main__':table()
