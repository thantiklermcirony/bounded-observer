"""Exploratory finite-size Metropolis tests of the full one-layer measure.
Fixed counts. No claim of convergence. Saves links when a destination is supplied.
"""
import os
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[k]='1'
import argparse,sys
from pathlib import Path
from itertools import combinations
import numpy as np
from scipy.linalg import schur
from window import dag,summary,widths,average
base=Path(__file__).resolve().parent.parent
sys.path.insert(0,str((base/'Draft-R560' if (base/'Draft-R560').exists() else base/'R560-gap')/'reference'))
import stack_holds_it as F
q=3
F.doors(5)
G=F.S.tables(5)
F.S.KIND.update(G=G,pairs=True)
F.HOW.update(layers=1,sort='whole')
tri=np.array(list(combinations(range(5),3))).T
pair=np.array(list(combinations(range(5),2))).T
eye=np.eye(q,dtype=complex)

def action(U,beta):
    i,j,k=tri
    f=U[i]@dag(U[j])@U[k]-U[k]@dag(U[j])@U[i]
    ring=beta*np.vdot(f,f).real/2
    T=np.einsum('iab,icd->iacbd',U,U.conj()).reshape(5,9,9)
    P=np.kron(np.eye(2),T.sum(0))
    M,K=[np.einsum('iab,icd->acbd',g,T).reshape(18,18) for g in (G,dag(G))]
    B=5.5*np.eye(36)-F.put(P,dag(P),2,9)
    C=F.put(M,-dag(K),2,9)
    w=np.block([[B,C],[-dag(C),B]])
    matter=-np.linalg.slogdet(w)[1]
    return ring+matter,ring,matter

def propose(U,rng,e):
    i=rng.integers(4)
    h=rng.random()
    if h<.2:
        j=(i+rng.integers(1,4))%4
        basis=schur(U[j],output='complex')[1]
        t=rng.normal(size=q)*rng.choice([.5*e,2*e,.5])
    else:
        z=rng.normal(size=(q,q))+1j*rng.normal(size=(q,q))
        t,basis=np.linalg.eigh((z+dag(z))/2)
        t*=rng.choice([.17*e,.09*e,.35*e**2,.8*e**2])
    V=U.copy()
    V[i]=(basis*np.exp(1j*t))@dag(basis)@U[i]
    return V

def experiment(beta,start,count,save=None):
    rng=np.random.default_rng(5610+int(np.log10(beta))*2+int(start=='spread'))
    U=np.stack([eye]*5)
    if start=='spread':
        for j in range(4):
            U[j]=np.diag(np.exp(1j*rng.uniform(0,2*np.pi,q)))
    e=beta**(-.25)
    A=action(U,beta)
    kept=0
    exceptional=0
    values=[]
    links=[]
    for step in range(count):
        V=propose(U,rng,e)
        B=action(V,beta)
        if np.log(rng.uniform())<A[0]-B[0]:
            U=V
            A=B
            kept+=1
        if step%100==99:
            assert abs(F.count(U,1,'whole')+A[2])<1e-8
            assert abs(10*q-F.H.rings(U).sum()-A[1]/beta)<1e-9
            i,j=pair
            z=U[i]@dag(U[j])
            a,b=[1-np.mean(abs(np.trace(t,axis1=1,axis2=2)/q)**2) for t in (z,z@z)]
            N=round(100/e)
            w,_=widths(U)
            if np.minimum(w,1-w).min()<1e-12:
                # Keep the exactly diagonal starting trajectory and its invariant modes.
                assert np.max(abs(U-np.diagonal(U,axis1=1,axis2=2)[:,:,None]*eye))<1e-11
                assert w[1]<1e-12 and w[2]>1e-12
                w[:2]=0
                top=w.max()
                bound=1.
                r=average(w,N,np.pi).mean()
                c=average(w,N,np.pi/2).mean()
                exceptional+=1
            else:
                width,top,r,bound,c=summary(U,N)
                bound=min(1.,bound)
            values.append([A[1],a,b/a,r,c,bound,top])
            links.append(U.copy())
    if save:
        tag='beta%d-%s'%(beta,start)
        np.save(save/(tag+'.npy'),U,allow_pickle=False)
        np.savez_compressed(save/(tag+'.npz'),links=np.array(links),measurements=np.array(values))
    print('beta',beta,start,'kept',kept,'of',count,'snapshots with extra zeros',exceptional)
    for a in np.split(np.array(values),4):
        print(*['%.7f'%v for v in np.mean(a,0)],flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--save',type=Path)
    p.add_argument('--count',type=int,default=4000)
    a=p.parse_args()
    if not __debug__:raise RuntimeError("Enable assertions")
    if a.save:a.save.mkdir(exist_ok=True)
    print('q=3, L=1. Four successive quarters. Samples every 100 proposals.')
    print('mean beta*S, near deficit, deficit ratio, reflection mean, i-phase mean, window bound, maximum width')
    for beta in (10000,100000000):
        for start in ('central','spread'):experiment(beta,start,a.count,a.save)
