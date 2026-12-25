"""Integer Clifford calculation. Amplitudes are stored before common normalization."""
from fractions import Fraction as F
from itertools import product
from math import factorial

def toggle(x,i):
    bit=1<<i
    return x^bit, (-1 if (x&(bit-1)).bit_count()%2 else 1)

def H(v,p,delta):
    out=[0]*len(v)
    for x,c in enumerate(v):
        if c:
            for i,a in enumerate((1,)+p):
                if a:
                    j,s=toggle(x,i)
                    out[j]+=s*c*a
    out[-1]+=delta*v[-1]
    return out

def dot(u,v):
    return sum(a*b for a,b in zip(u,v))

def moment(v,p,delta):
    u=H(H(v,p,delta),p,delta)
    n=dot(v,v)
    mean=F(dot(u,v),n)
    return mean,F(dot(u,u),n)-mean**2

def basis(n,i):
    return [int(j==i) for j in range(n)]

def axis(d,j,t=1):
    return tuple(t*int(i==j) for i in range(d))

def verify(d):
    n=2**(d+1)
    delta=F(1,2)
    zero=axis(d,-1)
    directions=[zero]+[axis(d,i) for i in range(d)]
    for x in range(n):
        for i in range(d+1):
            for j in range(d+1):
                a,b=toggle(x,i)
                c,e=toggle(x,j)
                s,t=toggle(a,j)
                w,y=toggle(c,i)
                assert s==w and b*t+e*y==2*int(i==j)
    count=0
    for length in range(d):
        for word in product(directions,repeat=length):
            v=basis(n,0)
            for p in word:v=H(v,p,delta)
            assert all(not a or i.bit_count()<=length for i,a in enumerate(v))
            for p in directions:
                assert H(H(v,p,delta),p,delta)==[(1+dot(p,p))*x for x in v]
                count+=1
    # H(e_i)/sqrt(2) is a quarter-period unitary up to a common phase
    # on each current state, even with the top perturbation present.
    v=basis(n,0)
    for p in directions[1:]:
        assert H(H(v,p,delta),p,delta)==[2*a for a in v]
        v=H(v,p,delta)
    assert dot(v,v)==2**d and v[-1]==0
    assert all(abs(v[(n-1)^(1<<i)])==1 for i in range(d+1))
    w0=moment(v,zero,delta)[1]
    assert w0==delta**2/2**d
    for j in range(d):
        for t in [1,2]:
            pair=[moment(v,axis(d,j,a),delta) for a in [t,-t]]
            assert all(mu==1+t*t for mu,w in pair)
            assert sum(w for mu,w in pair)/2-w0==t*t*w0
    witness=v
    # Only length d and an active H term in each dephasing can reach
    # a subset missing exactly one bit. Sum these terms with exact weights.
    totals=[F(0)]*(d+1)
    for word in product(directions,repeat=d):
        v=basis(n,0)
        weight=F(1,(d+1)**(d+1))
        for p in word:
            v=H(v,p,delta)
            weight/=2*(1+dot(p,p))
        for i in range(d+1):
            totals[i]+=weight*v[(n-1)^(1<<i)]**2
    z=F(factorial(d),(d+1)*(4*(d+1))**d)
    assert totals==[z]+[3*z]*d
    print("d",d,"uniform mixture excess",3*z*delta**2)
    print("d",d,"internal dimension",n,"short checks",count,"first excess",w0)
    if d==3:
        v=witness
        for j in range(3):
            print("Axis",j+1,"variances at steps -2,-1,0,1,2:",
                  *(moment(v,axis(d,j,t),delta)[1] for t in (-2,-1,0,1,2)))

for d in (2,3,4,5):
    verify(d)
print("Exact sparse checks passed.")
