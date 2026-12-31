"""Optional first argument is the scratch .npz produced by digits.py."""
from distributed import (ProcessPoolExecutor, RabitTracker, coll, multiprocessing,
                         ROWS, np, evaluate, xgb, sys)
from adaptive import compare, oracle
from fractions import Fraction as F

def worker(index,config,data):
    result=[]
    with coll.CommunicatorContext(**config,dmlc_task_id=str(index),dmlc_timeout=30):
        rank=coll.get_rank()
        assert coll.get_world_size()==2
        def reduce(v):
            return coll.allreduce(v,coll.Op.SUM)
        for key,y,a,b in data:
            for part in (np.arange(len(y))>=len(y)//2,np.arange(len(y))%2,y):
                take=part==rank
                labels=y[take]
                preds=[evaluate(labels,s[take])[1] for s in (a,b)]
                result.append(compare(labels,*preds,reduce))
    return rank,result

def main():
    data=[('forty',ROWS[:,0].astype('i4'),ROWS[:,1],ROWS[:,2])]
    if len(sys.argv)>1:
        with np.load(sys.argv[1],allow_pickle=False) as d:
            data.extend([('full-v-half',d['y'],d['a'],d['b']),
                         ('regularization',d['y'],d['a'],d['c'])])
    tracker=RabitTracker(host_ip="127.0.0.1",n_workers=2,timeout=30)
    tracker.start()
    with ProcessPoolExecutor(2,mp_context=multiprocessing.get_context('spawn')) as pool:
        jobs=[pool.submit(worker,j,tracker.worker_args(),data) for j in range(2)]
        results=dict(job.result(timeout=90) for job in jobs)
    tracker.wait_for(timeout=30)
    assert results[0]==results[1] and len(results[0])==3*len(data)
    print('XGBoost',xgb.__version__,'2 workers. Both ranks and all three layouts agree.')
    for j,(tag,y,a,b) in enumerate(data):
        truth=oracle(y,a),oracle(y,b)
        winner='A' if truth[0]>truth[1] else 'B' if truth[0]<truth[1] else 'tie'
        ans,intervals=results[0][3*j]
        assert all(v==(ans,intervals) for v in results[0][3*j:3*j+3])
        assert ans==winner
        print(tag,'pooled AUC',*truth,'winner',ans)
        for name,(lo,hi,bits,words),f in zip('AB',intervals,truth):
            assert lo<=f<=hi
            print(name,'interval',lo,hi,'bits',bits,'total input bytes/rank',8*words)

if __name__=='__main__':
    main()
