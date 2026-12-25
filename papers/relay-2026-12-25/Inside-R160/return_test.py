"""Synthetic returns and a finite clock. Standard library. No data acquisition."""
from math import sqrt,cos,sin,pi,ceil,fsum
from cmath import exp
from fractions import Fraction as F
from random import Random

def power(e,t):
    return abs(sum(exp(-1j*t*v) for v in e)/len(e))**2

def sinc(x):
    return sin(x)/x if x else 1.

def mean(e,T,M=None):
    def kernel(x):
        if M is None:return sinc(x)**2
        assert abs(x)<=pi*M/2+1e-10
        return (sinc(x)/sinc(x/M))**2
    return fsum(kernel((x-y)*T/2) for x in e for y in e)/len(e)**2

def finite(e,T,M):
    return (M+2*fsum((M-j)*power(e,j*T/M) for j in range(1,M)))/M**2

def main():
    rng=Random(160)
    for _ in range(800):
        t=rng.uniform(.01,4)
        M=rng.randrange(3,90)
        e=[rng.uniform(-.9,1.2) for _ in range(rng.randrange(2,13))]
        assert abs(mean(e,t,M)-finite(e,t,M))<1e-12
    print("800 finite clock probabilities checked by independent time averaging.")
    # Real and imaginary rational coordinates on a circle
    for _ in range(500):
        p=[F(rng.randrange(-80,80),100) for j in range(7)]
        x=[(1-q*q)/(1+q*q) for q in p]
        y=[2*q/(1+q*q) for q in p]
        a=sum(x)/len(p)
        b=sum(y)/len(p)
        s=a*a+b*b
        assert s>0
        c=sum(i*i-j*j for i,j in zip(x,y))/len(p)
        d=sum(2*i*j for i,j in zip(x,y))/len(p)
        v=sum((i*a+j*b-s)**2 for i,j in zip(x,y))/(s*len(p))
        z=((a*a-b*b)*d-2*a*b*c)/s
        assert c*c+d*d-(2*s-1)**2==4*(2*s-1)*v+4*v*v+z*z
    print("500 exact doubled-time identities on rational phase lists.")
    k=.4
    T=8*pi/3
    print("One doublet repeated three times, with intercepts all zero or (.5,-.25,-.25)")
    print("kind       r     early       doubled      mean       grid        nodes")
    for label,offset in [('common',(0,0,0)),('split',(.5,-.25,-.25))]:
        for r in [4,16,64,256,1024]:
            u=sqrt(1+r*r)
            e=[v+sign*u for sign in [-1,1] for v in offset]
            M=ceil(T*(max(e)-min(e))/pi)+1
            a,b=power(e,k/r),power(e,2*k/r)
            m,w=mean(e,T),mean(e,T,M)
            assert abs(m-w)<2/M**2
            assert abs(power(e,T)-cos(u*T)**2)<1e-10
            print("%-7s %5d   %.8f  %.8f  %.8f  %.8f   %5d"%(label,r,a,b,m,w,M))
        assert abs(a-cos(k)**2)<1e-6 and abs(b-cos(2*k)**2)<1e-6
        assert abs(m-(.5 if label=='common' else 5/18))<1e-7
    print("A single reading at T is identical for both examples at every r.")
    print("Three distinct slopes and a point with unequal weights.")
    for slopes in [(-1,0,1),(-1,1,1)]:
        q=power(slopes,k)
        D=power(slopes,2*k)-(2*q-1)**2
        assert q>.5 and D>0
        print(slopes,"doubled excess %.8f"%D)
    # Every fixed number of equally spaced late samples can alias a split.
    for M in range(2,52):
        e=[-19,-19,19,19]
        f=[e[j]+2*pi*M/T*(j%2) for j in range(4)]
        assert abs(finite(e,T,M)-finite(f,T,M))<1e-12
    print("50 deliberately undersampled clocks fooled by integer phase wraps.")
    print("PASS. Model examples only.")
if __name__=="__main__": main()
