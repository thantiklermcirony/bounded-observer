"""Exact lower-bound tests, finite reachability and a non-unique rest example."""
from fractions import Fraction as F
from itertools import product
from collections import Counter

def mirror(t):
    a,b,u,v=t
    return b,a,v,u

def inverse(t):
    a,b,u,v=t
    return 1/a,1/b,-u/a,-v/b

def apply(t,z):
    a,b,u,v=t
    x,y=z
    return a*x+u,b*y+v

def moves(t):
    return dict(zip('ABab',(t,mirror(t),inverse(t),mirror(inverse(t)))))

def run(word,table):
    z=0,0
    for letter in reversed(word):
        z=apply(table[letter],z)
    return z

def summary(t):
    table=moves(t)
    a,b,u,v=t
    s=a*b
    L,Q,R,S=[sum(run(w,table)) for w in ('AB','AABB','ba','bbaa')]
    assert L==(1+b)*u+(1+a)*v and Q==(1+a)*(1+b*b)*u+(1+b)*(1+a*a)*v
    assert Q==(s+a+b-1)*L+2*(1-s)*(u+v)
    assert R==-L/s and S==-Q/s**2
    return L,Q,R,S

def minimum(table,n):
    charges=Counter(sum(run(w,table)) for w in product(table,repeat=n))
    return min(charges),charges[0],sum(v for k,v in charges.items() if k<0)

bad=[(F(2),F(j,10),F(3),-1-F(j,10)) for j in (10,6,4)]
print('Letters read right to left. Lower case denotes the actual inverse.')
for t in bad:
    table=moves(t)
    print('a b u v =',*t,'   L Q reverse-L reverse-Q =',*summary(t))
    for n in range(1,5):
        print(n,4**n,'words, min / zeros / negatives:',*minimum(table,n))
for t in bad[1:]:
    assert all(minimum(moves(t),n)[0]>=0 for n in range(1,4))
    assert minimum(moves(t),4)[0]<0

def launch(a,m):
    return a,1/a,m*(a-1),m*(1/a-1)

def extrema(a,b,K):
    s=a*b
    c=s+a+b-1
    assert c>=0 and a!=b and s!=1
    e=2*K*abs(s-1)/(1+c*s if s>1 else s*s+c)
    l=s*e if s>1 else -e
    u=(l-(1+a)*K)/(b-a)
    v=K-u
    readings=summary((a,b,u,v))
    assert min(readings)==-e
    print('a / b / K / least tolerance / four costs:',a,b,K,e,*readings)
for b in (F(3,5),F(2,5),F(501,1000),F(499,1000)):
    extrema(F(2),b,F(1))

# Mixed words are AC(CA)^(-1) and CA(AC)^(-1).
def mixed(a,c,m,n):
    A,C=launch(a,m),launch(c,n)
    table={'A':A,'C':C,'a':inverse(A),'c':inverse(C)}
    z=run('ACac',table)
    w=run('CAca',table)
    assert (z[0]+w[0],z[1]+w[1])==(0,0)
    coeff=(a-1)*(c-1)*(1+1/(a*c))
    assert sum(z)==coeff*(n-m)
    return sum(z),sum(w)
for n in (F(4),F(5)):
    for c in (F(3),F(1,3)):
        print('motion 2 and',c,'scales 4 and',n,'cross costs',*mixed(F(2),c,F(4),n))
for a,b in product(range(1,9),repeat=2):
    for u,v in product(range(-4,5),repeat=2):
        if u+v<=0:continue
        t=F(a,4),F(b,4),F(u),F(v)
        x,y,r,q=t
        success=min(summary(t))>=0
        assert success==(x*y==1 and r+x*q==0 and q+y*r==0)
        if success:
            m=r/(x-1)
            assert m>0 and launch(x,m)==t
print('All 2304 positive-cost grid cases obey the equivalence.')
