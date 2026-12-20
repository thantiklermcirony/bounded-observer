"""Post-hoc audit after reading the planned Kingston results.
Test a fixed three-message code and locate its gains in the four input groups.
Positive differences are improvements relative to keeping M alone.
"""
from score import *
def main():
    data={(int(r['campaign']),int(r['job']),int(r['qubit']),float(r['cut'])):num(r) for r in records('kingston_counts.csv')}
    rows=[];summary=[];cells=[]
    for cut,c in product((.5,.45,.55),(0,1)):
        def tables(q,c):return [data[c,j,q,cut] for j in range(40)]
        maps={'M':'0101','ternary':'0102','full':'0123'}
        qrs=[]
        for q in [48,49,50]:
            a=add(tables(q,c));test=tables(q,1-c);b=add(test)
            p={k:rates(a,m) for k,m in maps.items()}
            for i in range(4):
                n,y=b[i],b[i+4]
                def piece(z):return (y*(1-z[i])**2+(n-y)*z[i]**2)*1e6/sum(b[:4])
                cells.append(dict(cut=cut,train=c,qubit=q,hm=format(i,'02b'),n=n,y=y,
                 rate=y/n if n else '',ternary=piece(p['M'])-piece(p['ternary']),full=piece(p['M'])-piece(p['full'])))
            for j,t in enumerate(test):
                scores={k:1e6*(loss(t,p['M'])-loss(t,p[k])) for k in ('ternary','full')}
                qrs.append(dict(train=c,cut=cut,qubit=q,job=j,**scores))
        rows.extend(qrs)
        for k in ('ternary','full'):
            gains=[mean(r[k] for r in qrs if r['job']==j) for j in range(40)]
            summary.append(dict(train=c,cut=cut,code=k,mean=mean(gains),sd=stdev(gains),
                min=min(gains),max=max(gains),wins=sum(v>0 for v in gains),
                first20=mean(gains[:20]),last20=mean(gains[20:]),
                min_leave_one_out=min((sum(gains)-v)/39 for v in gains),max_leave_one_out=max((sum(gains)-v)/39 for v in gains)))
    save('extra_cells.csv',cells);save('extra_jobs.csv',rows);save('extra_summary.csv',summary)
    for v in summary:print(*(round(x,4) if isinstance(x,float) else x for x in v.values()))
    for c in (0,1):
        for h in ('00','01','10','11'):
            x=[r for r in cells if r['hm']==h and r['cut']==.5 and r['train']==c]
            print(c,h,sum(r['y'] for r in x),'/',sum(r['n'] for r in x),'contribution',round(mean(t['full'] for t in x),4))
if __name__=='__main__':main()
