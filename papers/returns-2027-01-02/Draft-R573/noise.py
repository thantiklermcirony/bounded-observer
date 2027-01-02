"""R573. Passive terminal model. Exact covariances and an independent simulation."""
from fractions import Fraction as F
from itertools import product
from math import cos,exp
import numpy as np

def transpose(A):
    return list(zip(*A))
def dot(A,B):
    return [[sum(a*b for a,b in zip(row,column)) for column in transpose(B)] for row in A]
def diag(w):
    return [[v*int(i==j) for i in range(len(w))] for j,v in enumerate(w)]
def inv(A):
    n=len(A)
    a=[list(row)+[F(i==j) for j in range(n)] for i,row in enumerate(A)]
    for j in range(n):
        assert a[j][j]
        a[j]=[x/a[j][j] for x in a[j]]
        for i in range(n):
            if i!=j:
                a[i]=[x-a[i][j]*y for x,y in zip(a[i],a[j])]
    return [row[n:] for row in a]
def covariance(n,edges):
    # Pin site 0.
    D=[[F((i==a)-(i==b)) for i in range(1,n)] for a,b,_ in edges]
    w=[weight for _,_,weight in edges]
    W=diag(w)
    L=dot(dot(transpose(D),W),D)
    H=inv(L)
    G=dot(H,transpose(D))
    assert dot(dot(G,W),transpose(G))==H
    return H,G,w

base=[(0,1,F(3,2)),(1,2,F(5,4)),(0,2,F(2)),(2,3,F(3)),(0,3,F(2,3)),(1,3,F(1,5))]
H,G,w=covariance(4,base)
for j,(a,b,x) in enumerate(base):
    new=base[:j]+base[j+1:]+[(a,4,x),(4,b,x),(a,5,x),(5,b,x)]
    Q,_,_=covariance(6,new)
    assert [row[:3] for row in Q[:3]]==H
print('All six diamond replacements preserve full original pinned covariance exactly')
contrast=H[0][0]+H[2][2]-2*H[0][2]
print('Sites 1 and 3, variance',contrast)
# Non-Gaussian iid signs have the right variance yet fail the stronger test.
dist=[F(sum(outcome),2) for outcome in product([-1,1],repeat=4)]
assert dist.count(0)==6 and sum(x*x for x in dist)==16
assert sum(x**4 for x in dist)/16==F(5,2)
print('Sign source replaced once, zero mass 3/8 and fourth moment 5/2 instead of 1')
# The iterated law for Rademacher signs tends to a Gaussian.
diffs=[abs(cos(1/(2**j))**(4**j)-exp(-.5)) for j in range(9)]
assert all(a>b for a,b in zip(diffs,diffs[1:]))
print('Characteristic error at unit frequency after 8 replacements below 1e-6')
assert diffs[-1]<1e-6
# Conditional macro-climate. The common gain makes branches dependent.
# The ensemble is projective conditionally on gain but is a Gaussian mixture.
assert F(3,2)*(F(1,2)**2+F(3,2)**2)==F(15,4)
print('Shared variance mixture with mean variance 1, fourth moment 15/4')
# Direct sampling, making no independent draws of site voltages.
rng=np.random.default_rng(57381)
J=rng.standard_normal((len(base),300000))*np.sqrt(np.asarray(w,float))[:,None]
U=np.asarray(G,float)@J
assert np.max(abs(np.cov(U)-np.asarray(H,float)))<.006
assert abs((U[0]-U[2]).var()-float(contrast))<.006
print('300000 edge-current samples recover each covariance and held-out contrast within 0.006')
