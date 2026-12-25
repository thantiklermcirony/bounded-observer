"""Box consistency on a published figure. No parameter estimation or p-values."""
import argparse,hashlib,json
from pathlib import Path
from fractions import Fraction as F
from math import sqrt

points=json.loads(Path(__file__).with_name('points.json').read_text(encoding='utf8'))
args=argparse.ArgumentParser()
args.add_argument('--pdf',type=Path)
file=args.parse_args().pdf
if file:
    assert hashlib.sha256(file.read_bytes()).hexdigest()=='7c92149e97f09375f4ab5e2d4a3347f5b1e329a1257080900e2d9bdefb4cca09'
    import pdfplumber
    with pdfplumber.open(file) as pdf:
        p=pdf.pages[7]
        markers=[v for v in p.curves if v["top"]<250 and 3<v["width"]<3.5 and 3<v["height"]<3.5]
        xgrid=sorted(set(z["x0"] for z in p.lines if z["top"]<250 and 156<z["height"]<158))
        ygrid=sorted(set(z["top"] for z in p.lines if z["top"]<250 and 230<z["width"]<231))
        assert len(xgrid)==6 and len(ygrid)==9 and len(markers)==13
        data=sorted((round(1000*((c["x0"]+c["x1"])/2-xgrid[0])/(xgrid[-1]-xgrid[0]),2), round(800*(ygrid[-1]-(c["top"]+c["bottom"])/2)/(ygrid[-1]-ygrid[0]),2)) for c in markers)
    
    assert list(map(list,data))==points
    print('Figure 6 extracted. All marker centers matched.')
assert len(points)==13
def boxes(mult=F(1),err=F('.032')):
    for p,k in points:
        p,k=F(str(p)),F(str(k))
        dp,dk=p*err*mult+1,k*F('.005')*mult+1
        yield p-dp,p+dp,k-dk,k+dk
def qrange(rows):
    return max(l*l/(2*b) for l,r,a,b in rows),min(r*r/(2*a) for l,r,a,b in rows)
def fit(rows,f):
    return all(f(r)>=a and f(l)<=b for l,r,a,b in rows)
def allowed(rows,scale):
    return all((scale*r)**2 >= a*(1022+a) and (scale*l)**2 <= b*(1022+b) for l,r,a,b in rows)

for mult in (F(1),F(3,2),F(2)):
    rows=list(boxes(mult))
    lo,hi=qrange(rows)
    print('multiple',mult,'lower max %.2f, upper min %.2f, overlap'%(lo,hi),lo<=hi)
    assert (lo<=hi)==(mult==2)
rows=list(boxes())
assert fit(rows,lambda p:F('.00045')*p*p+F('.2')*p)
assert allowed(rows,F(1))
print('3.2 percent. Free slope through zero and conventional 511 shell each consistent.')
narrow=list(boxes(err=F('.01')))
lo,hi=qrange(narrow)
assert lo>hi
assert fit(narrow,lambda p:F('.000165')*p*p+F('.600')*p-F('130.6'))
s=F('1.025')
assert allowed(narrow,s) and abs(s-1)<=F('.031')
low=max(sqrt(a*(1022+a))/r for l,r,a,b in narrow)
high=min(sqrt(b*(1022+b))/l for l,r,a,b in narrow)
print('1 percent. Free intercept and slope consistent on measured patch.')
print('511 shell, extra common multiplier [%.6f, %.6f]. Witness 1.025.'%(low,high))
print('Common radius scale cancels in the rest-parabola test. No clock data in this comparison.')
