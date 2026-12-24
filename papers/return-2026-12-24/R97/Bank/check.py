"""Inspect the bank and the site after a recorded change."""
from fractions import Fraction as Q
import numpy as np
from math import ceil,log
if not __debug__: raise RuntimeError('Assertions required')
N=12

def microscopic(d):
    # Normalized Hermitian skew generators, plus complements for the complex model
    I=np.eye(d)
    ts=[]
    for i in range(d):
        for j in range(i):
            z=np.outer(I[i],I[j])*np.sqrt(d/2)
            ts.append(1j*(z-z.T))
            if d==3: ts.append(z+z.T)
    if d==3:
        ts.extend([np.diag([1,-1,0])*np.sqrt(3/2),np.diag([1,1,-2])/np.sqrt(2)])
        P=np.diag([1,1,0])
    else:
        J=np.kron([[0.,-1.],[1.,0.]],np.eye(2))
        P=(I-1j*J)/2
    R=2*P-I
    assert np.allclose(R@R,I)
    odd=[(t-R@t@R)/2 for t in ts]
    a,b=(2,2) if d==4 else (3,6)
    assert np.allclose(sum(t@(I-P)@t for t in odd),a*P)
    assert np.allclose(sum(t@P@t for t in odd),b*(I-P))
    return a,b

def row(d,k,l):
    if d==3:
        m=8+k
        x,y=3*m,6*(N-m)
        h,D,e=3*k,8,(9*k*k+3*l*(l+2))//2
    else:
        m=(N+k)//2
        x,y=2*m,2*(N-m)
        h,D,e=0,6,k*k+l*(l+2)
    assert 0<=m<=N
    O=(N-1)*(x+y)
    E=N*(4*N+h)-e
    assert E>=0 and O==(N-1)*(N*(D-4)-h)
    assert E+O==N*(N-1)*D+4*N-e+h
    return x,y,O,E

for d in (4,3):
    microscopic(d)
    for k in (2,4):
        for l in (0,2):
            x,y,a,c=row(d,k,l)
            u,v,b,e=row(d,-k,l)
            assert (N-1)*(c-e)==N*(b-a)
            assert a+b==(528 if d==4 else 1056)
            assert Q(a,a+b)==(Q(1,2) if d==4 else Q(1,2)-Q(k,32))
            expected=Q((N+k)**2,(N-k)**2) if d==4 else (Q(5) if k==2 else None)
            for i in range(1,41):
                f,g=Q(i,41),Q(41-i,41)
                p,q=Q(i+2,45*(a+b+c+e)),Q(i,43*(a+b+c+e))
                left=Q(p*f*a,p*g*b)
                right=Q(q*f*b,q*g*a)
                assert left/right==Q(a,b)**2
                assert p*f*x>0 and q*f*u>0 and q*g*v>0
                if expected is not None:
                    assert (p*f*x)*(q*g*v)/((p*g*y)*(q*f*u))==expected
                else:
                    assert y==0 and v>0
            print(f'd={d} k={k} ell={l}  strength={a+b+c+e}  changed L,R={a},{b}  left final P={Q(y,x+y)}  swap ratio={expected or "zero denominator"}')
n=ceil(log(.01)/log(2/3))
assert n==12 and Q(2,3)**12 < Q(1,100) < Q(2,3)**11
print('Perfect final-site test with 12 L changes, real miss probability %.8f'%((2/3)**n))
print('Both one-site operators, 8 sector sums and 320 exact two-efficiency controls passed.')
