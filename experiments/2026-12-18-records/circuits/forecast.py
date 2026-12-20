"""Fit only current setting, or also one bit of the scheduled neighbour. Inputs are public count summaries."""
from pathlib import Path
import json,base64,zlib,hashlib
import numpy as np
import pandas as pd
HERE=Path(__file__).resolve().parent
OUT=HERE/'results'; OUT.mkdir(exist_ok=True)
beta=np.array([1,-1,3,-3,0])*np.pi/4
b,f=np.meshgrid(beta,-beta[:4])
p1=np.round(((1-np.cos(f)*np.cos(b)+np.sin(f)*np.sin(b)*np.cos(b-f))/2).ravel(),12)
assert list(np.where(p1==.5)[0])==[1,5,13,17]
def get():
    archive={}
    for fn,sha,names in [('runs_in_order','c71aabaaac11696f34246f1ebc45b131ee0e52fc',['Torino','Garnet']),('blind_runs','a31125149e91f8f02ed2933783c1b64cfef18434',['Pittsburgh','Feb','Mar','Garnet0'])]:
        raw=(HERE/'inputs'/(fn+'.json')).read_bytes()
        assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\x00'+raw).hexdigest()==sha
        for name,m in zip(names,json.loads(raw)['machines'],strict=True):
            J,K,Q=m['jobs'],m['circuits'],len(m['qubits'])
            def arr(k,t):return np.frombuffer(zlib.decompress(base64.b64decode(m[k])),t).reshape(J,K,Q).astype(int)
            x=arr('setting','u1')
            y=1-arr('zeros','<u2')/m['runs_per_circuit']
            assert m['runs_per_circuit']==10000 and x.min()==0 and x.max()==19 and 0<=y.min()<=y.max()<=1
            assert np.all(np.sort(x,axis=1)==np.repeat(np.arange(20),K//20)[None,:,None])
            assert len(np.unique(x.reshape(J,-1),axis=0))==(1 if name=='Pittsburgh' else J)
            archive[name]=x,y,m['qubits']
    assert archive['Garnet'][2]==archive['Garnet0'][2]
    archive['Garnet13']=tuple(np.concatenate([archive['Garnet0'][i],archive['Garnet'][i]]) for i in range(2))+(archive['Garnet'][2],)
    return archive
def meanfit(code,y,n):
    cnt=np.bincount(code.ravel(),minlength=n)
    return np.bincount(code.ravel(),y.ravel(),minlength=n)/np.maximum(1,cnt),cnt
def fit(x,y,tr,te,offset=1,mode='inner',tie=False):
    J,K,Q=x.shape
    ix=np.arange(K)
    if mode=='inner':ix=ix[1:-1]
    if mode=='valid':ix=ix[abs(offset):-abs(offset)]
    a=x+20*np.arange(Q)
    h=(p1[x]>=.5 if tie else p1[x]>.5).astype(int)
    u=2*a+np.roll(h,offset,axis=1)
    base,n=meanfit(a[tr][:,ix],y[tr][:,ix],Q*20)
    assert n.min()>0
    new,m=meanfit(u[tr][:,ix],y[tr][:,ix],Q*40)
    new[m==0]=np.repeat(base,2)[m==0]
    t=y[te]; r=base[a[te]];s=new[u[te]]
    brier=t*(1-t)+(r-t)**2
    gains=((t-r)**2-(t-s)**2)*1e6
    return gains,brier,r,s,(m[u[te]]==0),new.reshape(Q,20,2)
def write(rows,name):
    d=pd.DataFrame(rows)
    d.to_csv(OUT/(name+'.csv'),index=False,float_format='%.12g')
    return d
NAMES=['Torino','Feb','Mar','Garnet']
def main():
    out=[]; offsets=[]; examples=[];byq=[];bonus=[]
    for name,(x,y,qs) in get().items():
        J,K,Q=x.shape
        if name=='Garnet0':continue
        ind=np.arange(J);left,right=ind[:(J+1)//2],ind[(J+1)//2:]
        for design,training in [('half',[(left,right)]),('reverse',[(right,left)]),('leave_one',[(ind[ind!=i],[i]) for i in ind]),('expanding',[(ind[:i],[i]) for i in right])]:
            for tr,te in training:
                for mode,tie in ([('inner',False),('inner',True),('cyclic',False),('cyclic',True)] if design=='half' else [('inner',False)]):
                    for l in (1,-1):
                        g,bs,r,s,miss,co=fit(x,y,tr,te,l,mode,tie)
                        for f0,j in enumerate(te):
                            ixs=slice(1,-1) if mode=='inner' else slice(None)
                            u=g[f0,ixs];base=bs[f0,ixs].mean()
                            out.append(dict(collection=name,design=design,mode=mode,ties_high=int(tie),offset=l,index=j,ntrain=len(tr),baseline=base,gain_micro=u.mean(),first_micro=g[f0,0].mean(),last_micro=g[f0,-1].mean(),miss=miss[f0,ixs].sum(),rows=u.size))
                        if (design,mode,tie,l)==('half','inner',False,1):
                            for q in range(Q):
                                byq.append(dict(collection=name,qubit=qs[q],gain_micro=g[:,1:-1,q].mean(),train_mean_abs_prob_delta=np.abs(np.diff(co[q],axis=1)).mean(),train_max_abs_prob_delta=np.abs(np.diff(co[q],axis=1)).max()))
                            j=te[0];A,B=np.rint(y[j,:2,0]*10000).astype(int)
                            lo,hi=max(0,A+B-10000),min(A,B)
                            risk=lambda t:t/A-(B-t)/(10000-A)
                            examples.append(dict(collection=name,index=j,qubit=qs[0],first=A,second=B,lo=lo,hi=hi,lowRD=risk(lo),highRD=risk(hi),near_null=round(A*B/10000),near_nullRD=risk(round(A*B/10000))))
        if name=='Garnet':
            x13,y13,_=get()['Garnet13']
            for l in (1,-1):
                g=fit(x13,y13,np.arange(1,13),[0],l)[0]
                bonus.append(dict(collection='Garnet0',train='other_12',offset=l,gain_micro=g[:,1:-1].mean()))
        for l in range(-20,21):
            if l==0: continue
            g=fit(x,y,left,right,l,'valid')[0][:,abs(l):-abs(l)]
            offsets.append(dict(collection=name,offset=l,gain_micro=g.mean(),wins=(g.mean((1,2))>0).sum(),jobs=len(g)))
    d=write(out,'job_scores')
    z=d.groupby(['design','mode','ties_high','offset','collection'],sort=False).agg(jobs=('gain_micro','size'),wins=('gain_micro',lambda v:(v>0).sum()),gain=('gain_micro','mean'),baseline=('baseline','mean'),first=('first_micro','mean'),last=('last_micro','mean'),firstwins=('first_micro',lambda v:(v>0).sum()),lastwins=('last_micro',lambda v:(v>0).sum()),miss=('miss','sum')).reset_index()
    z['rel_pct']=.0001*z.gain/z.baseline
    z.to_csv(OUT/'summary.csv',index=False,float_format='%.12g')
    print(z.query("design=='half' and mode=='inner' and ties_high==0").round(6).to_string(index=False))
    a=d[d.collection.isin(NAMES)].groupby(['design','mode','ties_high','offset'],sort=False).agg(n=('gain_micro','size'),wins=('gain_micro',lambda v:(v>0).sum()),gain=('gain_micro','mean'),baseline=('baseline','mean'),first=('first_micro','mean'),last=('last_micro','mean'),firstwins=('first_micro',lambda v:(v>0).sum()),lastwins=('last_micro',lambda v:(v>0).sum()),miss=('miss','sum')).reset_index()
    print(a.round(6).to_string(index=False))
    print(write(examples,'joint_bounds').round(5).to_string(index=False))
    print(write(bonus,'additional_job').round(6))
    print(write(byq,'qubits').groupby('collection').gain_micro.agg(['min','max',lambda v:(v>0).sum()]))
    print(write(offsets,'offsets').query('abs(offset)<=4').pivot(index='offset',columns='collection',values='gain_micro').round(4))
if __name__=='__main__':main()
