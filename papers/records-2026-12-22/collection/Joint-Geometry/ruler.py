"""A six-direction reconstruction and two exact types of ambiguity."""
import numpy as np
from itertools import product
I=np.eye(3)
axes=[I[0],I[1],I[2],I[0]+I[1],I[0]+I[2],I[1]+I[2],I.sum(axis=0)]
P=np.array([[1.,.4,-.2],[0.,1.2,.3],[0.,0.,.7]])
G=P@P.T
drift=np.array([.25,-.35,.2])
def gap(v):
    h=np.sqrt(v@G@v)
    p,m=-drift@v+h,-drift@v-h
    return ((p-m)/2)**2
def recover(values):
    a,b,c,d,e,f=values[:6]
    i,j,k=(d-a-b)/2,(e-a-c)/2,(f-b-c)/2
    return np.array([[a,i,j],[i,b,k],[j,k,c]])
def defect(s):
    return s[6]-sum(s[3:6])+sum(s[:3])
s=np.array(list(map(gap,axes)))
assert np.max(np.abs(G-recover(s)))<1e-12 and abs(defect(s))<1e-12
print('Six gap measurements reconstruct G despite common drift.')
for v in axes:
    v2=np.linalg.solve(P.T,v)
    assert abs(v2@(P@G@P.T)@v2-v@G@v)<1e-12
S=np.array([[1.,2.,-4.],[2.,-3.,1.],[-4.,1.,.3]])
K=S@np.linalg.inv(G)/2
assert np.allclose(K@G+G@K.T,S)
print('Shear covariance and infinitesimal frame formula pass.')
eta=.001
t=s+np.array([np.prod(v)**2/(v@G@v)**2 for v in axes])
assert np.allclose(recover(t),G) and defect(t)>7*eta
print('Nonquadratic seventh residual %.6f vs tolerance %.6f.'%(defect(t),7*eta))
corners=list(product((-1.,1.),repeat=7))
assert max(np.linalg.norm(recover(x),ord=2) for x in corners)<4+1e-10
assert max(abs(defect(x)) for x in corners)==7
print('All 128 unit-error corners meet operator and residual bounds.')
vol=1/np.sqrt(np.linalg.det(G))
for sigma in (0.,np.log(2.)):
    a=np.exp(sigma)/vol
    b=np.exp(-sigma)*vol*G
    assert np.allclose(a*b,G)
    print('Kinetic response %.6f, identical G.'%a)
