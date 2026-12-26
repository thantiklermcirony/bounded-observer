"""Retrospective interval test on the pion rows of MILC Table 6. No confidence model."""
from fractions import Fraction as F
import csv,math
from pathlib import Path
rows=list(csv.DictReader(Path(__file__).with_name('Table6.csv').open(encoding='ascii')))
def vec(r):return tuple(int(r[k]) for k in ['n1','n2','n3'])
def half(r):return F(1,2*10**len(r['c2'].split('.')[1]))
def test(rs,tol):
    def box(r):
        y=F(r['c2'])
        e=tol*F(r['c2_error'])+half(r)
        assert e<y
        return y-e,y+e
    lo=[];hi=[];feasible=[]
    for i in range(1,4):
        a,b=box(rs[i])
        c,d=box(rs[i+3])
        lo.append(c/b);hi.append(d/a)
        feasible.append(c<=b and a<=d)
    return lo,hi,feasible
for action in ['KS','Naik']:
    rs=[r for r in rows if r['action']==action]
    assert len(rs)==7
    for j,r in enumerate(rs[1:]):
        k2=sum(x*x for x in vec(r))*(2*math.pi/16)**2
        e0=float(rs[0]['aE'])
        v=float(r['aE'])
        assert abs((v*v-e0*e0)/k2-float(r['c2']))<.0007
    print(action)
    for i in range(1,4):
        r,s=rs[i],rs[i+3]
        assert vec(s)==tuple(x*2 for x in vec(r))
        scale=(abs(F(r['c2'])-F(s['c2']))-half(r)-half(s))/(F(r['c2_error'])+F(s['c2_error']))
        print(' ',vec(r),'ratio %.6f   minimum box multiplier for equality %.5f'%(float(F(s['c2'])/F(r['c2'])),float(scale)))
    for k in (1,2,3):
        lo,hi,ok=test(rs,F(k))
        match=max(lo)<=min(hi)
        print(' ',k,'x   unchanged directions',sum(ok),'of 3   common factor %.6f to %.6f   possible'%(float(max(lo)),float(min(hi))),match)
        assert match==((action=='Naik' and k>=2) or (action=='KS' and k>=3))
        assert ok[:2]==[False,False]
    l,r=F(0),F(5)
    for _ in range(52):
        x=(l+r)/2
        lo,hi,_=test(rs,x)
        if max(lo)<=min(hi):r=x
        else:l=x
    print('  common-factor box threshold %.6f'%float(r))
