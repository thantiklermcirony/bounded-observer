"""Independent pair and threshold checks, plus real loopback XGBoost allreduce."""
import os
for key in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key]='1'
from itertools import product
from time import perf_counter
from statistics import median
import sys
import numpy as np
from pooled import bounds,compare,plan,pack,unpack,ap_block,F,LIMIT
import adaptive

if not __debug__:
    raise RuntimeError("Enable assertions")


def oracle(y,x,metric):
    if metric=='auc':
        return adaptive.oracle(y,x)
    pos = x[y==1]
    return sum(F(int((pos>=s).sum()),int((x>=s).sum())) for s in pos)/len(pos)


def tests():
    y = np.array([0,1,1])
    a,b = np.array([4,1,1],'f4'),np.array([4,1,1.125],'f4')
    assert [oracle(y,x,'auc') for x in (a,b)] == [0,0]
    assert [oracle(y,x,'ap') for x in (a,b)] == [F(2,3),F(7,12)]
    assert compare(y,a,b,metric='ap')[0]=='A'
    assert compare(y,b,a,metric='ap')[0]=='B'
    assert compare(y,a,b,metric='auc')[0]=='tie'
    assert compare(y,a,b,budget=4)[0]=='undecided'
    assert compare(y,a,b,budget=0)[0]=='undecided'
    print('1 negative above 2 positives. Same AUC 0. AP tied 2/3, split 7/12.')
    count = 0
    for t,f,p,n in product(range(3),range(3),range(1,5),range(3)):
        # All assignments of p+n rows to four ordered scores, higher rows fixed.
        values=set()
        for scores in product(range(4),repeat=p+n):
            total = F(0)
            for v in scores[:p]:
                tp=t+sum(z>=v for z in scores[:p])
                fp=f+sum(z>=v for z in scores[p:])
                total += F(tp,tp+fp)
            values.add(total)
        assert (min(values),max(values))==ap_block(t,f,p,n,False)
        count+=1
    print(count,'blocks attain both AP endpoints under exhaustive enumeration.')
    rng=np.random.default_rng(921)
    for _ in range(150):
        r=int(rng.choice([2,4,16,256]))
        parents=[(int(rng.integers(0,1000)),int(rng.integers(0,1000))) for _ in range(3)]
        layout=plan(parents,r)
        parts=np.zeros((3,2*r*len(parents)),dtype=np.int64)
        for i,parent in enumerate(parents):
            for j,total in enumerate(parent):
                parts[:,i*2*r+j:(i+1)*2*r:2]=rng.multinomial(total,np.ones(3*r)/(3*r)).reshape(3,r)
        summed=sum(pack(x,layout) for x in parts)
        assert unpack(summed,layout,parents,r)==parts.sum(axis=0).tolist()
    layout=plan([(LIMIT-1,0)],2)
    assert unpack(pack([LIMIT-1,0,0,0],layout),layout,[(LIMIT-1,0)],2)==[LIMIT-1,0,0,0]
    print('150 three-way reductions and signed int64 boundary passed.')
    edge=np.array([-np.finfo('f4').max,-1.,-0.,0.,np.nextafter(np.float32(0),np.float32(1)),1.,np.finfo('f4').max],'f4')
    ncases=0
    for i in range(200):
        y=rng.integers(0,2,size=rng.integers(3,80))
        y[:2]=[0,1]
        x=rng.choice(edge,size=len(y)) if i%2 else rng.normal(size=len(y)).astype('f4')
        for metric in ('auc','ap'):
            chunk=[1,2,4,8][(i//2)%4]
            exact=oracle(y,x,metric)
            narrow=list(bounds(y,x,chunk=chunk,metric=metric))
            plain=list(bounds(y,x,chunk=chunk,metric=metric,packed=False))
            assert [s[:3] for s in narrow]==[s[:3] for s in plain]
            if metric=='auc':
                old=list(adaptive.bounds(y,x,chunk=chunk))
                assert [s[:3] for s in narrow[1:]]==[s[:3] for s in old]
            low,high=F(0),F(1)
            for l,h,depth,cost in narrow:
                assert low<=l<=exact<=h<=high
                low,high=l,h
            assert low==high==exact
            ncases+=1
    for p in (33,64,257):
        for f in (0,100):
            for n in (0,1,1000):
                lo,hi = ap_block(5,f,p,n,False)
                exact_min=sum(F(5+i,5+i+f+n) for i in range(1,p+1))
                assert lo<=exact_min<=hi
    print(ncases,'exact interval sequences passed with signed zeros, ties, extremes and subnormals.')
    for bad in [np.inf,np.nan,-np.inf]:
        try:
            list(bounds([0,1],np.array([bad,1],'f4')))
        except ValueError:
            continue
        raise AssertionError('nonfinite accepted')


def worker(index,config,data):
    from distributed import coll,evaluate
    result=[]
    with coll.CommunicatorContext(**config,dmlc_task_id=str(index),dmlc_timeout=60):
        rank=coll.get_rank()
        assert coll.get_world_size()==2
        def reduce(v):
            return coll.allreduce(v,coll.Op.SUM)
        for name,y,a,b in data:
            for part in (np.arange(len(y))>=len(y)//2,np.arange(len(y))%2,y):
                take=part==rank
                labels=y[take]
                preds=[evaluate(labels,s[take])[1] for s in (a,b)]
                for metric in ('auc','ap'):
                    old=compare(labels,*preds,reduce,metric=metric,packed=False)
                    new=compare(labels,*preds,reduce,metric=metric)
                    assert old[0]==new[0] and [s[:3] for s in old[1]]==[s[:3] for s in new[1]]
                    capped=compare(labels,*preds,reduce,metric=metric,budget=40)
                    old_cap=compare(labels,*preds,reduce,metric=metric,packed=False,budget=40)
                    result.append((old,new,capped,old_cap))
    return rank,result


def experiment(path):
    from distributed import ROWS,RabitTracker,ProcessPoolExecutor,multiprocessing,xgb
    data=[('forty',ROWS[:,0].astype('i4'),ROWS[:,1],ROWS[:,2])]
    with np.load(path,allow_pickle=False) as d:
        data.extend([('features',d['y'],d['a'],d['b']),('regularization',d['y'],d['a'],d['c'])])
    tracker=RabitTracker(host_ip="127.0.0.1",n_workers=2,timeout=60)
    tracker.start()
    with ProcessPoolExecutor(2,mp_context=multiprocessing.get_context('spawn')) as pool:
        jobs=[pool.submit(worker,j,tracker.worker_args(),data) for j in range(2)]
        results=dict(job.result(timeout=120) for job in jobs)
    tracker.wait_for(timeout=60)
    assert results[0]==results[1]
    print('XGBoost',xgb.__version__,'two workers, all three layouts agree.')
    for i,(name,y,a,b) in enumerate(data):
        for j,metric in enumerate(('auc','ap')):
            variants=results[0][6*i+j:6*i+6:2]
            assert len(variants)==3 and variants[0]==variants[1]==variants[2]
            old,new,capped,old_cap=variants[0]
            truth=[oracle(y,x,metric) for x in (a,b)]
            winner='A' if truth[0]>truth[1] else 'B' if truth[1]>truth[0] else 'tie'
            assert winner==new[0]
            assert all(l<=v<=h for v,(l,h,_,_) in zip(truth,new[1]))
            print(name,metric,*map(float,truth),winner,'depths',*[s[2] for s in new[1]],
                  'bytes/rank',*[8*sum(s[3] for s in z[1]) for z in (old,new)])
            cap=40
            assert capped[0]==winner and old_cap[0]=='undecided'
            decision=compare(y,a,b,metric=metric,budget=cap,packed=False)[0]
            # Give uniform packing the global sample size for free, even on round one.
            # It keeps the same digits, including zero-count classes omitted later.
            uniform = 0
            for scores, end in zip((a,b), new[1]):
                sizes=[]
                def trace(x):
                    sizes.append(len(x))
                    return x
                for z in bounds(y,scores,trace,metric=metric,packed=False):
                    if z[2]==end[2]:
                        break
                slots=63//len(y).bit_length()
                uniform+=8*sum((q+slots-1)//slots for q in sizes)
            print('uniform bit-packed baseline',uniform,'bytes/rank')
            assert old_cap[0]==decision and capped==compare(y,a,b,metric=metric,budget=cap)
            print('cap',cap,'words/model. Unpacked',decision,'packed',compare(y,a,b,metric=metric,budget=cap)[0])
            elapsed=[]
            for packed in (False,True):
                timings=[]
                for _ in range(15):
                    t=perf_counter()
                    compare(y,a,b,metric=metric,packed=packed)
                    timings.append((perf_counter()-t)*1000)
                elapsed.append(round(median(timings),3))
            print('local median ms (no network)',*elapsed)


if __name__=='__main__':
    tests()
    if len(sys.argv)>1:
        experiment(sys.argv[1])
