"""Exact, integer-arithmetic four-copy test for a hidden alignment.
Hypotheses equally likely, axes fixed within each batch, redrawn between batches.
Each copy is the five-spin state in README, a = b = 2/5.
Use the commuting outer parities as classical flags. Within each block,
absorb the left flag as an overall sign on every nonidentity Pauli factor.
For the four-copy difference every surviving term is identity-free, hence
only the product of the two flags in each copy affects its singular values.
We enumerate both flags explicitly by this reduction. No data from any device.
"""
import itertools as it
from fractions import Fraction as F
from functools import reduce
import numpy as np

# Y factors occur in pairs after independent sign averaging.
P=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
axes=range(3)
cases=[[(i,i) for i in axes],[(i,j) for i in axes for j in axes if i!=j]]
def moment(word, signs, pairs):
    # word uses -1 for I, 0,1,2 for X,Y,Z. q flag expressed relative to p.
    total=0
    for i,j in pairs:
        for s,t in it.product((-1,1),repeat=2):
            value=1
            for w,flag in zip(word,signs):
                if w!=-1:
                    value *= (s*int(w==i)+flag*t*int(w==j))
            total+=value
    return F(total,4*len(pairs))

a=F(2,5)
print("First testing equality through three copies, including all Pauli coefficients.")
for k in range(1,4):
    for z in it.product((-1,1),repeat=k):
        for w in it.product(range(-1,3),repeat=k):
            assert moment(w,z,cases[0])==moment(w,z,cases[1])
    print(k, "copies, optimal success 1/2")
# A simple two-setting correlator measured on four preparations.
gap=a**4/3
print("Four XXX product gap",gap,float(gap),"simple success",float(F(1,2)+gap/4))
# Conditional pivot matrix difference given the outer flags. The multiplier
# below is 6 * 16 / a**4 so that the matrix entries are integers.
total=0
for z in it.product((-1,1),repeat=4):
    D=np.zeros((16,16),complex)
    for w in it.product(axes,repeat=4):
        diff=6*(moment(w,z,cases[0])-moment(w,z,cases[1]))
        assert diff.denominator==1
        if diff:
            D+=int(diff)*reduce(np.kron,[P[i] for i in w])
    assert np.all(D.imag==0)
    D=D.real.astype(int)
    assert np.array_equal(D,D.T) and np.trace(D)==0
    # Exact candidate check by trace moments and annihilating polynomial.
    spec=({-24:3,-8:9,24:2,48:2} if abs(sum(z))==4 else
          {-24:1,-16:2,-8:3,8:10} if sum(z)==0 else {0:16})
    E=np.eye(16,dtype=object)
    poly=E
    power=E
    for v in spec:
        assert int(np.trace(power))==sum(c*x**list(spec).index(v) for x,c in spec.items())
        power=power@D
        poly=poly@(D-v*E)
    assert not poly.any()
    total+=sum(abs(int(v))*count for v,count in spec.items())
    print('relative flags',z,'spectrum of scaled difference',spec)
norm=F(total,16*6*16)*a**4
best=F(1,2)+norm/4
assert norm == a**4
print('trace norm',norm,'optimal success',best,float(best))
