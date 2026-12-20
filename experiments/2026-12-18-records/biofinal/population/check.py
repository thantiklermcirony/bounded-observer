"""Independent integer and fraction calculations for fixed-rule comparisons.
SPDX-License-Identifier: GPL-3.0-only
"""
import csv,itertools,math
from pathlib import Path
from collections import Counter,defaultdict
from fractions import Fraction as Q
BASE=Path(__file__).resolve().parent
def save(name,rows):
    with (BASE/name).open('w',newline='') as h:
        w=csv.DictWriter(h,list(rows[0]));w.writeheader();w.writerows(rows)
def sign(v):return '+' if v>0 else ('-' if v<0 else '0')
def score(train,test):
    # Leave out all observations in the same location, including other years.
    count=Counter();loc=defaultdict(Counter)
    for s,b in train:
        count.update(b);loc[s].update(b)
    rows=[]
    for s,c in test:
        n,k,y,x=[c[t] for t in ['n','n1','y','y1']]
        N,K,Y,X=[count[t]-loc[s][t] for t in ['n','n1','y','y1']]
        assert 0<K<N
        p,a,b=Q(Y,N),Q(X,K),Q(Y-X,N-K)
        m=Q(k,n);z=m*a+(1-m)*b;r=Q(y,n)
        base_i=r*(1-p)**2+(1-r)*p**2
        ind=base_i-(x*(1-a)**2+(k-x)*a**2+(y-x)*(1-b)**2+(n-k-y+x)*b**2)/n
        base_c=(r-p)**2
        co=base_c-(r-z)**2
        if k*(n-k)>0:
            trial=m*(1-m)*(2*(a-b)*(Q(x,k)-Q(y-x,n-k))-(a-b)**2)
            assert trial==ind-co
        else:assert ind==co
        rows.append(dict(site=s,t=c['interval'],n=n,k=k,p=p,a=a,b=b,I=ind,C=co,BI=base_i,BC=base_c))
    return rows
def weights(z,key):
    sizes=Counter(x['site'] for x in z)
    if key=='plots':return [Q(1,len(sizes)*sizes[x['site']]) for x in z]
    if key=='starts':
        N=sum(x['n'] for x in z)
        return [Q(x['n'],N) for x in z]
    return [Q(1,len(z))]*len(z)
def summary(tag,z,key):
    w=weights(z,key)
    def mean(col):return sum(a*x[col] for a,x in zip(w,z))
    gi,gc=mean('I'),mean('C')
    return dict(dataset=tag,weighting=key,signs=sign(gi)+sign(gc),individual_gain=float(gi),cohort_gain=float(gc),
        individual_pct=float(100*gi/mean('BI')),cohort_pct=float(100*gc/mean('BC')))
def cap(tag,z):
    w=weights(z,'plots')
    points=[]
    for m in range(1,max(x['n'] for x in z)+1):
        val=Q(0)
        for frac,x in zip(w,z):
            n=x['n'];k=min(m,n)
            val+=frac*(x['C']+Q(n-k,k*max(1,n-1))*(x['I']-x['C']))
        points.append(dict(dataset=tag,k=m,gain=float(val),sign=sign(val)))
    return points
def run():
    with (BASE/'counts.csv').open() as h:
        groups=defaultdict(list)
        for r in csv.DictReader(h):
            groups[r.pop('dataset')].append((r.pop('location'),{k:int(v) for k,v in r.items()}))
    with (BASE/'scores.csv').open() as h:expected={r['dataset']:r for r in csv.DictReader(h) if r['method']=='stage'}
    with (BASE/'predictions.csv').open() as h:
        details={(r['dataset'],r['location'],int(r['interval'])):r for r in csv.DictReader(h) if r['method']=='stage'}
    observed=[];legs=[];curves=[];boundaries=[];checked=0
    for name in list(groups)+['PortalFuture']:
        if name=='PortalFuture':
            train=[(s,c) for s,c in groups['Portal'] if c['interval']<2014]
            test=[(s,c) for s,c in groups['Portal'] if c['interval']>=2014]
        else:train=test=groups[name]
        z=score(train,test)
        for x in z:
            r=details[name,x['site'],x['t']]
            assert r['signs']==sign(x['I'])+sign(x['C'])
            for k,v in [('p','p'),('a','a'),('b','b'),('individual_gain','I'),('cohort_gain','C')]:
                assert abs(float(r[k])-float(x[v]))<1e-12
            checked+=1
        a,b,c=[summary(name,z,key) for key in ['plots','starts','cells']]
        observed.extend([a,b,c])
        for k in ['individual_pct','cohort_pct']:assert abs(a[k]-float(expected[name][k]))<1e-10
        for obj in ['individual_gain','cohort_gain']:
            if a[obj]*b[obj]<0:boundaries.append(dict(dataset=name,objective=obj,location_sign=sign(a[obj]),per_start_sign=sign(b[obj]),fraction_per_start=a[obj]/(a[obj]-b[obj])))
        curves.extend(cap(name,z))
        if name in ('Portal','Luquillo','PeriodControl','AlwaysControl','NoConstantRemoval'):
            for s in sorted(set(ss for ss,r in test)):
                u=score([(i,t) for i,t in train if i!=s],[(i,t) for i,t in test if i!=s])
                legs.append(dict(omitted=s,**summary(name,u,'plots')))
        print(name,'exact weighted signs',a['signs'],b['signs'],c['signs'])
    save('sensitivity.csv',observed);save('curves.csv',curves);save('deletion.csv',legs);save('mixture.csv',boundaries)
    print('Verified',checked,'including secondary checks.')
    for tag in ('Portal','Luquillo','PeriodControl','NoConstantRemoval','AlwaysControl'):
        print(tag,'deletion signs',dict(Counter(r['signs'] for r in legs if r['dataset']==tag)))
if __name__=='__main__':run()
