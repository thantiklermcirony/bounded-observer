"""Tie 500 ns data to the exact Lean matrix and check the shot bound."""
from pathlib import Path
from fractions import Fraction as F
from math import factorial
import re,runpy

if not __debug__: raise RuntimeError('Enable assertions')
here=Path(__file__).resolve().parent
raw=runpy.run_path(str(here.parents[0]/'Hardware/check.py'))
counts=raw['load']()[500]
fid=raw['F']
mats=[[a+g+b for b in fid] for g in ['Gi','Iz'] for a in fid]
assert len(set(w for v in mats for w in v))==72
R=[[counts[w] for w in row] for row in mats]
def cols(v): return [v[0]-v[3],v[1]-v[4],v[2]-v[5],v[0]+v[3]]
Y=[cols([300*(a-b) for a,b in zip(R[i],R[i+3])]) for i in range(3)]
Y.append(cols([300*R[6][j]-50*sum(R[i][j] for i in range(6)) for j in range(6)]))
for j in range(4):
    n=10*Y[0][j]+4*Y[1][j]+4*Y[2][j]
    assert n%100==0
    Y[3][j]-=n//100
s=(here/'Certificate.lean').read_text(encoding='utf8')
literal=s.split('!![',1)[1].split(']',1)[0]
assert [int(a) for a in re.findall('-?[0-9]+',literal)]==sum(Y,[])
print('500 ns, units of 1/307200. Each row matches the Lean literal.')
for row in Y:print(*row)
a,b=F(17,100),F(14,100)
def risk(radius,sq):
    z=2*1024*radius**2/sq
    return 2/sum(z**i/factorial(i) for i in range(100))
risk_total=39*(12*risk(a,4)+4*risk(b,F(7,3)))
print('Risk bound %.7f'%float(risk_total))
assert risk_total<F(1,2000)
assert (b+F(18,100)*a)*307200 < 54000
print('Raw 16-cell bound simultaneous over 39 delays; transformed box radius 54000 passes.')
