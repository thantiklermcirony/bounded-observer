"""Retrospective comparison. Numerical inputs are CC BY 4.0, Pompili et al.
(2021), 4TU.ResearchData, doi:10.4121/13600589.v3. See Delft.md.
"""
from pathlib import Path
import csv
import math
import itertools
import numpy as np

root=Path(__file__).resolve().parent
sign=np.array([1.,-1.,-1.,1.])


def clipped(mu,sd):
    # Moments of a normal variate clipped, rather than conditioned, to [0,1].
    a,b=-mu/sd,(1-mu)/sd
    phi=lambda x:math.exp(-.5*x*x)/math.sqrt(2*math.pi)
    tail=lambda x:.5*math.erfc(x/math.sqrt(2))
    prob=tail(a)-tail(b)
    first=mu*prob+sd*(phi(a)-phi(b))+tail(b)
    second=(mu**2+sd**2)*prob+2*mu*sd*(phi(a)-phi(b))
    second+=sd**2*(a*phi(a)-b*phi(b))+tail(b)
    return first,math.sqrt(max(0,second-first**2))


def joint(a,b,c,d):
    def mat(x,y):
        return np.array([[x,1-y],[1-x,y]])
    return np.kron(mat(a,b),mat(c,d))


def stats(pop,n,link):
    pars=[(float(m[k]),float(m['u_'+k])) for m in settings if m['link']==link
          for k in ['F0','F1']]
    assert len(pars)==4
    inv=np.linalg.inv(joint(*(x for x,e in pars)))
    v=sign@inv
    moments=[clipped(x,e) for x,e in pars]
    values=[]
    for eps in itertools.product((-1,1),repeat=4):
        M=joint(*(x+y*z for (x,y),z in zip(moments,eps)))@pop
        avg=v@M
        values.append((avg,(v*v)@M/n+(1-1/n)*avg**2))
    mean,m2=np.mean(values,axis=0)
    return sign@pop,mean,np.sqrt(m2-mean**2)


settings=list(csv.DictReader((root/'settings.csv').read_text('utf8').splitlines()))
rows=list(csv.DictReader((root/'delft.csv').read_text('utf8').splitlines()))
assert len(rows)==27 and len(settings)==6
data={}
for row in rows:
    pop=np.array([float(row['p'+a]) for a in ('00','01','10','11')])
    n=int(row['events'])
    assert abs(pop.sum()-1)<1e-9 and pop.min()>=0 and n>0
    sample=row['sample']
    data.setdefault(sample,{})[row['axis']]=(pop,n,stats(pop/pop.sum(),n,sample[:2]))
for a in ['XX','YY','ZZ']:
    total=sum(data['AC'+h][a][1] for h in ['00','01','10','11'])
    assert total==data['ACall'][a][1]
print('Delft aggregate data. AB and BC direct, AC swapped. AC all overlaps its four subgroups.')
print('Sample      x         z        min t     max t     observed -y   guard   memory ceiling')
for name,table in data.items():
    x,_,sx=table['XX'][2]
    z,_,sz=table['ZZ'][2]
    low,high=abs(x+z)-1,1-abs(x-z)
    # Three model SD per axis. This is a sensitivity calculation only.
    guard=abs(x)+abs(z)-1-3*(sx+sz)
    y,_,sy=table['YY'][2]
    assert low<=-y<=high
    p=lambda a,b:(1+a*x+b*z-a*b*y)/4
    ceiling=.5+sum(math.sqrt(p(1,b)*p(-1,b)) for b in [-1,1])
    assert .5-1e-10<=ceiling<=1+1e-10
    print(f'{name:6} {x:9.5f} {z:9.5f} {low:9.5f} {high:9.5f} {-y:12.5f} {guard:9.5f} {ceiling:11.5f}')
print('Model SD by basis. The last two columns use the authors\' target signs.')
print('Sample   XX SD     YY SD     ZZ SD      Fidelity     SD if uncorrelated')
for name,table in data.items():
    x,y,z=[table[a][2][0] for a in ['XX','YY','ZZ']]
    sd=[table[a][2][2] for a in ['XX','YY','ZZ']]
    F=(1+x-y+z)/4 if name[:2]=='AC' else (1+(-1)**int(name[-1])*(x+y)-z)/4
    print(f'{name:6} {sd[0]:8.5f}  {sd[1]:8.5f}  {sd[2]:8.5f}     {F:8.5f}        {np.linalg.norm(sd)/4:8.5f}')
print('No protocol score is inferred from the observed Y axis. Bounds require common Pauli axes.')
