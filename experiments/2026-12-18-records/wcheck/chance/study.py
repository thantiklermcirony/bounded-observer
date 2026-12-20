"""Witness variation due to list imbalance. Offline, deterministic. See README.md."""
import numpy as np
import base64,csv,json,sys,zlib
from pathlib import Path
here=Path(__file__).resolve().parent
F=Path(sys.argv[1]) if len(sys.argv)>1 else here.parent.parent/'circuits'/'inputs'/'blind_runs.json'
DRAWS=49999
SEED=810322
m=next(m for m in json.loads(F.read_text())['machines'] if m['set']=='Brisbane, March')
def load(k,t):
    b=np.frombuffer(zlib.decompress(base64.b64decode(m[k])),t)
    return b.reshape(m['jobs'],m['circuits'],len(m['qubits']))[:,:,m['qubits'].index(81)]
x=load('setting','u1').astype(int)
y=1-load('zeros','<u2')/m['runs_per_circuit']
assert m['runs_per_circuit']==10000
n,k=x.shape
base=np.arange(20).repeat(10)
assert (n,k)==(22,200) and np.all(np.sort(x)==base)
p=np.array([.25,.5,1,.75,(1-2**(-.5))/2])
ideal=np.r_[p,p[[1,0,3,2,4]],p[[2,3,0,1]],1-p[4],p[[3,2,1,0]],1-p[4]]
assert np.array_equal(np.where(ideal>.5)[0],[2,3,7,8,10,11,14,15,16,19])
def w(p):
    # Subtract last reference column from first four and expand along the row of ones.
    a=p.reshape(*p.shape[:-1],4,5)
    return np.linalg.det(a[...,:4]-a[...,4:])*1.e5
def table(a,b):
    i=a+20*np.arange(len(a))[:,None]
    return np.bincount(i.ravel(),weights=b.ravel()).reshape(len(a),20)/10
out=table(x,y)
ym=y-np.take_along_axis(out,x,axis=1)
def empirical(offset):
    h=(ideal[np.roll(x,offset,axis=1)]>.5).astype(float)
    t=table(x,h).mean(0)
    z=table(x,h*y).mean(0)
    assert np.all((t>0)&(t<1))
    return w(.5*(z/t+(out.mean(0)-z)/(1-t)))
def fit(train,h,shared=False):
    H=h[np.roll(x,1,axis=1)]
    f=table(x,H)
    hm=H-np.take_along_axis(f,x,axis=1)
    a=table(x,hm*ym)[train].sum(0)
    b=table(x,hm**2)[train].sum(0)
    beta=a.sum()/b.sum() if shared else a/b
    center=out[train].mean(0)-beta*(f[train].mean(0)-h.mean())
    return center,beta
def write(name,rows):
    with (here/(name+'.csv')).open('w',newline='') as s:
        d=csv.DictWriter(s,fieldnames=rows[0].keys(),lineterminator="\n")
        d.writeheader();d.writerows(rows)
def r(a,b):
    a=a-a.mean(-1,keepdims=True)
    b=b-b.mean(-1,keepdims=True)
    return (a*b).sum(-1)/np.sqrt((a*a).sum(-1)*(b*b).sum(-1))
def ext(a,b):
    return (1+np.count_nonzero(a>=b-1e-10))/(1+len(a))
def main():
    raw=w(out.mean(0));adjusted=empirical(1);lead=empirical(-1)
    print('raw, previous, next, absolute change',raw,adjusted,lead,abs(raw-adjusted))
    assert np.allclose([raw,adjusted,lead],[-18.188683775,-5.06885249,-17.943343656])
    row=[];detail=[];chance=[]
    ids=np.arange(22);first=ids[:11];second=ids[11:]
    partitions=[('first_to_last',first,second),('last_to_first',second,first),('pooled',ids,ids)]
    for form,h in [('bit',(ideal>.5)*1.),('shared',(ideal>.5)*1.),('linear',ideal),('ties_high',(ideal>=.5)*1.)]:
        params=[fit(tr,h,form=='shared') for _,tr,te in partitions]
        draw=np.random.default_rng(SEED)
        shifts=np.empty((3,DRAWS))
        rc=np.empty((2,DRAWS))
        for st in range(0,DRAWS,500):
            num=min(DRAWS-st,500)
            a=draw.permuted(np.broadcast_to(base,(num*n,k)),axis=1)
            frac=table(a,h[np.roll(a,1,axis=1)]).reshape(num,n,20)
            for i,((tag,tr,te),(intercept,beta)) in enumerate(zip(partitions,params)):
                exp=intercept+beta*(frac[:,te]-h.mean())
                shifts[i,st:st+num]=w(exp.mean(1))-w(intercept)
                if i<2:rc[i,st:st+num]=r(w(exp),w(out[te]))
        for i,((tag,tr,te),(intercept,beta)) in enumerate(zip(partitions,params)):
            # At fixed context average, the signed shift from the actual allocation.
            def predict(offset):
                frac=table(x,h[np.roll(x,offset,axis=1)])[te]
                return intercept+beta*(frac-h.mean())
            pred=predict(1);future=predict(-1)
            sim=shifts[i]
            change=w(pred.mean(0))-w(intercept)
            q=np.quantile(sim,[.025,.5,.975])
            sd=sim.std(ddof=1)
            # Control: every random permutation is without replacement. Expected score
            # conditional on a specific current setting s is (K*mean(h)-h_s)/(K-1).
            null_pi=(k*h.mean()-h)/(k-1)
            bias=w(intercept+beta*(null_pi-h.mean()))-w(intercept)
            chance.append(dict(form=form,partition=tag,ntest=len(te),W_center=w(intercept),pred_shift=change,
                expected_table_shift=bias,sim_mu=sim.mean(),sim_sd=sd,p025=q[0],p50=q[1],p975=q[2],
                freq_abs_actual_or_larger=ext(abs(sim),abs(change)),freq_abs_empirical_or_larger=ext(abs(sim),abs(raw-adjusted))))
            print(form,tag,'schedule',round(change,3),q.round(3),'at least',round(chance[-1]['freq_abs_actual_or_larger'],4),'or larger than empirical',round(chance[-1]['freq_abs_empirical_or_larger'],4))
            if i==2:continue
            true=w(out[te]);predicted=w(pred);next_w=w(future)
            rmse=lambda obs:np.sqrt(((true-obs)**2).mean())
            observed=r(true,predicted)
            # Conditional on the fixed training model and held-out schedules, permute
            # which test job got which list. Assumes exchangeability across test jobs.
            rng=np.random.default_rng(SEED+1)
            rr=r(true,rng.permuted(np.broadcast_to(predicted,(DRAWS,len(true))),axis=1))
            row.append(dict(form=form,partition=tag,njobs=len(te),r_previous=observed,r_future=r(true,next_w),
                 p_pair_two=ext(abs(rr),abs(observed)),p_schedule_two=ext(abs(rc[i]),abs(observed)),
                 rmse_center=rmse(w(intercept)),rmse_train_mean=rmse(w(out[tr].mean(0))),rmse_previous=rmse(predicted),rmse_future=rmse(next_w),
                 wins_center=int((abs(true-predicted)<abs(true-w(intercept))).sum()),
                 min_r_leave_one=min(r(np.delete(true,j),np.delete(predicted,j)) for j in range(len(te)))))
            print(tag,{key:round(val,6) for key,val in list(row[-1].items())[3:]})
            for j in range(len(te)):
                detail.append(dict(form=form,partition=tag,job=int(te[j]),obs=true[j],predict=predicted[j],future=next_w[j],baseline=w(intercept)))
    write('test',row);write('per_job',detail);write('random_lists',chance)
if __name__=='__main__':main()
