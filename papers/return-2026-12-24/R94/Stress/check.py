"""Cell-integrated stress tensor. Kinematics and isotropic rotation checks."""
from fractions import Fraction as Q
from itertools import product,permutations
from math import sqrt
import numpy as np
m=Q(1,4)
u=(1-m*m)/2
def tensor(i,j):
    e=Q(i,25);f=Q(j,25);z=1-e-f;t=e+f-u
    c=1-t/(e*f)
    p=np.array([float(e),0.,0.])
    q=np.array([float(f*c),float(f)*sqrt(float(1-c*c)),0.])
    C=np.array([p,q,-p-q])
    E=np.array([float(e),float(f),float(z)])
    assert np.max(abs((C*C).sum(axis=1)-E**2+[0,0,float(m*m)]))<1e-14
    T=(C.T/E)@C
    V=T-np.trace(T)*np.eye(3)/3
    value=Q(2,3)*(1-m*m/z)**2-2*t*(2*e*f-t)/(e*f*z)
    assert abs(np.trace(T)-float(1-m*m/z))<1e-14
    assert abs(np.sum(V*V)-float(value))<1e-14
    return V,value
rots=[]
for p in permutations(range(3)):
    for s in product([-1,1],repeat=3):
        R=np.eye(3)[:,p]*s
        if np.linalg.det(R)>0:rots.append(R)
assert len(rots)==24
def laws(L):
    arr=[];mean=Q(0)
    for i,j in L:
        V,q=tensor(i,j)
        arr.extend(R@V@R.T for R in rots)
        mean+=q/3
    arr=np.array(arr)
    assert abs(arr.mean(axis=0)).max()<1e-14
    combined=arr[:,None,:,:]+arr[None,:,:,:]
    assert abs(np.sum(combined**2,axis=(-1,-2)).mean()-2*float(mean))<1e-14
    return mean
a=laws([(6,8),(7,8),(7,9)])
b=laws([(7,7),(6,9),(8,8)])
assert b>a
print('A',a,'B',b)
print('B-A',b-a,'%.12g'%float(b-a))
print('relative change variance %.9f percent, rms %.9f percent'%(float(b/a-1)*100,(sqrt(b/a)-1)*100))
print('PASS direct tensor constructions and 10368 two-event rotation combinations')
