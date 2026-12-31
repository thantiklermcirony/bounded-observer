"""Fixed R529 test. Usage: python judge.py [completed.csv]. Default is synthetic checks."""
import csv
import math
import random
import sys
from collections import Counter,defaultdict
from unknown import tests
fields='run mode pair mask u v i h ref left right'.split()

def need(ok,reason):
    if not ok: raise ValueError(reason)

def evaluate(rows):
    counts=Counter()
    shifted=defaultdict(list)
    logs=[0.,0.,0.]
    for ix,row in enumerate(rows,1):
        need(len(row)==len(fields),'column count')
        run,mode,pair,mask,u,v,i,h,r,a,b=row
        need(run==ix,'run id must count all attempts in order')
        need(all(x in (-1,1) for x in (r,a,b)),'only scored signs are permitted')
        if mode in (0,1):
            need(0<=mask<8 and 0<=u<8 and 0<=v<8 and (i,h)==(-1,-1),'mask inputs')
            z=mask^u^v
            if mode==0:
                need(pair==z==0,'additive trial')
                counts['add']+=1
                counts['failure']+=r*a*b<0
            else:
                need(1<=pair<=2000 and z>0,'offset pair')
                shifted[pair].append((z,r*a*b))
        elif mode==2:
            need((pair,mask,u,v)==(0,1,-1,-1) and 0<=i<=2 and h in (0,1),'response trial')
            counts['active']+=1
            F=int(r<0)
            L=int(a*b!=(-1)**(F*h))
            for j,(c,d,l) in enumerate(tests):
                value=1+l*(c*(1-F)+d*F-12*L)
                need(value>=0,'negative factor')
                logs[j]+=math.log(value) if value else -math.inf
        else:raise ValueError('unknown mode')
    need(counts['add']==1000 and counts['active']==600,'attempt counts')
    need(len(shifted)==2000,'paired sample count')
    plus=0
    for pairs in shifted.values():
        need(len(pairs)==2 and pairs[0][0]==pairs[1][0],'offset pair mismatch')
        plus+=pairs[0][1]==pairs[1][1]
    # A tiny margin makes decisions more conservative at numerical equality.
    # Row 1 is diagnostic only. Rows 2 and 3 control the combined null.
    yes=counts['failure']<=9 and plus<=1057 and min(logs[1:])>math.log(100)+1.e-9
    return counts['failure'],plus,tuple(round(x,5) for x in logs),yes

def fake(seed,kind):
    rng=random.Random(seed)
    def mask_answer(x,j):return (-1)**((x&j).bit_count())
    def word():
        return 0 if kind=='fixed' else rng.randrange(8)
    rows=[]
    def xor(mode,pair,z,x):
        s,t=rng.randrange(8),rng.randrange(8)
        m=s^t^z
        r,a,b=[mask_answer(x,j) for j in (m,s,t)]
        rows.append([mode,pair,m,s,t,-1,-1,r,a,b])
    for _ in range(1000):
        xor(0,0,0,word())
    for pair in range(1,2001):
        z=rng.randrange(1,8)
        x=word()
        xor(1,pair,z,x)
        xor(1,pair,z,x if kind=='copied' else word())
    for _ in range(600):
        i,h=rng.randrange(3),rng.randrange(2)
        r=mask_answer(word(),1)
        if r>0:
            a=b=1
        elif kind=='classical':
            a=(-1)**i
            b=(-1)**((i+h)%3)
        else:
            a=rng.choice([-1,1])
            b=a*(-1)**h*(-1 if rng.random()<(2-math.sqrt(3))/4 else 1)
        rows.append([2,0,1,-1,-1,i,h,r,a,b])
    rng.shuffle(rows)
    return [[i]+row for i,row in enumerate(rows,1)]

def check():
    for kind in ('ideal','fixed','classical','copied'):
        data=fake(529,kind)
        result=evaluate(data)
        print(kind,result)
        assert result[-1]==(kind=='ideal')
        if kind=='ideal':
            row=next(r for r in data if r[1]==2 and r[8]==1)
            row[-1]*=-1
            changed=evaluate(data)
            assert changed[2][0]==-math.inf and changed[-1]
            print('One branch-zero loss, row 1 vanishes, combined test still passes:',changed)
    def bad(rows):
        try:evaluate(rows)
        except ValueError:return
        raise AssertionError('accepted malformed data')
    bad(data[1:])
    bad(data[:-1])
    data[0][-1]=0
    bad(data)
    print('Malformed controls rejected. These are synthetic diagnostics only.')

if __name__=='__main__':
    if len(sys.argv)==1: check()
    elif len(sys.argv)==2:
        with open(sys.argv[1],encoding='utf-8-sig',newline='') as stream:
            rows=csv.reader(stream)
            need(next(rows)==fields,'header')
            answer=evaluate([list(map(int,row)) for row in rows])
        print('Zero-offset failures, equal pairs, log products (row 1 diagnostic only), joint criterion:',answer)
        print('Check design, independence, isolation and precommitment separately. See Trial.md.')
    else:raise SystemExit('python judge.py [completed.csv]')
