"""IDA. Audit a fixed, anonymous, six-cell experiment. Read README first."""
import csv
from fractions import Fraction as Q
from math import log, sqrt
import sys

if not __debug__:
    raise RuntimeError('Assertions must be enabled')
def require(ok):
    if not ok:
        raise ValueError('Invalid roster or observation')
HEADER = 'slot,arm,risk,backup,difficulty,activity,return,intrusive,worse,status'.split(',')
ARMS = ('direct','early','late')
RISKS = ('low','high')

def gain(a,b,w,c):
    require(0 <= a <= b <= 1 and 0 <= w <= 1 and 0 <= c <= 1)
    p = (1-w)*a+w*b
    return min(p,c) - (1-w)*min(c,a) - w*min(c,b)

# Each contrast is a pair of arm/risk selection rules, a scale and
# a direction. A risk of '*' denotes a uniform mixture of both levels.
def pair(arm,risk): return (arm,risk)
def contrasts():
    for risk in RISKS:
        yield 'path '+risk,'backup',pair('early',risk),pair('direct',risk),1,1
    yield 'concealment','backup',pair('late','high'),pair('late','low'),1,1
    for key,scale,direction in [('difficulty',10,-1),('activity',1,1),('return',1,1),
                                 ('intrusive',1,-1),('worse',1,-1)]:
        yield key,key,pair('early','*'),pair('late','*'),scale,direction

def selected(row,cell):
    return row['arm']==cell[0] and cell[1] in ('*',row['risk'])

def audit(rows,n):
    require(type(n) is int and n>0 and len(rows)==n)
    observed = set()
    hold = False
    for row in rows:
        require(set(row)==set(HEADER) and all(isinstance(v,str) for v in row.values()))
        slot = int(row['slot'])
        require(1<=slot<=n and slot not in observed)
        observed.add(slot)
        require(row['arm'] in ARMS and row['risk'] in RISKS)
        require(row['status'] in ('clear','stop','concern','unknown'))
        for key in HEADER[3:-1]:
            require(row[key] in (['']+[str(i) for i in range(11 if key=='difficulty' else 2)]))
        hold |= row['status']!='clear' or row['worse']=='1'
    tests = list(contrasts())
    result = {}
    for label,key,plus,minus,B,d in tests:
        factor = 3 if plus[1]=='*' else 6
        twice,unknown = 0,0
        for row in rows:
            sign = int(selected(row,plus))-int(selected(row,minus))
            if row[key]=='': unknown += abs(sign)
            else: twice += sign*d*(2*int(row[key])-B)
        centre = factor*twice/(2*n)
        radius = factor*B/2*(unknown/n+sqrt(2*log(2*len(tests)/.05)/n))
        result[label] = (max(-B,centre-radius),min(B,centre+radius))
    if any(l>h for l,h in result.values()):
        return 'check assumptions', 'hold', result
    paths = ('path low','path high','concealment')
    model = 'contradicted' if any(l>0 or h<0 for l,h in (result[k] for k in paths)) else 'unresolved'
    targets = dict(difficulty=1,activity=.10,intrusive=0,worse=0)
    targets['return'] = 0
    verdict = 'inconclusive'
    if any(result[k][1]<v for k,v in targets.items()): verdict = 'target missed'
    if all(result[k][0]>=v for k,v in targets.items()): verdict = 'meets proposed margins'
    if hold: verdict += ' / hold for review'
    return model,verdict,result

def show(report):
    model,verdict,result = report
    print('Path predictions',model,'| Experience and behaviour',verdict)
    for label,(l,h) in result.items():
        print(f' {label:12s} {l:+.4f} to {h:+.4f}')

def sample(case):
    # Constructed frequencies for exercising decisions. No human data.
    rows=[]
    for arm in ARMS:
        for risk in RISKS:
            for i in range(1800):
                early = arm=='early'
                backup = (5 if arm=='late' else 2 if risk=='low' else 8)
                if case=='path' and early and risk=='low': backup=7
                effort = 3 if early and case!='flat' else 6
                record = [len(rows)+1,arm,risk,int(i%10<backup),effort,
                          int(i%10 < (9 if early else 6)),
                          int(i%10 < (9 if early else 7)),
                          int(i%10 < (0 if early else 2)),0,'clear']
                if case=='missing' and i%2==0:
                    record[3:9]=['']*6
                    record[9]='unknown'
                rows.append(dict(zip(HEADER,map(str,record))))
    return rows

def replay():
    vals = [Q(i,12) for i in range(13)]
    total=0
    for a in vals:
        for b in vals:
            if a>b: continue
            for w in vals:
                p=(1-w)*a+w*b
                assert gain(a,b,w,p)==w*(1-w)*(b-a)
                for c in vals:
                    v=gain(a,b,w,c)
                    assert v==max(0,min((1-w)*(c-a),w*(b-c)))
                    assert v<=gain(a,b,w,p)
                    assert (v>0)==(0<w<1 and a<c<b)
                    total+=1
    print(total,'exact forecast / cost tests')
    a,b,w=Q(1,10),Q(7,10),Q(1,2)
    for c in (Q(1,4),Q(11,20)):
        print('Cost',c,'before',int(c<Q(2,5)),'after',w,'gain',gain(a,b,w,c))
        assert gain(a,b,w,c)==Q(3,40)
    for case,model,verdict in [('matched','unresolved','inconclusive'),
                               ('path','contradicted','inconclusive'),
                               ('flat','unresolved','target missed'),
                               ('missing','unresolved','inconclusive / hold for review')]:
        rows=sample(case)
        print(case,len(rows),'synthetic slots')
        report=audit(rows,len(rows))
        assert report[:2]==(model,verdict)
        show(report)
    for bad in (rows[:-1],rows[:-1]+[rows[0]],rows[:-1]+[dict(rows[-1],backup='3')]):
        try: audit(bad,len(rows))
        except ValueError: continue
        raise AssertionError('Invalid input accepted')
    print('Short, duplicate and invalid rosters rejected.')

if __name__=='__main__':
    if len(sys.argv)==1: replay()
    elif len(sys.argv)==3:
        with open(sys.argv[1],newline='',encoding='utf-8-sig') as f:
            r=csv.DictReader(f)
            require(r.fieldnames==HEADER)
            show(audit(list(r),int(sys.argv[2])))
    else: raise SystemExit('python -B check.py [table.csv planned_size]')
