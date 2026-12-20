"""Random-choice expectations, retrospective thresholds, leave-one-site checks."""
from check_rates import *
rows=list(load())
studies=sorted(set(m['study'] for m,_,_ in rows))
output=[];random=[];effects=[]
for s in studies:
    fs=[f for m,f,_ in rows if m['study']==s]
    need=[];reads=[];floor=max(kmin(sparse(f)) for f in fs)
    for f in fs:
        y=sparse(f);m=mids(y);b=max(y.values())
        reads.extend(2*(b-m[h]) for h in H)
        if max(f)>b:need.append(min(2*(b-m[h]) for h in H if f[h]==max(f)))
    k=max(need)
    output.append(dict(study=s,n=len(fs),hidden_strict_best=len(need),strict_threshold=k,calls_right_limit=sum(r<=k for r in reads),minimum_feasible_calls=sum(r<floor or r<=k for r in reads)))
    for test in (['record','rep3'] if s=='lupin92' else ['record']):
        trials=[]
        for m,f,records in rows:
            if m['study']!=s:continue
            g=f
            if test=='rep3':
                if any(r['complete3']!='1' for r in records):continue
                f=[Q(r['first_two']) for r in records];g=[Q(r['last']) for r in records]
            trials.append((m['site'],f,g))
        losses=[score(f,g,[h])[1] for _,f,g in trials for h in H]
        random.append(dict(study=s,test=test,n=len(trials),expected_hits=Q(losses.count(0),2),expected_shortfall=mean(losses)))
        if test=='rep3':
            for drop in ['none']+sorted(set(z[0] for z in trials)):
                v=[];spread=[]
                for site,f,g in trials:
                    if drop==site:continue
                    mid=max(H,key=lambda i:mids(sparse(f))[i])
                    v.append(score(f,g,[])[1]-score(f,g,[mid])[1])
                    spread.extend(abs(x-y) for x,y in zip(f,g))
                effects.append(dict(exclude=drop,n=len(v),improved=sum(t>0 for t in v),equal=v.count(0),worse=sum(t<0 for t in v),mean_change=mean(v),median_block_difference=median(spread),necessary_common_e=max(spread)/2))
save('retrospective.csv',output);save('random.csv',random);save('replicate_sensitivity.csv',effects)
