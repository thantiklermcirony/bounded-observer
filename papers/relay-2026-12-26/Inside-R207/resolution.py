"""R207 offline check. Heights are graphics units, not event counts.
Optional --pdf PATH checks the transcription against the vector PDF.
The two sub-bin witnesses are constructed, not measured distributions.
"""
from fractions import Fraction as F
import math
import sys
from pathlib import Path
import hashlib
height=[0,0,1,1,1,1,2,2,2,3,4,5,7,11,20,41,91,207,485,1082,1099,517,233,108,53,28,16,10,7,5,4,3,2,2,2,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0]
mu=F(5618,10**6)
sig=F(1111,10**4)
s2=mu**2+sig**2
step=F(1,20)
if len(sys.argv)>1:
    assert len(sys.argv)==3 and sys.argv[1]=="--pdf"
    import pdfplumber
    src=Path(sys.argv[2])
    assert hashlib.sha256(src.read_bytes()).hexdigest()=="4bd7dcf37a37d59892c1ca7ba6a44bf4f75919aa01a5d1fe0bc0f58f4e4686eb"
    with pdfplumber.open(src) as doc:
        paths=[c for c in doc.pages[7].curves if len(c['pts'])==58 and 155<c['x0']<156]
        assert len(paths)==1
        pts=paths[0]['pts']
        extracted=[]
        for (x,y),(r,b) in zip(pts[::2],pts[1::2]):
            assert abs(y-b)<1e-3
            tick=(pts[0][1]-y)/.085625
            span=(r-x)/2.6645
            assert abs(tick-round(tick))<.06 and abs(span-round(span))<.06
            extracted+=[round(tick)]*round(span)
        assert extracted==height

def edge(i):return (i-20)*step
def triangle(t):return 1-4*abs(t-round(t))
def ordinates(n,i):
    a,b=n*edge(i),n*edge(i+1)
    return [(t,triangle(t)) for t in sorted({a,b}|{
        F(j,2) for j in range(math.ceil(2*a),math.floor(2*b)+1)})]
def row(n,i):
    z=ordinates(n,i)
    y=[v for x,v in z]
    area=sum((r-l)*(a+b)/2 for (l,a),(r,b) in zip(z,z[1:]))
    return min(y),area/(step*n),max(y)
def weighted(n):
    return tuple(sum(h*t for h,t in zip(height,col))/sum(height)
                 for col in zip(*(row(n,i) for i in range(len(height)))))
def one_tick(n):
    # Sharp endpoint choices within each bin plus independent height error of
    # one graphics unit. Sign of every possible unnormalized contrast.
    scores=[row(n,i)[0] for i in range(len(height))]
    lower=sum(s*((h+1) if s<0 else max(0,h-1)) for s,h in zip(scores,height))
    return lower
def law(code):
    # 0 or 1 select points at 1 or 99 percent into a bin.
    # x leaves the split between them to the two moment constraints.
    masses={}
    missing=[]
    nz=[i for i in range(len(height)) if height[i]]
    assert len(code)==len(nz)
    for k,i in zip(code,nz):
        a,b=edge(i)+step/100,edge(i+1)-step/100
        m=F(height[i],sum(height))
        if k=='1':masses[b]=m
        else:
            masses[a]=m
            if k=='x':missing.append((a,b))
    (a,b),(c,d)=missing
    rem1=mu-sum(x*y for x,y in masses.items())
    rem2=s2-sum(x*x*y for x,y in masses.items())
    left=(rem2-(c+d)*rem1)/((b-a)*(a+b-c-d))
    right=(rem1-left*(b-a))/(d-c)
    for x,y,amt in [(a,b,left),(c,d,right)]:
        masses[x]-=amt
        masses[y]=amt
    assert min(masses.values())>0 and sum(masses.values())==1
    assert sum(x*y for x,y in masses.items())==mu
    assert sum((x-mu)**2*y for x,y in masses.items())==sig**2
    for i,h in enumerate(height):
        assert sum(p for x,p in masses.items() if edge(i)<x<edge(i+1))==F(h,sum(height))
    return masses
L=law("111111111111111x1010x000000000000000000000")
R=law("1111111111111111x10x0000000000000000000000")
def response(n,mass):return sum(triangle(n*x)*p for x,p in mass.items())
assert response(10,L)<F(-7,10) and response(10,R)>F(7,10)
print("KLOE Fig. 5 digitized heights. 51 bins of width 0.05 from -1 to 1.55.")
print("Both witnesses match every normalized bin and the two target moments exactly.")
print("Two constructed ten-cycle transfers: %.9f %.9f"%(response(10,L),response(10,R)))
print("cycles    low       uniform      high       sign stays positive with +/-1 tick")
for n in range(1,11):
    lo,av,hi=weighted(n)
    for w in [L,R]:assert lo<=response(n,w)<=hi
    assert lo<=av<=hi
    print("%2d  %10.6f  %10.6f  %10.6f      %s"%(n,lo,av,hi,one_tick(n)>0))
# Endpoints of each Dalitz interval yield worst-case sign loss via the triangle.
assert one_tick(2)>0
print("Transmission under a randomized pattern shift, using an aggregate residual law.")
