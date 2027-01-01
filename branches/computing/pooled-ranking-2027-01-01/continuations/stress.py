"""Synthetic end-to-end loopback timing. Times include reductions and local computation."""
from check import compare, F, np, median, perf_counter
from distributed import RabitTracker, coll, ProcessPoolExecutor, multiprocessing, xgb


def dataset():
    rng=np.random.default_rng(20270102)
    y=rng.integers(0,2,100000,dtype='i4')
    noise=rng.standard_normal(len(y))
    return y, (noise+0.9*y).astype('f4'), (noise+0.8*y).astype('f4')


def sorted_auc(y,x):
    # Full-score comparison by searching sorted negatives, with half credit for ties.
    neg=np.sort(x[y==0])
    pos=x[y==1]
    wins=sum(int(np.searchsorted(neg,pos,side=s).sum()) for s in ('left','right'))
    return F(wins,2*len(pos)*len(neg))


def worker(index, config):
    y,a,b=dataset()
    with coll.CommunicatorContext(**config,dmlc_task_id=str(index),dmlc_timeout=60):
        rank=coll.get_rank()
        x=[v[rank::2] for v in (y,a,b)]
        def reduce(t):
            return coll.allreduce(t,coll.Op.SUM)
        result={}
        for i in range(8):
            for packed in ([False,True] if i%2==0 else [True,False]):
                reduce(np.ones(1,dtype='i8'))
                t=perf_counter()
                outcome=compare(*x,reduce,metric='auc',packed=packed)
                elapsed=perf_counter()-t
                if i==0:
                    result[packed]=(outcome,[])
                else:
                    assert outcome==result[packed][0]
                    result[packed][1].append(elapsed)
        return rank,result


if __name__=='__main__':
    y,a,b=dataset()
    ta,tb=[sorted_auc(y,z) for z in (a,b)]
    assert ta>tb
    print('100000 synthetic rows, exact pooled AUC',ta,tb)
    tracker=RabitTracker(host_ip='127.0.0.1',n_workers=2,timeout=60)
    tracker.start()
    with ProcessPoolExecutor(2,mp_context=multiprocessing.get_context('spawn')) as pool:
        jobs=[pool.submit(worker,j,tracker.worker_args()) for j in range(2)]
        r=dict(job.result(timeout=120) for job in jobs)
    tracker.wait_for(timeout=60)
    print('XGBoost',xgb.__version__,'two CPU ranks, loopback, seven timed comparisons')
    for mode in (False,True):
        ans,last=r[0][mode][0]
        assert r[1][mode][0]==(ans,last) and ans=='A'
        assert all(l<=s<=h for (l,h,*_),s in zip(last,[ta,tb]))
        times=[max(pair)*1000 for pair in zip(r[0][mode][1],r[1][mode][1])]
        print('packed',mode,'winner',ans,'bytes/rank',8*sum(z[3] for z in last),
              'median slower rank ms',round(median(times),3))
    assert [z[:3] for z in r[0][False][0][1]]==[z[:3] for z in r[0][True][0][1]]
