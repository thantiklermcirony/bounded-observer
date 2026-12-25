"""R191. Compare directly propagated clocks with the spectral prediction."""
from math import pi,sin,cos,sqrt,expm1,log
from cmath import exp
from random import Random

def identity(n):
    return [[int(i==j) for j in range(n)] for i in range(n)]
def diag(d):
    return [[x*int(i==j) for j in range(len(d))] for i,x in enumerate(d)]
def adj(a):
    return [list(map(complex.conjugate,map(complex,row))) for row in zip(*a)]
def mul(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def tr(a):
    return sum(row[i] for i,row in enumerate(a))
def sq(a,b):
    return sum(abs(x-y)**2 for row,col in zip(a,b) for x,y in zip(row,col))
def avg(p):
    return sum(p)/len(p)
def propagate(alpha,beta,S,M):
    n=len(alpha)
    U=diag([exp(1j*a) for a in alpha])
    V=mul(mul(S,diag([exp(1j*b) for b in beta])),adj(S))
    A=B=identity(n)
    out=[]
    for j in range(1,M+1):
        A,B=mul(A,U),mul(B,V)
        p=sq(A,B)/(4*n)
        assert abs(p-(1-tr(mul(adj(A),B)).real/n)/2)<2e-12
        spectral=sum(abs(S[a][b])**2*sin(j*(alpha[a]-beta[b])/2)**2
                     for a in range(n) for b in range(n))/n
        assert abs(spectral-p)<2e-12
        if alpha==beta:assert abs(tr(A)-tr(B))<1e-11
        out.append(p)
        assert max(out)<=3*avg(out)+2e-12
    return out

rng=Random(1987331)
def rotation(n):
    s=identity(n)
    for _ in range(4*n):
        i,j=rng.sample(range(n),2)
        t=rng.random()*2*pi
        c,z=cos(t),sin(t)*exp(1j*2*pi*rng.random())
        a,b=s[i],s[j]
        s[i]=[c*x+z*y for x,y in zip(a,b)]
        s[j]=[-z.conjugate()*x+c*y for x,y in zip(a,b)]
    assert sq(mul(s,adj(s)),identity(n))<1e-24
    return s

if __name__=="__main__":
    for deg in (0,15,30,45,60,90):
        t=deg*pi/180
        p=propagate([0,pi/2],[0,pi/2],[[cos(t),-sin(t)],[sin(t),cos(t)]],8)
        assert all(abs(y-sin(t)**2*sin(j*pi/4)**2)<1e-12 for j,y in enumerate(p,1))
        print(f"Aligned spectra, rotation {deg:2d} degrees. mean {avg(p):.6f}, worst {max(p):.6f}")
    count=0
    for n in range(2,7):
        for k in range(12):
            a,b=([rng.uniform(-12,12) for _ in range(n)] for _ in range(2))
            p=propagate(a,b if k%2 else a,rotation(n),60)
            count+=len(p)
    print(count,"direct matrix comparisons, including all prefix windows")
    count=0
    for i in range(2001):
        x=pi*i/2000
        s=w=0
        for j in range(1,161):
            v=sin(j*x/2)**2
            s,w=s+v,max(w,v)
            assert w*j <= 3*s+1e-10
            if j>=8:assert w*j<=6*j*j*s/((j+1)*(2*j+1))+1e-10
            count+=1
    print(count,"scalar windows, including zero, pi, and wraparound")
    for M in (8,64,512,4096):
        x=.0001/M
        a=[sin(x*j/2)**2 for j in range(1,M+1)]
        r=max(a)/avg(a)
        assert abs(r-6*M*M/((M+1)*(2*M+1)))<1e-8
        print(f"near-extremal ratio M={M:4d}: {r:.7f}")
    # A one-off error and an unobserved half-tick are two different failures.
    assert max([0]*7+[1])>3*avg([0]*7+[1])
    assert all(abs(sin(pi*j))<1e-10 for j in range(1,101))
    assert abs(sin(pi/2))==1
    upper=-expm1(log(.05)/10000)
    print(f"zero of 10000 at 95%: average {upper:.9f}, max {3*upper:.9f}, RMS {sqrt(12*upper):.9f}, 2D {sqrt(24*upper):.9f}")
    assert upper<.0003 and 3*upper<.000899 and sqrt(12*upper)<.06 and sqrt(24*upper)<.0848
    assert abs((1-upper)**10000-.05)<1e-12
