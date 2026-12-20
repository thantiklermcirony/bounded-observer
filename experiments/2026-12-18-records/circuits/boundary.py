"""Test the unseen first row using interior fits, then probe fixed contiguous alternatives."""
from forecast import np,get,fit,NAMES,write,p1
def main():
    scans=[];drops=[];chunk=[];wrap=[];all_tests={};boot=[]
    for nm,(x,y,qubits) in get().items():
        if nm not in NAMES:continue
        J,K,Q=x.shape;tr=np.arange(J//2);te=np.arange(J//2,J)
        g,bs,r,s,miss,co=fit(x,y,tr,te)
        assert not miss.any()
        h=(p1[x[te]]>.5).astype(int);a=x[te];b=y[te]
        rk=np.argsort(-abs(co[:,:,1]-co[:,:,0]).mean(1))
        for k in [0,1,2,3]:
            d=g[:,1:-1,rk[k:]].mean((1,2))
            drops.append(dict(collection=nm,dropped=k,removed=' '.join(str(qubits[q]) for q in rk[:k]),score=d.mean(),wins=sum(d>0),jobs=len(d)))
        d=g[:,1:-1].mean((1,2));boot.append((nm,d))
        for off in range(1,K):
            # Does the end of the list predict position zero better than other rows?
            u=co[np.arange(Q),a[:,0],h[:,off]]
            val=((r[:,0]-b[:,0])**2-(u-b[:,0])**2).mean(axis=1)*1e6
            scans.append(dict(collection=nm,source_row=off,candidate_gain=val.mean(),wins=sum(val>0)))
        for width in [5,10,20,25,40,50,100,200]:
            if K%width:continue
            start=np.arange(0,K,width)
            alt=co[np.arange(Q),a[:,start],h[:,start+width-1]]
            now=g[:,start].mean(2)
            other=1e6*((r[:,start]-b[:,start])**2-(alt-b[:,start])**2).mean(2)
            diff=(now-other).mean(1);diff[np.abs(diff)<1e-8]=0
            chunk.append(dict(collection=nm,width=width,neligible=len(te)*len(start),ring=now.mean(),chunk=other.mean(),ring_adv=diff.mean(),ring_wins=sum(diff>0),jobs=len(diff)))
        for reverse in (False,True):
            if reverse:tr,te=te,tr
            for tie in [False,True]:
                for l in [1,-1]:
                    g,bs,r,s,miss,co=fit(x,y,tr,te,l,tie=tie)
                    h=(p1[x[te]]>=.5 if tie else p1[x[te]]>.5).astype(int)
                    a=x[te];b=y[te]
                    focus,source=(0,np.arange(1,K)) if l==1 else (-1,np.arange(K-2,-1,-1))
                    # One shared candidate row per job for all qubits.
                    others=co[np.arange(Q),a[:,focus,None,:],h[:,source]]
                    gain=1e6*((r[:,focus,None,:]-b[:,focus,None,:])**2-(others-b[:,focus,None,:])**2).mean(axis=2)
                    assert np.allclose(gain[:,-1],g[:,focus].mean(1))
                    all_tests.setdefault((int(reverse),int(tie),l),{})[nm]=gain
    import pandas as pd
    for k,suite in all_tests.items():
        for group in [*NAMES,'IBM','All']:
            which=[group] if group in NAMES else (NAMES[:3] if group=='IBM' else NAMES)
            v=[suite[n] for n in which]
            obs=np.concatenate([a[:,-1] for a in v]);mean=obs.mean()
            rng=np.random.default_rng(1826);R=99999
            def sample(a):
                j,n=a.shape
                return a[np.arange(j),rng.integers(n,size=(R,j))].sum(1)
            scores=sum(sample(a) for a in v)/len(obs)
            ge=int(np.sum(scores>=mean-1e-10))
            wrap.append(dict(collection=group,reverse=k[0],tie_high=k[1],offset=k[2],jobs=len(obs),gain=mean,wins=sum(obs>0),random_mean=scores.mean(),null95=np.quantile(scores,.95),ge=ge,draws=R,p=(ge+1)/(R+1)))
    t=write(wrap,'wrap');print(t.query("tie_high==0 and (reverse==0 or collection=='IBM')").round(5).to_string(index=False))
    print(write(drops,'drop').round(5).to_string(index=False))
    print(write(chunk,'chunks').round(4).to_string(index=False))
    scan=write(scans,'first_slot')
    for n,s0 in scan.groupby('collection'):
        print(n,'last-row rank',int(s0.candidate_gain.rank(ascending=False,method='min').iloc[-1]),'of',len(s0))
    rng=np.random.default_rng(1826)
    def go(v):return rng.choice(v,(50000,len(v)),replace=True).sum(1)
    sample=sum(go(v) for _,v in boot)/sum(len(v) for _,v in boot)
    print('fixed-training stratified job bootstrap',np.quantile(sample,[.025,.975]))
if __name__=='__main__':main()
