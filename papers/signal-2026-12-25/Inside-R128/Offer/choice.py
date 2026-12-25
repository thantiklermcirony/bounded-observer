"""Research only. No prompts, sensors, internet or recordings.
Usage: python -B choice.py [deidentified.csv --n N]
"""
import csv
from argparse import ArgumentParser
from math import log, sqrt
from random import Random

FIELDS='slot arm request action after intrusive worse status'.split()
# Name, bound on individual signed score, effect limit, decision margin
RULES=[('both',2,2,.20),('switch',2,1,0),('stay',2,1,0),
       ('ease',10,10,1),('intrusion',1,1,0),('worsening',1,1,0)]

def audit(rows,n,verbose=True):
    if n<=0 or len(rows)!=n or {r['slot'] for r in rows}!={str(i+1) for i in range(n)}:
        raise ValueError('Incomplete roster or duplicate slots')
    score=[0]*6
    missing=[0]*6
    flags=0
    for r in rows:
        if (set(r)!=set(FIELDS) or r['arm'] not in ('cue','quiet')
           or r['request'] not in ('stay','switch') or r['action'] not in ('stay','switch','')
           or r['after'] not in ['']+list(map(str,range(11)))
           or any(r[k] not in ('0','1','') for k in ('intrusive','worse'))
           or r['status'] not in ('clear','stop','concern','unknown')):
            raise ValueError('Invalid field')
        flags+=r['status']!='clear'
        a=1 if r['arm']=='cue' else -1
        g=1 if r['request']=='switch' else -1
        y=(2*a if r['action']==r['request'] else -2*a) if r['action'] else None
        values=[y,y if g==1 else 0,y if g==-1 else 0]
        for key,span in [('after',10),('intrusive',1),('worse',1)]:
            values.append(a*(span-2*int(r[key])) if r[key] else None)
        for k,z in enumerate(values):
            if z is None: missing[k]+=1
            else: score[k]+=z
    status='MEETS PROPOSED MARGINS'
    result={}
    for k,(name,B,limit,target) in enumerate(RULES):
        radius=missing[k]*B/n+B*sqrt(2*log(2*len(RULES)/.05)/n)
        low=max(-limit,score[k]/n-radius)
        high=min(limit,score[k]/n+radius)
        result[name]=(low,high)
        if low>high: flags+=1
        elif high<target: status='TARGET RULED OUT'
        elif low<target and status=='MEETS PROPOSED MARGINS': status='INCONCLUSIVE'
        if verbose: print('%-10s [%7.4f,%7.4f] unknown %d'%(name,low,high,missing[k]))
    if flags: status='HOLD FOR REVIEW'
    if verbose: print(status)
    return status,result

def synthetic(case,n=8192):
    rng=Random(128)
    rows=[]
    for i in range(n):
        arm=rng.choice(['cue','quiet'])
        g=rng.choice(['stay','switch'])
        cue=arm=='cue'
        p,q=((.45,.65) if case=='direction' else (.05,.85)) if cue else (.20,.40)
        action='switch' if i%100 < (q if g=='switch' else p)*100 else 'stay'
        if case=='missing' and i%4==0: action=''
        ease=(8 if case=='discomfort' else 2) if cue else 6
        harm=int(i%10< (1 if cue else 3))
        flag='stop' if case=='flag' and i==50 else 'clear'
        rows.append(dict(zip(FIELDS,map(str,(i+1,arm,g,action,ease,harm,harm,flag)))))
    return rows

def replay():
    cases={'flexible':'MEETS PROPOSED MARGINS','direction':'TARGET RULED OUT',
           'discomfort':'TARGET RULED OUT','missing':'INCONCLUSIVE','flag':'HOLD FOR REVIEW'}
    for case,want in cases.items():
        print('SYNTHETIC',case)
        sample=synthetic(case)
        result,bounds=audit(sample,len(sample))
        assert result==want
        if case=='direction':
            assert bounds['stay'][1]<0<bounds['switch'][0]
    for bad in ([sample[0]]*2,[dict(sample[0],arm='')],[dict(sample[0],after='11')]):
        try: audit(bad,len(bad),False)
        except ValueError: continue
        raise AssertionError('Bad input accepted')
    print('PASS')

if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('csv_path',nargs='?')
    p.add_argument('--n',type=int)
    opt=p.parse_args()
    if opt.csv_path is None and opt.n is None:
        if not __debug__: raise RuntimeError('Enable assertions')
        replay()
    elif opt.csv_path is None or opt.n is None:
        p.error('Supply both a path and a fixed roster size')
    else:
        with open(opt.csv_path,newline='',encoding='utf-8-sig') as f:
            reader=csv.DictReader(f)
            if reader.fieldnames!=FIELDS: raise ValueError('Invalid columns')
            audit(list(reader),opt.n)
