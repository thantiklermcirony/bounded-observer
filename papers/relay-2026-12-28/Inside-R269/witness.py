"""Generate the integer certificate in Record.lean from exact response rows."""
from tomography import certificate
from math import lcm
import numpy as np
from pathlib import Path

def arrays():
    data,B,H,_,_=certificate()
    A=data[:,1:]
    scale=lcm(*(x.denominator for x in A.ravel()))
    mult=lcm(*(x.denominator for x in B.ravel()))
    F=np.vectorize(lambda x:int(x*scale),otypes=[object])(A)
    G=np.vectorize(lambda x:int(x*mult),otypes=[object])(B)
    assert np.array_equal(G@F,(scale*mult)*np.eye(15,dtype=object))
    return F,G,scale,mult

def block():
    A,B,s,m=arrays()
    lines=[]
    for label,value in [('inputScale',s),('outputScale',m)]:
        lines.append(f'def {label} : ℤ := {value}')
    for name,arr in [('sensor',A),('decoder',B)]:
        n,k=arr.shape
        lines.append(f'def {name}Rows : List (List ℤ) := [')
        lines.append(',\n'.join('  ['+', '.join(map(str,r))+']' for r in arr))
        lines.append(']')
        lines.append(f'def {name} : Matrix (Fin {n}) (Fin {k}) ℤ := Matrix.of fun i j =>')
        lines.append(f'  ({name}Rows.getD i.val []).getD j.val 0')
    return '\n'.join(lines)+'\n'

if __name__=='__main__':
    assert block() in Path(__file__).with_name('Record.lean').read_text(encoding='utf8')
    A,B,s,m=arrays()
    print('Both scaled integer matrices in the Lean source match the exact rational calculation.')
    print('Input scale',s)
    print('Output scale',m)
