"""Fixed-design one-sided check. CSV cells: ns,route,pre,post,n,selected,zero.
route Gi with selected=n. Iz counts only reported ones. zero is among selected.
These scores are interpretable only under the sampling model in README.md.
"""
from fractions import Fraction as F
import csv, sys, math
from pathlib import Path
if not __debug__: raise RuntimeError('Enable assertions')
delays=range(1020,2021,40)
required={(t,g,i,j) for t in delays for g in ('Gi','Iz')
          for i in range(6 if g=='Gi' else 1) for j in range(6)}
fields='ns,route,pre,post,n,selected,zero'.split(',')
def readtable(lines):
    rd=csv.reader(lines)
    if next(rd)!=fields:raise ValueError('Expected '+','.join(fields))
    data={}
    for t,g,i,j,n,k,z in rd:
        key=int(t),g,int(i),int(j)
        n,k,z=int(n),int(k),int(z)
        if key not in required or key in data or not (n==1024 and 0<=z<=k<=n) or (g=='Gi' and k!=n):
            raise ValueError('Check row '+str(key))
        data[key]=k,z
    if data.keys()!=required:raise ValueError('Incomplete design')
    return data
def root(x):
    return F(math.isqrt(int(x*10**28))+1,10**14)
def score(data):
    if any(k==0 for k,z in data.values()):return 'INCONCLUSIVE, empty group'
    V=F(0)
    adj=F(0)
    rho=F(22,100)
    for t in delays:
        G=[[F(data[t,'Gi',i,j][1],1024) for j in range(6)] for i in range(6)]
        D=[[x-y for x,y in zip(G[i],G[i+3])] for i in range(3)]
        err=sum(((D[i][j]-D[i][j+3])/2-([F(94,100),F(-94,100),F(-94,100)][i] if i==j else 0))**2
               for i in range(3) for j in range(3))
        sq=sum(sum(row)**2 for row in D)/12
        if err>=F(94,1000)**2 or sq>=F(48,1000)**2:
            return 'INCONCLUSIVE, control check at '+str(t)
        part=[data[t,'Iz',0,j] for j in range(6)]
        w=[F(z,k)-sum(c)/6 for (k,z),c in zip(part,zip(*G))]
        adj-=sum(w)/6+rho*root(sum((w[j]-w[j+3])**2 for j in range(3))/12)
        V+=(1+rho*rho)*(F(1,min(k for k,z in part))+F(1,6144))/24
    ans='REJECT shared-qubit model' if adj>root(14*V) else 'INCONCLUSIVE'
    return ans+f', signed lower statistic {float(adj/26):.7f}, threshold {float(root(14*V)/26):.7f}'
def selftest():
    def fixture(low):
        yield ','.join(fields)
        for t,g,i,j in sorted(required):
            if g=='Gi':
                k=1024
                diff=(1 if i==j else -1 if i%3==j%3 else 0)
                z=512+(481 if i%3==0 else -481)*diff
            else:k,z=100,low
            yield f'{t},{g},{i},{j},1024,{k},{z}'
    data=readtable(fixture(50))
    assert score(data).startswith('INCONCLUSIVE, signed')
    assert score(readtable(fixture(39))).startswith('REJECT')
    assert score(readtable(fixture(75))).startswith('INCONCLUSIVE')
    data[1020,'Iz',0,1]=(0,0)
    assert 'empty group' in score(data)
    for malformed in [list(fixture(42))[:-1],list(fixture(42))+[list(fixture(42))[1]]]:
        try: readtable(malformed)
        except ValueError: pass
        else:raise AssertionError('Accepted malformed design')
    print('Six synthetic checks passed. No replication data collected.')
if __name__=='__main__':
    if len(sys.argv)!=2:raise SystemExit('Supply --self-test or a CSV path')
    if sys.argv[1]=='--self-test': selftest()
    else:
        with Path(sys.argv[1]).open(encoding='utf-8-sig',newline='') as f:
            print(score(readtable(f)))
        print('Interpret only after auditing trial dependence and calibration.')
