"""Exact rational interval for the reference shape constant. Python standard library."""
from fractions import Fraction as F
from math import comb,factorial
from pathlib import Path
import json

# Ascending monomial coefficients in the unit variable.
def add(*ps):
    out=[0]*max(map(len,ps))
    for p in ps:
        for i,a in enumerate(p):
            out[i]+=a
    return out

def scale(k,p):
    return [k*x for x in p]

def mul(*ps):
    p=[1]
    for q in ps:
        z=[0]*(len(p)+len(q)-1)
        for i,a in enumerate(p):
            if a:
                for j,b in enumerate(q):
                    z[i+j]+=a*b
        p=z
    return p

def diff(p):
    return [i*p[i] for i in range(1,len(p))]

def integ(p):
    return sum(F(c,i+1) for i,c in enumerate(p))

def cheb(coeff):
    # Chebyshev expansion on [0,1] via T_{k+1}=2(2t-1)T_k-T_{k-1}.
    a,b=[1],[-1,2]
    p=[0]
    for c in coeff:
        p=add(p,scale(c,a))
        a,b=b,add(mul([-2,4],b),scale(-1,a))
    return p

def positive(p):
    # Positive polynomial via Bernstein coefficients and exact dyadic subdivision.
    n=len(p)-1
    b=[sum(p[j]*comb(i,j)*(factorial(n)//comb(n,j)) for j in range(i+1))
       for i in range(n+1)]
    def split(b,depth):
        if min(b)>0:return 1
        assert b[0]>0 and b[-1]>0 and depth<32
        left,right=[],[]
        for j in range(n+1):
            left.append(b[0]<<(n-j))
            right.append(b[-1]<<(n-j))
            b=[a+c for a,c in zip(b,b[1:])]
        return split(left,depth+1)+split(right[::-1],depth+1)
    return split(b,0)

def check():
    if not __debug__:raise RuntimeError('Assertions required.')
    data=json.loads(Path(__file__).with_suffix('.json').read_text(encoding='utf8'))
    S=data['scale']
    assert type(S) is int and S>0 and S%100==0
    for k in ('dual','density','majorant'):
        assert all(type(z) is int for z in data[k])
    t=[0,1]
    u=[1,-1]
    # g(x)=12/x^2+t^2*Q(t)/S,  t=x/(1+x), u=1-t.
    # Check u*(2g''-g^2-a-b*x)*S^2. The inverse powers cancel.
    b=data['slope']
    assert type(b) is int and b<0
    a=47789*(S//100)-b
    q=cheb(data['dual'])
    v=mul(t,t,q)
    poly=add(scale(2*S,mul(u,u,u,u,u,diff(diff(v)))),
             scale(-4*S,mul(u,u,u,u,diff(v))),
             scale(-24*S,mul(u,u,u,q)),scale(-1,mul(u,v,v)),
             scale(-a*S,u),scale(-b*S,t))
    print('Lower polynomial certified on',positive(poly),'dyadic intervals.')
    # Trial density W(t)=t^4*(1-t)^4*Q(t), normalized to mean one by rescaling.
    c=data['density']
    assert min(c)>=0 and c[0]>0 and c[-1]>0
    m=len(c)+7
    Q=add(*(scale(z*comb(m,k),mul([0]*(k-4)+[1],[(-1)**i*comb(m-k-4,i)
            for i in range(m-k-3)])) for k,z in enumerate(c,4)))
    W=mul(t,t,t,t,u,u,u,u,Q)
    W2=diff(diff(W))
    # W''=t^2(1-t)^2 R. Divide exactly.
    assert W2[:2]==[0,0]
    R=[]
    for i,value in enumerate(W2[2:-2]):
        R.append(value+(2*R[-1] if i else 0)-(R[-2] if i>=2 else 0))
    assert mul(t,t,u,u,R)==W2
    P=cheb(data['majorant'])
    print('Reciprocal majorant certified on',positive(add(mul(Q,P),[-S*S])),'dyadic intervals.')
    norm=integ(W)
    mean=integ(mul(t,W))/norm
    upper=mean**4*integ(mul(R,R,P))/(norm*S*S)
    lower=F(a+b,S)
    assert lower==F(47789,100) and lower<upper<F(47791,100)
    # z*=5/4*(J0/6)^(1/5), strict fifth-power comparisons.
    zlo,zhi=F(300016,100000),F(300020,100000)
    assert 6*(4*zlo/5)**5<lower<upper<6*(4*zhi/5)**5
    assert 6*(4*F(300016645,10**8)/5)**5<lower<upper<6*(4*F(300018141,10**8)/5)**5
    print('Tighter bound from the exact upper certificate, 3.00016645 < z* < 3.00018141.')
    print('Painleve I extremal endpoint by (10), 3.00016 < z* < 3.00020.')
    print('J0 >= 477.89 and J0 < 477.91. Exact integer and rational checks passed.')
    print('Upper rounded up to millionths:',-(-upper.numerator*10**6//upper.denominator),'/ 1000000')

if __name__=='__main__':check()
