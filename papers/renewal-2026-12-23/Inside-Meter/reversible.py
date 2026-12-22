from allocation import spectra,groups,plan,weights,base,sharp
from collections import Counter
from itertools import product
import numpy as np
from math import log2

def H(p):
    return -sum(v*log2(v) for v in p if v>0)
def hb(r):
    return H([r,1-r])
def slot(R,d):
    # A permutation of the 8 tuples x 8 positions in a fixed energy/offset block
    _,rows=plan(R)
    before=np.outer(weights,np.arange(8)<R).ravel()
    after=np.roll(np.array(rows),d,axis=1).ravel()
    idx=np.empty(64,dtype=int)
    idx[np.argsort(after,kind='stable')]=np.argsort(before,kind='stable')
    W=np.eye(64)[idx]
    assert np.array_equal(W@W.T,np.eye(64))
    assert np.array_equal((W*before[None,:])@W.T,np.diag(after))
    assert np.array_equal(after.reshape(8,8).sum(1),np.array(weights)*R)
    assert np.array_equal(W.T@after,before)
    return W

def verify_special():
    # Put all eight offsets into physical sector-vector bases. Each column is a
    # different energy-split tuple and offset. Columns are orthonormal.
    S={}
    for c,d in product(spectra(7),repeat=2):S.setdefault(c+d,[]).append(d)
    for (t,h,x,y),rows in groups(7).items():
        if h<8 or t not in [31,37]:continue
        rows=sorted(rows,reverse=True)
        V=np.zeros((112,64),complex)
        start=0
        for i,(w,s,u) in enumerate(rows):
            labels=np.array([a+b for a in S[s] for b in S[u]])
            V[start:start+w,i::8]=np.exp(-2j*np.pi/8*np.outer(labels,np.arange(8)))/np.sqrt(w)
            start+=w
            assert w==weights[i]*8 and s+u==t
        assert np.linalg.norm(V.conj().T@V-np.eye(64))<1e-10
        for R in range(1,9):
            for d in range(8):
                W=slot(R,d)
                A=V[:,8*d:8*d+8]
                # Input and output conditional on d, tracing out pointer
                q=np.outer(weights,np.arange(8)<R).ravel()/(14*R)
                rho=A@np.diag(np.array(weights)/14)@A.conj().T
                joint=W@q
                back=A@np.diag(joint.reshape(8,8).sum(1))@A.conj().T
                assert np.linalg.norm(back-rho)<1e-10
                assert abs(joint.reshape(8,8)[:,d].sum()-plan(R)[0]/(14*R))<1e-12
        print('Energy',t,'8 offsets x 8 ranks. Exact permutations, identical clock marginals.')

def verify_all():
    for a in (7,9):
        for R in range(1,9):
            p=0
            for (e,h,x,y),rows in groups(a).items():
                mass=sum(w for w,s,t in rows)/4096
                if a==7 and e in (31,37) and h==8:
                    p+=mass*plan(R)[0]/(14*R)
                    continue
                # For h=1 the only output is independent of d.
                for d in range(8):
                    order=sorted(range(8),key=lambda j:j%h!=d%h)
                    assert len(set(order))==8
                    p+=mass*(d in order[:R])/(8*R)
            assert abs(p-float(sharp(a,R)))<1e-11
        print('Rates',a,6,4,'all full-system scores reproduced.')
if __name__=='__main__':
    verify_special()
    verify_all()
    print('Optimal rank two. Extra quantum correlation in the special block %.9f bits.'%
          (H(np.array([20,4,2,2])/28)-1))
    residual=hb(5/7)-3/7-2*hb(.75)/7
    print('Least information from correctness about row class %.9f bits.'%residual)
    # Fourier rotation of seven wrong slots to attain the readout-only lower bound
    U=np.eye(8,dtype=complex)
    U[1:,1:]=np.exp(2j*np.pi*np.outer(np.arange(7),np.arange(7))/7)/np.sqrt(7)
    A=(np.array(plan(2)[1])/28)@abs(U.T)**2
    assert abs(H(A.sum(0))+H(A.sum(1))-H(A.ravel())-residual)<1e-10
    print('A seven-slot rotation attains the classical bound after readout.')
