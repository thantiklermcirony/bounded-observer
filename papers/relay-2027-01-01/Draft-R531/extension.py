"""Explicit calibrated measurements and failing preparations on every tested length."""
import itertools
import numpy as np

Z=np.eye(2,dtype=complex)
X=np.array([[1,1],[1,-1]])/np.sqrt(2)
Y=np.array([[1,1j],[1,-1j]])/np.sqrt(2)
z=np.vstack([Z,X,Y])
def cube(u):return np.kron(u,np.kron(u,u))
T=np.array([cube(u) for u in z])
base=np.linalg.svd(T,full_matrices=False)[0][:,:4]
assert np.linalg.matrix_rank(T)==4
for n in [3,4,5,8,16]:
    H=np.zeros((2*n,n+1),complex)
    H[:6,:4]=base
    for i in range(3,n):
        H[2*i,:4]=base[0]+base[1]
        H[2*i,i+1]=-1
        H[2*i+1,i+1]=1
    assert np.linalg.matrix_rank(H)==n+1
    U=np.linalg.qr(H)[0]
    P=U@U.conj().T
    assert np.allclose(U.conj().T@U,np.eye(n+1))
    # Honest rays for all words by the cubic. Extend each in batches.
    q=0
    for x in itertools.product([0,1],repeat=3):
        bad=z[2*np.arange(3)+1-np.array(x)]
        a=2*np.prod(z[:,0,None]*bad[:,1]-z[:,1,None]*bad[:,0],axis=1)
        assert np.allclose(abs(a).reshape(3,2),np.eye(2)[list(x)])
        for start in range(0,2**(n-3),512):
            end=min(start+512,2**(n-3))
            tails=(np.arange(start,end)[:,None]>>np.arange(n-3))&1
            y=np.zeros((2*n,end-start),complex)
            y[:6]=a[:,None]
            for j,b in enumerate(tails.T):
                y[6+2*j+b,np.arange(end-start)]=a[0]+a[1]
            assert np.allclose(P@y,y)
            assert np.allclose(np.sum(abs(y)**2,axis=0),n)
            q+=end-start
    assert q==2**n
    rows=np.vstack([T]+[T[:2]]*(n-3))/np.sqrt(2*n)
    assert np.allclose(P@rows,rows) and np.linalg.matrix_rank(rows)==4
    assert np.allclose(np.sum(abs(rows)**2,axis=1),1/(2*n))
    for i in range(n):
        pair=z[2*i:2*i+2] if i<3 else Z
        for sign,r in enumerate(rows[2*i:2*i+2]):
            for role in range(3):
                projected=np.tensordot(pair[1-sign].conj(),r.reshape(2,2,2),axes=(0,role))
                assert np.linalg.norm(projected)<1e-10
    pair_rho=sum(v.reshape(4,2)@v.reshape(4,2).conj().T for v in rows)
    assert np.linalg.matrix_rank(pair_rho)==3
    print("n=%d dim=%d calibrated=%d, uniform passing transcript, verifier rank 4, pair rank 3"%(n,n+1,q))
