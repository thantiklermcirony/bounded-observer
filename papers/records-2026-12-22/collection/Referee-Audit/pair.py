"""The proposed combined change embedded in the published local room algebra.
This is a compatibility check at a point. It assumes the field equations.
"""
import JointLaw as jl
from fractions import Fraction as Q
from itertools import product
import ClosedRoom as room
if not __debug__:raise RuntimeError("Assertions must be enabled.")
D,F,S,g=jl.D,jl.F,jl.S,jl.sg
t=(1,0,0,0); l=(1,0,0,1); a=(0,1,0,0)
ir=jl.gravity_jet(t,(1,1))
x=[l[i]*a[j]-l[j]*a[i] for i,j in F]
assert all(sum(l[i]*g[i]*g[j]*jl.read((i,j),x) for i in D)==0 for j in D)
assert all(l[i]*jl.read((j,k),x)+l[j]*jl.read((k,i),x)+l[k]*jl.read((i,j),x)==0
           for i,j,k in product(D,repeat=3))
e=jl.ein(ir)
assert any(e)
# Basis fields + zero suffice since the increment is affine in the field.
for bg in [[0]*6]+[jl.unit(6,i) for i in range(6)]+[[1,-2,3,4,-1,5]]:
    ds=jl.polar(bg,x)
    X={(c,i,j):Q(g[i]*g[j]*(t[c]*e[S.index(jl.pair(i,j))]-l[c]*ds[S.index(jl.pair(i,j))]))
       for c,i,j in product(D,repeat=3)}
    assert all(sum(g[i]*X[i,i,j] for i in D)==0 for j in D)
    U=room.inverse(X)
    assert room.forward(U)==X
    assert all(U[i,j,k]==U[j,i,k] for i,j,k in product(D,repeat=3))
    assert all(sum(g[i]*U[i,i,j] for i in D)==0 for j in D)
print('Mixed comparison. Electric current jump zero, cyclic identity satisfied.')
print('Matter inverse reconstructed on zero field, six basis fields and one mixed field.')
print('Local algebra only. No claim of physical preparation or global PDE evolution.')
