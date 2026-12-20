"""March Brisbane 81. Rates from published zero counts. NumPy and stdlib only.
Run python -B precision.py ../../circuits/inputs/blind_runs.json . No network.
"""
import os
os.environ.update(OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',OMP_NUM_THREADS='1')
from pathlib import Path
import csv, json, base64, zlib, sys, hashlib, itertools, math
from fractions import Fraction
import numpy as np
here=Path(__file__).resolve().parent
path=Path(sys.argv[1]) if len(sys.argv)>1 else here.parent.parent/'circuits/inputs/blind_runs.json'
content=path.read_bytes()
assert hashlib.sha1(b'blob '+str(len(content)).encode()+b'\x00'+content).hexdigest()=='a31125149e91f8f02ed2933783c1b64cfef18434'
m=next(a for a in json.loads(content)['machines'] if a['set']=='Brisbane, March')
Q=m['qubits'].index(81)
J,K,S=m['jobs'],m['circuits'],m['runs_per_circuit']
assert (J,K,S)==(22,200,10000)
def unpack(key,dtype):
    return np.frombuffer(zlib.decompress(base64.b64decode(m[key])),dtype=dtype).reshape(J,K,len(m['qubits']))[:,:,Q].astype(int)
x=unpack('setting','u1')
z=unpack('zeros','<u2')
assert np.all(np.sort(x,axis=1)==np.repeat(np.arange(20),10))
assert np.all((z>=0)&(z<=S))
high=np.isin(x,[2,3,7,8,10,11,14,15,16,19])
p=z/S
def save(name,rows):
    with (here/(name+'.csv')).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator="\n")
        w.writeheader()
        for row in rows:w.writerow({k:'%.13g'%v if isinstance(v,(float,np.floating)) else v for k,v in row.items()})
def W(t):
    """t[-1] has length 20. Subtract prep 4 from prep 0..3, expand along final row."""
    a=t.reshape(t.shape[:-1]+(4,5))
    return np.linalg.det(a[...,:4]-a[...,4:])*1e5
def exact(t):
    a=list(t)+[Fraction(1)]*5
    def sign(c):return (-1)**sum(v>w for j,v in enumerate(c) for w in c[j+1:])
    return 100000*sum(sign(c)*math.prod(a[5*j+idx] for j,idx in enumerate(c)) for c in itertools.permutations(range(5)))
hs=(np.roll(high,1,axis=1),np.roll(high,-1,axis=1))
names=['raw','prior','next','prior_minus_raw','next_minus_raw','prior_minus_next','abs_raw_minus_abs_prior','abs_next_minus_abs_prior']
def contrasts(a):
    r,b,c=a.T
    return np.stack((r,b,c,b-r,c-r,b-c,abs(r)-abs(b),abs(c)-abs(b)),axis=1)
def count(g):
    return np.stack([np.bincount(a*2+b,minlength=40).reshape(20,2) for a,b in zip(x,g)])
def sums(g):
    return np.stack([np.bincount(a*2+b,weights=c,minlength=40).reshape(20,2) for a,b,c in zip(x,g,z)])
N=np.stack([count(g) for g in hs],axis=1)
Z=np.stack([sums(g) for g in hs],axis=1)
complete=N.min(axis=(1,2,3))>0
assert np.array_equal(np.where(~complete)[0],[13])
rawjob=Z[:,0].sum(axis=2)/(10*S)
def tab(w):
    n=(w@N.reshape(J,-1)).reshape(-1,2,20,2)
    v=(w@Z.reshape(J,-1)).reshape(-1,2,20,2)
    assert n.min()>0
    rates=(v/n).mean(-1)/S
    raw=(w@rawjob)/w.sum(axis=1)[:,None]
    return np.concatenate((raw[:,None],rates),axis=1)
def stat(w):return contrasts(W(tab(w)))
def within_statistics():
    t=(Z[complete]/N[complete]).mean(-1)/S
    a=np.concatenate((rawjob[complete,None],t),axis=1)
    vals=contrasts(W(a))
    save('complete_jobs',[{'index':i,**dict(zip(names,row))} for i,row in zip(np.where(complete)[0],vals)])
    ret=[{'method':'equal_mean_of_job_W',**dict(zip(names,vals.mean(0)))},
         {'method':'W_of_job_balanced_tables',**dict(zip(names,contrasts(W(a.mean(0)[None]))[0]))},
         {'method':'pooled_21_only',**dict(zip(names,stat(complete.astype(float)[None])[0]))}]
    save('jobs_summary',ret)
    print('complete',len(a),'wins',sum(vals[:,6]>0),'W mean, W of mean, pooled-21',np.array([list(row.values())[1:4] for row in ret]).round(4))
    return a
alljobs=np.ones((1,J))
obs=stat(alljobs)[0]
main=tab(alljobs)[0]
def exact_verify():
    def pair(mask):
        n=int(mask.sum())
        return Fraction(int(z[mask].sum()),n*S)
    t=[[pair(x==i) for i in range(20)]]
    for g in hs:t.append([(pair((x==i)&g)+pair((x==i)&(~g)))/2 for i in range(20)])
    ans=[exact(k) for k in t]
    assert np.max(np.abs(obs[:3]-np.array([float(v) for v in ans])))<1.e-9
    save('rational',[dict(method=key,numerator=a.numerator,denominator=a.denominator,value=float(a)) for key,a in zip(names,ans)])
    print('main',obs.round(6))
def shot_cov():
    # W is affine separately in each cell. Difference is the cofactor.
    grad=np.zeros_like(main)
    for i in range(20):
        b=main.copy()
        b[:,i]+=1
        grad[:,i]=W(b)-W(main)
    deriv=[grad[0][x]/(10*J)]
    for i,g in enumerate(hs):
        cnt=N[:,i].sum(axis=0)
        deriv.append(grad[i+1][x]/(2*cnt[x,g.astype(int)]))
    d=np.array(deriv).reshape(3,-1)
    # Assume individual Bernoulli shots are independent conditionally on fixed schedule.
    v=(p*(1-p)/(S-1)).ravel()
    return (d*v)@d.T
def resample(block,rng,n=100000):
    split=(J-1)//block+1
    vals=[]
    for _ in range(n//2000):
        sample=(rng.integers(0,J,(2000,split,1))+np.arange(block))%J
        ind=sample.reshape(2000,-1)[:,:J]
        w=np.bincount((ind+J*np.arange(2000)[:,None]).ravel(),minlength=J*2000).reshape(-1,J)
        vals.append(stat(w))
    return np.concatenate(vals)
def describe(vals,source,point=obs):
    a=[]
    for i,name in enumerate(names):
        t=vals[:,i]
        q=np.quantile(t,[.025,.5,.975])
        a.append(dict(series=source,stat=name,estimate=point[i],replicates=len(t),mean=t.mean(),sd=t.std(ddof=1),q025=q[0],median=q[1],q975=q[2],positive=(t>0).mean()))
    return a
def delsplit():
    rows=[]
    def store(label,j,w):
        score=stat(w[None])[0]
        rows.append({'sample':label,'id':j,**dict(zip(names,score))})
    for i in range(J):store('drop_one',i,(np.arange(J)!=i).astype(int))
    for i in range(2):
        store('half',i,(np.arange(J)//11==i).astype(int))
        store('parity',i,(np.arange(J)%2==i).astype(int))
    for i in range(0,J-3):store('drop_four',i,((np.arange(J)<i)|(np.arange(J)>i+3)).astype(int))
    save('splits',rows)
    print('halves',np.array([list(m.values())[2:5] for m in rows[J:J+4]]).round(4))
    vals=np.array([list(m.values())[2:] for m in rows[:J]])
    print('delete one min/max',vals.min(0).round(4),vals.max(0).round(4))
    return np.cov(vals.T,ddof=0)*(J-1)
def half_samples():
    # Distinct pairs by forcing job 0 into the first half.
    it=itertools.combinations(range(1,J),10)
    values=[]
    while rows:=list(itertools.islice(it,4000)):
        w=np.zeros((len(rows),J))
        w[:,0]=1
        w[np.arange(len(rows))[:,None],np.array(rows)]=1
        values.append(np.stack([stat(w),stat(1-w)],axis=0))
    values=np.concatenate(values,axis=1)
    assert values.shape[1]==math.comb(J,11)//2
    turns=values.reshape(-1,len(names))
    s=describe(turns,'all_11_job_subsets')
    d=values[:,:,6]>0
    signed=values[:,:,3]>0
    freq=[dict(condition=label,neither=(arr.sum(0)==0).mean(),one=(arr.sum(0)==1).mean(),both=(arr.sum(0)==2).mean(),pairs=arr.shape[1])
        for label,arr in [('abs_reduction',d),('positive_signed_shift',signed),('abs_prior_smaller_than_next',values[:,:,7]>0)]]
    save('split_pairs',freq)
    print('all halves',freq)
    return s
def main_run():
    exact_verify()
    a=within_statistics()
    vc=shot_cov()
    covs={'fixed_shots_first_order':vc,'delete_one_jackknife':delsplit()[:3,:3]}
    s=[]
    for block in [1,2,4,6]:
        v=resample(block,np.random.default_rng(81032024+block))
        label='jobs' if block==1 else 'circular_block_'+str(block)
        covs[label]=np.cov(v[:,:3].T,ddof=1)
        d=describe(v,label)
        s+=d
        print(label,np.array([[r[k] for k in ['sd','q025','q975','positive']] for r in d]).round(4))
    # Resample complete jobs as a separate target. Balance within jobs first.
    idx=np.random.default_rng(81032032).integers(len(a),size=(100000,len(a)))
    w=np.bincount((idx+len(a)*np.arange(len(idx))[:,None]).ravel()).reshape(-1,len(a))/len(a)
    b=contrasts(W((w@a.reshape(len(a),-1)).reshape(-1,3,20)))
    s+=describe(b,'complete21_equal_job_weight',contrasts(W(a.mean(0)[None]))[0])
    s+=half_samples()
    save('resampling',s)
    corr=[]
    errs=[]
    transform=np.array([[1,0,0],[0,1,0],[0,0,1],[-1,1,0],[-1,0,1],[0,1,-1]])
    for tag,cov in covs.items():
        for i,a in enumerate(names[:3]):
            for j,b in enumerate(names[:3]):
                corr.append(dict(series=tag,first=a,second=b,covariance=cov[i,j],corr=cov[i,j]/np.sqrt(cov[i,i]*cov[j,j])))
        sd=np.sqrt(np.diag(transform@cov@transform.T))
        print('standard errors',tag,sd.round(4))
        for i,a in enumerate(names[:6]):errs.append(dict(series=tag,stat=a,estimate=obs[i],se=sd[i]))
    save('covariance',corr)
    save('errors',errs)
if __name__=='__main__':main_run()
