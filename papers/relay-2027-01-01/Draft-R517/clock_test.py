"""Run the small OpenQASM example and an exact classical comparison rival.
Only the specific gates in trine.qasm are supported. No external execution.
"""
from fractions import Fraction as F
from itertools import product
from math import sqrt
from pathlib import Path
from re import fullmatch, findall

if not __debug__:
    raise RuntimeError("Assertions required.")
rng=range(32)
psi=[1.]+[0.]*31
lines=[s.strip() for s in Path(__file__).with_name("trine.qasm").read_text().splitlines()
       if s.strip() and not s.startswith("//")]
assert lines[:4]==["OPENQASM 2.0;", 'include "qelib1.inc";',"qreg q[5];","creg c[2];"]
assert lines[-2:]==["measure q[3] -> c[1];","measure q[4] -> c[0];"]
for s in lines[4:-2]:
    indices=[1<<int(a) for a in findall(r'q\[(\d)\]',s)]
    if fullmatch(r'cswap q\[\d\],q\[\d\],q\[\d\];',s):
        a,b,c=indices
        psi=[psi[i^b^c] if (i&a) and bool(i&b)!=bool(i&c) else psi[i] for i in rng]
    else:
        bit,=indices
        if fullmatch(r'h q\[\d\];',s):
            matrix=[[1/sqrt(2),1/sqrt(2)],[1/sqrt(2),-1/sqrt(2)]]
        else:
            assert fullmatch(r'ry\(2\*pi/3\) q\[\d\];',s)
            matrix=[[.5,-sqrt(3)/2],[sqrt(3)/2,.5]]
        psi=[sum(matrix[int(bool(i&bit))][j]*psi[(i&~bit)+j*bit] for j in (0,1)) for i in rng]
    assert abs(sum(x*x for x in psi)-1)<1e-12
observed=[sum(psi[i]**2 for i in rng if ((i>>3)&1,i>>4)==out)
          for out in product(range(2),repeat=2)]
ideal=[F(k,32) for k in [11,9,9,3]]
assert max(abs(x-y) for x,y in zip(ideal,observed))<1e-12
print("OpenQASM state vector. ++,+-,-+,--",*[f"{x:.8f}" for x in observed])
x,y,z=[tuple(F(i==j) for j in range(3)) for i in range(3)]
states=(x,y,z)
def combine(*terms):
    return tuple(sum(a*p[i] for a,p in terms) for i in range(3))
def affine(u,v):
    return combine((sum(v)/2,u),(sum(u)/2,v))
def bilinear(u,v,rows):
    return combine(*[(u[i]*v[j],rows[min(i,j),max(i,j)]) for i,j in product(range(3),repeat=2)])
table={(0,0):x,(1,1):y,(2,2):z,(0,1):(-F(1,4),F(1,2),0),(0,2):(F(1,4),0,F(1,4)),(1,2):(0,0,0)}
def J(u,v):
    return bilinear(u,v,table)
def branch(u,v,a):
    return combine((F(1,2),affine(u,v)),(F(a,2),J(u,v)))
def joint(u,v,w):
    return [sum(branch(branch(u,v,a),w,b)) for a,b in product([1,-1],repeat=2)]
for u,v in product(states,repeat=2):
    assert min(branch(u,v,1))>=0 and min(branch(u,v,-1))>=0
    assert sum(branch(u,v,1))+sum(branch(u,v,-1))==1
assert joint(x,y,z)==ideal
assert sum(J(J(x,y),z))==-F(1,8) and sum(J(x,J(y,z)))==0
assert 1-F(1,4)**2-F(1,2)**2==F(11,16)>0
print("Three-label rival:",*[str(t) for t in ideal])
print("Rebracketed rival:",*[str(t) for t in joint(y,z,x)])
print("Two sign product means for rival:",sum(J(J(x,y),z)),sum(J(x,J(y,z))))
def T(p):
    return (F(0),p[0],p[1]+p[2])
assert T(x)==y and T(y)==z and T(z)==z and T(z)!=x
print("Positive weight-preserving step of rival: x to y to z to z.")
