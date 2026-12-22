"""One common real stochastic compression and three independent defects.
Run with Python 3 and NumPy. No random draws or files required.
"""
from math import sqrt
import numpy as np
from numpy.linalg import norm, lstsq, svd, qr

if not __debug__:
    raise RuntimeError("Enable assertions")


def check(x,y):
    assert np.max(np.abs(np.asarray(x)-y))<1e-11


s,d=np.array([[1.,1.],[1.,-1.]])/sqrt(2)
a,b=.5,sqrt(3)/2
J=np.zeros((5,2))
J[:2]=[s,d]
A=np.array([[3.,1.],[1.,3.]])/4
I=np.eye(5)
R=2*J@J.T-I
U=I.copy()
U[1:3,1:3]=[[a,-b],[-b,-a]]
W=R@U
check(J.T@J,np.eye(2))
check(U.T,U)
check(U@U,I)


def spectral(phases,weights):
    # First two basis vectors align both the input and its first image.
    z=np.array(phases)
    f=np.sqrt(weights)
    g=(z*f-a*f)/b
    Q=qr(np.column_stack([f,g]),mode='complete')[0]
    Q[:,:2]=np.column_stack([f,g])
    check(Q.conj().T@Q,np.eye(len(z)))
    V=-I.astype(complex)
    V[0,0]=1
    V[1:1+len(z),1:1+len(z)]=Q.conj().T@(z[:,None]*Q)
    check(V@J,W@J)
    return V


def test(name,V,expected):
    adj=V.conj().T
    check(adj@V,I)
    check(J.T@V@J,A)
    check(V@J@s,J@s)
    H=np.column_stack([J,V@J])
    coef=lstsq(H,adj@J,rcond=1e-12)[0]
    memory=norm(adj@J-H@coef)
    F=J.T@V@V@J
    herm=norm(F-F.conj().T)
    # Project onto the WHOLE +1 eigenspace, including any hidden fixed states.
    _,sigma,vh=svd(V-I)
    fixed=vh[sigma<1e-12].conj().T
    check(V@fixed,fixed)
    reset=norm((np.eye(2)-A)@J.T@fixed)
    gap=norm((V+adj)@J-2*J@A)**2
    check(gap,np.trace(F+F.conj().T+2*np.eye(2)-4*A@A))
    m2=d@F@d
    check([memory,herm,reset,gap,m2],expected)
    print(f'{name:14s} {memory:.8f}  {herm:.8f}  {reset:.8f}  {gap:.8f}  '
          f'{m2.real: .8f} {abs(m2.imag)*(-1 if m2.imag < -1e-11 else 1): .8f}')


z=(2+1j*sqrt(5))/3
four=spectral([1j,-1j,z,z.conjugate()],[1/8,1/8,3/8,3/8])
skew=spectral([1j,(4-3j)/5],[3/8,5/8])
check(R@U@R@J,W@J)
print('All use the same J and A=[[3,1],[1,3]]/4. Every step fixes J times the constant vector.')
print('F=J* V^2 J, d=(1,-1)/sqrt(2). Defects use Frobenius norms. Gap is squared.')
print('step             memory      herm(F)     reset       gap         Re(d*Fd)   Im(d*Fd)')
test('reference RU',W,[0,0,0,0,-.5])
test('four phases',four,[sqrt(8/27),0,0,1/3,-1/3])
test('skew pair',skew,[0,6/5,0,3/5,(-1-3j)/5])
test('repeat U',U,[0,0,sqrt(3)/4,3,1])
test('repeat RUR',R@U@R,[0,0,sqrt(3)/4,3,1])
print('PASS: each condition separately necessary. Even VJ is identical except for repeat U.')

# Real Hadamard overlap from the common normalized difference input.
# Binomial tails bounded by exact integers under iid common additive biases.
from math import comb
from fractions import Fraction as F

def miss(n,lo,hi,p,err):
    lower,upper = max(F(0),p-err),min(F(1),p+err)
    def mass(r,indices):
        a,b=r.numerator,r.denominator
        return F(sum(comb(n,k)*a**k*(b-a)**(n-k) for k in indices),b**n)
    return mass(lower,range(lo))+mass(upper,range(hi,n+1))

for n,bias in [(1200,F(0)),(1800,F(1,200))]:
    cuts=[0,7*n//24,11*n//30,7*n//10,n+1]
    probs=[F(1,4),F(1,3),F(2,5),F(1)]
    errors=[miss(n,lo,hi,p,bias) for lo,hi,p in zip(cuts,cuts[1:],probs)]
    print('trials',n,'bias <=',str(bias),'cutoffs',cuts[1:-1])
    print('Miss upper bounds (rounded) for reference, memory, reciprocity, reset:')
    print(' '.join(('below-1e-15' if 0<x<F(1,10**15) else '%.10g'%float(x)) for x in errors))
    assert all(x<F(1,100) for x in errors)
print('PASS: exact rational bounds below 1 percent for each stated alternative.')
