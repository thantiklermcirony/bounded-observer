"""Rigorous finite-N partial-transpose test on the infinite radial system.
All enclosures use integers. See Certificate.md for bounds and readout.
"""
from math import isqrt,factorial
from fractions import Fraction as F
S=10**24
M=128
L=56
D=21
G=[isqrt((n+1)*(n+3)*S*S) for n in range(M)]
vector=[(1717,0),(-3033,-3721),(881,-1227),(-4388,383),(-524,-1670),(-5582,-4255)]
def start(sign):
    # true w=sqrt(5)-2. Lower approximation of w and upper for sqrt(1-w^2).
    w=isqrt(5*S*S)-2*S
    assert 0<w+1<S//4
    # amplitude squared (n+1)(n+2)/2 (1-w^2)^3 w^(2n)
    t0,t1=S,S
    row=[]
    err=0
    for n in range(M):
        c=(n+1)*(n+2)//2
        lo=isqrt(c*(S*S-(w+1)**2)**3*t0**2)//S**3
        hi=isqrt(c*(S*S-w**2)**3*t1**2)//S**3+1
        err+=hi-lo
        row.append([(lo,0),(0,sign*lo),(-lo,0),(0,-sign*lo)][n%4])
        t0=t0*w//S
        t1=(t1*(w+1)+S-1)//S
    # n>=M: (n+2) 4^(-n), ratio at most 1/2
    return row,err+(2*(M+2)*S+4**M-1)//4**M

def frequency(j,arm,n):
    # (j+x)/L = a.  P=3+2n+aE=P0+P1*x
    num=(7+4*n+(24 if arm==2 else 0))*L+(25 if arm==1 else 1)*j
    inc=25 if arm==1 else 1
    assert inc*L<=num and num<=2*L*324
    f=isqrt(num*S*S//(2*L));last=0
    out=[]
    for k in range(D+1):
        out.append(4*(j*f+last)//L)
        last,f=f,f*inc*(1-2*k)//(num*(2*k+2))
    return out

def step(p,j,arm):
    freq=[frequency(j,arm,n) for n in range(M)]
    series=[p]
    for k in range(D):
        cur=series[k]
        new=[]
        denom=S*j*(k+1)
        for n,(x,y) in enumerate(cur):
            a=-k*S*x
            b=-k*S*y
            if n:
                u,v=cur[n-1]
                a+=G[n-1]*u
                b+=G[n-1]*v
            if n<M-1:
                u,v=cur[n+1]
                a-=G[n]*u
                b-=G[n]*v
            terms=freq[n]
            for i in range(k+1):
                u,v=series[k-i][n]
                a+=terms[i]*v
                b-=terms[i]*u
            new.append((a//denom,b//denom))
        series.append(new)
    # Each component of (j+x)p' - (G-i f)p.
    mag=[sum(abs(u)+abs(v) for u,v in col) for col in series]
    low=M*j*D*(D+1)
    high=(D+2*(M+2))*mag[D]
    # upper bound on 1-norm of sum over unbalanced frequency products
    fm=[max(abs(z) for z in t) for t in zip(*freq)]
    s=0
    for k in range(D+1):
        s+=fm[D-k]
        high+=(s*mag[k]+S-1)//S
    # sqrt Taylor remainder and integer roundoff of all multipliers
    assert 216*S < (L-1)*L**D
    high+=((40*(D+1)+3)*sum(mag)+S-1)//S
    # Unresolved link into the full infinite space
    edge=(M+2)*sum(abs(col[-1][0])+abs(col[-1][1]) for col in series)
    inc=(low+high+edge+j-1)//j
    out=[(sum(z[0] for z in col),sum(z[1] for z in col)) for col in zip(*series)]
    return out,inc

def run(sign,arm):
    row,e=start(sign)
    for j in range(L,3*L):
        row,inc=step(row,j,arm)
        e+=inc
    return row,e

def mul(x,y):
    a,b=x;c,d=y
    return a*c-b*d,a*d+c*b
def conj(x):return x[0],-x[1]
def inner(x,y):return tuple(map(sum,zip(*(mul(a,conj(b)) for a,b in zip(x,y)))))
def enclosure(q,unit=10**10):
    return q.numerator*unit//q.denominator,-((-q.numerator*unit)//q.denominator)
if __name__=="__main__":
    states=[]
    errors=[]
    for sign in [1,-1]:
        for arm in [0,1,2]:
            x,e=run(sign,arm)
            states.append(x)
            errors.append(e)
            print(sign,arm,"norm error upper x10^12",enclosure(F(e,S),10**12)[1],flush=True)
    total=0
    for i in range(6):
        for j in range(6):
            left=(j//3)*3+i%3
            right=(i//3)*3+j%3
            total+=mul(mul(conj(vector[i]),vector[j]),inner(states[left],states[right]))[0]
    q=F(total,6*S*S*inner(vector,vector)[0])
    err=F(max(errors),S)
    dev=2*err+err*err
    print("PT expectation x10^10",enclosure(q-dev)[0],enclosure(q+dev)[1])
    assert q+dev < -F(46,10000)
    assert q+dev < -F(4633,10**6)
    assert err < F(18,10**9)
    A=3
    delta=F(1,100000)
    end=A+delta
    assert 16*end*(11*end/A+13)<35**2
    eps=35*delta
    null=F(1,2)+eps
    alt=(1-(q+dev))/2-eps
    print("memory lower x10^10",enclosure(alt)[0],"null upper x10^10",enclosure(null)[1])
    threshold=F(50115,100000)
    margin=F(8,10000)
    assert min(alt-threshold,threshold-null)>=margin
    x=2*4200000*margin**2
    assert sum(x**n/factorial(n) for n in range(20))>200
    pi=F(22,7)
    peak=(2*pi/delta)**2/(16*A)
    pressure=(8*pi**3/(16*A*delta**3)+peak/A)/(3*A*A)
    assert peak<83*10**8 and pressure<2*10**14
    print("pulse energy <8.3e9 and absolute pressure <2e14 in normalized units")
    print("4200000 independent readings, one-sided error less than 1/200 in either case")
