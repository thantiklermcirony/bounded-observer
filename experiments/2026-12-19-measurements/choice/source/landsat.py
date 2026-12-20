"""Replay one-at-a-time access to Landsat centre bands. No external packages."""
from pathlib import Path
from collections import defaultdict, Counter
from bisect import bisect_right
from hashlib import sha256
from zipfile import ZipFile
import argparse, csv
DIGEST='7c54e0e11c872a1b0b647da370d596dcb06746159cce4121d92ccd70b7d7ce3c'

def rows(blob):
    result=[]
    for line in blob.splitlines():
        if not line.strip():continue
        fields=list(map(int,line.split()))
        assert len(fields)==37 and fields[-1] in (1,2,3,4,5,7)
        result.append(tuple(fields[16:20]+[fields[-1]]))
    return result
def binned(data,edges):
    return [tuple(bisect_right(edges[i],r[i]) for i in range(4))+(r[-1],) for r in data]
def mode(counter):
    return min(counter,key=lambda x:(-counter[x],x))
def table(data,features):
    freq=defaultdict(Counter)
    for r in data:freq[tuple(r[j] for j in features)][r[-1]]+=1
    return {k:mode(v) for k,v in freq.items()}

def fit(data,start):
    initial=table(data,[start])
    common=mode(Counter(r[-1] for r in data))
    pairs={b:table(data,(start,b)) for b in range(4) if b!=start}
    def predict(first,added=None,second=None):
        base=initial.get((first,),common)
        if added is None:return base
        return pairs[added].get((first,second),base)
    return predict

def trained(train,start):
    additions=sorted(set(range(4))-{start})
    counts=[[0]*4 for _ in range(8)]
    n=[0]*8
    for f in range(5):
        fit_fold=fit([r for i,r in enumerate(train) if i%5!=f],start)
        for r in train[f::5]:
            i=r[start]
            for b in additions:counts[i][b]+=int(fit_fold(i,b,r[b])==r[-1])
            n[i]+=1
    total=[sum(row[b] for row in counts) for b in range(4)]
    fixed=max(additions,key=lambda b:total[b])
    bybin=[max(additions,key=lambda b:counts[i][b]) if n[i] else fixed for i in range(8)]
    pred=fit(train,start)
    full=table(train,range(4))
    def deployment(first):
        return bybin[first]
    def reveal(r):
        first=r[start]
        chosen=deployment(first)
        return chosen,pred(first,chosen,r[chosen])
    return dict(start=start,additions=additions,counts=counts,n=n,total=total,fixed=fixed,bybin=bybin,
                pred=pred,full=full,reveal=reveal)

def save(path,items):
    with path.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(items[0]),lineterminator='\n')
        w.writeheader();w.writerows(items)
def run(source,out):
    if sha256(source.read_bytes()).hexdigest()!=DIGEST:raise ValueError('Unexpected file')
    out.mkdir(parents=True,exist_ok=False)
    with ZipFile(source) as z:
        raw=rows(z.read('sat.trn'))
        assert len(raw)==4435
        bands=[sorted(r[k] for r in raw) for k in range(4)]
        edges=[[v[j*len(raw)//8] for j in range(1,8)] for v in bands]
        train=binned(raw,edges)
        models=[trained(train,s) for s in range(4)]
        # All policies, classifiers and action tables are fixed before opening the test file.
        save(out/'edges.csv',[dict(band=i+1,edges=' '.join(map(str,e))) for i,e in enumerate(edges)])
        policy=[]
        for model in models:
            for k in range(8):
                policy.append(dict(start=model['start']+1,bin=k,n=model['n'][k],fixed=model['fixed']+1,
                     selected=model['bybin'][k]+1,**{'cv_right_'+str(b+1):v for b,v in enumerate(model['counts'][k])}))
        save(out/'policies.csv',policy)
        test=binned(rows(z.read('sat.tst')),edges)
    assert len(test)==2000
    records=[];scores=[]
    for model in models:
        start=model['start'];opt=model['fixed'];pred=model['pred']
        batch=[]
        for j,r in enumerate(test):
            picked,adaptive=model['reveal'](r)
            opts={b:pred(r[start],b,r[b]) for b in model['additions']}
            base=pred(r[start])
            all4=model['full'].get(r[:4],base)
            batch.append(dict(start=start+1,row=j,bin=r[start],picked=picked+1,actual=r[-1],
                  base=base,fixed=opts[opt],adaptive=adaptive,all4=all4,
                  **{'plus'+str(b+1):opts.get(b,'') for b in range(4)}))
        records.extend(batch)
        def count(k):return sum(q[k]==q['actual'] for q in batch)
        wins=sum(r['adaptive']==r['actual']!=r['fixed'] for r in batch)
        losses=sum(r['fixed']==r['actual']!=r['adaptive'] for r in batch)
        assert count('adaptive')-count('fixed')==wins-losses
        summary=dict(start=start+1,selected_fixed=opt+1,base=count('base'),fixed=count('fixed'),
                  adaptive=count('adaptive'),all4=count('all4'),wins=wins,losses=losses,
                  ties=len(batch)-wins-losses,delta_pp=(wins-losses)/20,
                  **{'plus'+str(b+1):count('plus'+str(b+1)) if b!=start else '' for b in range(4)},
                  **{'picked'+str(b+1):sum(row['picked']==b+1 for row in batch) for b in range(4)})
        scores.append(summary)
        print('start',start+1,'fixed +',opt+1,'baseline/fixed/adaptive/all four',*[summary[k] for k in ['base','fixed','adaptive','all4']],
              'wins/losses/ties',wins,losses,summary['ties'],'pp',summary['delta_pp'])
    save(out/'scores.csv',scores)
    save(out/'predictions.csv',records)
    print('Primary at least +1 pp:',scores[0]['delta_pp']>=1)
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('archive',type=Path);ap.add_argument('out',type=Path)
    args=ap.parse_args();run(args.archive,args.out)
