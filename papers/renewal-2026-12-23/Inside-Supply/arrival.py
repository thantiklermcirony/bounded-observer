"""Local charge-preserving Hamiltonian. The test state has zero perturbation
on every word containing 2. All operators keep those sectors separate.
Compute on the active binary subspace, with full ternary normalisation.
"""
import itertools as it
from math import comb
import numpy as np
if not __debug__:raise RuntimeError('Keep assertions enabled.')

def trace_test(h):
    n=h+1
    X=np.array([[0,1],[1,0]],complex)
    Y=np.array([[0,-1j],[1j,0]])
    Z=np.diag([1.,-1.])
    amps=[0j]*(h+3+(h==1))
    for k in range(1,n):
        w=[v for v in it.product(range(2),repeat=n) if sum(v)==k]
        idx={v:i for i,v in enumerate(w)}
        dim=2*len(w)
        H=np.zeros((dim,dim),complex)
        pairs=[]
        for i,v in enumerate(w):
            row=slice(2*i,2*i+2)
            H[row,row]=v[0]*X+(v[1]*Y if h>=2 else Z)
            for j in range(h):
                if v[j]==v[j+1]:continue
                q=idx[v[:j]+(v[j+1],v[j])+v[j+2:]]
                H[row,2*q:2*q+2]=np.eye(2)
            if v[0]==0 and v[-1]==1:
                pairs.append((idx[(1,)+v[1:-1]+(0,)],i,(-1)**sum(v[1:-1])))
        assert np.array_equal(H,H.conj().T)
        A=np.kron(np.eye(len(w)),Z).astype(complex)
        for r in range(len(amps)):
            # Exact Gaussian integers. Each row has at most h+3 unit contributions.
            assert np.max(np.abs(A))*(2*(h+3))<2**50
            for j,i,sign in pairs:
                amps[r]+=sign*(A[2*j,2*i]+A[2*j+1,2*i+1])
            if r+1<len(amps):A=1j*(H@A-A@H)
    expected=(1j**(h+3))*(-1)**(h-1)*(comb(h+1,2)-1)*2**(h+1)
    if h==1:expected=16
    assert not any(amps[:-1]) and amps[-1]==expected
    print('h=%d   derivatives 0 through %d vanish. First order %d. Unnormalised trace %s.'%
          (h,len(amps)-2,len(amps)-1,str(complex(amps[-1]))))

if __name__=='__main__':
    print('Derivative here is for one off-diagonal direction, before dividing by 2*3^(h+1).')
    for h in range(1,8):trace_test(h)
