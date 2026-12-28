"""Three-path witness. Generate amplitudes in the lab frame, filter, trace and transpose."""
import os
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
if not __debug__: raise RuntimeError("Assertions required.")
gen=np.random.default_rng(347711)
def adj(x):return x.conj().T
def close(x,y):assert np.max(np.abs(x-y))<1.e-7
def rand(d):return gen.normal(size=(d,d))+1j*gen.normal(size=(d,d))
def unitary(d):return np.linalg.qr(rand(d))[0]
def columns(M):return np.stack([x.ravel() for x in M],axis=1)
def check(B,W,j,positive):
    d=len(B)
    I=np.eye(d,dtype=complex)
    close(adj(B)@B,I)
    close(adj(W)@W,I)
    waves=[W]
    for _ in range(d*d+j+1):waves.append(adj(B)@waves[-1]@B)
    r=np.linalg.matrix_rank(columns(waves),tol=1.e-9)
    late=columns(waves[j+1:j+1+r])
    h=waves[j]
    L=np.zeros((3,1+r),dtype=complex)
    L[0,0]=1
    L[1:,1:]=np.linalg.lstsq(late,columns([W,h]),rcond=1.e-11)[0].T
    close(columns([I]+waves[j+1:j+1+r])@L.T,columns([I,W,h]))
    scale=np.linalg.norm(L,2)
    L/=scale
    close(np.linalg.norm(L,2),1)
    S=rand(d)
    S/=np.linalg.norm(S)
    comm=(W@h-h@W)@S
    ref=-np.linalg.norm(comm)**2
    assert (ref < -1.e-7)==positive
    if positive:
        assert 2*j<=r
        for k in range(j):close(W@waves[k],waves[k]@W)
    # Select orthogonal paths. All omitted path labels have zero filter coefficients.
    V=[]
    for start in (-1,0,j):
        early=S
        for t in range(j+1):
            early=B@(W@early if t==start else early)
        row=[]
        for kick in range(-1,r):
            z=early
            for t in range(r):z=B@(W@z if t==kick else z)
            row.append(z.ravel())
        V.append(L@np.array(row))
    M=np.array(V).reshape(9,-1)*2**(-(r+j+1)/2)
    state=M@adj(M)
    assert 0<np.trace(state).real<=1+1.e-10
    pt=state.reshape(3,3,3,3).transpose(0,3,2,1).reshape(9,9)
    v=np.diag([-2.,1.,1.]).ravel()
    c2=2.0**(-(r+j+1))/scale**2
    close(np.vdot(v,pt@v)/c2,ref)
    if positive:assert np.linalg.eigvalsh(pt/c2)[0]<-1.e-9
    else:assert np.linalg.eigvalsh(pt/c2)[0]>-1.e-8
    return r
for d in (2,3,4):
    for _ in range(10):
        assert check(unitary(d),unitary(d),1,True)==d*(d-1)+1
        B=np.roll(np.eye(d),1,axis=0)
        check(B,np.diag(np.exp(1j*gen.normal(size=d))),1,False)
H=np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
Z=np.diag([1.,-1.])
swap=np.eye(4)[[0,2,1,3]]
assert check(swap@np.kron(H,np.eye(2)),np.kron(Z,np.eye(2)),2,True)==4
print('30 noncommuting and 30 commuting devices plus a first lag of two.')
print('All filtered partial transpose signs and normalized commutator squares matched.')
print('Lab-frame amplitudes, 1e-7 absolute tolerance, seed 347711.')
