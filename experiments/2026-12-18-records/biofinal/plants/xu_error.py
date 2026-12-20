"""Worst-case precision with complete coverage. LP only proposes feasible profiles.
The exact checks use fractions; no numerical optimality claim is needed."""
import csv
from collections import defaultdict
from fractions import Fraction as Q
from check_rates import ROOT,save,absK
from scipy.optimize import linprog
import numpy as np
K=Q('2.725');T=Q('0.5')
def data():
    rows=defaultdict(dict)
    for r in csv.DictReader((ROOT/'xu2021.csv').open()):
        rows[r['condition']][int(r['grass_n'])]=Q(r['total_dry_g_per_pot'])
    return rows
def upper_safe(y):
    eps=[(T+y[10]-v)/2 for i,v in y.items() if i!=10]
    eps.extend((T+y[10]-(K+y[i-1]+y[i+1])/2)/(1 if abs(i-10)==1 else 2) for i in range(1,13,2))
    return max(T/2,min(eps))
def pair(y,e,b):
    I=np.eye(27);A=[];rhs=[]
    for j,a in enumerate([10,b]):
        z=I[j*13:j*13+13]
        for t in np.diff(z,2,axis=0):
            A.extend([t,-t]);rhs.extend([K,K])
        for i in range(13):
            if i!=a:A.append(z[i]-z[a]+I[-1]);rhs.append(0)
            if i in y:A.extend([z[i],-z[i]]);rhs.extend([y[i]+e,e-y[i]])
    for i in range(1,13,2):
        t=I[i]-I[13+i];A.extend([t,-t]);rhs.extend([2*e,2*e])
    r=linprog(-I[-1],A_ub=A,b_ub=np.array(rhs,float))
    if not r.success:return None
    v=[Q(float(t)).limit_denominator(1000000) for t in r.x]
    f,g,d=v[:13],v[13:26],v[-1]
    assert min(v)>=0 and max(absK(f),absK(g))<=K
    assert all(abs(z[i]-y[i])<=e for i in y for z in [f,g])
    assert all(abs(f[i]-g[i])<=2*e for i in range(1,13,2))
    assert all(z[a]-z[i]>=d for z,a in [(f,10),(g,b)] for i in range(13) if i!=a)
    return d,f,g

if __name__=='__main__':
    out=[];records=[]
    for name,y in data().items():
        e0=upper_safe(y);e1=e0+Q('0.1')
        for b in [9,11,8,12,7,6,5,4,3,2,1,0]:
            p=pair(y,e0,b);q=pair(y,e1,b)
            if p and q and p[0]>=T and q[0]>T:
                for e,(d,f,g) in [(e0,p),(e1,q)]:
                    records.append(dict(condition=name,e=str(e),rival=b,margin=str(d),**{f'{s}{i}':str(v) for s,a in [('f',f),('g',g)] for i,v in enumerate(a)}))
                out.append(dict(condition=name,max_error=e0,rival=b,margin0=p[0],error1=e1,margin1=q[0]))
                print(name,e0,b,p[0],q[0])
                break
        else: raise AssertionError(name)
    save('pairs.csv',records);save('thresholds.csv',out)
