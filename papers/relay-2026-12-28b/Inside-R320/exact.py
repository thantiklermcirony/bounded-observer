"""R320 exact rational comparison, independent of the floating point eigensolver."""
from fractions import Fraction as F
from math import comb
assert __debug__

def solve(A,b):
    n=len(A)
    rows=[list(A[j])+[b[j]] for j in range(n)]
    for j in range(n):
        v=rows[j][j]
        assert v>0
        rows[j]=[x/v for x in rows[j]]
        for i in range(n):
            if i==j:continue
            t=rows[i][j]
            rows[i]=[x-t*y for x,y in zip(rows[i],rows[j])]
    ans=[row[-1] for row in rows]
    assert [sum(a*x for a,x in zip(row,ans)) for row in A]==list(b)
    return ans

def choose(n,k):return comb(n,k) if 0<=k<=n else 0
def exact(d,detector,seq,b):
    """Unnormalized binomial polynomial basis. Vector e_i has norm squared binom(2d,i)."""
    m=len(seq)
    assert sum(seq)==0
    rng=range(d)
    def poly(n,j):return sum((-1)**i*choose(n,i)*choose(2*d-n,j-i) for i in range(j+1))
    v=[[poly(n,j) for j in rng] for n in range(2*d+1)]
    w=[F(comb(2*d,n),2**(2*d-1)) for n in range(2*d+1)]
    gram=[comb(2*d,j) for j in rng]
    answer=[]
    for odd in (0,1):
        ns=range(odd,2*d+1,2)
        T=[[[w[n]*v[n][i]*v[n][j] for j in rng] for i in rng] for n in ns]
        assert all(sum(row[i][j] for row in T)==(gram[i] if i==j else 0)
                   for i in rng for j in rng)
        result=F()
        for s in range(m):
            rate=[1/(1+b*seq[(s+a)%m]) for a in range(len(T))]
            A=[[sum(r*row[i][j] for row,r in zip(T,rate)) for j in rng] for i in rng]
            y=solve(A,[F(gram[i] if i==detector else 0) for i in rng])
            result+=1-y[detector]
        answer.append(result/m)
    return answer

word='+++-++-++++---+----+++-+---+--+-'
f=[1 if c=='+' else -1 for c in word]
assert len(f)==32 and sum(f)==0
assert all(sum(x*f[(i+j)%32] for i,x in enumerate(f))==0 for j in range(1,5))
for b in [F(1,4),F(1,2),F(3,4)]:
    a=exact(4,1,[1,-1]*16,b)
    z=exact(4,1,f,b)
    assert a==[0,0] and z[0]>0 and z[1]==0
    print('contrast',b,'alternating',sum(a),'paired',sum(z),'decimal %.12f'%float(sum(z)))
    if b==F(1,2):assert abs(float(sum(z))-.045252228345)<5.e-13
