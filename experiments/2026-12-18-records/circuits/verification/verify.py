"""Independent calculations from the two compressed input tables.
Run python verify.py path/to/circuits. Python, NumPy, pandas, SciPy.
"""
import os
os.environ['OPENBLAS_NUM_THREADS']='1';os.environ['MKL_NUM_THREADS']='1'
import sys,json,base64,zlib
from pathlib import Path
from collections import defaultdict
import numpy as np,pandas as pd
from scipy.linalg import lstsq
base=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent
a=(1-2**-.5)/2
p=np.array([.25,.5,1,.75,a,.5,.25,.75,1,a,1,.75,.25,.5,1-a,.75,1,.5,.25,1-a])
def load(name):
    return pd.read_csv(base/'results'/(name+'.csv'))
archive={}
for fn,names in [('runs_in_order',['Torino','Garnet']),('blind_runs',['Pittsburgh','Feb','Mar','Garnet0'])]:
    for name,m in zip(names,json.loads((base/'inputs'/(fn+'.json')).read_text())['machines']):
        def array(key,dtype):
            v=np.frombuffer(zlib.decompress(base64.b64decode(m[key])),dtype)
            return v.reshape(m['jobs'],m['circuits'],-1).astype(int)
        archive[name]=(array('setting','u1'),10000-array('zeros','<u2'),m['qubits'])
archive['Garnet13']=tuple(np.concatenate((archive['Garnet0'][i],archive['Garnet'][i])) for i in [0,1])+(archive['Garnet'][2],)
sets=['Torino','Feb','Mar','Garnet']
errors=defaultdict(list)
combined=defaultdict(dict)
envelope=load("envelope")
depth=load("depth")
F=952*2*192*(2*20*19+12)
def bounds(A,B,c,v):
    # Build coefficient matrices on the forty original stratum means.
    I=np.eye(40).reshape(20,2,40)
    contrasts=[];threshold=[]
    for a in A:
        for b in B:
            contrasts.extend([(I[b,0]-2*I[a,0])/3,(2*I[b,0]-I[a,0])/3])
            threshold.extend([0,1/3])
    sign=1 if sum(np.mean(v[k,1]-v[k,0]) for k in [A,B])>=0 else -1
    for k in (A,B):
        contrasts.append(sign*(I[k,1]-I[k,0]).mean(axis=0)/2)
        threshold.append(0)
    L=np.array(contrasts)
    val=L@v.ravel()-threshold
    ss=(L**2)@(1/np.maximum(1,c.ravel())/10000)
    return [max(0,min(val)),max(0,min(val-np.sqrt(np.log(F/.05)*ss/2))),min(1,F*np.exp(-2*max(0,min(val/np.sqrt(ss)))**2))]
def check(name,calc,reported):
    v=np.asarray(calc,dtype=float);w=np.asarray(reported,dtype=float)
    assert v.shape==w.shape and np.allclose(v,w,atol=1e-7,rtol=0,equal_nan=True),(name,v,w)
    errors[name].append(np.nanmax(np.abs(v-w)) if np.isfinite(v).any() else 0.)
def stats(x,n,ix,h):
    j,k,q=np.indices(x[:,ix].shape)
    sums=np.zeros((len(x),x.shape[2],20,2),dtype='i8')
    count=np.zeros_like(sums)
    code=(j,q,x[:,ix],h[:,ix])
    np.add.at(sums,code,n[:,ix])
    np.add.at(count,code,1)
    return sums,count
def grouped(sums,count):
    return sums/np.maximum(count,1)/10000
def brier(y,f):
    # Binary outcomes, averaged before pooling slots.
    return (y*(1-f)**2+(10000-y)*f**2)/10000
def gains(y,b,f):
    return 1e6*(brier(y,b)-brier(y,f))
results=load('job_scores');tables=load('reset_jobs')
shapes=load('shape');scans=load('first_slot');chunks=load('chunks');wrap=load('wrap');drop=load('drop')
for name,(x,n,qs) in archive.items():
    if name=='Garnet0':continue
    J,K,Q=x.shape
    left=np.arange((J+1)//2);right=np.arange((J+1)//2,J)
    q=np.arange(Q)
    interior=np.arange(1,K-1)
    series=results[results.collection==name]
    subs=tables[tables.collection==name]
    for (mode,tie,l),part in series.groupby(['mode','ties_high','offset']):
        ix=interior if mode=='inner' else np.arange(K)
        h=((p[x[:,(np.arange(K)-l)%K]]>.5) | ((p[x[:,(np.arange(K)-l)%K]]==.5)&bool(tie))).astype(int)
        s,c=stats(x,n,ix,h)
        for z in part.itertuples():
            j=z.index
            tr={'reverse':right,'half':left,'expanding':np.arange(j),'leave_one':np.delete(np.arange(J),j)}[z.design]
            t,u=s[tr].sum(0),c[tr].sum(0)
            b=grouped(t.sum(2),u.sum(2))
            f=np.where(u>0,grouped(t,u),b[:,:,None])
            r=b[q,x[j]];v=f[q,x[j],h[j]]
            g=gains(n[j],r,v)
            check('job_scores',[g[ix].mean(),g[0].mean(),g[-1].mean(),brier(n[j,ix],r[ix]).mean(),(u[q,x[j,ix],h[j,ix]]==0).sum()],[z.gain_micro,z.first_micro,z.last_micro,z.baseline,z.miss])
        if name not in sets or mode!='inner':continue
        # Independently calculate exact-label matched table arithmetic and distances.
        for z in subs[(subs.ties_high==tie)&(subs.offset==l)].itertuples():
            j=z.index;i=qs.index(z.qubit)
            v=grouped(s[j,i],c[j,i]); valid=(c[j,i]>0).all(1)
            vals=[];sizes=[]
            for prop in [.25,.5,1.]:
                use=valid&(p==prop)
                vals.extend(v[use].mean(0) if use.any() else [np.nan]*2)
                sizes.append(use.sum())
            L,L1,M,M1,R,R1=vals
            d=L1-L;e=R1-R
            if not sizes[0]*sizes[2]:floor=np.nan
            elif d*e<=0:floor=0.
            else:floor=max(0.,min(R/3-2*L/3,2*R/3-L/3-1/3,abs(d)/2,abs(e)/2))
            check('reset_jobs',vals+sizes+[d,M1-M,e,floor],[z.low_L,z.low_H,z.mid_L,z.mid_H,z.high_L,z.high_H,z.nlow,z.nmid,z.nhigh,z.d_low,z.d_mid,z.d_high,z.bound])
        for z in envelope[(envelope.collection==name)&(envelope.tie_high==tie)&(envelope.offset==l)].itertuples():
            j=z.index;i=qs.index(z.qubit)
            v=grouped(s[j,i],c[j,i]); valid=(c[j,i]>0).all(1)
            A=np.flatnonzero(valid&(p==.25));B=np.flatnonzero(valid&(p==1))
            calc=bounds(A,B,c[j,i],v)
            check('envelope',calc,[z.distance,z.lower95,z.upper_tail])
        for rev,(tr,te) in enumerate([(left,right),(right,left)]):
            t,u=s[tr].sum(0),c[tr].sum(0)
            b=grouped(t.sum(2),u.sum(2));f=np.where(u>0,grouped(t,u),b[:,:,None])
            focus=0 if l==1 else K-1
            z=wrap.query('collection==@name and offset==@l and reverse==@rev and tie_high==@tie').iloc[0]
            seq=np.arange(1,K) if l==1 else np.arange(K-2,-1,-1)
            alt=np.zeros((len(te),K-1))
            for i,j in enumerate(te):
                a=x[j,focus]
                alt[i]=gains(n[j,focus],b[q,a],f[q,a,h[j,(seq+l)%K]]).mean(1)
            combined[rev,tie,l][name]=alt
            rng=np.random.default_rng(1826)
            rs=rng.integers(K-1,size=(int(z.draws),len(te)))
            test=alt[np.arange(len(te)),rs].mean(1)
            check('wrap',[alt[:,-1].mean(),test.mean(),np.quantile(test,.95),(test>=alt[:,-1].mean()-1e-10).sum()],[z.gain,z.random_mean,z.null95,z['ge']])
            if rev or tie or l!=1:continue
            check('first_slot',alt.mean(0),scans[scans.collection==name].candidate_gain)
            a=x[te]
            rank=np.argsort(np.mean(abs(f[:,:,1]-f[:,:,0]),axis=1))[::-1]
            for d in drop[drop.collection==name].itertuples():
                allg=gains(n[te],b[q,a],f[q,a,h[te]])
                check('drop',allg[:,1:-1,rank[d.dropped:]].mean(),d.score)
            for d in chunks[chunks.collection==name].itertuples():
                ii=np.arange(0,K,d.width)
                cur=a[:,ii]
                ring=gains(n[te][:,ii],b[q,cur],f[q,cur,h[te][:,ii]])
                other=gains(n[te][:,ii],b[q,cur],f[q,cur,h[te][:,(ii+d.width)%K]])
                check('chunks',[ring.mean(),other.mean(),(ring-other).mean()],[d.ring,d.chunk,d.ring_adv])
    if name not in sets:continue
    # Direct fits of per-setting regressions for the neighbour-distance test.
    slopes=np.zeros((Q,20));mz=slopes.copy();ma=slopes.copy()
    for i in range(Q):
        for k in range(20):
            a=x[left,1:-1,i]==k
            xx=p[x[left,:-2,i][a]];yy=n[left,1:-1,i][a]/10000
            ma[i,k]=xx.mean();mz[i,k]=yy.mean()
            slopes[i,k]=np.polyfit(xx,yy,1)[0]
    for z in depth[depth.collection==name].itertuples():
        d=z.distance
        pos=np.arange(d,K-d,2*d+1)
        xx=x[right][:,pos]; yy=n[right][:,pos]/10000
        r=yy-mz[q,xx]
        if d>1:r-=slopes[q,xx]*(p[x[right][:,pos-1]]-ma[q,xx])
        trial=slopes[q,xx]*(p[x[right][:,pos-d]]-p[x[right][:,pos+d]])*r*1e6
        rng=np.random.default_rng(1826)
        count=0
        scores=trial.mean(axis=2).ravel()
        for bb in range(0,z.draws,1024):
            m=min(1024,z.draws-bb)
            bits=rng.integers(2,size=(m,len(scores)),dtype='i1')
            # Reference minus resampled score is twice the sum of reversed contributions.
            count+=np.count_nonzero((1-bits)@scores<=5.e-11)
        check('depth:random',count,z.ge)
        check('depth:observed',[trial.mean(),trial.shape[0]*trial.shape[1],(trial.mean((1,2))>0).sum(),(z.ge+1)/(z.draws+1)],[z.mean,z.groups,z.wins,z.p])
    # Direct uncentred least squares with twenty unpenalized dummy intercepts.
    ii=np.arange(3,K-3)
    target=n[:,ii,:]/10000
    models=shapes[shapes.collection==name]
    out=defaultdict(lambda: np.zeros(len(right)))
    for i in range(Q):
        cur=x[:,ii,i]
        A=np.eye(20)[cur]
        y=target[:,:,i]
        def solve(F):
            T=np.vstack(F[left]);v=y[left].ravel()
            coef,_,rank,_=lstsq(T,v,lapack_driver='gelsy',check_finite=False)
            assert rank==len(coef)
            return np.clip(F[right]@coef,0,1)
        prior=solve(A)
        for (form,lag),part in models.groupby(['form','lag']):
            features=[A]
            for shift in map(int,str(lag).split('_')):
                hist=p[x[:,ii-shift,i]][:,:,None]
                if form in ['bit','free']:features.append(A*((hist>.5) if form=='bit' else hist))
                if form in ['two','one']:features.append(hist)
                if form in ['two','flip']:features.append(hist*(1-2*p[cur])[:,:,None])
            after=solve(np.concatenate(features,axis=2))
            out[form,lag]+=((prior-y[right])**2-(after-y[right])**2).mean(axis=1)*1e6/Q
    for (form,lag),part in models.groupby(['form','lag']):
        check('shape',out[form,lag],part.gain)
    print('verified',name,flush=True)
for (rev,tie,l),v in combined.items():
    for name,which in [('IBM',sets[:3]),('All',sets)]:
        z=wrap.query('collection==@name and offset==@l and reverse==@rev and tie_high==@tie').iloc[0]
        rng=np.random.default_rng(1826)
        partial=[];obs=[]
        for label in which:
            a=v[label]
            sample=rng.integers(a.shape[1],size=(int(z.draws),len(a)))
            partial.append(a[np.arange(len(a)),sample].sum(1))
            obs.extend(a[:,-1])
        test=sum(partial)/len(obs)
        check('combined wrap',[np.mean(obs),test.mean(),np.quantile(test,.95),(test>=np.mean(obs)-1e-10).sum()],[z.gain,z.random_mean,z.null95,z['ge']])
for k,v in errors.items():print(k,len(v),'max discrepancy',max(v))
