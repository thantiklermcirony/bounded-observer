"""Read signed frequency intervals on the seven- or ten-setting design.
Standard Python. No numerical tolerance beyond the supplied absolute errors.
Use python spectra.py input.csv results.csv. Example step size delta = 1.
"""
from fractions import Fraction as Q
import csv
import sys
from pathlib import Path

seven=['000','100','010','001','110','101','011']
extra=['-100','0-10','00-1']
settings=seven+extra
pairs=[(0,1),(0,2),(1,2)]

def read(path):
    cases={}
    with Path(path).open(encoding='utf-8-sig',newline='') as o:
        for r in csv.DictReader(o):
            case=cases.setdefault(r['case'],{})
            if r['setting'] not in settings: raise ValueError('Unknown setting')
            spec=case.setdefault(r['setting'],{})
            label=r['mode']
            if not label or label in spec: raise ValueError('Missing or duplicate mode')
            e=Q(r['frequency']); err=Q(r['max_error'])
            if err<0: raise ValueError('Negative error')
            spec[label]=(e-err,e+err)
    return cases

def inspect(case):
    if set(case)!=set(seven) and set(case)!=set(settings):
        raise ValueError('Supply the seven base points or all ten points')
    dim=len(case['000'])
    if any(len(modes)!=dim for modes in case.values()) or dim<2:
        raise ValueError('Incomplete spectrum')
    exact=True
    mean={};sq={}
    for x in settings:
        if x not in case:continue
        spec=list(case[x].values())
        if any(l<=0<=u for l,u in spec):return ['unresolved_sign',x]
        low=[p for p in spec if p[1]<0]
        high=[p for p in spec if p[0]>0]
        if not low or not high:return ['outside_model',x]
        if len(low)!=len(high):return ['reject_multiplicity',x]
        for group in (low,high):
            if max(l for l,u in group)>min(u for l,u in group):
                return ['reject_split',x]
        if any(l!=u for l,u in spec):exact=False
        a,b=low[0][0],high[0][0]
        mean[x]=(b+a)/2
        sq[x]=((b-a)/2)**2
    if not exact:return ['unresolved_width','']
    # Seven exact tests decide equality GIVEN a single physical pencil
    # of the class in the paper. Here also check its affine trace.
    z=mean['000']; u=[mean[k]-z for k in seven[1:4]]
    for k,(i,j) in zip(seven[4:],pairs):
        if mean[k]!=z+u[i]+u[j]:return ['inconsistent_trace',k]
    if len(case)==7:return ['equal_if_model','']
    q0=sq['000']
    diag=[]; h=[]
    for i,(pos,neg) in enumerate(zip(seven[1:4],extra)):
        if mean[neg]!=z-u[i]: return ['inconsistent_trace',neg]
        diag.append((sq[pos]+sq[neg])/2-q0)
        h.append((sq[pos]-sq[neg])/4)
    off=[(sq[k]-sq[seven[i+1]]-sq[seven[j+1]]+q0)/2
         for k,(i,j) in zip(seven[4:],pairs)]
    def matrix(diagonal,upper):
        a,b,c=diagonal;d,e,f=upper
        return [[a,d,e],[d,b,f],[e,f,c]]
    def pd(A):
        a=[row[:] for row in A]
        while a:
            if a[0][0]<=0:return False
            a=[[a[i][j]-a[i][0]*a[0][j]/a[0][0] for j in range(1,len(a))]
               for i in range(1,len(a))]
        return True
    C=matrix(diag,off)
    # Q(p) - (z+u.p)^2 must be positive and two-way at infinity.
    A=[[q0]+h]+[[h[i]]+C[i] for i in range(3)]
    t=[z]+u
    if not pd([[A[i][j]-t[i]*t[j] for j in range(4)] for i in range(4)]):
        return ['inconsistent_gap_or_cone','']
    if dim%4: return ['inconsistent_dimension','']
    return ['equal_if_model','',z,*u,q0,*h,*diag,*off]

def main():
    if len(sys.argv) not in (1,3):raise SystemExit('python spectra.py input.csv output.csv')
    source,out=('spectra.csv','readings.csv') if len(sys.argv)==1 else sys.argv[1:]
    if Path(source).resolve()==Path(out).resolve():raise ValueError('Use a distinct output path')
    rows=[[name]+inspect(data) for name,data in read(source).items()]
    if len(sys.argv)==1:
        assert [r[1] for r in rows]==['equal_if_model','reject_split','unresolved_width','unresolved_sign','equal_if_model']
        assert rows[0][-6:]==[3,3,3,1,1,1]
    with open(out,'w',newline='') as o:
        writer=csv.writer(o)
        fields=['case','result','setting','b','u1','u2','u3','Q0','h1','h2','h3','C11','C22','C33','C12','C13','C23']
        writer.writerow(fields)
        for r in rows:
            writer.writerow(r+['']*(len(fields)-len(r)))
            print(*r[:3])
    if len(sys.argv)==1:print('PASS exact, split, unresolved and seven-point controls')
if __name__=='__main__':main()
