"""Exact rational safety margins, then the retrospective Gaussian survey diagnostic."""
from fractions import Fraction as F
import sys
from pathlib import Path
from math import sqrt
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'Population'))
import survey

A,C,W=F(80594,10**8),F(34124,10**8),F(1,10**7)
lo,hi=C*(1-F(3,100000)),C*(1+F(3,100000))
Y=10600
# bounds on conformal expansion via tangent to A/y^2 at 5/3 and convexity
def tangent(y):return (A*(F(27,25)-F(54,125)*y)+lo*y)/W
def upper(y):return (A/y**2+hi*y)/W
for y in (F(1),F(7,4)):
    assert tangent(y)>92**2 and upper(y)<108**2
X=F(71,10000)
assert X**2*(A+lo)>W*F(3,4)**2
# g from the two terms proportional to the accumulated forcing and initial velocity
G=F(78,10000)
assert F(4,5)*F(8,5)*F(4,25)*W/lo < (G-F(1,10**7))**2
assert F(4,5)/5*F(7,4*Y)**4 < F(1,10**7)**2
Q=F(2)
assert Q>108*G and (Q-108*G)**2>F(4,3)
def envelopes(x):
    b=(G*x/2+Q*x*x/6)/(1-x*x/6)
    d=b+G/92 # 0 <= x*cot x / h - x <= 1/92 here
    c=2*b+3*G/92+2*x*G
    return [x*G,b,d,c]
assert 1-X**2/2>108*X
Z,B,D,N=envelopes(X)
assert D<F(13,100000) and N<F(46,100000)
CAP=F(46,100000)
def rows_data():
    limits=[]
    for z,_,_,s,y,V in survey.load():
        _,v,e=survey.contrasts(s,y,V,*survey.WINDOWS[0])
        L=float((v-survey.CUT*e)[3])
        rms=sqrt(3*L/8)
        limits.append([float(z),L,rms,rms/float(CAP),rms/float(CAP)/.1])
    return limits

if __name__=='__main__':
    print('y in [1,7/4], 92 < conformal H < 108, x <',float(X))
    print('abs(rms) bounds per unit initial joint norm. g <=',float(G),' Q <=',float(Q))
    print('Z, B, D, N ceilings from rational arithmetic:')
    print(' '.join('%.10g'%float(v) for v in [Z,B,D,N]))
    print('Rounded count ceiling',float(CAP))
    print('z   Q_pair lower   rms floor   gain x input    gain at input 0.1')
    for line in rows_data():
        print('%.2f  %.9f   %.8f   %.6f   %.5f'%tuple(line))
    print('Worst upper Q_pair at input 0.1 and unit gain = %.9g'%float(F(8,3)*(CAP/10)**2))
    assert min(v[-1] for v in rows_data())>420
