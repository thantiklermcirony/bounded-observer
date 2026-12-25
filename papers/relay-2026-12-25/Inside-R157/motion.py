"""A moving 11-level detector. Floating spectral checks plus rigorous rational
interval propagation for synthetic reports. Standard library only."""
from math import atan2,cos,sin,sqrt,hypot,pi
from fractions import Fraction as F
from pathlib import Path
from itertools import combinations
import re

def system():
    # The compressed operator was checked independently in bench.py.
    rows=Path(__file__).with_name('bench.txt').read_text(encoding='utf8').splitlines()
    norm=list(map(F,next(x for x in rows if x.startswith("Basis squared norms")).split()[3:]))
    table=rows[rows.index("Upper triangle before norm division for delta 1/2")+1]
    n=len(norm)
    a=[[0.]*n for i in norm]
    for i,j,x in re.findall(r'\((\d+),(\d+)\)=(\S+)',table):
        i,j=int(i),int(j)
        a[i][j]=a[j][i]=float(F(x))/sqrt(norm[i]*norm[j])
    return a

def eig(a):
    n=len(a)
    old=[r[:] for r in a]
    v=[[float(i==j) for j in range(n)] for i in range(n)]
    pairs=list(combinations(range(n),2))
    for _ in range(5000):
        i,j=max(pairs,key=lambda p:abs(a[p[0]][p[1]]))
        if abs(a[i][j])<1e-14:break
        angle=atan2(2*a[i][j],a[j][j]-a[i][i])/2
        c,s=cos(angle),sin(angle)
        for y in [a,v]:
            for row in y:
                row[i],row[j]=c*row[i]-s*row[j],s*row[i]+c*row[j]
        a[i],a[j]=[c*x-s*y for x,y in zip(a[i],a[j])],[s*x+c*y for x,y in zip(a[i],a[j])]
    data=sorted((a[j][j],[row[j] for row in v]) for j in range(n))
    for i in range(n):
        for j in range(n):
            assert abs(old[i][j]-sum(x*u[i]*u[j] for x,u in data))<1e-12
            assert abs((i==j)-sum(u[i]*u[j] for x,u in data))<1e-12
    return data

def alarm(data):
    return [[a[0]*b[0]*sum(a[i]*b[i] for i in (4,7,8,10))
        for _,b in data] for _,a in data]

def rates(mass,p,law):
    if law=='root':
        return [hypot(p,x) for x in mass]
    if law=='rival':
        # A smooth, monotone cubic distortion coinciding at rest.
        return [hypot(p,x)+.002*(p*p/(36+p*p))*((x-6)**3) for x in mass]
    if law=='linear':return [x+0.1*p*p for x in mass]
    raise ValueError(law)

def obs(data,p,law='root'):
    mass=[6+x for x,u in data]
    freq=rates(mass,p,law)
    theta=[atan2(p,m)/2 for m in mass]
    a=alarm(data)
    return freq,[[x*cos(theta[i]-theta[j]) for j,x in enumerate(row)] for i,row in enumerate(a)]

def snapshot(freq,a,t):
    return sum(a[i][j]*cos(t*(x-y)) for i,x in enumerate(freq) for j,y in enumerate(freq))

def triangle(freq,a,T,t0=0):
    def f(x):
        y=x*T/2
        return 1 if not x else (sin(y)/y)**2*cos(x*(t0+T))
    return sum(a[i][j]*f(x-y) for i,x in enumerate(freq) for j,y in enumerate(freq))

def gaps(seq):
    return [(x-seq[0])/(seq[1]-seq[0]) for x in seq]

def recover(z,x):
    p,q=[z[i]*(z[i]-1) for i in (2,3)]
    r,s=[x[i]*(x[i]-1) for i in (2,3)]
    a,b=[x[i]-z[i] for i in (2,3)]
    return (a*s-b*r)/(p*s-q*r),(a*q-b*p)/(p*s-q*r)

labels=(0,3,7,9,10)

def bound(raw,uncertainty):
    # Linear constraints on beta and kappa. Rectangular ratio error intervals.
    # beta, kappa in [0,1], 0<=kappa<=beta.
    # x+kappa*x*(x-1) increases in x>=1. Same for z and beta.
    # Each box therefore gives two half planes. Intersect them exactly.
    z,x=raw
    planes=[(1,0,1),(-1,0,0),(0,-1,0),(-1,1,0)]
    for a,b in zip(z[2:],x[2:]):
        l,h=a-uncertainty,a+uncertainty
        u,v=b-uncertainty,b+uncertainty
        assert l>1 and u>1
        planes.extend([(l*(l-1),-v*(v-1),v-l),(-h*(h-1),u*(u-1),h-u)])
    out=[]
    for (a,b,c),(e,f,g) in combinations(planes,2):
        det=a*f-b*e
        if not det:continue
        beta,k=F(c*f-b*g)/det,F(a*g-c*e)/det
        if all(q*beta+r*k<=s for q,r,s in planes):out.append((beta,k))
    return out

def reports(data,law):
    f,a=obs(data,6,law)
    ref,aa=obs(data,0,law)
    for freq,table in [(f,a),(ref,aa)]:
        for t in labels[1:]:
            assert abs(2*table[0][t])>.001
            assert min(abs(freq[j]-freq[i]-freq[t]+freq[0])
                    for i,j in combinations(range(len(freq)),2) if (i,j)!=(0,t))>1e-5
    z,x=[gaps([seq[i] for i in labels]) for seq in (ref,f)]
    b,k=recover(z,x)
    assert 0<k<b<1
    A=z[4]+b*z[4]*(z[4]-1)
    forecast=2*A/(1-k+sqrt((1-k)**2+4*k*A))
    print(law,"fit from four levels. beta %.7f kappa %.7f"%(b,k))
    print("Fifth predicted %.7f, computed %.7f"%(forecast,x[4]))
    if law=='root':
        assert abs(forecast-x[4])<1e-10
        assert abs((1-b)/(2*b)-ref[0]/(ref[3]-ref[0]))<1e-10
        assert abs((1-k)**2/(4*k*b)-((1-b)/(2*b))**2-(6/(ref[3]-ref[0]))**2)<1e-10
    numbers=[[F(f"{y:.7f}") for y in row] for row in (z,x)]
    print("Reported rest, moving (zero and one omitted)")
    for row in numbers:print(" ".join(f"{float(t):.7f}" for t in row[2:]))
    for eps in (F(1,10**6),F(1,10**5),F(1,10**4),F(1,10**3)):
        vs=bound(numbers,eps)
        print("Half width",str(eps),"compatible with closed region" if vs else "excluded")
        if law=='root':assert vs
        if eps<=F(1,10**5) and law=='rival':assert not vs

def consistency(data,law):
    print("Four levels only, two settings. Half width 1/1000.",law)
    rest=obs(data,0,law)[0]
    intervals=[]
    scales=[]
    for p in (6,9):
        f,a=obs(data,p,law)
        for t in labels[1:4]:
            assert abs(2*a[0][t])>.001
            assert min(abs(f[j]-f[i]-f[t]+f[0])
                for i,j in combinations(range(len(f)),2) if (i,j)!=(0,t))>1e-5
        z,x=[gaps([seq[i] for i in labels[:4]]) for seq in (rest,f)]
        b,k=recover(z,x)
        assert 0<k<b<1
        S=(b-k)*(1-b*k)/(4*k*b*b*p*p)
        scales.append(S)
        box=[[F(f"{y:.7f}") for y in row] for row in (z,x)]
        vs=bound(box,F(1,1000))
        assert vs
        interval=(min(t for t,u in vs),max(t for t,u in vs))
        intervals.append(interval)
        print("p",p,"x"," ".join(f"{float(t):.7f}" for t in box[1][2:]),
              "beta range %.8f to %.8f"%(interval),"point R/p^2 %.8f"%S)
    separated=max(l for l,h in intervals)>min(h for l,h in intervals)
    assert separated==(law=="rival")
    if law=="root":
        assert max(abs(v-1/(rest[3]-rest[0])**2) for v in scales)<1e-10
    print("No common beta" if separated else "Overlapping necessary intervals")

def main():
    data=eig(system())
    assert min(u for u,_ in data)>-6
    print("11-level reduction. Momentum in synthetic units, branch 6 plus eigenvalue.")
    p0=None
    print("model  momentum  at launch    at 21.5    long average   min gap")
    for law in ('root','rival','linear'):
        for p in (0,3,6,12):
            f,a=obs(data,p,law)
            mu=sum(v[i] for i,v in enumerate(a))
            gap=min(y-x for x,y in zip(f,f[1:]))
            assert gap>0
            if p0 is None:p0=mu
            assert abs(mu-p0)<1e-12
            if not p:assert abs(snapshot(f,a,21.5)-.0985345401)<1e-10
            for w in (4,8,12,20):
                for t0 in (0,5,100):
                    assert abs(triangle(f,a,w/gap,t0)-mu)<=16*mu/w**2
            print("%-6s %4d     %.9f  %.9f  %.9f   %.6f"%(
                law,p,snapshot(f,a,0),snapshot(f,a,21.5),mu,gap))
    for law in ('root','rival'):reports(data,law)
    for law in ('root','rival'):consistency(data,law)
    print("PASS. Floating propagation, rational boxes on rounded reports.")
if __name__=='__main__':main()
