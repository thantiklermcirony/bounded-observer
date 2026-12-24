"""Exact tests of finite comparison networks. No measured frequencies."""
from fractions import Fraction as F
from math import sqrt
import numpy as np

def ports(x):
    small=min(x,1-x)
    carry=int(x>F(1,2))
    t=2*x-carry
    a=(small,small,1-2*small)
    assert sum(a)==1 and min(a)>=0
    assert t==(1-a[2] if carry==0 else a[2])
    return a,carry,t
def network(x):
    seen={}
    while x not in seen:
        seen[x]=len(seen)
        x=ports(x)[-1]
    return list(seen),seen[x]
def rule(x,k):
    return x**k/(x**k+(1-x)**k)
def check(graph,p):
    delta=res=F(0)
    for x in graph:
        (a,b,c),bit,t=ports(x)
        assert t in p
        delta=max(delta,abs(p[x]-x))
        res=max(res,abs(2*p[x]-p[t]-bit))
        if a:
            g=np.array([[1,-1,0],[1,1,0],[0,0,sqrt(2)]])/sqrt(2)
            amp=g@np.sqrt(np.array([a,b,c],float))
            assert np.max(abs(amp**2-[0,float(2*a),float(c)]))<1e-13
    assert delta<=res
    return delta,res
size=0
for n in range(1,81):
    graph=[F(j,n) for j in range(n+1)]
    for k in range(1,5):
        check(graph,{x:rule(x,k) for x in graph})
    size+=len(graph)
print('Closed grids, denominators 1..80, nodes',size,'power laws 1..4 passed residual bound')
G,l=network(F(1,5))
print('Orbit',', '.join(map(str,G)),'returns to index',l)
for k in (1,2,3):
    a,b=check(G,{x:rule(x,k) for x in G})
    print('power',k,'largest error',a,'largest residual',b)
    assert bool(k-1)==bool(b)
eps=F(1,100)
assert check(G,{x:x+eps for x in G})==(eps,eps)
print('Uniform one-sided offset saturates the abstract residual bound on this graph.')
# Honest tagged chance can depend on the rest if isolation fails.
x=F(1,5)
a,b,c=ports(x)[0]
binary=rule(a,2)
ternary=a*a/(a*a+b*b+c*c)
print('Squared-weight alternative, same tag in binary and ternary settings',binary,ternary)
assert binary!=ternary
# Approximate geometry residual enters additively.
r=F(314159265,10**9)
for n in [4,8,16,32]:
    z=r
    for _ in range(n):z=ports(z)[-1]
    low=r-z/2**n
    assert low<=r<=low+F(1,2**n)
    print('Steps %2d, endpoint-only uncertainty width %.12g'%(n,2**(-n)))
# Enumerate the full joint return weights. Each event is a tagged output.
from itertools import product
h=F(3,5)
c=F(4,5)
m=F(1,2)
def signs():
    return (-1,1)
def fixed(axis):
    return lambda s:[(m,m*i*axis[0],m*i*axis[1],i) for i in signs()]
rules={'X':fixed((1,0)),'Y':fixed((0,0)),'Z':fixed((0,1)),
       'late':lambda s:fixed((s*h,c))(s),
       'early':lambda s:[(F(53,162),-F(14,81),F(5,18)*i,i) for i in signs()]
                  +[(F(28,81),F(28,81),F(0),s)]}
targets=set()
for name,scheme in rules.items():
    cells=[]
    win=0
    for s,y in product(signs(),repeat=2):
        for w,x,z,guess in scheme(s):
            weight=sum(m*(1+h*s*r)*m*(1+h*y*r)*m*(w+c*x+h*z*r) for r in signs())
            assert weight>=0
            cells.append(weight)
            if guess==y:win+=weight
    assert sum(cells)==1
    targets.update(cells)
    print('Joint table',name,len(cells),'events, fixed-decoder win',win)
    if name=='early':assert win==F(89,125)
    if name=='late':assert win==F(913,1250)
print('Distinct full joint weights',len(targets))
nodes=set()
for x in targets:
    nodes.update(network(x)[0])
assert check(nodes,{x:x for x in nodes})==(0,0)
print('Union of successor graphs',len(nodes),'nodes, largest denominator',max(x.denominator for x in nodes))
# A second certificate uses unequal splits and one common denominator.
from math import lcm
from collections import Counter
from pathlib import Path
import sys
d=lcm(*(x.denominator for x in targets))
keys=sorted([int(x*d) for x in targets])
def graph(ends,method):
    nodes=set(ends)
    todo=list(nodes)
    G={}
    while todo:
        i=todo.pop()
        if i==1:continue
        if method=='power':
            a=1<<((i-1).bit_length()-1)
        else:a=i//2
        G[i]=(a,i-a)
        for j in G[i]:
            if j not in nodes:
                nodes.add(j)
                todo.append(j)
    return dict(sorted(G.items()))
def cert(G):
    weights={1:Counter({1:1})}
    for i,(a,b) in G.items():
        weights[i]=weights[a]+weights[b]+Counter({i:1})
    bounds=[]
    for j in keys:
        C={i:weights[j][i]-F(j,d)*weights[d][i] for i in G}
        test=Counter()
        for i,(a,b) in G.items():
            test[i]+=C[i]
            test[a]-=C[i]
            test[b]-=C[i]
        assert all(test[i]==(1 if i==j else -F(j,d) if i==d else 0) for i in [1]+list(G))
        bounds.append(sum(map(abs,C.values())))
    return max(bounds)
for kind in ['halves','power']:
    G=graph(keys+[d],kind)
    K=cert(G)
    print(kind,'common denominator',d,'splits',len(G),'largest L1 residual multiplier',K,'%.5f'%K)
csv='sum,left,right,requested,denominator\n'+''.join(f'{i},{a},{b},{int(i in keys)},{d}\n' for i,(a,b) in G.items())
p=Path(__file__).with_name('splits.csv')
if '--write' in sys.argv:p.write_text(csv,encoding='utf8',newline='\n')
assert p.read_text(encoding='utf8')==csv
