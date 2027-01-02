"""R560 original spin tables, direct open matrices, periodic symbols and weak mixing."""
import os,sys
from pathlib import Path
for name in ['OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS']:
    os.environ[name]='1'
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'Draft-R560'/'reference'))
import stack_holds_it as F
import numpy as np
from math import log
from itertools import product
from station import dag,kron,unitary,close
F.doors(5)
F.S.KIND.update(G=F.S.tables(5),pairs=True)
G=F.S.KIND['G']
f0=4*log(5.25)
g0=4*log(10.5)
def av(x):return (x+(x*x-121)**.5)/2
gmax=4*log(av(37.5))
gmin=2*log(av(31.25)*av(43.75))
def parts(x):
    # Restrict R560's full parts to ordered color (0,1).
    z=np.exp(1j*np.append(x,0.))
    U=np.array([np.diag([a,1.]) for a in z])
    B,C=F.parts(U)[2:4]
    return B[1::4,1::4],C[1::4,1::4]
def symbol(x,samples=128):
    B,C=parts(x)
    k=np.exp(2j*np.pi*np.arange(samples)/samples)
    H=B-k[:,None,None]*np.eye(4)
    A=np.empty((samples,8,8),complex)
    A[:,:4,:4]=H
    A[:,4:,4:]=H.conj().transpose(0,2,1)
    A[:,:4,4:]=C
    A[:,4:,:4]=-dag(C)
    return np.linalg.slogdet(A)[1].mean()
def gap(doors):
    mats=[kron(u,u.conj())-np.eye(9) for u in doors]
    return np.linalg.eigvalsh(sum(dag(a)@a for a in mats))[1]
def main():
    v=2*np.pi*np.arange(1,5)/5
    zero=np.zeros(4)
    close(symbol(zero),g0)
    assert 4*gmax+2*g0<6*gmin
    print("Open scalar, periodic scalar, universal upper, fifth-root lower (natural logs/layer)")
    print(*(f"{x:.9f}" for x in [f0,g0,gmax,gmin]))
    print("Analytic bracket for alpha_*",*(f"{log(2)/(6*(a-f0)):.10f}" for a in [gmax,gmin]))
    print("Actual two fifth-root periodic values",*(f"{symbol(j*v):.9f}" for j in [1,2]))
    rng=np.random.default_rng(56320)
    for x in [zero,v,2*v]+list(rng.uniform(-np.pi,np.pi,size=(24,4))):
        B,C=parts(x)
        estimate=np.linalg.slogdet(B)[1]+np.maximum(0,np.log(np.linalg.eigvalsh(F.up(B,C)[2]))).sum()
        close(estimate,symbol(x),1e-8)
        assert estimate<gmax+1e-10
    for j in [1,2]:close(symbol(j*v),gmin)
    print("27 quadrature / transfer comparisons passed")
    table=np.array([zero,v,2*v])
    U=np.array([np.diag(z) for z in np.exp(1j*np.column_stack((table,np.zeros(3))).T)])
    score=sum(symbol(x-y) for i,x in enumerate(table) for j,y in enumerate(table) if i!=j)
    print(f"One regular triple, estimated H={score-6*f0:.7f}, ratio={log(2)/(score-6*f0):.8f}")
    print("L    original open logdet/L    bulk prediction    difference in whole logdet")
    for L in [1,2,4,8,12]:
        w=np.linalg.slogdet(F.row(U,L))[1]
        pred=3*f0+score
        print(f"{L:2}   {w/L:.8f}         {pred:.8f}         {w-pred*L:.8f}")
        if L<=2:
            close(w,F.count(U,L,'whole'),2e-9)
    H=rng.normal(size=(5,3,3))+1j*rng.normal(size=(5,3,3))
    H=(H+H.conj().transpose(0,2,1))/2
    H[4]=0
    print("eta   link gap(near scalar)/eta^2   link gap(near separated)/eta^4")
    for j in [1,2,3,4,5,6,7]:
        e=2.**(-j)
        X=[unitary(h,e) for h in H]
        Y=[unitary(h,e*e)@u for h,u in zip(H,U)]
        a,b=gap(X)/e**2,gap(Y)/e**4
        print(f"{e:.7f} {a:.7f}                     {b:.7f}")
        assert a>0 and b>0
    print("These are link gaps for fixed perturbations. No equilibrium sampling.")
if __name__=="__main__":main()
