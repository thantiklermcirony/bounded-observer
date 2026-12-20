"""Exact per-qubit Fréchet bounds for the separate register exports, before pooling.
Bounds for separate qubits are individually attainable. A joint optimum across
qubits is not assumed. No dependence between shots is required.
"""
import json,sys,zipfile
from score import save
def ones(counter,k):
    assert sum(counter.values())==1024 and all(len(x)==3 for x in counter)
    return sum(n for x,n in counter.items() if x[2-k]=='1')
def run(path):
    raw=[]
    with zipfile.ZipFile(path) as z:
        m=next(f for f in z.namelist() if f.endswith('space_memory/20261107T050740Z/campaign.json'))
        md=json.loads(z.read(m))
        assert not md['dry_run'] and md['physical_qubits']==[48,49,50] and md['shots']==1024
        jobs=set()
        assert md['completed_pairs']==33
        for j in range(md['completed_pairs']):
            r=json.loads(z.read(m.replace('campaign.json',f'pair{j:03}.json')))
            assert all(r[i]['job_id'] not in md['excluded_jobs'] for i in ('A','B'))
            jobs.add(r['B']['job_id'])
            assert {(b['u'],b['tau_us']) for b in r['controls']}=={(0,0),(0,20),(1,0),(1,20)} and len(r['controls'])==4
            for b in r['controls']:
                for k in range(3):
                    n=1024
                    a,y=[ones(b['counts_'+key],k) for key in ['c1','c2']]
                    assert b['p1_c1'][k]==a/n and b['p1_c2'][k]==y/n
                    raw.append(dict(job=j,qubit=48+k,delay=b['tau_us'],prep=b['u'],m=a,y=y,n=n,lower=max(0,a+y-n),upper=min(a,y)))
        assert len(jobs)==33
    bounds=[]
    for d in (0,20):
        for q in (48,49,50):
            for h in (0,1):
                vals=[r for r in raw if (r['qubit'],r['delay'],r['prep'])==(q,d,h)]
                assert len(vals)==33
                totals={key:sum(r[key] for r in vals) for key in ['n','m','y','lower','upper']}
                a=totals['m']
                bounds.append(dict(qubit=q,delay=d,prep=h,**totals,lo_rate=totals['lower']/a,hi_rate=totals['upper']/a))
    save('delay_bounds.csv',bounds)
    save('delay_jobs.csv',raw)
    print('Checked',len(raw),'marginal records.')
if __name__=='__main__':run(sys.argv[1])

