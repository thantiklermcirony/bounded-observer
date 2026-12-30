"""R418. Static comparison by derivative recovery, all arithmetic rational."""
from math import comb,prod
from fractions import Fraction as F
from random import Random

def diff(mu,k):
    return sum((-1)**j*comb(k,j)*mu[j]*mu[k-j] for j in range(k+1))

def biased(mu,g):
    # First shift H by -gI, then add gP. Split the first P insertion.
    a=[sum(comb(k,j)*(-g)**(k-j)*mu[j] for j in range(k+1)) for k in range(len(mu))]
    b=[]
    for k in range(len(mu)):
        b.append(a[k]+g*sum(a[j]*b[k-1-j] for j in range(k)))
    return b

def solve(A,B,g,m):
    v=[F(1),F(0)]
    assert A[2]==B[2] and g
    v.append(A[2]/2)
    for r in range(4,2*m+1,2):
        s=v+[F(0),F(0)]
        s[r]=(A[r]-diff(s,r))/2
        s[r-1]=(diff(biased(s,g),r)-B[r])/(2*g*(r-2))
        v=s
    return v

def observed(E,p,g,m):
    v=[F(1)]*len(E)
    mu=[]
    for k in range(2*m+1):
        avg=sum(a*b for a,b in zip(v,p))
        mu.append(avg)
        v=[(x-g)*a+g*avg for x,a in zip(E,v)]
    return {k:diff(mu,k) for k in range(2,2*m+1,2)}

def test():
    rng=Random(417)
    for m in range(2,11):
        for _ in range(25):
            raw=rng.sample(range(-60,70),m)
            w=[rng.randint(1,13) for i in raw]
            p=[F(x,sum(w)) for x in w]
            g=F(rng.choice([-3,1,5]),rng.randint(1,9))
            E=[x-sum(b*t for b,t in zip(raw,p)) for x in raw]
            C=observed(E,p,0,m)
            D=observed(E,p,g,m)
            ans=solve(C,D,g,m)
            assert ans==[sum(t*x**r for t,x in zip(p,E)) for r in range(2*m+1)]
    print('225 weighted spectra (2 to 10 levels). Both signs of bias. Exact recovery through 2m.')

def path(m,c,g):
    v=[1]+[0]*(m-1)
    a=[]
    for _ in range(2*m+1):
        a.append(v[0])
        v=[(v[j-1]*j if j else 0)+(v[j+1]*(j+1) if j<m-1 else 0)
           +(c*v[j] if j==m-1 else 0)-(g*v[j] if j else 0) for j in range(m)]
    return [diff(a,k) for k in range(0,2*m+1,2)]

if __name__=='__main__':
    test()
    for m in range(2,21):
        c,g=3,-2
        a,b=path(m,c,g),path(m,-c,g)
        assert a[:-1]==b[:-1] and path(m,c,0)==path(m,-c,0)
        assert a[-1]-b[-1]==-4*c*g*(2*m-2)*prod(range(1,m))**2
    print('19 endpoint sign pairs (2 to 20 sites). First differing derivative at 2m.')
