"""R334. Test the clock construction and rank argument. Python 3.11 + NumPy."""
import math
import numpy as np

def targets(q,t):
    inv = np.exp(-0.5*np.log(q)*np.asarray(t,dtype=float))
    return 1-2/np.pi*np.arctan(inv*np.sqrt(2+inv**2))

def rank_check(q):
    stride=math.ceil(4*math.log(32)/math.log(q))
    T=7*stride+3
    p=targets(q,np.arange(T+1))
    # One exact implementation. In the cyclic basis a_j vanishes off zero.
    # A nontrivial contraction is obtained using a rank one rejection term
    # plus the residual diagonal, keeping the same diagonal.
    v=np.sqrt(1-p)
    w=0.2/(v@v)
    Q=np.diag((1-w)*v**2)+w*np.outer(v,v)
    ev=np.linalg.eigvalsh(Q)
    assert ev[0]>=-1e-12 and ev[-1]<1
    assert np.max(abs(1-np.diag(Q)-p))<1e-12
    n=1+T//stride
    delta=np.arange(n)[None,:]-np.arange(n)[:,None]
    B=4.**delta*Q[0,(delta*stride)%(T+1)]
    assert np.linalg.matrix_rank(B)==n
    sums=np.sum(abs(B),axis=1)-abs(np.diag(B))
    assert max(sums)<1/3+math.sqrt(2*math.sqrt(3)/np.pi)/7<2/3
    print("exact",q,"horizon",T,"stride",stride,"rank",n,"max row tail",format(max(sums),".8f"))

def clock(q,eps,T,seed):
    K=1
    while 1-targets(q,K+1)>eps/2:
        K+=1
    eta=min(1/(2*K),math.sqrt(eps/(4*(K+1))))
    dim=math.ceil(4*math.log(8*T)/eta**2)
    rng=np.random.default_rng(seed)
    angles=rng.uniform(-np.pi,np.pi,dim)
    z=np.exp(1j*angles)
    columns=z[:,None]**np.arange(K+1)/np.sqrt(dim)
    gram=columns.conj().T@columns
    assert np.linalg.eigvalsh(gram)[0]>.5
    basis=np.linalg.qr(columns,mode="reduced")[0]
    bias=1-targets(q,np.arange(K+1))
    maxerr=0.
    maxoverlap=0.
    state=np.ones(dim,dtype=complex)/np.sqrt(dim)
    powers=[state]
    for step in range(1,T+1):
        state=state*z
        powers.append(state)
        if len(powers)==96 or step==T:
            block=np.stack(powers,axis=1)
            t=np.arange(step+1-len(powers),step+1)
            coeff=basis.conj().T@block
            if t[0]==0:
                assert abs(abs(coeff[0,0])-1)<1e-10
            maxoverlap=max(maxoverlap,float(np.max(abs(coeff[0,t>0]))))
            probs=1-bias@(abs(coeff)**2)
            # Other outcomes share the residual equally. All three commands
            # are conjugate by relabeling the orthogonal clock sectors.
            assert min(probs)>0 and max(probs)<=1+1e-12
            maxerr=max(maxerr,float(np.max(abs(targets(q,t)-probs))))
            powers=[]
    assert maxoverlap<eta and maxerr<eps
    print("approx",q,"tolerance",eps,"horizon",T,"K",K,"clock dimension",dim,
          "shared dimension",1+3*(dim-1),"peak overlap",format(maxoverlap,".6f"),
          "peak error",format(maxerr,".6f"))

if __name__=="__main__":
    for q in [1.5,2,4,16,64]:
        rank_check(q)
    for T in [64,512,4096,32768]:
        clock(16,.12,T,334)
    clock(4,.08,4096,1334)
