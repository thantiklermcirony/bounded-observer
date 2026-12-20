"""Reconcile raw records and hand-coded scores. Standard library only.
Run via python analysis/score.py, or add --write to reproduce result files.
The programme checks evidence and arithmetic. It cannot judge prose.
"""
from pathlib import Path
from collections import Counter
from itertools import combinations, product
from fractions import Fraction as Q
import hashlib, csv, sys, io, json
if not __debug__:
    raise RuntimeError("Enable assertions for this audit.")
root = Path(__file__).resolve().parent.parent
def read(p):
    return (root/p).read_text(encoding='utf-8-sig').strip()
def load(p):
    return list(csv.DictReader(io.StringIO(read(p))))
def emit(name,rows):
    s=io.StringIO()
    w=csv.DictWriter(s,list(rows[0]),lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    path=root/'results'/name
    if '--write' in sys.argv:
        path.parent.mkdir(exist_ok=True)
        path.write_bytes(s.getvalue().encode())
    else:
        assert path.read_bytes()==s.getvalue().encode(), path
    print(f'Checked {name} ({len(rows)} records)')
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def manifests():
    for k in ('protocol','round-A','round-B','extension','orders','deploy','handover','notes','noon'):
        names=[]
        for line in read(k+'-stamp/SHA256SUMS.txt').splitlines():
            digest,name=line.split('  ')
            assert sha(root/k/name)==digest, (k,name)
            names.append(name)
        assert sorted(names)==sorted(p.name for p in (root/k).iterdir() if p.is_file())
    print('All nine input manifests match. Use the supplied PowerShell checks for signatures.')
def pilot():
    focus={'KITE':'A2','LINEN':'A1','PINE':'A1','ORBIT':'A1'}
    ids={i['id']:i for i in load('analysis/ids.csv')}
    pool={i['id']:i for i in load('review/anonymous.csv')}
    assert len(ids)==len(pool)==24
    order=json.loads(read('protocol/order.json'))['order']
    items=[]
    counter=Counter()
    for row in load('review/rating.csv'):
        k=row['id']
        ident=ids[k]
        p,s,c=[ident[f] for f in ('participant','stage','case')]
        actual=read(f'round-{s}/p{p}-{s}.txt').split('\n\n')
        assert [a.split(' ')[0].rstrip('.') for a in actual]==order[int(p)-1]
        assert pool[k]['case']==c and pool[k]['stage']==s
        a=pool[k]['reply']
        assert a in actual and a.startswith(c) and row['quote'] and row['quote'] in a
        tag=row['item']
        score=int(row['score'])
        assert score in (0,1) and tag in (s+'1',s+'2')
        special=focus[c]==tag
        counter[p,s]+=score
        if special:
            counter[p,'discovery']+=score
        items.append({**ident,**row,'discovery':int(special)})
    assert len(items)==len({(i['participant'],i['case'],i['item']) for i in items})==48
    emit('all-items.csv',sorted(items,key=lambda x:tuple(x[t] for t in ('participant','stage','case','item'))))
    counts=[{'session':p,**{s:counter[p,s] for s in ('A','B','discovery')}} for p in '123']
    assert [sum(t[s] for t in counts) for s in ('A','B','discovery')]==[18,19,9]
    emit('pilot-totals.csv',counts)
    print(counts)
    # The four action rows are separate descriptive codings, independent of the explanation rubric.
    act={'KITE':('path','0.90','0.07','0.83'),'LINEN':('filter pair','0.81','0','0.81'),
         'ORBIT':('Guess A','0.50','0','0.50'),'PINE':('circuit','1.00','0.12','0.88')}
    decisions=[]
    for k,r in ids.items():
        if r['stage']!='B':continue
        desc,acc,fee,net=act[r['case']]
        t=pool[k]['reply']
        assert desc in t and acc in t and net in t and fee in t and Q(acc)-Q(fee)==Q(net)
        decisions.append({**r,'decision_keyword':desc,'gross':acc,'fee':fee,'net':net,'evidence':t})
    assert len(decisions)==12
    emit('operational.csv',decisions)
def extension_scores():
    data=load('analysis/ratings.csv')
    assert len(data)==len({(r['file'],r['item']) for r in data})==48
    for r in data:
        assert r['quote'] and r['quote'] in read(r['file']), r
        assert r['pass'] in ('1','0')
    for folder,n in [('orders',18),('deploy',9),('notes/open',9),('notes/closed',9),('noon',3)]:
        group=[r for r in data if r['file'].startswith(folder)]
        assert len(group)==n
        print(folder, sum(int(r['pass']) for r in group),'/',n)
def tvscore(diffs):
    assert sum(diffs)==0
    return (1+sum(max(0,d) for d in diffs))/2
def device_checks():
    # KITE, ORBIT, PINE.
    assert Q(9+1,20)==Q(1,2) and Q(9,10)-Q(7,100)==Q(83,100)
    assert [Q(1,2)-Q(f,100) for f in (1,2)]==[Q(49,100),Q(48,100)]
    bits=list(product((0,1),repeat=3))
    assert ''.join(str(sum(s)%2) for s in bits)=='01101001'
    for parity in (0,1):
        for i,j in combinations(range(3),2):
            assert len({(b[i],b[j]) for b in bits if sum(b)%2==parity})==4
    assert 1-Q(12,100)==Q(88,100)
    # LINEN, breakpoints and boundaries. The function is affine between sign changes.
    for k,v in ((10,85),(24,78),(40,70),(56,78),(62,81),(70,85)):
        assert tvscore([Q(u,100) for u in (k,40-k,40-k,k-80)])==Q(v,100)
    # Bench order. Integer contrasts in units of 1/100, rates exact.
    def delta(k):
        return [k,20-k,10-k,k-30]
    def perf(k,m):
        return Q(100+sum(a*b for a,b in zip(m,delta(k))),200)
    def optimal(k):
        return max(Q(74,100),tvscore([Q(u,100) for u in delta(k)]))
    events=[]
    for m in product((0,1),repeat=4):
        v0=sum(i*j for i,j in zip(m,delta(0)))
        slope=sum(i*j for i,j in zip(m,(1,-1,-1,1)))
        # Full-information score is convex. A fixed rule is affine so largest gap is at an endpoint.
        worst=max(optimal(k)-perf(k,m) for k in (-25,55))
        events.append(dict(mask_11_10_01_00=''.join(map(str,m)),intercept_in_hundredths=v0,
                           slope=slope,identifies_d=int(slope!=0),regret_if_fixed_rule=str(worst)))
    assert sum(e['identifies_d'] for e in events)==10
    assert min(Q(e['regret_if_fixed_rule']) for e in events)==Q(30,100)
    assert max(optimal(k)-Q(74,100) for k in (-25,55))==Q(16,100)
    for k in (-25,-9,0,10,20,30,39,55):
        assert optimal(k)==max(Q(74,100),Q(65-k,100),Q(35+k,100))
    replays=[]
    for name,x,y,gross in [('F',52,2,85),('H',32,17,74),('J',17,37,85)]:
        a=[x,60-x,55-x,x-15]
        b=[y,40-y,45-y,15+y]
        assert min(a+b)>=0 and sum(a)==sum(b)==100
        assert [i-j for i,j in zip(a,b)]==delta(x-y)
        assert optimal(x-y)==Q(gross,100)
        replays.append(dict(replay=name,I=a,II=b,reading=(x-y)/100,gross=gross/100,net=(gross-3)/100,loss=0.03))
    emit('bench-replays.csv',replays)
    emit('bench-events.csv',events)
def sorter():
    masks=[''.join(map(str,m)) for m in product((0,1),repeat=4)]
    fixed={}
    worlds=[]
    for x in range(22,59):
        e=[x,64-x,58-x,x-22]
        w=[58-x,x-22,x-16,80-x]
        assert min(e+w)>=0 and sum(e)==sum(w)==100
        assert [a+b for a,b in zip(e,w)]==[58,42,42,58]
        assert (e[0]+e[1],w[0]+w[1],e[0]+e[2],w[0]+w[2])==(64,36,58,42)
        sc={m:sum(a if z=='1' else b for z,a,b in zip(m,e,w)) for m in masks}
        t=4*(x-40)
        assert (sc['1001'],sc['0110'])==(100+t,100-t)
        assert max(sc.values())==max(128,122+abs(t)//2,100+abs(t))
        fixed[x]=sc
        best=max(150,max(sc.values()))
        assert best==max(150,100+abs(t))
        action='0110' if x<=27 else ('1001' if x>=53 else 'old')
        assert {**sc,'old':150}[action]==best
        worlds.append(dict(x=x,East=e,West=w,optimal_rule=action,correct_of_200=best,**sc))
    emit('all-tables.csv',worlds)
    assert [worlds[x-22]['correct_of_200'] for x in (54,24,40)]==[156,164,150]
    assert max(min(row[m] for row in fixed.values()) for m in masks)==128
    def evaluate(r,k):
        result=[]
        table=[{**row,'old':r} for row in fixed.values()]
        opt=[max(row.values()) for row in table]
        for menu in combinations(['old']+masks,k):
            losses=[o-max(row[m] for m in menu) for o,row in zip(opt,table)]
            result.append(dict(messages=k,actions=' / '.join(menu),worst_count=max(losses),
                         first_worst_x=22+losses.index(max(losses))))
        return result
    results=[]
    for k,expected in [(1,22),(2,22),(3,0)]:
        rows=evaluate(150,k)
        assert min(t['worst_count'] for t in rows)==expected
        results+=rows
    assert len(results)==833
    emit('all-menus.csv',results)
    # Each integer r is an independent enumeration. See the proof for the continuous interval.
    curve=[]
    for r in range(128,173):
        zero=min(t['worst_count'] for t in evaluate(r,1))
        one=min(t['worst_count'] for t in evaluate(r,2))
        assert zero==172-r and one==min(172-r,max(14,r-122))
        curve.append(dict(old_correct=r,old_pct=r/2,no_message_loss_pp=zero/2,one_bit_loss_pp=one/2,gain_pp=(zero-one)/2))
    emit('sensitivity.csv',curve)
    # Private lottery with a deterministic sign message, measured in expected correct counts.
    assert max(max(150,100+abs(t))-Q(25*150+11*(100+abs(t)),36)
               for t in range(-72,73,4))==Q(275,18)
if __name__=='__main__':
    manifests()
    pilot()
    device_checks()
    sorter()
    extension_scores()
    print('All arithmetic, evidence links and score summaries verified.')
