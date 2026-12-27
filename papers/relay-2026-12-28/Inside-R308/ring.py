"""R308. Integer enclosures for a moving reader on 32 sites. See Timing.md."""
from math import factorial, isqrt
from fractions import Fraction as R
import numpy as np

N=32
G=10**46
I=np.eye(N,dtype=object)*G
PAD=R(1,10**24)


def hop():
    # Taylor through degree 60 over an exact common denominator.
    D=10000**60*factorial(60)
    z=np.zeros(N,dtype=object)
    z[0]=1
    a=z*D
    v=D
    for j in range(1,61):
        assert v%(10000*j)==0
        v=v//(10000*j)*5131
        z=np.roll(z,1)-np.roll(z,-1)
        a+=v*z
    assert 8*2**61*10**60 < factorial(61)
    c=(a*G)//D
    return np.stack([np.roll(c,i) for i in range(N)],axis=1)


def carrier():
    # Unnormalized columns Re and Im of exp(i pi j / 8).
    r=isqrt(2*G*G)
    a=isqrt(((2*G+r)*G)//4)
    b=r//2
    c=isqrt(((2*G-r)*G)//4)
    w=[G,a,b,c,0,-c,-b,-a,-G,-a,-b,-c,0,c,b,a]
    return np.array([[w[j%16],w[(4-j)%16]] for j in range(N)],dtype=object)


def multiply(a,b):
    return (a@b)//G


def powers(a,k=33):
    result=[a]
    for _ in range(k-1):
        result.append(multiply(result[-1],result[-1]))
    return result


def evolved(p,t,x=I):
    assert t>=0 and t.bit_length()<=len(p)
    for j in range(t.bit_length()):
        if t&(1<<j):
            x=multiply(p[j],x)
    return x


def rootfloor(r):
    return R(isqrt(r.numerator*G*G//r.denominator),G)


def score(x):
    eta=1-R(sum(int(v)**2 for v in x.flat),N*G**2)
    L=max(0,eta-PAD)
    H=min(1,eta+PAD)
    return (1+rootfloor(L))**2/4,(1+rootfloor(H)+R(1,G))**2/4


def first(A,step,limit):
    p=powers(A,limit.bit_length())
    x=carrier()
    n=0
    mark=R(9,10)
    for i in reversed(range(len(p))):
        if n+(1<<i)>limit:continue
        y=multiply(p[i],x)
        a,b=score(y)
        assert b<mark or mark<a
        if b<mark:
            n+=1<<i
            x=y
    assert n<limit and (n+1)*step<=2**32
    lo=score(x)
    hi=score(multiply(A,x))
    assert lo[1]<mark<hi[0]
    return n+1,lo,hi


def bounds(a,b):
    k=10**15
    return '%d..%d'%(int(k*a),(k*b).__ceil__())


def trials():
    U=hop()
    for name,v,ports,step,limit in [
        ('against',-1,[0],1,256),
        ('adjacent',0,[0,1],1,256),
        ('with',1,[0],1,2**32),
        ('spaced',1,[0],8795,256)]:
        A=np.roll(U,-v,axis=0)
        if step>1:
            A=evolved(powers(A,step.bit_length()),step)
        A[ports,:]=0
        n,before,after=first(A,step,limit)
        yield name,step,n,before,after


def main():
    print('First 90% Bell crossing. Outward endpoints in units of 10^-15.')
    for name,step,n,before,after in trials():
        print(name, 'spacing',step,'visits',n,'ticks',n*step)
        print('previous visit',bounds(*before),'crossing',bounds(*after))
    U=hop()
    R0=np.roll(U,-1,axis=0)
    free=powers(R0,19)
    R0=R0.copy()
    R0[0,:]=0
    tap=powers(R0,19)
    x=carrier()
    for j in range(3):
        if j:
            x=evolved(free,196535-10000,x)
        x=evolved(tap,10000,x)
        print('burst',j+1,'tick',j*196535+10000,bounds(*score(x)))
    assert score(x)[0]>R('.92786')
    continuous=score(evolved(tap,403070,carrier()))
    print('every visit at tick 403070',bounds(*continuous))
    assert continuous[1]<R('.64')
    fixed=U.copy()
    fixed[0,:]=0
    fast=np.roll(U,1,axis=0)
    fast[0,:]=0
    one=np.roll(U,-1,axis=0)
    one[0,:]=0
    far=U.copy()
    far[[0,8],:]=0
    for name,matrix in [('fixed',fixed),('with',one),('against',fast),('far',far)]:
        print(name,'at tick 16',bounds(*score(evolved(powers(matrix,5),16,carrier()))))


if __name__=='__main__':
    main()
