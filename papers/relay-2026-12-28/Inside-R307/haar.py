"""Integer bounds for the random pure-state threshold. See Typical.md."""
from math import comb, isqrt
from fractions import Fraction as F

S=10**20
# Verified below by Machin's identity.
piL=F('3.14159265358979323846264')
piU=F('3.14159265358979323846265')


def atan_inv(n):
    vals=[(-1)**i*F(1,(2*i+1)*n**(2*i+1)) for i in range(36)]
    return sum(vals),sum(vals[:-1])


def constants():
    l,h=atan_inv(5)
    a,b=atan_inv(239)
    assert piL<16*l-4*b<16*h-4*a<piU
    # m(1/2) hypergeometric series. Absolute tail <= first omitted term times 2.
    t=F(1)
    u=t
    for k in range(32):
        t*=F((2*k-1)*(2*k+1),8*(k+1)*(k+2))
        u+=t
    assert F('.93279946') < u+2*t < u < F('.93279948')
    assert (1+3*(F(8,3)/piL)**2)/4 < F('.79038')
    assert (1+3*(u+2*t)**2)/4 > F('.902586')


def sum_root(r,a):
    # E Tr sqrt(W) / sqrt(pi), Laguerre connection weights.
    # Every downward truncation error is at most one grid unit.
    low=0
    err=0
    l=a+1
    binom=comb(2*l,l)
    for k in range(r):
        l=a+k+1
        v=(S*l*binom)>>(2*l)
        low+=v
        for j in range(1,r-k):
            v=v*((k+j)*(2*j-3)**2)//((a+k+j)*4*j*j)
            low+=v
            if v==0:
                break
        err+=(r-k)*(r-k+1)//2
        binom=binom*2*(2*l+1)//(l+1)
    return F(low,S),F(low+err,S)


def pretty(n,b):
    h=1<<b
    e=1<<(n-b-1)
    N=2*e
    L=1<<n
    assert L==N*h
    r=min(h,N)
    lo,hi=sum_root(r,abs(h-N))
    z=F(e*e-1,N*N-1)
    a=piL*lo**2/(L*N)
    c=(piU*hi**2+F(r,2))/(L*N)
    assert 0<a<c<1
    return z+(1-z)*a,z+(1-z)*c


def sqrt_upper(x):
    return F(1+isqrt(x.numerator*S*S//x.denominator),S)


def tail(n,y,low):
    # Cosine-squared of the mean angle. Derivative bounded on the test arc.
    t=F(9,10)
    if low:
        if y<=t:return F(1)
        slope=F(3,5)
    else:
        if y>=t:return F(1)
        slope=F(1) if y<F(1,2) else sqrt_upper(4*y*(1-y))
    x=(2**n-1)*(y-t)**2/slope**2
    # Use e^(-x) <= (1+x/2^16)^(-2^16), rounded upward after each square.
    v=F(1)/(1+x/65536)
    P=10**50
    k=(v.numerator*P+v.denominator-1)//v.denominator
    for _ in range(16):
        k=(k*k+P-1)//P
    return min(F(1),F(k,P))


def row(n):
    L=2**n
    delta=F(1,2*L-2)
    b=n//2
    _,up=pretty(n,b)
    down,_=pretty(n,b+1)
    x=sqrt_upper(up)+delta
    y=down-delta
    t=tail(n,x,False)
    v=tail(n,y,True)
    all_cuts=comb(n-1,b)*t+comb(n-1,b+1)*v
    return x,y,t,v,all_cuts


def main():
    constants()
    print("n   held    cap at one less    floor at held    fail one less / held / any subset")
    for n in [10,11,12,13,14,15,16,17,18,19,20,21,22]:
        a,b,x,y,z=row(n)
        print("%2d    %2d       %.9f          %.9f       %.3g   %.3g   %.3g"%(
              n,n//2+1,a,b,x,y,min(z,1)))
        if n>=16 and n%2==0:
            assert z<F(1,10000)
        if n==21:
            assert z<F(1,10**8)
    print("Columns 3/4 bound cosine squared of mean optimal angle. Tails rounded for display.")


if __name__=='__main__':
    main()
