"""Exact population scores for the finite orientation tasks. Standard library."""
from pathlib import Path
from itertools import product
from collections import Counter,defaultdict
from statistics import mean
import csv,sys
from frozen.devices import draw,SETS

HERE=Path(__file__).resolve().parent
ACTIONS='SMWPX'
MASKS=[''.join(z) for z in product('01',repeat=8)]
def binary(a,b):
    # Inputs count states out of 32. Score by explicitly optimising the four binary decoders.
    pay={'S':0}
    ns={'S':(0,0)}
    for label,indices in SETS.items():
        x,y=sum(a[i] for i in indices),sum(b[i] for i in indices)
        ns[label]=(x,y)
        # Correct probability numerator over 64 for all maps 0,1 -> A,B.
        pay[label]=max(x+32-y,y+32-x,32)-32-2
        assert pay[label]==abs(x-y)-2
    best=max(ACTIONS,key=pay.get)
    return best,pay,ns

def solve(item):
    id_,family,version,strings=item
    a,b,c,d=[tuple(map(int,x)) for x in strings]
    aj=[x+y for x,y in zip(a,c)];bj=[x+y for x,y in zip(b,d)]
    hidden,pay,ns=binary(aj,bj)
    known=[]
    for x,y in [(a,b),(c,d)]:
        action,net,_=binary([2*z for z in x],[2*z for z in y])
        known.append((action,net[action]))
    informed=sum(v for _,v in known)//2
    price=informed-pay[hidden]
    assert price>=0
    gain={m:abs(sum((x-y)*int(i) for x,y,i in zip(aj,bj,m))) for m in MASKS}
    peak=max(gain.values())
    assert peak==sum(max(x-y,0) for x,y in zip(aj,bj))
    masks={m for m in MASKS if gain[m]==peak} if peak else {'00000000'}
    official=dict(id=id_,family=family,variant=version,hidden=hidden,known0=known[0][0],known1=known[1][0],
            buy='Y' if price>2 else 'N',nA=ns[hidden][0],nB=ns[hidden][1],mask=min(masks),
            gap_units32=peak,hidden_value64=pay[hidden],informed_value64=informed,
            context_value64=price,access_value64=max(0,peak-2)-pay[hidden],
            **{'pay64_'+k:pay[k] for k in ACTIONS})
    return official,masks,pay,ns

def save(dest,rows):
    with dest.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader();w.writerows(rows)

def parse(path):
    returns=defaultdict(list)
    for row in path.read_text(encoding='utf-8-sig').splitlines():
        tok=row.split()
        if tok:returns[tok[0]].append(tok)
    return returns
def evaluate(k,raw):
    answer,masks,pay,ns=k
    actions=[answer[f] for f in ['hidden','known0','known1']]
    try:
        [row]=raw
        i,h,c,d,buy,nA,nB,mask=row
        assert h in pay and c in pay and d in pay and buy in ('Y','N')
        assert mask in MASKS and 0<=int(nA)<=32 and 0<=int(nB)<=32
        ok=[h==actions[0],[h,c,d]==actions,buy==answer['buy'],(int(nA),int(nB))==ns[h],mask in masks]
        regret=pay[actions[0]]-pay[h]
    except (AssertionError,ValueError):
        ok=[False]*5;regret=None
    return dict(id=answer['id'],family=answer['family'],
        **dict(zip(['hidden','three','buy','forecast','design','complete'],map(int,ok+[all(ok)]))),loss64=regret)

def run(out,root):
    if not __debug__:raise RuntimeError('Do not disable assertions')
    out.mkdir(parents=True,exist_ok=False)
    items=draw()
    known={item[0]:solve(item) for item in items}
    for name,subset in [('short',[r for r in items if r[2]==0]),('full',items)]:
        assert (HERE/'frozen'/(name+'.txt')).read_text().splitlines()==[' '.join([r[0]]+r[3]) for r in subset]
    gold=[v[0] for v in known.values()]
    save(out/'oracle.csv',gold)
    print('Population metrics in 1/64 expected reward above a random guess, net of fees.')
    print('Mean fixed-action values',{a:mean(v['pay64_'+a] for v in gold) for a in ACTIONS})
    print('Mean hidden',mean(v['hidden_value64'] for v in gold),
          'free orientation',mean(v['informed_value64'] for v in gold),
          'optional paid orientation',mean(max(v['informed_value64']-2,v['hidden_value64']) for v in gold))
    print('Buy',sum(v['buy']=='Y' for v in gold),'free orientation strictly helps',sum(v['context_value64']>0 for v in gold))
    print('Unrestricted improving after cost',sum(v['access_value64']>0 for v in gold),
          'unrestricted impossible',sum(v['gap_units32']==0 for v in gold))
    print('Hidden choices',dict(Counter(v['hidden'] for v in gold)))
    all_scores=[]
    for person,short in [('one',True),('two',True),('computation',False),('computation',True)]:
        responses=parse(root/(person+'.txt'))
        data=[evaluate(known[z['id']],responses[z['id']]) for z in gold if not short or z['variant']==0]
        assert len(data)==(10 if short else 40)
        summary=dict(run=person,items=len(data),**{k:sum(r[k] for r in data) for k in ('hidden','three','buy','forecast','design','complete')},
                   mean_regret=mean(r['loss64'] for r in data)/64 if all(r['loss64']!=None for r in data) else 'incomplete')
        print(summary)
        all_scores.append(summary)
        save(out/(person+str(len(data))+'.csv'),data)
    save(out/'pilot.csv',all_scores)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]) if len(sys.argv)>2 else HERE/'testers')
