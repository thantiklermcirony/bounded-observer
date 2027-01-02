"""Revisit the two q=8 configurations with proposal counts fixed in advance."""
from pathlib import Path
import os, sys
for k in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[k]='1'
sys.path.insert(0,str(Path(__file__).resolve().parent / 'reference'))
from itertools import permutations
import numpy as np
import far_spin as F
from far_spin import H,S
from concurrent.futures import ProcessPoolExecutor

def scores(U):
    n=len(U[0])
    V=H.dag(U)
    paths=[np.eye(n)]+[U[i]@V[j] for i,j in permutations(range(5),2)]
    A=np.array(paths).reshape(21,-1)/np.sqrt(n)
    gram=A@H.dag(A)
    def measure(G):
        v=np.linalg.eigvalsh(G)
        return [v[0], v.sum()**2/(v@v)]
    miss=[abs(np.trace(U[i]@V[j]@U[i]@V[k])/n)**2 for i,j,k in permutations(range(5),3)]
    defect=max(np.linalg.norm(U[i]@V[j]@U[k]-U[k]@V[j]@U[i],2)
               for i,j,k in H.TRIPLES)
    gap=np.min(abs(F.parts(U,.05)[3]))
    return [*F.look(U),max(miss),*measure(gram),*measure(abs(gram)**2),defect,gap]

def replicate(a):
    F.doors(5)
    S.KIND.update(G=S.tables(5),pairs=True)
    # Same proposal and warmup as hold_the_room.run. Deterministic stopping and sampling.
    rng=np.random.default_rng(714+a)
    q=8
    if a:
        U=H.turn(H.draw(rng,q),np.array([np.eye(q,dtype=complex)]*5),.05)
    else:
        U=np.array([np.diag(np.exp(1j*rng.uniform(0,2*np.pi,q))) for _ in range(5)])
    beta=24.
    e=.5/np.sqrt(beta*6+4+1)
    out=[]
    keep=0
    for k in range(1,66):
        P=H.draw(rng,q)
        h=(abs(P)**2).sum()/2+F.price(U,beta,1,.05)
        W=U
        d=e*rng.uniform(.7,1.3)
        P=P-d/2*F.push(W,beta,1,.05)
        for j in range(10):
            W=H.turn(P,W,d)
            P=P-(d if j<9 else d/2)*F.push(W,beta,1,.05)
        h2=(abs(P)**2).sum()/2+F.price(W,beta,1,.05)
        if np.log(rng.random())<h-h2:
            U=W
            keep+=1
        if k<40:
            e*=1.05 if h2-h<.5 else .8
        if k>=23:
            out.append(scores(U))
    return keep,np.array(out)

if __name__=='__main__':
    with ProcessPoolExecutor(2) as pool:
        rows=list(pool.map(replicate,[0,1]))
    print('Fixed budget, 65 proposals. First 22 discarded. Each row is a within-chain statistic.')
    print('same near worst twice worst mixed worst repeatedMax Gmin Gparticipation AdMin AdParticipation defect gap')
    for name,(count,values) in zip(['spread','together'],rows):
        print(name,'accepted',count,'of 65')
        for desc,x in [('mean',values.mean(0)),('min',values.min(0)),('max',values.max(0)),
                       ('after warmup 40-65',values[17:].mean(0))]:
            print(desc,*[f'{t:.6f}' for t in x])
