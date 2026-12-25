"""Figure 2 of Schwindt, Kwiat and Englert, quant-ph/9908072v1.

Python 3.10+, offline by default. To check coordinates against a local PDF:
    python -B check.py /path/to/9908072v1.pdf
The optional source check uses pdfplumber 0.11.9. No files are written.
"""
from math import sqrt
from statistics import mean
from pathlib import Path
import sys

# Ordinates in PDF points (bottom origin), Fig. 2. Columns are the centres
# of visibility crosses, optimized diamonds, fixed triangles, combined
# quantity symbols and the lower/upper cap of the V and K error bars.
lo, hi = 633.759, 717.674
points = [
    (716.030,634.8560,637.1485,714.3300,715.930,716.030,634.208,635.703),
    (713.239,655.5855,636.7495,714.6290,713.140,713.339,654.738,656.632),
    (704.469,675.3185,651.6985,713.9315,704.070,704.868,674.073,676.664),
    (691.713,693.0585,671.3315,715.6260,691.513,691.812,691.613,694.603),
    (673.674,706.7115,693.7555,716.1240,673.475,673.773,705.366,708.157),
    (654.041,714.8835,710.6980,717.1210,653.841,654.340,713.439,716.429),
    (637.497,717.4745,717.2755,717.5190,637.298,637.796,715.930,719.219),
]


def audit_pdf(path):
    import pdfplumber
    with pdfplumber.open(path) as doc:
        page = doc.pages[2]
        lines, curves = page.lines, page.curves
        assert abs(lines[1]['y0']-lo)<.001 and abs(lines[6]['y0']-hi)<.001
        for i, expected in enumerate(points):
            x = lines[8+i]['x0']
            assert abs((x-68.1059)*45/(289.652-68.1059)-7.5*i)<.02
            def centre(start, count=1):
                group=curves[start:start+count]
                for axis in ('x','y'):
                    mid=(min(t[axis+'0'] for t in group)+max(t[axis+'1'] for t in group))/2
                    if axis=='x':assert abs(mid-x)<.06
                return mid
            def cap(index):
                line=lines[index+2*i]
                assert line['height']<.001 and abs((line['x0']+line['x1'])/2-x)<.06
                return line['y0']
            values=(centre(192+4*i,4),centre(220+9*i),centre(283+5*i),
                    centre(318+2*i),cap(30),cap(16),cap(58),cap(44))
            assert max(abs(x-y) for x,y in zip(values,expected))<.001,(i,values)


def read(y):
    return (y-lo)/(hi-lo)


def replay():
    rows=[tuple(map(read,p)) for p in points]
    sums=[]
    print("plate   V        K        fixed    V^2+K^2   mismatch interval    caps cross 1?")
    for i,(v,k,f,s,vl,vh,kl,kh) in enumerate(rows):
        total=v*v+k*k
        sums.append(total)
        assert 0<=vl<=v<=vh<1 and 0<=kl<=k<=kh
        assert abs(s-total)<.0013
        assert total<=1
        lower=1-sqrt(1-k*k)
        upper=1-v
        crosses=vl**2+kl**2<=1<=vh**2+kh**2
        print('%4.1f    %.5f  %.5f  %.5f  %.5f    %.5f to %.5f    %s'%
              (7.5*i,v,k,f,total,lower,upper,'yes' if crosses else 'no'))
    print("Mean of seven sums %.5f. Authors give 0.976."%mean(sums))
    assert abs(mean(sums)-.976)<.001
    v,k,f,_,vl,vh,kl,kh=rows[3]
    print("22.5 deg: success from fixed %.5f, optimized %.5f"%((1+f)/2,(1+k)/2))
    print("22.5 deg: balanced squared mismatch %.5f to %.5f"%
          (2*(1-sqrt(1-k*k)),2*(1-v)))
    print("22.5 deg: balanced lower bound from lower K cap %.5f"%
          (2*(1-sqrt(1-kl*kl))))
    # A real offset and setting-independent fringe attenuation require
    # sqrt(2)*V22.5 = |V0 +/- V45|. Distance to either possibility.
    a,b,c=(rows[j][0] for j in (0,3,6))
    residual=min(abs(sqrt(2)*b-abs(a+sign*c)) for sign in (-1,1))
    bound=residual/(2+sqrt(2))
    print("Real offset + scale: min absolute residual %.5f"%residual)
    print("At least one visibility must move by >= %.5f"%bound)
    largest=max(max(abs(r[0]-r[4]),abs(r[5]-r[0])) for r in rows)
    print("Largest visibility centre-to-cap distance %.5f"%largest)
    assert bound>.0119 and largest<.005
    # Explicitly show compatibility of the three central values with
    # fixed complex amplitudes. This does not fit the other four settings.
    cosine=(2*b*b-a*a-c*c)/(2*a*c)
    assert abs(cosine)<=1
    print("Complex amplitudes, three points only: cos(relative phase) %.5f"%cosine)
    def predicted(a,b,c):
        return sqrt((sqrt(3)*b*b-(sqrt(3)-1)*a*a/2+(3-sqrt(3))*c*c/2)/2)
    print("Complex amplitudes: V(30) predicted %.5f, plotted %.5f"%
          (predicted(a,b,c),rows[4][0]))
    for margin in [0.,.002,.005]:
        low=predicted(rows[0][5]+margin,rows[3][4]-margin,rows[6][4]-margin)
        high=predicted(rows[0][4]-margin,rows[3][5]+margin,rows[6][5]+margin)
        actual=rows[4][4]-margin,rows[4][5]+margin
        print("Caps + %.3f: predicted [%.5f, %.5f], plotted [%.5f, %.5f]"%
              (margin,low,high,*actual))
        if margin<=.002:assert low>actual[1]
        else:assert low<actual[1]
    # Survey of all four-angle linear consistency tests. Every 4x3 design
    # [1, cos(4 theta), sin(4 theta)] has one signed-minor left null vector.
    from itertools import combinations
    from math import sin, pi
    def minor(i,j,k):
        return sin((k-j)*pi/6)+sin((j-i)*pi/6)-sin((k-i)*pi/6)
    for margin in [0.,.002,.005]:
        fail=total=0
        for subset in combinations(range(7),4):
            terms=[(i,(-1)**j*minor(*(subset[:j]+subset[j+1:])))
                   for j,i in enumerate(subset)]
            low=sum(c*(rows[i][4]-margin if c>0 else rows[i][5]+margin)**2
                    for i,c in terms)
            high=sum(c*(rows[i][5]+margin if c>0 else rows[i][4]-margin)**2
                     for i,c in terms)
            total+=1
            fail+=int(low>0 or high<0)
        print("Caps + %.3f: %d of %d four-angle contrasts exclude zero"%(margin,fail,total))

if __name__=='__main__':
    if not __debug__ or len(sys.argv)>2:
        raise SystemExit('Run with assertions enabled and optionally a PDF path.')
    if len(sys.argv)==2:
        audit_pdf(Path(sys.argv[1]))
    replay()
