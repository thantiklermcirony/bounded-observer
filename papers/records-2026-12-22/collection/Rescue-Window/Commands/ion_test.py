"""USAGE: python -B ion_test.py [ion-data folder]. No hardware jobs."""
from pathlib import Path
from itertools import product
from statistics import NormalDist
from math import sqrt,log
from collections import defaultdict,Counter
import re,sys,hashlib
def unpack(w):
    if w=='{}':return ''
    w=re.sub(r'\((G[xyi](?:G[xyi])*)\)\^(\d+)',lambda m:m[1]*int(m[2]),w)
    assert re.fullmatch(r'(G[xyi])+',w),w[:70]
    return w[1::2]
def model():
    predictions = {}
    settings=[]
    for a,b in [('x','y'),('y','x')]:
        for k in range(5):
            for w in map(''.join,product('PR',repeat=k)):
                for prep in range(4):
                    for suffix in range(2):
                        v,u=1,0
                        for _ in range(prep):v,u=u,-v
                        seq=a*prep
                        for g in w:
                            v,u=u,(v if g=='R' else -v)
                            seq+=a if g=='P' else b+b+a
                        z=u if suffix else v
                        seq+=a*suffix
                        assert predictions.setdefault(seq,z)==z
                        settings.append((a,w,prep,suffix,seq))
    return predictions,settings
def row_stats(selected,raw):
    nd=nf=err=plus=worst=0
    maximum=0
    bad='-'
    for w,z in sorted(selected.items()):
        if w not in raw: continue
        y,n=raw[w]
        obs=y/n
        expected=(1-z)/2
        diff=abs(obs-expected)
        if diff>worst:
            worst=diff;bad=w or 'blank'
        maximum=max(maximum,diff*sqrt(n))
        if z==0:
            nf+=n;plus+=y
        else:
            nd+=n;err+= (y if z==1 else n-y)
    pct=lambda y,n: f"{100*y/n:.4f}" if n else "-"
    return (len(set(selected)&set(raw)),nd,err,pct(err,nd),nf,plus,pct(plus,nf),round(100*worst,4),bad[:24] if len(bad)<25 else f'{bad[0]}^{len(bad)}',round(maximum,4))
def load(p):
    raw=defaultdict(lambda:[0,0]); rows=Counter()
    for line in p.read_text(encoding='utf8').splitlines():
        if not line.strip() or line.startswith('#'):continue
        seq,plus,n,*_=line.split()
        if 'i' in seq:continue
        w=unpack(seq)
        assert float(plus).is_integer() and float(n).is_integer()
        y,n=int(float(plus)),int(float(n))
        assert n>=y>=0 and n>0
        raw[w][0]+=y;raw[w][1]+=n
        rows[w]+=1
    assert raw[''][0]/raw[''][1]<.05
    return dict(raw),rows
def main():
    plan=Path(__file__).with_name('Ion-plan.md')
    assert hashlib.sha256(plan.read_bytes()).hexdigest()=='c5e409ba0cf4db0881167563c477e34aa3b1506d747fe442ee848a27efac372b'
    preds,forms=model()
    groups={'short':{},'later':{}}
    for a,w,prep,suffix,seq in forms:
        groups['short' if len(w)<=2 else 'later'][seq]=preds[seq]
    for x in groups['short']:groups['later'].pop(x,None)
    print("Distinct command strings by shortest command count",[(label,len(v)) for label,v in groups.items()])
    print("row format: set, sequences, deterministic shots, wrong, wrong %, fair shots, plus, plus %, worst absolute deviation (pp), sequence, max deviation times sqrt(n)")
    raw_all=defaultdict(lambda:[0,0]); allpred={k:{} for k in groups}
    base=Path(sys.argv[1] if len(sys.argv)>1 else 'ion-data')
    hashes=Path(__file__).with_name('ion-files.txt').read_text(encoding='utf-8-sig')
    for entry in hashes.splitlines():
        name,digest=entry.split()
        p=base/name
        assert hashlib.sha256(p.read_bytes()).hexdigest()==digest
        raw,rows=load(p)
        print(name[:10],"identity",raw[''],"extra rows in matched sequences",sum(max(rows[w]-1,0) for w in preds))
        for label,subset in groups.items():
            print(label,*row_stats(subset,raw))
            for w,z in subset.items():
                if w in raw:
                    raw_all[(name[:10]+'.'+w)]=raw[w]
                    allpred[label][name[:10]+'.'+w]=z
        missing=Counter((a,len(w)) for a,w,pr,su,seq in forms if seq not in raw)
        print('missing settings by A and length',sorted(missing.items()))
        pure={w:(1,0,-1,0)[len(w)%4] for w in raw if len(set(w))==1 and w not in preds}
        for lo,hi in [(0,64),(65,512),(513,10000)]:
            take={w:z for w,z in pure.items() if lo<=len(w)<=hi}
            if take:print(f'stress{lo}-{hi}',*row_stats(take,raw))
    for label,p in allpred.items():
        print('all.'+label,*row_stats(p,raw_all))
    print("Signed z=1-2(plus/total). Fair rows are compared with p=0.5. The first archive has repeated rows. No fit or readout correction.")
if __name__=="__main__":main()
