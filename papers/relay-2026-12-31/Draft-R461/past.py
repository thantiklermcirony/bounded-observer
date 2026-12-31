"""Exact probabilities and conditional moment matrices. No physical data."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, log10

def weight(j):
    return F(15*3**(6-j)+(-1)**j*5**(6-j),16*4**6)

words={s:weight(sum(s)) for s in product(range(2),repeat=6)}
assert min(words.values())>0 and sum(words.values())==1
def avg(f):
    return sum(f(s)*p for s,p in words.items())

mom=[avg(lambda s: int(all(s[:k]))) for k in range(7)]
assert mom==[(15*F(1,4)**k+F(-1,4)**k)/16 for k in range(7)]
score=[int(j==3)-F(comb(j,2),6)+F(j,48) for j in range(4)]
gap=avg(lambda s: score[sum(s[:3])])
assert gap==F(-1,256)
print('Six bit words',len(words),'moments',*(str(x) for x in mom))
print('score',*(str(x) for x in score),'mean',gap,'TV lower',-gap/(max(score)-min(score)))
g=lambda x:F(7*x-2,5)
q=avg(lambda s:s[0]*(1+g(s[1])*g(s[2]))/2)/mom[1]
assert q==F(77,160)
print('herald',mom[1],'match',q,'deficit',F(1,2)-q)
for k in range(1,4):
    for v in product([-1,1],repeat=2**k):
        h=dict(zip(product(range(2),repeat=k),v))
        assert avg(lambda s:h[s[:k]]*h[s[k:2*k]])>=0
    print('unconditioned deterministic binary probes',k,2**(2**k))

t={(0,0):5,(1,0):6,(0,1):6,(2,0):11,(0,2):11,(1,1):4,
   (3,0):77,(0,3):77,(2,1):3,(1,2):3}

def pd(A):
    # Strict positivity by fraction-free symmetric elimination
    old=1
    while A:
        u=A[0][0]
        if u<=0:
            return False
        B=[]
        for r in A[1:]:
            row=[]
            for i,x in enumerate(r[1:],1):
                val,rem=divmod(u*x-r[0]*A[0][i],old)
                assert rem==0
                row.append(val)
            B.append(row)
        A=B
        old=u
    return True

def checks(n):
    count=0
    for a in range(n+1):
        for b in range(n-a+1):
            for m in range((n-a-b)//2+1):
                ij=[(j,k-j) for k in range(m+1) for j in range(k+1)]
                A=[[t[a+i+h,b+j+l] for i,j in ij] for h,l in ij]
                if not pd(A):
                    return 0
                count+=1
    return count

for n in range(3,10):
    exponent=0
    if n>3:
        while True:
            t.update({(i,n-i):2**exponent*factorial(i) for i in range(n+1)})
            if checks(n):
                break
            exponent+=1
    count=checks(n)
    assert count
    M=sum(comb(n,i)*comb(n-i,j)*v for (i,j),v in t.items())
    witness=t[2,1]+t[1,2]+t[0,0]-3*t[1,1]
    assert witness==-1 and (n!=3 or M==303)
    print('ternary N',n,'C exponent',exponent if n>3 else '-', 'PD forms',count,
          'log10(P(all prefix Z))',round(log10(303)-log10(M),4),
          'scaled witness',witness)
