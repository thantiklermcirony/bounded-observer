"""Exact interval comparisons on the supplied cell bounds.
Usage: python -B windows.py [measurements.csv]. No files are changed.
"""
from fractions import Fraction as F
from pathlib import Path
from collections import namedtuple
import csv, io, sys
C=namedtuple('C','window dt area_lo area_hi rate_lo rate_hi speed2_lo speed2_hi')
def read(data):
    rows=csv.reader(io.StringIO(data))
    if tuple(next(rows))!=C._fields:raise ValueError("Column names or order")
    out={k:[] for k in ('I','J','K')}
    for x in rows:
        r=C(x[0],*map(F,x[1:]))
        if not (r.dt>0 and 0<r.area_lo<=r.area_hi and 0<r.rate_lo<=r.rate_hi
                and 0<r.speed2_lo<=r.speed2_hi<=1):raise ValueError("Bad interval")
        out[r.window].append(r)
    for i,j in [('I','J'),('J','K')]:
        if max(r.area_hi for r in out[i])>=min(r.area_lo for r in out[j]):
            raise ValueError("Need separated area intervals")
    return list(out.values())
def mean(rows,fn):
    return sum(r.dt*fn(r) for r in rows)/sum(r.dt for r in rows)
def measured(i,j,kind):
    lo=lambda rows:mean(rows,lambda r:getattr(r,kind+'_lo'))
    hi=lambda rows:mean(rows,lambda r:getattr(r,kind+'_hi'))
    return lo(j)/hi(i),hi(j)/lo(i)
def model(i,j,p,upper):
    f=lambda a:a/(1+p*(a-1))
    return mean(j,lambda r:f(r.area_hi if upper else r.area_lo))/mean(i,lambda r:f(r.area_lo if upper else r.area_hi))
def invert(i,j):
    yl,yh=measured(i,j,'rate')
    if yh<1 or yl>model(i,j,F(0),True):return None
    def root(y,hi):
        lo,r=F(0),F(1)
        for _ in range(34):
            m=(lo+r)/2
            if model(i,j,m,hi)>y:lo=m
            else:r=m
        return r if hi else lo
    return root(yh,False),root(yl,True)
def compare(a,b):return max(a[0],b[0])<=min(a[1],b[1])
def show(z):
    # Decimal outer enclosure, with integers to avoid rounding inwards.
    d=10**7
    return "[%.7f, %.7f]"%(int(z[0]*d)/d,-((-z[1]*d)//1)/d)
def check(data):
    i,j,k=data
    bounds=invert(i,j)
    per=measured(i,k,'speed2')
    obs=measured(i,k,'rate')
    print('Rate I to J',show(measured(i,j,'rate')))
    print('Rate I to K',show(obs),'    speed squared ratio',show(per))
    if bounds is None:
        print('Calibration impossible for these bounds.')
        return False
    lo,hi=bounds
    target=model(i,k,hi,False),model(i,k,lo,True)
    print('First two windows only, reference squared speed under saturation',show(bounds))
    print('Predicted I to K',show(target))
    print('Held-out rate intervals overlap:',compare(obs,target))
    print('Held-out speed intervals overlap:',compare(per,target))
    print('Weak-signal ordering excluded by intervals:',per[1]<obs[0])
    if not compare(obs,per):print('Saturation equality excluded by direct ratio comparison.')
    return compare(obs,target) and compare(per,target) and compare(obs,per)
def simulate():
    from contextlib import redirect_stdout
    import runpy
    with redirect_stdout(io.StringIO()):
        trial=runpy.run_path(str(Path(__file__).with_name('clock.py')))['trial']
    obs=trial(300)
    data=[','.join(C._fields)]
    for key,start in zip('IJK',(0,105,210)):
        for n in range(start,start+90):
            A,v,f=obs[n]
            B,u,g=obs[n+1]
            w=(g-f)*2400*(1/u+1/v)
            b=.5*(A/(1+A)+B/(1+B))
            data.append(key+',1,'+','.join('%.7f'%z for z in
               (A-.00001,B+.00001,w-.0002,w+.0002,b-.00005,b+.00005)))
    return '\n'.join(data)+'\n'
if __name__=='__main__':
    if len(sys.argv)>1:
        check(read(Path(sys.argv[1]).read_text(encoding='utf-8-sig')))
    else:
        data=Path(__file__).with_name('trial.csv').read_text(encoding='utf8')
        assert data==simulate()
        obs=read(data)
        assert check(obs)
        lo,hi=invert(*obs[:2])
        assert lo<F(1,2)<hi
        print('Negative control. Multiply only the last signal rate by 1.025.')
        altered=[r._replace(rate_lo=r.rate_lo*F(41,40),rate_hi=r.rate_hi*F(41,40)) for r in obs[2]]
        assert not check([*obs[:2],altered])
        print('Calibration inputs untouched. Exact rational interval comparisons passed.')
