"""Real three-site two-rail quantized model. Independent checks in count sectors."""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
from math import sqrt,pi
from itertools import product
from functools import lru_cache
import numpy as np
from scipy.linalg import expm
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply

# Three equispaced sites, period six. Spectral drift and sampled multiplication.
p=np.roll(np.eye(3),1,axis=0)
R=pi/(3*sqrt(3))*(p-p.T)
A=-R/3
v=1/(2*sqrt(3)*np.cosh([-2.,0.,2.]))
V=np.diag(v)
H=np.block([[R,V],[V,A]])

@lru_cache(None)
def occ(k):
    return tuple((a,b,k-a-b) for a in range(k+1) for b in range(k-a+1))

def change(x,i,d=1):
    y=list(x)
    y[i]+=d
    return tuple(y)

def sector(N,seed):
    # Order r+,a+,r-,a- after matching a labels to the coupling sign.
    states={}
    for k in range(N+1):
        for m in range(k+1):
            for b in product(occ(m),occ(m+seed),occ(k-m),occ(k-m)):
                states[sum(b,())]=len(states)
    klist=[]
    left=[]
    row=[]; col=[]; weight=[]
    def edge(x,w):
        row.append(states[x]);col.append(t);weight.append(w)
    for b,t in states.items():
        k=sum(b[:3])+sum(b[6:9])
        klist.append(k);left.append(sum(b[:3]))
        for o in (0,6):
            for j in range(3):
                if k<N:
                    d=change(change(b,o+j),o+j+3)
                    edge(d,v[j]*sqrt((1-k/N)*(b[o+j]+1)*(b[o+j+3]+1)))
                for i in range(j):
                    for start,G in [(o,R),(o+3,A)]:
                        l=start+j
                        h=start+i
                        if b[l]:
                            edge(change(change(b,l,-1),h),G[i,j]*sqrt((b[h]+1)*b[l]))
    g=coo_matrix((weight,(row,col)),shape=(len(states),)*2).tocsr()
    init=np.zeros(len(states))
    init[states[change((0,)*12,4,seed)]]=1.
    x=expm_multiply(g-g.T,init,start=0,stop=6,num=4)
    assert np.allclose(np.linalg.norm(x,axis=1),1,rtol=0,atol=1.e-11)
    return states,np.array(klist),np.array(left),x

def study(N):
    I,k,m,x=sector(N,0)
    J,_,_,y=sector(N,1)
    # c^dag r_+(centre) / sqrt(N) intertwines the two preparations.
    r=np.array([b[1] for b in I])
    use=r>0
    target=[J[change(b,1,-1)] for b in I if b[1]]
    W=np.sqrt(r[use]*(1-(k[use]-1)/N))
    tie=np.flatnonzero(k==2*m)
    swap=[I[b[:3]+b[9:]+b[6:9]+b[3:6]] for b in I if sum(b[:3])==sum(b[6:9])]
    for t,xi,yi in zip((2,4,6),x[1:],y[1:]):
        K=k@xi**2
        q=xi[tie]@xi[tie]
        joint=abs(np.bincount(k[tie],weights=xi[tie]*xi[swap])).sum()
        b=yi[target]@(W*xi[use])
        n=r@xi**2
        assert b*b<=n+1.e-12 and joint<=q+1.e-12 and K<=N+1.e-12
        print('%2d %d  %7d  %.6f  %.6f   %.6f   %.6f  %.6f'%(N,t,len(I),K,q,joint,b,n))

def gaussian(t):
    beta=expm(t*H)[:3,3:]
    a=np.linalg.svd(beta,compute_uv=False)**2
    u=np.pi*np.arange(4096)/4096
    q=np.prod(1/(1+4*a[:,None]*(1+a[:,None])*np.sin(u)**2),axis=0).mean()
    print('oo %d        -  %.6f  %.6f   %.6f   %.6f  %.6f'%(
        t,2*a.sum(),q,np.prod(1/(1+2*a)),beta[1,1],beta[1]@beta[1]))

if __name__=='__main__':
    print('N  T    states    pairs    sum tie    best fail   beta_N     n_centre')
    for n in [1,2,3,4,5]:
        study(n)
    for t in [2,4,6]:
        gaussian(t)
