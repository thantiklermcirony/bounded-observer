"""Full second-moment contraction on synthetic near-commuting trips."""
import os
for key in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
from scipy.linalg import expm,qr
from scipy.optimize import linprog
if not __debug__:raise RuntimeError('enable assertions')
D=lambda x:x.conj().T
I=np.eye
kron=np.kron
def rep(u):
    v=kron(u,u)
    return kron(v,v.conj())
def setup(q):
    x=np.arange(q)
    d=np.diag(np.exp(1j*.76*(2.**x-1)))
    e=np.diag(np.exp(1j*1.21*x))
    H=np.ones((q,q))-I(q)
    h=d@H@D(d)-H
    assert np.linalg.norm(np.diag(h))<1.e-14
    assert np.linalg.matrix_rank(np.array([(np.linalg.matrix_power(d,r)@h@D(np.linalg.matrix_power(d,r))).ravel() for r in range(q*(q-1))]))==q*(q-1)
    v=I(q*q).reshape(q,q,-1).transpose(1,0,2).reshape(q*q,-1)
    z=np.stack([(I(q*q)+s*v).ravel() for s in (1,-1)])
    z=z/np.linalg.norm(z,axis=1)[:,None]
    P=D(z)@z
    return d,e,H,P
def gap(us,P):
    T=sum(rep(u) for u in us)/len(us)
    W=.5*I(len(P))+.25*(T+D(T))
    assert np.linalg.norm(W@P-P)<1.e-10
    lam=np.linalg.eigvalsh(W-P)
    assert lam[0]>-1.e-11 and lam[-1]<1 and lam[-1]>0
    return 1-lam[-1]
print('q eps       gap/eps^2  coherent gap   longest*eps')
for q in (2,3,4):
    d,e,H,P=setup(q)
    gaps=[];pulses=[]
    for eps in (.08,.04,.02,.01,.005,.0025):
        w=expm(1j*eps*H)@e
        c=d@w@D(d)@D(w)
        B=[]
        for r in range(q*(q-1)):
            f=np.linalg.matrix_power(d,r)
            B.append(f@np.linalg.matrix_power(c,round(.34/eps))@D(f))
        g=gap([d,w],P)
        b=gap(B,P)
        gaps.append(g);pulses.append(b)
        print(f'{q} {eps:.4f}    {g/eps**2:.7f}   {b:.7f}   {eps*(4*round(.34/eps)+2*(len(B)-1)):.3f}')
    assert abs(gaps[-2]/gaps[-1]-4)<.06
    assert .92<pulses[-1]/pulses[-2]<1.08
# Positive weights for q=2. Output checks all real and imaginary constraints.
q=2
d,e,H,P=setup(q)
eps=.007
w=expm(1j*eps*H)@e
c=d@w@D(d)@D(w)
rng=np.random.default_rng(56291)
pool=[]; lengths=[]
for _ in range(320):
    word=I(q);length=0
    for j in range(9):
        k=int(rng.integers(-430,431))
        y=np.linalg.matrix_power(c,k)
        if j%2:y=d@y@D(d)
        word=y@word;length+=4*abs(k)+2*(j%2)
    pool.append(rep(word).ravel());lengths.append(length)
A=np.array(pool).T
A=np.vstack([np.ones(len(pool)),A.real,A.imag])
b=np.r_[1.,P.ravel(),np.zeros(P.size)]
_,_,perm=qr(A.T,mode='economic',pivoting=True)
idx=perm[:np.linalg.matrix_rank(A,tol=1.e-9)]
sol=linprog(np.array(lengths)/max(lengths),A_eq=A[idx],b_eq=b[idx],bounds=(0,None),method='highs')
assert sol.success and sol.x.min()>=-1.e-10
assert np.linalg.norm(A@sol.x-b,np.inf)<1.e-9
print(f'Positive weighted full 2-design q=2, support {sum(sol.x>1.e-9)} of {len(pool)}, residual below 1e-9')
print('No repeated eigenphase used. No dimension-uniform estimate inferred.')
