"""Exploratory follow-up. Run from the folder containing baseline.py.
python -B placement.py path_to_existing_verified_EEGMMIDB_cache
"""
import sys
from pathlib import Path
import numpy as np
import baseline as core
from signals import _eeg

def main(cache):
    files=core.verify_cache(cache)
    old=core.LABELS
    labels=(*old,"AF7","AF8")
    from collections import Counter
    failures=Counter()
    full=[]
    logs=[]
    usable=[]
    try:
        core.LABELS=labels
        for i in range(1,110):
            run=[]
            for j in [1,2]:
                x,rails,_=core.decode(files[i,j])
                w=x[:,640:9600].reshape(5,14,640)
                power=np.array([[core.alpha_uv2(epoch,160) for epoch in ch] for ch in w])
                core.check_spectrum(w,power)
                assert (power>0).all()
                def eligible(c,epoch):
                    block=[(k/160,v,True) for k,v in enumerate(epoch)]
                    reasons=_eeg(block,0,160)[1]
                    failures.update((labels[c],j,r) for r in reasons)
                    return not reasons
                good=np.array([[eligible(c,epoch) for epoch in ch] for c,ch in enumerate(w)])
                first=[not _eeg([(k/160,v,True) for k,v in enumerate(epoch)],0,160)[1] for epoch in x[:,:640]]
                full.append(good.sum(axis=1)+np.array(first))
                usable.append(good)
                run.append(np.log(power))
            logs.append(run)
    finally:
        core.LABELS=old
    X=np.array(logs)
    mask=np.array(usable).reshape(109,2,5,14)
    print('Exploratory. Signals at five named electrodes, same recordings and filters.')
    print('Channel        n+  n-     median ratio   usable open   usable closed  /1526')
    for col,name in enumerate(labels):
        med=np.median(X[:,:,col,:],axis=-1)
        d=med[:,1]-med[:,0]
        print('%-12s  %3d %3d    %12.5f     %4d          %4d'%(name,(d>0).sum(),(d<0).sum(),np.exp(np.median(d)),mask[:,0,col].sum(),mask[:,1,col].sum()))
    metrics=[]
    for name,region in [('Posterior',slice(0,3)),('Frontal',slice(3,5))]:
        a=np.median(X[:,:,region].mean(axis=2),axis=-1)
        d=a[:,1]-a[:,0]
        metrics.append(d)
        print(name,'positive',sum(d>0),'median closed/open',format(np.exp(np.median(d)),'.6f'))
    print('Higher paired ratio posterior',sum(metrics[0]>metrics[1]),'of',len(metrics[0]))
    print('Common usable epochs in all channels and both conditions',mask.all(axis=(1,2)).sum(),'of 1526')
    passed=(np.array(full).reshape(109,2,5)>=12)
    print('60 s runs meeting count requirement of at least 12/15, before checking scale')
    for c,name in enumerate(labels):
        print(name,int(passed[:,0,c].sum()),'open',int(passed[:,1,c].sum()),'closed, of 109')
    for (name,j,r),count in sorted(failures.items()):
        print(name,'open' if j==1 else 'closed',r,count)
    print('The means and medians use every epoch. Eligibility reports are separate.')
    print('No TP9/TP10 data. No device, mental-state or clinical validation.')
if __name__=='__main__':main(Path(sys.argv[1]))