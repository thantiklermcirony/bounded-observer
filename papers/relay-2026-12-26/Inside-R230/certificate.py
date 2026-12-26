"""Exact integer left inverse check for the 32-channel response."""
from patch import *
from pathlib import Path
from math import lcm
def table(name,x):
    return 'def '+name+' : List (List ℤ) := [\n'+',\n'.join('  ['+', '.join(map(str,r))+']' for r in x)+'\n]\n'
def statement():
    A=sum((block(event(i)) for i in I),[])
    A=[[int(x*lcm(*(v.denominator for v in r))) for x in r] for r in A]
    B=invert(A)
    den=lcm(*(v.denominator for r in B for v in r))
    B=[[int(x*den) for x in r] for r in B]
    assert all(sum(B[i][k]*A[k][j] for k in range(32))==int(i==j)*den
               for i,j in product(range(32),repeat=2))
    return table('response',A)+table('witness',B)+'def denom : ℤ := '+str(den)+'\n'
if __name__=='__main__':
    assert statement() in Path(__file__).with_name("Record.lean").read_text(encoding="utf-8")
    print('32 integer rows, witness and denominator agree with the Lean source.')
