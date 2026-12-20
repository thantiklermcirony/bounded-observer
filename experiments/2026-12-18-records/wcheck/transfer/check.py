"""Secondary checks of held-out W forecasts. No imports from transfer.py."""
import os
os.environ.update(OPENBLAS_NUM_THREADS="1",OMP_NUM_THREADS="1",MKL_NUM_THREADS="1")
import sys,json,zlib,base64,itertools,math
from pathlib import Path
import numpy as np
import pandas as pd
HERE=Path(__file__).resolve().parent
def read(root):
    for fn,names in [("runs_in_order",["Torino","Garnet"]),("blind_runs",[None,"Feb","Mar",None])]:
        for n,m in zip(names,json.loads((root/(fn+".json")).read_text())["machines"],strict=True):
            if not n:continue
            def arr(k,t):
                return np.frombuffer(zlib.decompress(base64.b64decode(m[k])),t).reshape(m['jobs'],m['circuits'],-1)
            x=arr('setting','u1').astype(int);y=1-arr('zeros','<u2')/10000
            for i,q in enumerate(m['qubits']):yield n,q,x[:,:,i],y[:,:,i]
b=np.arange(5);u=np.array([1,-1,3,-3,0])*np.pi/4
beta,phi=np.meshgrid(u,-u[:4])
ideal=((1-np.cos(beta)*np.cos(phi)+np.sin(phi)*np.sin(beta)*np.cos(beta-phi))/2).ravel().round(12)
def W(a):
    return np.linalg.det(np.column_stack((a.reshape(4,5).T,np.ones(5))))*1.e5
def exact(x,y):
    # Exhaustive tail in n! assignments, split into all combinations for one half,
    # with all permutations inside the halves, counting sums by binary search.
    n=len(x);k=n//2
    assert n==11
    xp=(x-x.mean())/np.linalg.norm(x-x.mean())
    yp=(y-y.mean())/np.linalg.norm(y-y.mean())
    i=np.array(list(itertools.permutations(range(k))))
    j=np.array(list(itertools.permutations(range(n-k))))
    all_=np.arange(n)
    cutoff=xp@yp-1e-11
    count=0
    for a in itertools.combinations(range(n),k):
        A=np.asarray(a)
        B=np.delete(all_,A)
        L=yp[A[i]]@xp[:k];R=np.sort(yp[B[j]]@xp[k:])
        count+=int(np.sum(len(R)-np.searchsorted(R,cutoff-L,side='left')))
    return count,math.factorial(n),count/math.factorial(n)
def predict(x,y,tr,te,kind,side,wrap=True,both=True):
    # Direct raw OLS after subtracting each qubit/job/setting mean, exact grouping.
    p=ideal[x]
    z=np.roll(p if kind=="continuous" else (p>.5).astype(float),side,axis=1)
    def pool(a,sel,c=x):
        return np.array([np.mean(a[sel][c[sel]==s]) for s in range(20)])
    use=slice(None) if wrap else (slice(1,None) if side==1 else slice(None,-1))
    A=[];B=[]
    for t in tr:
        for s in range(20):
            keep=x[t,use]==s
            f=z[t,use][keep]; v=y[t,use][keep]
            A.extend([(di,di*(1-2*ideal[s])) for di in f-f.mean()])
            B.extend(v-v.mean())
    A=np.asarray(A);B=np.asarray(B)
    a,b=np.linalg.solve(A.T@A,A.T@B) if both else ((A[:,0]@B)/(A[:,0]@A[:,0]),0)
    slope=a+b*(1-2*ideal)
    m=pool(y[:,use],tr,x[:,use])
    h=pool(z[:,use],tr,x[:,use])
    predictions=[]
    for t in te:
        r=pool(z[:,use],[t],x[:,use])
        predictions.append(W(m+slope*(r-h)))
    truth=np.array([W(pool(y[:,use],[t],x[:,use])) for t in te])
    return truth,W(m),np.array(predictions)
def checks(root):
    saved=pd.read_csv(HERE/'jobs.csv')
    observed=[];maxerr=0.
    for n,q,x,y in read(root):
        front,back=np.split(np.arange(len(x)),2)
        for split,tr,te in [('forward',front,back),('reverse',back,front)]:
            methods=[('continuous','continuous',1,True,True)]
            if (n,q)==('Mar',81):
                methods += [('bit','bit',1,True,True),('next','continuous',-1,True,True),('no_wrap','continuous',1,False,True),('one_slope','continuous',1,True,False)]
            for label,kind,side,wrap,both in methods:
                Y,A,D=predict(x,y,tr,te,kind,side,wrap,both)
                if wrap and both:
                    d=saved[(saved.collection==n)&(saved.qubit==q)&(saved.split==split)&(saved.model==label)].sort_values('job')
                    assert np.array_equal(d.job.to_numpy(),te)
                    for t,w in [(Y,d.W),(A,d.base),(D,d.forecast)]:
                        maxerr=max(maxerr,np.abs(t-w.to_numpy()).max())
                err=D-Y
                nr=np.mean((A-Y)**2)
                drop=[np.corrcoef(np.delete(Y,j),np.delete(D,j))[1,0] for j in range(len(Y))]
                ec,nt,p=exact(D,Y) if (n,q)==('Mar',81) else (None,None,None)
                observed.append(dict(collection=n,qubit=q,split=split,model=label,correct_signs=sum(np.sign(D)==np.sign(Y)),n=len(Y),mae_zero=np.mean(np.abs(Y)),mae_const=np.mean(abs(Y-A)),mae=np.mean(abs(err)),rmse=np.sqrt(np.mean(err**2)),corr=np.corrcoef(Y,D)[0,1],min_drop_r=min(drop),max_drop_r=max(drop),exact_ge=ec,assignments=nt,p_exact=p))
    assert maxerr<1e-7
    print('Max output difference',maxerr)
    sc=pd.DataFrame(observed)
    print(sc.query("collection=='Mar' and qubit==81").round(7).to_string(index=False))
    sc.to_csv(HERE/'checks.csv',index=False,float_format='%.12g')
def pooled():
    scores=pd.read_csv(HERE/'jobs.csv')
    # Simultaneously permute all measured qubits within each job for the global comparisons.
    outputs=[]
    for split in ['forward','reverse']:
        for model in ['continuous','bit','next','past_applied_to_next']:
            nsim=99999
            rng=np.random.default_rng(1863)
            stat=[];nuls=[];mae=[];mse=[]
            for name,d in scores[(scores.model==model)&(scores.split==split)].groupby('collection'):
                def table(z):return d.pivot(index='job',columns='qubit',values=z).to_numpy()
                a=table('W');b=table('forecast');c=table('base')
                mae0=np.mean(abs(a-c),0);mae1=np.mean(abs(a-b),0)
                mse0=np.mean((a-c)**2,0);mse1=np.mean((a-b)**2,0)
                mae.append(1-mae1/mae0);mse.append(1-mse1/mse0)
                z=lambda m:(m-m.mean(0))/np.linalg.norm(m-m.mean(0),axis=0)
                m=z(a)@z(b).T
                n,q=a.shape
                ix=np.arange(n)
                repeat=rng.permuted(np.tile(ix,(nsim,1)),axis=1)
                ref=m[repeat,ix].sum(1)
                st=np.trace(m)
                stat.append(st);nuls.append(ref)
                outputs.append(dict(split=split,model=model,collection=name,n=q,mae_wins=(mae[-1]>0).sum(),mse_wins=(mse[-1]>0).sum(),mean_corr=st/q,p_positive=(1+sum(ref>=st-1.e-11))/(1+nsim)))
            outputs.append(dict(split=split,model=model,collection='All',n=41,mae_wins=(np.concatenate(mae)>0).sum(),mse_wins=(np.concatenate(mse)>0).sum(),mean_corr=sum(stat)/41,p_positive=(1+sum(sum(nuls)>=sum(stat)-1.e-11))/(1+nsim)))
    out=pd.DataFrame(outputs);out.to_csv(HERE/'pooled.csv',index=False,float_format='%.12g')
    print(out[out.collection=='All'].to_string(index=False))
if __name__=="__main__":
    checks(Path(sys.argv[1]) if len(sys.argv)>1 else HERE.parent.parent/'circuits'/'inputs')
    pooled()
