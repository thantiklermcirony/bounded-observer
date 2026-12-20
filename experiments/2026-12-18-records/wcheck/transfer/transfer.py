"""Forecast the raw dimension witness in a new job given only its planned list.
Run python -B transfer.py [path/to/inputs]. Requires NumPy and pandas.
"""
import os
os.environ.update(OPENBLAS_NUM_THREADS="1",OMP_NUM_THREADS="1",MKL_NUM_THREADS="1")
import sys,json,zlib,base64
from pathlib import Path
import numpy as np
import pandas as pd
HERE=Path(__file__).resolve().parent
p=(1-2**-.5)/2
P=np.array([.25,.5,1,.75,p, .5,.25,.75,1,p, 1,.75,.25,.5,1-p, .75,1,.5,.25,1-p])
SHAPE=np.column_stack([np.ones(20),1-2*P])
DRAWS=99999

def data(root):
    for fn,names in [("runs_in_order",["Torino","Garnet"]),("blind_runs",[None,"Feb","Mar",None])]:
        m=json.loads((root/(fn+".json")).read_text())["machines"]
        for name,d in zip(names,m,strict=True):
            if not name:continue
            q=d["qubits"]
            def read(key,typ):
                buf=zlib.decompress(base64.b64decode(d[key]))
                return np.frombuffer(buf,dtype=typ).reshape(d["jobs"],d["circuits"],len(q)).astype(int)
            x=read("setting","u1");y=(10000-read("zeros","<u2"))*.0001
            assert d["runs_per_circuit"]==10000 and x.shape[1]%20==0
            assert len(np.unique(x.reshape(len(x),-1),axis=0))==len(x)
            assert np.all(np.sort(x,axis=1)==np.repeat(np.arange(20),x.shape[1]//20)[None,:,None])
            yield name,q,x,y

def witness(a):
    # group columns by each preparation and subtract the last column from the others.
    # The augmented row of ones then leaves this four-dimensional determinant.
    b=a.reshape(*a.shape[:-1],4,5)
    return 1e5*np.linalg.det(b[...,:4]-b[...,4:])

def forecast(x,y,train,test,bit,lag,apply_lag):
    Q=x.shape[2]
    # Sort repeated occurrences within each job by setting, per qubit.
    ix=x.transpose(0,2,1).argsort(kind="stable")
    def group(t):
        return np.take_along_axis(t.transpose(0,2,1),ix,axis=-1).reshape(len(x),Q,20,-1)
    f=1.*(P[x]>.5) if bit else P[x]
    z=group(np.roll(f,lag,axis=1))[train]
    u=group(y)[train]
    a=z-z.mean(-1,keepdims=True)
    b=u-u.mean(-1,keepdims=True)
    # Least squares for each qubit. Regress within-job residuals on two features.
    g=np.einsum("jqsr,sa->qsrja",a,SHAPE).reshape(Q,-1,2)
    r=b.transpose(1,2,3,0).reshape(Q,-1)
    coef=np.stack([np.linalg.lstsq(m,n,rcond=None)[0] for m,n in zip(g,r)])
    beta=coef@SHAPE.T
    base=u.mean((0,3))
    assert len(set(train)&set(test))==0
    at=group(np.roll(f,apply_lag,axis=1))
    contrast=at[test].mean(-1)-at[train].mean((0,3))
    a=base+beta*contrast
    neutral=base+beta*(f.mean()-at[train].mean((0,3)))
    assert np.all((a>0)&(a<1))
    return witness(a),np.broadcast_to(witness(base),a.shape[:2]),np.broadcast_to(witness(neutral),a.shape[:2]),np.broadcast_to(coef,(*a.shape[:2],2))

def run(root):
    details=[];summary=[];checks=[]
    for cname,q,x,y in data(root):
        mean=lambda s: ((x==s)*y).sum(1)/(x==s).sum(1)
        table=np.stack([mean(i) for i in range(20)],axis=-1)
        truth=witness(table)
        allj=np.arange(len(x));l,r=np.split(allj,2)
        rng=np.random.default_rng(849)
        perm=rng.permuted(np.tile(np.arange(len(r)),(DRAWS,1)),axis=1)
        methods=[("continuous",False,1,1),("bit",True,1,1),("bit_next",True,-1,-1),("next",False,-1,-1),("past_applied_to_next",False,1,-1)]
        methods.extend(("lag"+str(k),False,k,k) for k in [2,-2,3,-3])
        for design,groups in [("forward",[(l,r)]),("reverse",[(r,l)]),("loo",[(allj[allj!=j],[j]) for j in allj])]:
            for method,bit,lag,apply_lag in methods:
                tests=np.concatenate([t for tr,t in groups])
                pred,base,ref,coeff=[np.concatenate(k,axis=0) for k in zip(*[forecast(x,y,tr,t,bit,lag,apply_lag) for tr,t in groups])]
                true=truth[tests]
                # Main objective and paired differences between all members of a test fold.
                for k,number in enumerate(q):
                    Y=true[:,k];D=pred[:,k];A=base[:,k];N=ref[:,k]
                    mse0=np.mean((Y-A)**2);mse=np.mean((Y-D)**2)
                    mae0=np.mean(np.abs(Y-A));mae=np.mean(np.abs(Y-D))
                    centered_pred=D-D.mean()
                    if design!="loo":
                        assert np.ptp(A)<1e-9
                        r0=Y-Y.mean()
                        sd=np.linalg.norm(centered_pred)*np.linalg.norm(r0)
                        corr=(centered_pred@r0)/sd
                        null=r0[perm]@centered_pred/sd
                        exceed=int((null>=corr-1e-12).sum())
                        pval=(exceed+1)/(1+DRAWS)
                        pairgain=1.-np.sum((r0-centered_pred)**2)/np.sum(r0**2)
                        i,j=np.triu_indices(len(Y),1)
                        correct=int(((Y[i]-Y[j])*(D[i]-D[j])>0).sum())
                        pairs=int(len(i))
                        assert abs(pairgain-(1-((Y[i]-Y[j]-D[i]+D[j])**2).sum()/((Y[i]-Y[j])**2).sum()))<1e-9
                        checks.append((cname,design,method,number,corr,exceed,pval))
                    else:
                        corr=exceed=pval=pairgain=correct=pairs=np.nan
                    row=dict(collection=cname,qubit=number,split=design,model=method,n=len(Y),W_mean=Y.mean(),base_mean=A.mean(),forecast_mean=D.mean(),neutral_mean=N.mean(),fitted_shift=(D-N).mean(),residual_mean=(Y-(D-N)).mean(),
                             rmse0=np.sqrt(mse0),rmse=np.sqrt(mse),mse_gain=1-mse/mse0,mae0=mae0,mae=mae,mae_gain=1-mae/mae0,wins=int((np.abs(Y-D)<np.abs(Y-A)).sum()),
                             delta_mse_gain=pairgain,corr=corr,correct_pairs=correct,pairs=pairs,exceed=exceed,p_positive=pval)
                    summary.append(row)
                    for i,job in enumerate(tests):
                        details.append(dict(collection=cname,qubit=number,split=design,model=method,job=job,W=Y[i],base=A[i],forecast=D[i],neutral=N[i],fitted_shift=D[i]-N[i],intercept_slope=coeff[i,k,0],sign_slope=coeff[i,k,1]))
    score=pd.DataFrame(summary)
    detail=pd.DataFrame(details)
    # Bonferroni within forward continuous and across all displayed tests.
    score["p_41"]=np.where((score.split=="forward")&(score.model=="continuous"),(41*score.p_positive).clip(upper=1),np.nan)
    score["p_all"]=(len(checks)*score.p_positive).clip(upper=1)
    for f,d in [('scores',score),('jobs',detail)]:d.to_csv(HERE/(f+'.csv'),index=False,float_format="%.12g")
    print(score[(score.collection=='Mar')&(score.qubit==81)&((score.model.isin(['continuous','next','bit']))|(score.split=='forward'))].round(5).to_string(index=False))
    d=score[(score.split=='forward')&(score.model=='continuous')]
    print(d.sort_values('corr',ascending=False).head(9).round(5).to_string(index=False))
    print(d.groupby('collection').agg(mse=('mse_gain',lambda z:(z>0).sum()),mae=('mae_gain',lambda z:(z>0).sum()),pair=('delta_mse_gain',lambda z:(z>0).sum()),pos=('corr',lambda z:(z>0).sum()),count=('corr','size')))
if __name__=="__main__":
    run(Path(sys.argv[1]) if len(sys.argv)>1 else HERE.parent.parent/"circuits"/"inputs")
