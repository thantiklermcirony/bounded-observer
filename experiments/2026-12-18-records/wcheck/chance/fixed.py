"""Condition on the actual schedule and test whether balancing alone creates this change."""
from study import np, x,y,k,n, w,table,ideal,write,empirical,ext,DRAWS,SEED

def run():
    # Within each setting there are 22 jobs with ten occurrences each.
    # Swap whole observed fractions only, not 10,000 individual outcomes.
    idx=np.argsort(x,axis=1,kind='stable').reshape(n,20,10)
    def order(A):
        return np.take_along_axis(A[:,None,:],idx,axis=2).transpose(1,0,2)
    q=order(y).reshape(20,-1)
    raw=w(q.mean(1))
    high=ideal[x]>.5
    label=np.stack([order(np.roll(high,i,axis=1)).reshape(20,-1) for i in [1,-1]])
    m=label.sum(2,keepdims=True)
    weights=.5*(label/m+(~label)/(q.shape[1]-m))
    obs=w((weights*q).sum(2))-raw
    assert np.allclose(obs,[empirical(1)-raw,empirical(-1)-raw])
    rows=[]
    for window in [200,100,50,20]:
        # Partition each target's 220 occurrences by job and original list segment.
        tag=order(np.arange(n*k).reshape(n,k)//window)
        tag=tag.reshape(20,-1)+np.arange(20)[:,None]*(n*k//window)
        _,start,size=np.unique(tag.ravel(),return_index=True,return_counts=True)
        assert np.array_equal(start,np.r_[0,np.cumsum(size)[:-1]])
        idxs=[start[size==s,None]+np.arange(s) for s in np.unique(size) if s>=2]
        r=np.random.default_rng(SEED+window)
        shift=np.empty((DRAWS,2))
        # Expected adjusted table under each blockwise permutation.
        mean=q.ravel().copy()
        for a in idxs:mean[a]=mean[a].mean(1)[:,None]
        ref=w((weights*mean.reshape(q.shape)).sum(2))-raw
        for startrow in range(0,DRAWS,256):
            B=min(256,DRAWS-startrow)
            trial=np.tile(q.ravel(),(B,1))
            for a in idxs:
                trial[:,a]=r.permuted(np.broadcast_to(q.ravel()[a],(B,*a.shape)),axis=2)
            adj=np.einsum('bsk,dsk->bds',trial.reshape(B,*q.shape),weights)
            shift[startrow:startrow+B]=w(adj)-raw
        for j,t in enumerate(['previous','next']):
            lo,mid,hi=np.quantile(shift[:,j],[.025,.5,.975])
            rows.append(dict(window=window,direction=t,non_singleton_groups=len(size[size>=2]),singleton_groups=len(size[size==1]),actual=obs[j],
                W_shift_of_mean_table=ref[j],null_mean=shift[:,j].mean(),null_sd=shift[:,j].std(ddof=1),p025=lo,p50=mid,p975=hi,
                p_centered_two=ext(abs(shift[:,j]-ref[j]),abs(obs[j]-ref[j])),p_absolute=ext(abs(shift[:,j]),abs(obs[j]))))
            print(window,t,'actual',round(obs[j],5),'ref',round(ref[j],5), 'central 95%', np.round([lo,hi],5),'p around ref',rows[-1]['p_centered_two'],'p absolute',rows[-1]['p_absolute'])
    write('fixed',rows)
if __name__=='__main__':run()
