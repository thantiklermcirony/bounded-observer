"""Exploratory full-list reversal control. After inspection of the initial transfer analysis."""
from transfer import HERE,data,forecast,witness,np,pd,Path,sys

def signs(n):
    v=(np.arange(2**n,dtype=np.uint32)[:,None]>>np.arange(n,dtype=np.uint32))%2
    return 1.-2.*v
def main(root):
    records=[];detail=[]
    for split in ('forward','reverse'):
        effects=[]
        for name,q,x,y in data(root):
            tr,te=np.split(np.arange(len(x)),2)
            if split=='reverse':tr,te=te,tr
            pred,base,_,_=forecast(x,y,tr,te,False,1,1)
            # Reverse each test cycle about the same anchor at the first position.
            # Keep every training row and every coefficient, including centring, fixed.
            rx=x.copy()
            rx[te,1:]=x[te,:0:-1]
            post=forecast(rx,y,tr,te,False,1,1)[0]
            tab=np.stack([((x==s)*y).sum(1)/(x==s).sum(1) for s in range(20)],axis=-1)
            Y=witness(tab[te])
            cost=(Y-post)**2-(Y-pred)**2
            group=np.mean(cost/np.mean((Y-base)**2,axis=0),axis=1)
            effects.append(group*len(q)/len(te))
            S=signs(len(te))
            def enter(label,v):
                obs=v.sum()
                ge=int(np.count_nonzero(S@v>=obs-1.e-9))
                records.append(dict(collection=name,split=split,qubit=label,n=len(v),prefer_forward=sum(v>0),mean_gain=v.mean(),ge=ge,draws=len(S),p=ge/len(S)))
            enter('aggregated',group)
            for k,b in enumerate(q):
                enter(b,cost[:,k])
                for j,t in enumerate(te):
                    detail.append(dict(collection=name,split=split,qubit=b,job=t,W=Y[j,k],forecast=pred[j,k],flipped=post[j,k],base=base[j,k]))
        v=np.concatenate(effects);rng=np.random.default_rng(88135)
        sim=(2*rng.integers(2,size=(99999,len(v)),dtype=np.int8)-1)@v
        ge=int(np.count_nonzero(sim>=v.sum()-1.e-9))
        records.append(dict(collection="All",split=split,qubit='aggregated',n=len(v),prefer_forward=sum(v>0),mean_gain=v.sum()/41.,ge=ge,draws=len(sim),p=(1+ge)/(1+len(sim))))
    df=pd.DataFrame(records)
    df.to_csv(HERE/'orientation.csv',index=False,float_format='%.12g')
    dd=pd.DataFrame(detail)
    dd.to_csv(HERE/'orientation_jobs.csv',index=False,float_format='%.12g')
    print(df[(df.qubit=='aggregated')|(df.qubit==81)].to_string(index=False))
if __name__=='__main__':
    main(Path(sys.argv[1]) if len(sys.argv)>1 else HERE.parent.parent/'circuits'/'inputs')
