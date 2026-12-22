"""Integer certificate for one neutral tag and seven physical dimers.
No floating point, external libraries or approximate trigonometric values.
"""
from math import factorial
from fractions import Fraction as F
if not __debug__:raise RuntimeError('Keep assertions enabled.')
n=16
Q=2**80
Hz=64
d=10
steps=140*Hz
first=60*Hz

def mul(M,x):return [sum(a*b for a,b in zip(row,x)) for row in M]
def step_matrix():
    # Transpose of the Heisenberg propagator. A has positive upper links.
    D=10*Hz
    A=[[0 for _ in range(n)] for _ in range(n)]
    for j in range(n-1):
        A[j][j+1]=10 if j%2==0 else 1
        A[j+1][j]=-A[j][j+1]
    cols=[]
    den=D**d * factorial(d)
    for j in range(n):
        v=[int(i==j) for i in range(n)]
        col=[0]*n
        for k in range(d+1):
            fac=den//(D**k*factorial(k))
            col=[a+fac*b for a,b in zip(col,v)]
            v=mul(A,v)
        cols.append([a*Q//den for a in col])
    return list(zip(*cols))

def contrast(a,b):
    return sum(a[i]*b[i+1]-a[i+1]*b[i] for i in range(2,n,2))

def certificate():
    x=F(11,10*Hz)   # bound on the generator norm per step
    err=F(n,Q)+x**(d+1)/factorial(d+1)/(1-x/(d+2))
    # Inductively ||xhat|| <= 2, exact propagator has unit norm.
    drift=2*err+F(4,Q)
    E=steps*drift
    assert E<F(1,10**14)
    local=(2*E+E**2)/2
    interp=F(1,40*Hz) # |P'|<=1/20 and distance to closest grid point <=1/(2 Hz)
    M=step_matrix()
    a=[Q]+[0]*(n-1);b=[0,Q]+[0]*(n-2)
    low=(Q**2+1,-1);high=(-Q**2-1,-1)
    for k in range(1,steps+1):
        a=[x//Q for x in mul(M,a)]
        b=[x//Q for x in mul(M,b)]
        if k<first:continue
        u=contrast(a,b)
        low=min(low,(u,k));high=max(high,(u,k))
    p=F(Q**2+low[0],2*Q**2)
    cert=p-local-interp
    print('One tracial tag. Seven dimers. g=1, v=1/10, perfect initial pair order.')
    print('Grid points on [60,140]:',steps-first+1)
    print('Minimum scaled contrast and grid index:',*low)
    print('Maximum scaled contrast and grid index:',*high)
    print('Grid minimum probability, rounded down to 1e-9:',int(p*10**9),'/ 1000000000')
    print('One-vector accumulated error < 1e-14. Interpolation allowance:',interp)
    print('Certified probability at EVERY time, rounded down:',int(cert*10**7),'/ 10000000')
    assert cert>F(99,100)
if __name__=='__main__':certificate()
