"""Read only elapsed times and calibrated echo factors.
Usage: python audit.py times.csv verdicts.csv
Each reported interval uses rational arithmetic on the input decimal
strings. Display values are rounded. Factors D are treated as given.
"""
from fractions import Fraction as F
import csv,sys
from pathlib import Path


class I:
    def __init__(self,low,high=None):
        self.lo=F(low)
        self.hi=F(low if high is None else high)
        if self.lo>self.hi: raise ValueError("inverted interval")
    def __add__(self,j):
        j=iv(j)
        return I(self.lo+j.lo,self.hi+j.hi)
    __radd__=__add__
    def __neg__(self): return I(-self.hi,-self.lo)
    def __sub__(self,j): return self+-iv(j)
    def __rsub__(self,j): return -self+j
    def __mul__(self,j):
        j=iv(j)
        products=[a*b for a in (self.lo,self.hi) for b in (j.lo,j.hi)]
        return I(min(products),max(products))
    __rmul__=__mul__
    def __truediv__(self,j):
        j=iv(j)
        if j.lo<=0: raise ValueError("denominator is unresolved")
        return self*I(1/j.hi,1/j.lo)
    def __rtruediv__(self,j):return iv(j)/self
    def overlaps(self,j):return self.hi>=j.lo and j.hi>=self.lo
    def bounds(self):return float(self.lo),float(self.hi)


def iv(j):
    return j if isinstance(j,I) else I(j)


def test(name,records):
    t=[{} for _ in range(3)]
    z=[None]*3
    for r in records:
        i=int(r['station']);k=r['route']
        if i not in range(3) or k not in ('FF','PF','FP','PP') or k in t[i]:
            raise ValueError("invalid or duplicate record")
        w=F(r['far_time'])-F(r['near_time'])
        e=2*F(r['max_error'])
        if w<=e or e<0:raise ValueError("unresolved flight time or negative error")
        t[i][k]=I(w-e,w+e)
        D=F(r['D_from_0'])
        if z[i] is not None and z[i]!=D:raise ValueError("inconsistent clock factor")
        z[i]=D
    if len(records)!=12 or not (z[0]==1<z[1]<z[2]):
        raise ValueError("need three ordered stations with calibrated factors")
    D,Q=z[1:]
    r,s,f=[j['PF']/j['FP'] for j in t]
    ratio=s/r
    cl=all((j['PF']+j['FP']).overlaps(j['FF']+j['PP']) for j in t)
    # If U or V is inferred from a pure fast route it must also scale
    # consistently across all three stations, including the fitted two.
    xs=[(1-j['FF']/j['PF'])/k for j,k in zip(t,z)]
    ys=[(1-j['FF']/j['FP'])*(k/D) for j,k in zip(t,z)]
    ok=all(max([0]+[b.lo for b in axis])<=min([b.hi for b in axis])
           for axis in (xs,ys))
    H=D*D*s-r
    pred=None
    if H.lo>0:
        x=(D*(s-1)-(r-1))/H
        y=(D*s-r-(D-1)*r*s)/H
        if (1-Q*x).lo>0:
            pred=(1-D*y/Q)/(1-Q*x)
    third='unresolved' if pred is None else 'consistent' if pred.overlaps(f) else 'reject'
    if not cl: status='reject_sum'
    elif third=='reject':status='reject_forecast'
    elif not ok or ratio.hi<1: status='reject_scaling'
    elif third=='unresolved': status='unresolved'
    elif ratio.lo>1:status='gap'
    else:status='no_resolved_gap'
    bound=(ratio.hi-1)/(D*ratio.hi-1) if status in ('gap','no_resolved_gap') else None
    return [name,status,*ratio.bounds(),cl,ok,third,
            *(pred.bounds() if pred else ('','')),*f.bounds(),float(bound) if bound is not None else '']


def run(src,dst):
    if Path(src).resolve()==Path(dst).resolve():raise ValueError("Use a different output path")
    with open(src,encoding='utf-8-sig',newline='') as stream:
        data=list(csv.DictReader(stream))
    cases=list(dict.fromkeys(r['scenario'] for r in data))
    if not cases:raise ValueError('No timing records')
    rows=[test(n,[r for r in data if r['scenario']==n]) for n in cases]
    with open(dst,'w',newline='') as out:
        w=csv.writer(out)
        w.writerow(['scenario','status','T_low','T_high','sum_ok','scaling_ok','forecast_status',
                    'forecast_low','forecast_high','measured_low','measured_high','bound'])
        w.writerows(rows)
    for r in rows:print(r[0],r[1])
    if len(sys.argv)==1:
        assert [r[1] for r in rows]==['no_resolved_gap','gap','gap','gap','gap',
                                     'reject_forecast','reject_sum','reject_scaling']
        print("PASS  8 timing audits from durations alone with external D factors.")


if __name__=='__main__':
    if not __debug__:raise RuntimeError("Enable assertions")
    if len(sys.argv)==1:run('times.csv','verdicts.csv')
    elif len(sys.argv)==3:run(*sys.argv[1:])
    else:raise SystemExit("Usage: python audit.py input.csv output.csv")
