"""R113. A bounded, fixed iteration decoder. Only a 39-point table is used."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import ast
from math import prod
def calibration():
    table=[]
    src=Path(__file__).resolve().parents[1]/'Trigger/results.txt'
    for line in src.read_text(encoding="utf8").splitlines():
        if line.startswith("ROW "):
            _,k,data=line.split(' ',2)
            assert int(k)==len(table)
            table.append(ast.literal_eval(data))
    assert len(table)==13
    assert all(len(row)==3 and all(len(a)==3 and all(type(n)==int and 0<=n<2**40 for n in a) for a in row) for row in table)
    return table
def row(x):
    return (x*(x-1)/2,1-x*x,x*(x+1)/2)
def predict(table,point):
    e,z=point[:2]
    L=point[2] if len(point)==3 else F(1)
    i=min(10,2*(e//2))
    a,b=row(e-i-1),row(z/50)
    return [-sum(a[u]*b[v]*table[i+u][v][j] for u,v in product(range(3),repeat=2))/10**7+
            (L-1)*F(c,10**7) for j,c in enumerate([-82710,-341350,-22525])][:len(point)]
def mat(rows):
    return [[F(str(x)) for x in r] for r in rows]
Q2=mat([[-10.303,4.478],[15.657,-.727]])
Q3=mat([[-34.544,5.473,43.905],[-21.864,.813,67.958],[-358.36,14.707,649.049]])
def initial(n):return list(map(F,[6,0,F(1,2)]))[:n]
def solve(table,readings):
    n=len(readings)
    assert n in [2,3] and all(isinstance(a,F) for a in readings)
    if n==3:
        a,b,c=readings
        readings=[a+b,c,4*a]
    q=Q3 if n==3 else Q2
    point=initial(n)
    for _ in range(12):
        r=[-x*10**6-y for x,y in zip(readings,predict(table,point))]
        for i,(lo,hi) in enumerate([(0,12),(-50,50),(0,1)][:n]):
            out=point[i]+sum(m*z for m,z in zip(q[i],r))
            point[i]=F(round(min(hi,max(lo,out))*10**7),10**7)
    return point
# Derivative limits for scaled (negative) integrals in (eta, 1e6 xi, load fraction)
limits=[
    [(109000,123000),(714000,716000),(-82750,-82670)],
    [(2000000,3000000),(1640000,1650000),(-341600,-341100)],
    [(7200,7600),(357000,358000),(-22540,-22510)]]
def verify(n):
    q=Q2 if n==2 else Q3
    w=[1,1,10][:n]
    R=[]
    for i in range(n):
        row_errors=[]
        for j in range(n):
            col=product(*[limits[k][j] for k in range(n)])
            r=max(abs(int(i==j)-sum(m*F(z,10**7) for m,z in zip(q[i],corner))) for corner in col)
            row_errors.append(r)
        R.append(row_errors)
    row_sums=[sum(v*t for v,t in zip(r,w))/u for u,r in zip(w,R)]
    print(n,'row bounds',*[str(x) for x in row_sums])
    contraction=F('.24') if n==2 else F('.32')
    assert max(row_sums)<contraction
    # Interpolation in eta then in the rescaled rate, each on [-1,0,1].
    for i in range(n):
        cubic=F('3.5e-11') if i==1 else F('6e-14')
        err=cubic*F(2,5)+F(5,4)*F('.8')*F(2,5)*F('5e-5')**3+F(5,4)**2*F('1e-13')
        assert err<(F('1.5e-11') if i==1 else F('3e-13'))
    if n==2:
        errors=[F('1.003e-4'),F('1.15e-4')]
        bias=F('.0017')
        final=F('.0023')
    else:
        errors=[F('1.7e-5'),F('4.7e-5'),F('2.7e-5')]
        for i,count in enumerate([2,1,4]):
            lo,hi=limits[i][2]
            loaderr=F(hi-lo,2*10**7)
            assert loaderr+F('6.25e-6')*count+(F('1.5e-5') if i==1 else F('3e-7'))<=errors[i]
        bias=F('.0025')
        final=F('.0038')
    assert max((sum(abs(m)*z for m,z in zip(r,errors))+F(1,2*10**7))/u for r,u in zip(q,w))<bias
    assert 50*contraction**12+bias/(1-contraction)<final
    print(n,'distance after 12 updates <',final)
def fmt(v):return ' '.join('%.8f'%float(x) for x in v)
if __name__=='__main__':
    table=calibration()
    for n in (2,3):
        verify(n)
        for i in range(13):
            for j,x in enumerate((-50,0,50)):
                point=[F(i),F(x),F(1)][:n]
                J=[F(z,10**13) for z in table[i][j]]
                times=J[:2] if n==2 else [J[2]/4,J[0]-J[2]/4,J[1]]
                for signs in product((-1,1),repeat=n):
                    step=F('1e-10') if n==2 else F('6.25e-12')
                    obs=[a+step*b for a,b in zip(times,signs)]
                    fitted=solve(table,obs)
                    assert max(abs(a-b)/w for a,b,w in zip(point,fitted,[1,1,10]))<F('.0038' if n==3 else '.0023')
        print(39*2**n,'table-center and error-corner controls passed')
    print('PASS')
