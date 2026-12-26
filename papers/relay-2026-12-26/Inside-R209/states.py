"""Conditional three-time test on a finite reversible model. Exact lower certificate."""
from fractions import Fraction as F
import numpy as np
from scipy.linalg import expm
# Nonzero characters k=1,2,3 in the three modes, including full resets at 1/10.
costs=[[F(1),F('2.8'),F('3.7')],[F(11,3),F('1.8'),F(161,30)],
       [F('3.325'),F('3.775'),F(1)]]
# Real rate generator from the six cyclic Fourier coefficients.
def jump(r,z):
    a,b,c=[x-F('0.1') for x in r]
    w=[2,1,-1,-2,-1,1]
    return -(a*w[z]+b*w[(2*z)%6]+c*(-1)**z)/6
Q=np.zeros((18,18))
for i,r in enumerate(costs):
    y=[jump(r,z) for z in range(6)]
    assert min(y[1:])>=0 and sum(y)==0
    for x in range(6):
        for z in range(6):Q[6*i+x,6*i+(x+z)%6]=float(y[z])
Q+=.1*(np.ones((18,18))/18-np.eye(18))
t=F(2,5)
P=expm(float(t)*Q)
assert np.min(P)>0 and np.max(abs(P-P.T))<1e-12
k=np.array([1,2,3])
V=np.exp(-float(t)*np.array(costs,float))
H=V.T@V/3
for x in range(6):
    W=np.exp(2j*np.pi*(np.arange(18)[:,None]%6-x)*k[None,:]/6)
    # Stationary joint law with middle observation x, summed over hidden modes.
    joint=P[:,x::6]@P[x::6,:]/3
    assert abs(joint.sum()-1)<1e-12
    check=W.conj().T@joint@W
    assert np.max(abs(check-H))<1e-12
print('All six conditional tables agree with the full 18-state calculation.')
for row in H:print(' '.join('%.9f'%v for v in row))
print('Eigenvalues',*['%.9f'%v for v in np.linalg.eigvalsh(H)])
# Integral remainder of exp(-x) fixes the sign of the Taylor error for x>=0.
def bounds(x):
    a=b=F(1)
    for j in range(1,22):
        a*=-x/j
        b+=a
    assert 0<b<b-a
    return b,b-a
L=[[bounds(t*x) for x in r] for r in costs]
def entry(i,j,s):return sum(row[i][s]*row[j][s] for row in L)/3
n=10**8
C=[[F(int(entry(i,j,0)*n),n) for j in range(3)] for i in range(3)]
for i in range(3):
    for j in range(3):
        assert C[i][j]<=entry(i,j,0)<=entry(i,j,1)<C[i][j]+F(2,n)
print('Rational floor matrix in units of 1e-8')
for row in C:print(*[int(n*x) for x in row])
mu=F('0.0275')
for i in range(3):C[i][i]-=mu
(a,b,c),(_,d,e),(_,_,f)=C
minors=[a,a*d-b*b,a*d*f+2*b*c*e-a*e*e-d*c*c-f*b*b]
assert min(minors)>0
print('Leading minors of floor matrix minus .0275 I')
for x in minors:print(x)
limit=mu-F(6,n)
assert limit>3*F('0.009')
print('Smallest eigenvalue strictly above',float(limit))
print('Every table within 0.009 per entry has rank three.')
