"""Pairing-free, within-block rank test. No fitting. See README.md."""
import json,math
from itertools import permutations,product
from fractions import Fraction as F
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
samples=json.loads((ROOT/'Evidence/counts.json').read_text())['samples']
rows=[r for layout in samples.values() for r in layout if r['xy']==[9,3]]
T=np.array([r['short'] for r in rows],dtype=np.int64).reshape(3,200,20,4,4)
assert np.all(T.sum((3,4))==50)
for i,r in enumerate(rows):
    assert T[i].sum((0,1)).reshape(16).tolist()==r['four'][0]
perms=list(permutations(range(3)))
sgn=np.array([-1,1,1,-1,-1,1],dtype=np.int64)
def moments(D):
    # D holds counts by history and future. Every table totals <= 1000.
    assert np.min(D)>=0 and np.max(D.sum((1,2)))<=1000
    n=D.sum(2)
    m=n.min(1)
    # 6 and 36 disjoint terms. Each sum of absolute counts <= (1000/3)^6.
    nums=np.array([D[:,range(3),x] for x in perms])
    a=sum(s*v.prod(1) for s,v in zip(sgn,nums))
    b=sum(s*t*(v*(w-(np.array(i)==j))).prod(1)
          for s,v,i in zip(sgn,nums,perms) for t,w,j in zip(sgn,nums,perms))
    den=n.prod(1)
    den2=den*(n-1).prod(1)
    assert np.all(abs(a)<=den) and np.all(abs(b)<=den2)
    return list(zip(*(v.tolist() for v in [m,a,den,b,den2])))
def factors(row):
    m,a,d,b,e=row
    if not m:return 1,1,1
    z=math.isqrt(m-1)+1
    assert z*z>=m
    if m==1:b,e=0,1
    den=d*e*z*z
    x=m*a*e*z
    y=(m*(m-1)//2)*b*d
    assert den+y>=abs(x)
    return den+x+y,den-x+y,den
def combine(terms):
    A,B,Z=map(math.prod,zip(*terms))
    return F(A+B,2*Z)
def toy(groups):
    D=np.array([[np.bincount(g,minlength=3) for g in groups]])
    term=factors(moments(D)[0])
    m=min(map(len,groups))
    z=math.isqrt(m-1)+1
    pairs=list(product(*(permutations(g,m) for g in groups)))
    for s in [1,-1]:
        total=0
        for p in pairs:
            v=[sgn.tolist()[perms.index(j)] if len(set(j))==3 else 0 for j in zip(*p)]
            Z=sum(v)
            total+=z*z+s*z*Z+(Z*Z-sum(x*x for x in v))//2
        assert F(total,len(pairs)*z**2)==F(term[int(s<0)],term[2])
for g in [([0],[1],[2]),([1,1],[1,2,1],[0,0,1]),([0,1,2],[0,0,1,2],[2,2,0])]:toy(g)
print('All explicit permutations of three small examples agree with the moment formula.')
family=math.comb(12,3)*20*17*4*6
# Exploratory allowance for the block widths and betting choices considered.
penalty=family*5*10
for width in [1000,500,250,100,50]:
    raw=T.reshape(-1,width//50,4,4).sum(1)
    D=raw[:,[0,2,3]].copy()
    D[:,:,2]+=D[:,:,3]
    tab=moments(D[:,:,:3])
    parts=[factors(v) for v in tab]
    E=combine(parts)
    cut=len(parts)//3
    neg=sum(v[0] for v in tab)
    bound=min(F(1),penalty/E)
    print('Width %4d  matched triples %4d   log10(E) %.5f   adjusted bound %.6g'%(width,neg,math.log10(E),float(bound)))
    print('  log10 E per layout (descriptive only)',*[round(math.log10(combine(parts[k*cut:(k+1)*cut])),4) for k in range(3)])
    if width==1000:
        assert F(penalty,1)/E<F(1,1000)
        assert len(tab)==600
        print('  Mean over pairings, negative minus positive %.8f'%sum(m*a/d for m,a,d,_,_ in tab))
print('Family',family,'times 5 partitions and 10 analysis choices =',penalty)
# Negative control. Uniform random cyclic relabeling common to the block.
toyM=np.zeros((3,3,3),int)
for k in range(3):
    for i in range(3):toyM[k,i,(i+k)%3]=16
assert (toyM.sum(0)==16).all()
ev=combine([factors(moments(toyM)[0])]*30)
assert all(factors(r)==factors(moments(toyM)[0]) for r in moments(toyM))
assert ev>10**20
print('Shared-offset control: rank-one one-shot law, dependent shots, log10 E %.5f'%math.log10(ev))
