"""All eight depths using the same R80 gates. Verify the invariant subspace explicitly."""
from pathlib import Path
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'Baseline'))
from machine import gates,words,keys,tags,psi,dag,tr,apparatus
import numpy as np
from scipy.linalg import expm
from math import pi,sqrt
if not __debug__:
    raise RuntimeError('Enable assertions')
def close(A,B):
    np.testing.assert_allclose(A,B,atol=5.e-11,rtol=5.e-11)
def clock(v):
    # Include only occupied lines. The unused levels may be added as spectators.
    w=np.array(v,float);w/=sum(w)
    w=np.r_[w[:0:-1]/2,w[0],w[1:]/2]
    f=np.arange(-4.,5.)[w>0]
    w=w[w>0]
    V=np.sqrt(w[:,None])*(f[:,None]/4)**np.arange(len(w))
    Q,R=np.linalg.qr(V)
    Q*=np.sign(np.diag(R))
    H=Q.T@(f[:,None]*Q)
    J=np.diag(np.diag(H,1),1)
    close(H,J+J.T)
    assert min(np.diag(J,1))>0
    close(Q[:,0],np.sqrt(w))
    return J+J.T,f,w,Q

G=list(gates())
V=np.zeros(3840,complex)
V[192*words.index((0,0,0,1,1,1))]=1
target=np.zeros((4,4,6,2))
for (a,b),E in apparatus().items():
    sig=psi.T@E.T@psi.conj()
    for c,L in enumerate([L for i in (0,2) for L in tags(i)]):
        for j,sign in enumerate([1,-1]):
            target[keys.index(a),keys.index(b),c,j]=tr(sig@(np.eye(8)+sign*L))/12
close(target.sum(),1.)

def attached(H,d):
    m=len(H)
    groups=[G[8*i//d:8*(i+1)//d] if i<d else [] for i in range(m-1)]
    def run(i,v,back=False):
        for K in (reversed(groups[i]) if back else groups[i]):
            v=(K.getH() if back else K)@v
        return v
    states=[V]
    for i in range(m-1):
        states.append(run(i,states[-1]))
    # Orthonormal history basis. Check the full tridiagonal block action on every column.
    A=np.zeros((m,3840,m),complex)
    for i in range(m):
        A[i,:,i]=states[i]
    Y=np.zeros_like(A)
    for i in range(m-1):
        Y[i+1]+=H[i+1,i]*run(i,A[i])
        Y[i]+=H[i,i+1]*run(i,A[i+1],True)
    Z=A.reshape(-1,m)
    close(dag(Z)@Z,np.eye(m))
    close(Y.reshape(-1,m),Z@H)
    return Z

rows=json.loads(Path(__file__).with_name('witness.json').read_text())
print(' d   occupied lines   minimum on tests   sample at phase pi')
for d,row in enumerate(rows,1):
    H,f,w,Q=clock(row['weights'])
    Z=attached(H,d)
    theta=np.r_[pi,2*np.arcsin(np.sqrt(np.asarray(row['queries'],float)/1e18)),
                np.linspace(pi/3,5*pi/3,13)]
    scores=[]
    for t in theta:
        a=expm(-1j*t*H)[:,0]
        data=(Z@a).reshape(len(f),20,4,4,6,2)
        table=np.sum(abs(data[d:])**2,axis=(0,1))
        ready=1-np.linalg.norm(Q[:,:d].T@(np.sqrt(w)*np.exp(-1j*t*f)))**2
        close(table,ready*target)
        close(table.sum(),ready)
        scores.append(sqrt(3/32)*ready)
        if d==8:
            close(ready,np.sin(t/2)**16)
    print('%2d %13d %18.10f %20.10f'%(d,len(f),min(scores),scores[0]))
    if d<=2:assert min(scores)>.30
    else:assert min(scores)<.30
print('All 192 joint record probabilities matched at each query in every layout.')
print('Each full block Hamiltonian preserved the history subspace including reverse couplings.')
