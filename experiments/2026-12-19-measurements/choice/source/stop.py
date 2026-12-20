"""Exploratory cost and stopping diagnostic, written after viewing transfer outcomes."""
from landsat import save,rows
from area_audit import load,AREAS
from bisect import bisect_right
from collections import Counter
from zipfile import ZipFile
from pathlib import Path
from itertools import product
import sys

def test(name,train,test):
    edges=[]
    for k in range(4):
        v=sorted(r[k] for r in train)
        edges.append([v[i*len(v)//8] for i in range(1,8)])
    def binrow(row):return (*[bisect_right(edges[j],row[j]) for j in range(4)],row[-1])
    def cells(r):
        return [(r[0],a,r[a] if a else 0,r[4]) for a in range(4)]
    folds=[Counter() for _ in range(5)]
    for i,r in enumerate(train):folds[i%5].update(cells(binrow(r)))
    total=sum(folds,Counter())
    labels=sorted(set(r[4] for r in train))
    def fit(cnt):
        model={}
        base_mode=max(labels,key=lambda lab:sum(cnt[b,0,0,lab] for b in range(8)))
        for b,a in product(range(8),range(4)):
            for j in (range(8) if a else [0]):
                best=max(labels,key=lambda label:cnt[b,a,j,label])
                model[b,a,j]=best if cnt[b,a,j,best] else (base_mode if not a else model[b,0,0])
        return model
    cv=Counter()
    for fold in folds:
        for (b,a,j),label in fit(total-fold).items():cv[b,a]+=fold[b,a,j,label]
    model=fit(total)
    policies=[]
    for fee in [0,1]:
        policy=[]
        for b in range(8):
            size=sum(total[b,0,0,l] for l in labels)
            policy.append(max(range(4),key=lambda a:32*cv[b,a]-fee*size*int(a!=0)))
        policies.append(policy)
    stats=[]
    for policy,fee in zip(policies,[0,1]):
        correct=buys=base=0
        for row in test:
            b=bisect_right(edges[0],row[0])
            act=policy[b]
            correct+=int(model[b,act,bisect_right(edges[act],row[act]) if act else 0]==row[4])
            buys+=int(act!=0)
            base+=int(model[b,0,0]==row[4])
        n=len(test)
        res=dict(held=name,n=n,cost=fee/32,policy=''.join('S234'[k] for k in policy),
               correct=correct,base=base,acquisitions=buys,accuracy_pct=100*correct/n,
               net_minus_base_pp=100*(correct-base-fee*buys/32)/n)
        print(name,fee,'/32',res['policy'],correct,base,buys,round(res['net_minus_base_pp'],4))
        stats.append(res)
    return stats
if __name__=='__main__':
    path=Path(sys.argv[1])
    result=[]
    with ZipFile('source/landsat.zip') as z:
        result.extend(test('Landsat',rows(z.read('sat.trn')),rows(z.read('sat.tst'))))
    data=list(load())
    for i,region in enumerate(AREAS):
        result.extend(test(region,[r[1:] for r in data if r[0]!=i],[r[1:] for r in data if r[0]==i]))
    save(path,result)
