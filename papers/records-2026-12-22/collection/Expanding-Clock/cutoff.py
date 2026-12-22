"""Finite-sample lower certificates for the FLRW example in Cutoff.md.

Only Python's standard library is used. Candidate inverses from Decimal
are checked with integer arithmetic against verified entry intervals.
"""
from decimal import Decimal, localcontext
from math import isqrt, factorial
from fractions import Fraction

S = 10**205

def add(a,b):
    return (a[0]+b[0],a[1]+b[1])

def neg(a): return (-a[1],-a[0])
def sub(a,b): return add(a,neg(b))

def quo(a,b):
    assert b>0
    return (a[0]//b,-((-a[1])//b))

def mul(a,b):
    l,h=a
    p,q=b
    r=(l*p,l*q,h*p,h*q)
    return quo((min(r),max(r)),S)

def inv(a):
    assert a[0]>0
    return (S*S//a[1], -((-S*S)//a[0]))

def sqrt(a):
    assert a[0]>=0
    return (isqrt(a[0]*S),isqrt(a[1]*S)+1)

def num(i,j=1): return quo((i*S,i*S),j)
one=num(1)
two=num(2)
r2=sqrt(two)

def taylor(x,kind):
    # x <= 12. Exp tail after 420 terms < 1/S, also valid for sin/cos.
    assert 0<=x[0] and x[1]<=12*S
    assert 3**12*12**420*S<factorial(420)
    a=one
    result=num(0)
    for k in range(420):
        c={'sin':(0,1,0,-1),'cos':(1,0,-1,0),'exp':(1,1,1,1)}[kind][k%4]
        if c==1:result=add(result,a)
        if c==-1:result=sub(result,a)
        a=quo(mul(a,x),k+1)
    return add(result,(-1,1))

def loga(a):
    # Four square roots, then log a = 32 atanh(z).
    for _ in range(4):a=sqrt(a)
    z=mul(sub(a,one),inv(add(a,one)))
    assert -S//2<=z[0]<=z[1]<=S//2
    assert 64*S < 2**721
    p=z
    z2=mul(z,z)
    result=num(0)
    for k in range(360):
        result=add(result,quo(p,2*k+1))
        p=mul(p,z2)
    return add(mul(num(32),result),(-1,1))

def design(shells,T):
    d=11+2*len(shells)
    dt=num(T.numerator,T.denominator*(d-1))
    cos0=[]
    sin0=[]
    for m in shells:
        t=mul(sqrt(num(2*m-1)),dt)
        cos0.append(taylor(t,"cos"))
        sin0.append(taylor(t,"sin"))
    c=[one]*len(shells)
    b=[num(0)]*len(shells)
    matrix=[]
    for j in range(d):
        x=taylor(quo(mul(dt,num(j)),2),"exp")
        ch=quo(add(x,inv(x)),2)
        sh=quo(sub(x,inv(x)),2)
        a=add(ch,mul(r2,sh))
        u=quo(mul(add(sh,mul(r2,ch)),inv(a)),2)
        g=add(mul(a,a),num(1,2))
        l=loga(a)
        v=[one]
        for _ in range(4): v.append(mul(v[-1],u))
        matrix.append([mul(entry,inv(g)) for entry in v+[mul(k,l) for k in v]+c+b]+[one])
        c,b=([sub(mul(p,q),mul(r,s)) for p,q,r,s in zip(c,cos0,b,sin0)],
             [add(mul(p,q),mul(r,s)) for p,q,r,s in zip(c,sin0,b,cos0)])
    return matrix

def estimate(matrix):
    d=len(matrix)
    with localcontext() as ctx:
        ctx.prec=190
        a=[[Decimal((p+q)//2)/S for p,q in row]+[Decimal(i==j) for j in range(d)]
           for i,row in enumerate(matrix)]
        for i in range(d):
            j=max(range(i,d),key=lambda j:abs(a[j][i]))
            a[i],a[j]=a[j],a[i]
            pivot=a[i][i]
            a[i]=[v/pivot for v in a[i]]
            for j in range(d):
                if j!=i:
                    a[j]=[u-a[j][i]*v for u,v in zip(a[j],a[i])]
        return [[int(v*S) for v in row[d:]] for row in a]

def certify(matrix):
    B=estimate(matrix)
    sums=[sum(map(abs,row)) for row in B]
    norm=max(sums)
    last=sums[-1]
    err=0
    for i,row in enumerate(B):
        value=0
        for j,col in enumerate(zip(*matrix)):
            lo=hi=-(i==j)*S*S
            for v,(a,b) in zip(row,col):
                u,w=(a,b) if v>=0 else (b,a)
                lo+=u*v
                hi+=w*v
            value+=max(abs(lo),abs(hi))
        err=max(err,value)
    assert 10**20*err<S*S and err*norm*10**10 < last*S*S
    # If E=I-BM, inverse row norm <= (last + ||E||*norm/(1-||E||))/S
    return Fraction(S*(S*S-err),last*(S*S-err)+norm*err)

def lower(x):
    assert 0<x
    power=0
    while x<1000:
        x*=10
        power-=1
    while x>=10000:
        x/=10
        power+=1
    d=x.numerator//x.denominator
    return "%i.%03ie%+i"%(d//1000,d%1000,power+3)

if __name__=="__main__":
    windows=[Fraction(3,50),Fraction(1,2),Fraction(2),Fraction(4),Fraction(8),Fraction(12)]
    print("Relative residual lower bounds, forward optical duration",*(str(t) for t in windows))
    for m in (0,1,2,4,9,16):
        shells=range(1,m+1)
        print("shell cap",m,"samples",11+2*m,*(lower(certify(design(shells,t))) for t in windows))

