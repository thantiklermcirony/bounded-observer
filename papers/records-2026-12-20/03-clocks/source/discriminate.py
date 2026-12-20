"""A synthetic discriminator for two total-conserving spherical models."""
from radar import scan
import csv
import math

probes=[]

def test(J,eta,sub=5):
    records=list(scan(J,sub=sub,eta=eta,times=(.4,1.2),fine=True))
    wider=list(scan(J,sub=sub,eta=eta,times=(.4,1.2),span=2,legs=16,fine=True))
    for r,s,v,u in zip(records[:3],records[3:],wider[:3],wider[3:]):
        assert r['label']==s['label']
        w=s['work']
        exact=s['mass']-r['mass']
        measured=s['inferred']-r['inferred']
        corrected=(4*measured-(u['inferred']-v['inferred']))/3
        for event,span,source in [('early',1,r),('late',1,s),('early',2,v),('late',2,u)]:
            readings={k:z for k,z in source.items() if k.startswith(('span_', 'earlier_', 'later_'))}
            probes.append(dict(J=J,eta=eta,label=r['label'],event=event,span=span,
                               own_area=4*math.pi*source['R']**2,**readings,work=w))
        assert w>0
        yield dict(J=J,eta=eta,sub=sub,label=s['label'],work=w,change=exact,radar=measured,
                   true_residual=exact/w-1,echo_residual=measured/w-1,two_span=corrected/w-1)


if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable assertions')
    rows=[]
    for J in (32,64,128,256):
        for eta in (0.,300.):
            run=list(test(J,eta))
            rows+=run
            for r in run:
                print(J,eta,r['label'],*(f"{r[k]:.10g}" for k in ('work','change','radar','true_residual','echo_residual','two_span')),flush=True)
    with open('work_test.csv','w',newline='') as f:
        w=csv.DictWriter(f,list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    with open('probes.csv','w',newline='') as f:
        w=csv.DictWriter(f,list(probes[0]))
        w.writeheader()
        w.writerows(probes)
    fine=[r for r in rows if r['J']==256]
    assert max(abs(r['two_span']-r['true_residual']) for r in fine)<2.e-5
    assert max(abs(r['two_span']) for r in fine if not r['eta'])<1.e-6
    assert all(r['two_span']<-.001 for r in fine if r['eta'])
    print("All histories passed total, shell and final geometric checks.")
