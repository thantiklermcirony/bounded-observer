"""Fresh random assignment, including conservative missing signs. No device access."""
from fractions import Fraction as F
from math import log,comb
from paired import positive,read,need
from pathlib import Path
import sys,json

# Planning probabilities from the ideal forward calculation, fixed before the data.
P,Q=F(929229002,10**9),F(810446499,10**9)
A,B=(P-Q)/(P+Q),(P-Q)/(2-P-Q)
def factor(arm,y):
    need(arm in ('vacuum','precursor'),'arm required')
    if arm=='vacuum':return 1+A if y is True else 1-B
    return 1+B if y is False else 1-A

def report(data):
    need(type(data) is dict and data.get('protocol')=='Fresh-sign-1','protocol')
    need(data.get('source') in ['local-simulation','external-observations'],'source')
    need(data.get('fresh_fair_assignment') is True and data.get('all_attempts') is True,
         'prior fair assignment and every attempt required')
    items=data.get('attempts')
    need(type(items) is list and 0<len(items)<=4096,'1 to 4096 attempts')
    need(type(data.get('total_attempts')) is int and data['total_attempts']==len(items),'total')
    e=F(1);first=None;lost=0
    for i,row in enumerate(items,1):
        need(type(row) is dict and type(row.get('index')) is int and row['index']==i,'order')
        need('bits' in row,'use explicit null for a missing sign')
        y=None if row['bits'] is None else positive(row['bits'])
        lost+=int(y is None)
        e*=factor(row.get('arm'),y)
        if e>=100 and first is None:first=i
    return {'source':data['source'],'scope':'immediate conditional raw response',
            'attempts':len(items),'missing':lost,'first_crossing':first,
            'endpoint_log10':round((log(e.numerator)-log(e.denominator))/log(10),8)}
def tests():
    # Exact step law over the full ordered grid, including erasure by outcome.
    count=0
    for i in range(21):
        for j in range(i,21):
            p,q=F(i,20),F(j,20)
            vals=[('vacuum',True,p),('vacuum',False,1-p),
                  ('precursor',True,q),('precursor',False,1-q)]
            for mask in range(16):
                e=sum(z*factor(arm,None if mask>>k&1 else y) for k,(arm,y,z) in enumerate(vals))/2
                assert e<=1
                if mask==0:assert e==1+(A+B)*(p-q)/2
                count+=1
    print(count,'conditional null and outcome-dependent erasure checks')
    # A randomly ordered pair, first response +, second determined by first setting.
    # No effect of the current assignment, but a positive discordance if vacuum came first.
    bad=F(sum(comb(32,k) for k in range(12,33)),2**32)
    assert F(3,2)**11<100<=F(3,2)**12
    print('Random-order pair test under carry-over, crossing by 32 pairs %.9f'%float(bad))
    vals=[('vacuum',True,P),('vacuum',False,1-P),
          ('precursor',True,Q),('precursor',False,1-Q)]
    g=sum(float(z)*log(factor(arm,y)) for arm,y,z in vals)/2
    loss_g=(log(1-A)+log(1-B))/2
    print('Fresh assignment log growth %.9f nats/attempt, mean bound %.6f attempts'%(
         g,(log(100)+log(1+B))/g))
    print('Sign-independent constant loss, positive log growth below %.6f'%(g/(g-loss_g)))
    for name in ['ibm_heron','quantinuum']:
        t=Path(__file__).resolve().parent
        src=read(t/(name+'_fresh.json'))
        result=report(src)
        assert result==read(t/(name+'_fresh_result.json'))
        print(name,result)
        for j in range(6):
            from copy import deepcopy
            d=deepcopy(src)
            if j==0:d['attempts'][0]['index']=3
            if j==1:del d['attempts'][4]['bits']
            if j==2:d['attempts'][5]['arm']='unknown'
            if j==3:d['attempts'][0]['bits']='1'
            if j==4:d['fresh_fair_assignment']=False
            if j==5:d['total_attempts']+=1
            try:report(d)
            except ValueError:continue
            raise AssertionError(j)
        for row in d['attempts']:row['bits']=None
        d['total_attempts']-=1
        assert report(d)['first_crossing'] is None
    print('12 malformed recordings rejected, both all-missing controls inconclusive')
if __name__=='__main__':
    if len(sys.argv)==1:tests()
    elif len(sys.argv)==2:
        try:print(json.dumps(report(read(sys.argv[1])),indent=2))
        except (ValueError,TypeError,OSError) as e:raise SystemExit(f'INCONCLUSIVE: {e}')
    else:raise SystemExit('Use python fresh.py [stream.json]')
