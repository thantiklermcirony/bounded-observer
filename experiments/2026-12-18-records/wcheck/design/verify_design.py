"""Check the exported lists and illustrative detector with standard-library arithmetic.
Run python -B verify_design.py in this directory. No network or hardware calls.
The frozen scale values below are copied from the job-centred fit, not reestimated.
"""
from collections import Counter
import csv
from decimal import Decimal as D, getcontext
from itertools import permutations,product
from pathlib import Path
getcontext().prec=50
here=Path(__file__).resolve().parent
def read(name):
    with (here/name).open(newline='') as f:return list(csv.DictReader(f))
rows=read('proposed_lists.csv')
checks={(r['schedule'],int(r['target'])):r for r in read('checks.csv')}
models={r['schedule']:r for r in read('model_example.csv')}
assert [int(r['position_0_based']) for r in rows]==list(range(200))
a,b,d=map(D,('0.11075895939561098','0.6949894994921636','0.046915543548305176'))
L=(2-D(2).sqrt())/4
p=list(map(D,['.25','.5','1','.75',L,'.5','.25','.75','1',L,
              '1','.75','.25','.5',1-L,'.75','1','.5','.25',1-L]))
R=range(20)
H=[q>D('.5') for q in p]
m=sum(p)/20
g=sum(t for t,h in zip(p,H) if h)/10-m
assert abs(m-D('.6'))<D('1e-45')
c=[u*v for u in [1,-1,1,-1] for v in [1,-1,1,-1,0]]
def determinant(t):
    z=D(0)
    for q in permutations(range(5)):
        term=D(1)
        for i in range(4):term*=t[5*i+q[i]]
        count=sum(q[i]>q[j] for i in range(5) for j in range(i+1,5))
        z+=(-1)**count*term
    return z
zero=D('1e-43')
assert abs(determinant(p))<zero
for s in R:
    t=p.copy(); t[s]+=1
    assert abs(determinant(t)-D(c[s])/16)<zero
def response(u,t):return a+b*t+d*(p[u]-m)
for u in R:
    assert 0<=response(u,0)<=response(u,1)<=1
    assert abs(determinant([response(u,t) for t in p]))<zero
edges={};tables={}
for name,sign in [('balanced_A',0),('balanced_B',0),('plus',1),('minus',-1)]:
    x=[int(r[name]) for r in rows]
    assert Counter(x)==Counter({j:10 for j in R})
    edges[name]=Counter(zip([x[-1]]+x[:-1],x))
    assert len(edges[name])==200
    y=[]
    for s in R:
        ix=[j for j,t in enumerate(x) if s==t]
        prev=[x[j-1] for j in ix];nxt=[x[(j+1)%200] for j in ix]
        incoming=sum(H[u] for u in prev)
        outgoing=sum(H[u] for u in nxt)
        lag2=sum(H[x[j-2]] for j in ix)
        before=sum(p[u] for u in prev)/10
        after=sum(p[u] for u in nxt)/10
        assert incoming==5+5*sign*c[s] and outgoing==lag2==5
        assert abs(before-(m+sign*g*c[s]))<zero and abs(after-m)<zero
        if sign==0:
            for group in [prev,nxt]:assert Counter([p[u] for u in group]*2)==Counter(p)
        z=checks[name,s]
        assert list(map(int,[z[k] for k in ['incoming_high','outgoing_high','high_two_back']]))==[incoming,outgoing,lag2]
        for k,v in [('incoming_mean',before),('outgoing_mean',after)]:
            assert abs(D(z[k])-v)<D('1e-11')
        y.append(sum((1-p[s])*response(u,0)+p[s]*response(u,1) for u in prev)/10)
    tables[name]=y
    w=determinant(y)
    assert abs(w-sign*g*d*b**3)<zero
    for k in ('analytical_W','synthetic_W'):assert abs(D(models[name][k])-w*100000)<D('1e-8')
    assert abs(D(models[name]['score'])-sign*g*16)<D('1e-9')
    print(name,'distinct cyclic links',len(edges[name]),'W times 100000',float(w*100000))
for f,s in [('balanced_A','balanced_B'),('plus','minus')]:
    assert edges[f]+edges[s]==Counter(product(R,R))
    assert abs(determinant([(x+y)/2 for x,y in zip(tables[f],tables[s])]))<zero
print('Detector probabilities for inputs 0 and 1 within',float(min(response(u,0) for u in R)),float(max(response(u,1) for u in R)))
print('Both complementary pairs contain every ordered label transition once, including self-loops.')
