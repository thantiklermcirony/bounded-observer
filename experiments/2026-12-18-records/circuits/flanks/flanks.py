"""Conditional order test. Arrays [job, slot, qubit] for ONE collection.
Call flanks(x, high, fraction, ...). x codes exact present setting as integers.
Adjacent slots must be physically adjacent, no dropped/misordered entries.
Only for uniform exchangeable scheduling within declared blocks.
"""
import numpy as np
from scipy.sparse import coo_matrix

def flanks(x, high, fraction, schedule=None, block_size=None, draws=9999,seed=1826):
    x, h, y = np.asarray(x), np.asarray(high), np.asarray(fraction,float)
    J,N,Q=x.shape
    assert x.shape==y.shape==h.shape and np.isin(h,[0,1]).all()
    assert np.all((y>=0)&(y<=1)) and draws>0
    B=block_size or N
    assert N%B==0 and B>=3
    # Identical copies of a schedule cannot acquire independent random signs.
    if schedule is None:
        _,group=np.unique(x.reshape(J,-1),axis=0,return_inverse=True)
    else:
        _,group=np.unique(schedule,return_inverse=True)
    group=group.ravel()
    assert len(group)==J
    for j in range(J):
        k=np.flatnonzero(group==group[j])[0]
        assert np.array_equal(x[k],x[j]) and np.array_equal(h[k],h[j])
    mid=np.concatenate([a+np.arange(1,B-1,3) for a in range(0,N,B)])
    M=len(mid)
    # Subtract only means of centre-slot outcomes. Flank outcomes never enter.
    xc=x[:,mid]; yc=y[:,mid]
    d=h[:,mid-1].astype(float)-h[:,mid+1].astype(float)
    j,t,q=np.indices(yc.shape)
    _,xi=np.unique(xc,return_inverse=True)
    xi=xi.reshape(yc.shape)
    a=q*(xi.max()+1)+xi
    s=j*(a.max()+1)+a
    s=s.ravel()
    count=np.bincount(s)
    ybar=np.bincount(s,yc.ravel())/np.maximum(count,1)
    resid=yc-ybar[s].reshape(yc.shape)
    # One sign per unordered pair of flank vectors, shared by all qubits and copies.
    rows=group[j]*M+t
    A=coo_matrix(((d*resid).ravel(),(rows.ravel(),a.ravel())),
                 shape=((group.max()+1)*M,a.max()+1)).tocsr()
    # Statistic = sum of squared signed sums by (qubit,setting), scaled
    # by conditional null variances. No independence between columns needed.
    variance=np.asarray(A.power(2).sum(axis=0)).ravel()
    valid=variance>1.e-26
    if not valid.any():raise ValueError("No identifiable, varying contrasts")
    A=A[:,valid].multiply(1/np.sqrt(variance[valid])).tocsr()
    def score(v):return np.sum((A.T@v)**2,axis=0)
    ref=float(score(np.ones(A.shape[0])))
    rng=np.random.default_rng(seed)
    ge=0
    for start in range(0,draws,128):
        signs=2*rng.integers(0,2,size=(A.shape[0],min(128,draws-start)),dtype=np.int8)-1
        ge+=np.count_nonzero(score(signs)>=ref-1.e-10*max(1,ref))
    return dict(jobs=J,orders=int(1+group.max()),triples_per_job=M,
                discordant=int(np.count_nonzero(d)),active=int(valid.sum()),
                observed=ref,ge=int(ge),draws=draws,p=(1+int(ge))/(1+draws))

def forecast(x,h,y):
    """Synthetic equal-shot leave-one-job-out mean Brier gain on interior slots."""
    J,N,Q=x.shape
    j,_,q=np.indices(x[:,1:-1].shape)
    def train(code):
        a=code.ravel()
        shift=1+a.max()
        b=a+j.ravel()*shift
        z=y[:,1:-1].ravel()
        n=np.bincount(a)[a]-np.bincount(b)[b]
        assert np.all(n>0)
        return ((np.bincount(a,z)[a]-np.bincount(b,z)[b])/n).reshape(j.shape)
    c=q*(1+x.max())+x[:,1:-1]
    pred=train(c)
    for side in [h[:,:-2],h[:,2:]]:
        alt=train(2*c+side)
        delta=((pred-y[:,1:-1])**2-(alt-y[:,1:-1])**2).mean(axis=(1,2))
        print('gain',format(delta.mean(),'.7g'),'wins',sum(delta>0),'of',J)

def demo():
    """Constructed examples. No archived measurements."""
    J,N,Q=47,240,4
    channels=np.repeat(np.arange(12),20)
    # Pure slot drift, drift with actual predecessor dependence, then a reused list.
    for case in ['drift alone','drift and a 0.6 percentage point effect','drift with reused order']:
        rng=np.random.default_rng(652)
        x=np.stack([rng.permutation(channels) for _ in range(J*Q)]).reshape(J,Q,N).transpose(0,2,1).copy()
        if case=='drift with reused order':x[:]=x[0]
        h=(x>=6).astype(int)
        p=.12+.76*x/11+.018*np.sin(np.arange(N)[None,:,None]*.3)+rng.normal(0,.005,(J,1,Q))
        if case.startswith('drift and'):p[:,1:]+=.006*(h[:,:-1]-.5)
        y=rng.binomial(10000,p)/10000
        print(case)
        forecast(x,h,y)
        print(flanks(x,h,y))

def clock():
    # Counterexample, deliberately NON-uniform shuffle. The phase of the clock
    # affects assignment and readout, with zero response to the previous circuit.
    J,N,Q=47,240,4
    rng=np.random.default_rng(652)
    pattern=np.tile([0,0,0,1,0,1,1,1],N//8)
    x=np.empty((J,N,Q),int)
    for j in range(J):
        for q in range(Q):
            # Balance the list. Perturb the template through 12 swaps each side.
            u=rng.permutation(np.flatnonzero(pattern==0))
            v=rng.permutation(np.flatnonzero(pattern==1))
            u[:12],v[:12]=v[:12].copy(),u[:12].copy()
            x[j,u,q]=rng.permutation(np.repeat(np.arange(6),20))
            x[j,v,q]=rng.permutation(np.repeat(np.arange(6,12),20))
    h=(x>=6).astype(int)
    assert len(np.unique(h.reshape(J,-1),axis=0))==J
    phase=np.roll(pattern,1)[None,:,None]
    p=.12+.76*x/11+.006*(phase-.5)+rng.normal(0,.005,(J,1,Q))
    y=rng.binomial(10000,p)/10000
    print('Nonuniform assignments and common clock, no effect, before clock control')
    forecast(x,h,y)
    print('Nonuniform assignments and common clock, after clock control')
    forecast(2*x+phase,h,y)
if __name__=='__main__':
    demo()
    clock()

