"""Exact spectra, direct comparison returns and a separate five-qubit simulation."""
from fractions import Fraction as F
from itertools import product
from math import ceil, log

if not __debug__:
    raise RuntimeError('Enable assertions.')


def rank(rows):
    r = 0
    for j in range(len(rows)):
        i = next((i for i in range(r,len(rows)) if rows[i][j]), None)
        if i is None:
            continue
        rows[i],rows[r] = rows[r],rows[i]
        d = rows[r][j]
        for i in range(r+1,len(rows)):
            a = rows[i][j]/d
            rows[i]=[x-a*y for x,y in zip(rows[i],rows[r])]
        r+=1
    return r


def branch(x,y,s,c):
    # Diagonal records, physical normalization t(x)=c sum x.
    a,b = c*sum(y),c*sum(x)
    return tuple((a*u+b*v+2*s*u*v)/4 for u,v in zip(x,y))


def moments(x,c):
    v=x
    for _ in range(11):
        yield c*sum(v)
        plus,minus=[branch(v,x,s,c) for s in (1,-1)]
        v=tuple(a-b for a,b in zip(plus,minus))


def inspect(weights,c,N):
    p = [F(k,sum(weights)) for k in weights]
    assert sum(p)==1 and c>=1 and min(p)>0
    raw = tuple(v/c for v in p)
    w = tuple(v/N for v in raw)*N
    mu = [N**k*m for k,m in enumerate(moments(w,c))]
    assert mu==list(moments(raw,c))==[sum(v**(k+1) for v in p)/c**k for k in range(11)]
    r=len(set(p))
    for h in range(1,7):
        assert rank([[mu[i+j] for i in range(h)] for j in range(h)])==min(r,h)
    _,a,b,d = mu[:4]
    gap=b-a*a
    residual=d-b*b/a
    assert (gap==0)==(residual==0)==(r==1)
    assert gap>=0 and residual>=0 and b*b<=a**3
    assert c*sum((v*v-b/a*v)**2 for v in raw)==residual
    return r,a,gap,residual


print('Spectator weights; scale; distinct blocks, first mean, excess, squared residual')
for weights,c in [([1],4),([1,1,1,1],1),([3,1],F(5,2)),([4,2,1],1),([3,3,2,1],2)]:
    out=inspect(weights,F(c),4)
    print(weights,c,'=>',*out)
    if weights==[3,1]:
        assert out==(2,F(1,4),F(3,400),F(9,10000))
count=0
for n in range(1,5):
    for weights in product(range(1,4),repeat=n):
        for c in [1,F(7,4)]:
            inspect(weights,F(c),4)
            count+=1
print(count,'ordered exact model checks, Hankel orders 1 through 6.')


def two_swaps(bits):
    # Three qubits at 0,1,2. Hadamard-control-SWAP-Hadamard on 3, then 4.
    v=[0]*32
    v[sum(int(b)<<i for i,b in enumerate(bits))]=1
    for ctrl,b in [(3,1),(4,2)]:
        for step in range(2):
            for j in range(32):
                if j & (1<<ctrl):
                    continue
                k=j|(1<<ctrl)
                v[j],v[k]=v[j]+v[k],v[j]-v[k]
            if step==0:
                for j in range(32):
                    if j & (1<<ctrl) and j & 1 and not (j & (1<<b)):
                        k=j^1^(1<<b)
                        v[j],v[k]=v[k],v[j]
    assert sum(t*t for t in v)==16
    return tuple(F(sum(t*t for j,t in enumerate(v) if (j>>3)==r),16) for r in range(4))


# Combine each string with its complement at a(1-a)=1/8.
raw=[F(0)]*4
for bits in product([0,1],repeat=3):
    if bits[0]:continue
    probs=two_swaps(bits)
    assert probs==two_swaps([1-b for b in bits])
    for j,v in enumerate(probs):
        raw[j]+=v*F(5 if sum(bits)==0 else 1,8)
noisy=[F(a*b,64) for a,b in product((7,1),repeat=2)]
print('Two sign bits, first sign is low bit. Order ++, -+, +-, --.')
for name,row,ans in [('independent reporting noise',noisy,F(25,32)),('uneven spectator',raw,F(13,16))]:
    assert sum(row)==1 and row[0]+row[2]==F(7,8) and row[0]+row[3]==ans
    print(name,*row,'agreement',ans)
print('Midpoint',F(51,64),'Hoeffding 5 percent per hypothesis',ceil(2048*log(20)))
for k in [1,4,16,256]:
    u=F(9,16)+F(1,16*k)
    v=F(27,64)+F(1,64*k*k)
    assert 0<=v-u*u<F(27,256)
    print('Tail size',k,'excess',float(v-u*u))

def tagged(x,y,sign,d):
    # Unnormalized label masses on a common pure visible state.
    z=[F(0)]*len(d)
    for i,a in enumerate(x):
        for j,b in enumerate(y):
            if i==j:
                z[i]+=a*b*(1+F(sign,d[i]))/2
            else:
                z[i]+=a*b/4
                z[j]+=a*b/4
    return tuple(z)


def algebra(x,y,sign,d):
    a,b=sum(v*k for v,k in zip(x,d)),sum(v*k for v,k in zip(y,d))
    return tuple((b*u+a*v+2*sign*u*v)/4 for u,v in zip(x,y))


amount=0
for dist,ds in [([3,1],[1,1]),([3,1],[1,7]),([1,2,3],[2,1,5]),([1],[4])]:
    p=tuple(F(v,sum(dist)) for v in dist)
    x=tuple(v/k for v,k in zip(p,ds))
    u=sum(a*b for a,b in zip(p,x))
    m=sum(a*b*b for a,b in zip(p,x))
    states={1:[(p,x)]}
    for order in range(2,7):
        states[order]=[]
        for left in range(1,order):
            for (r,v),(s,w),sign in product(states[left],states[order-left],[-1,1]):
                h=tagged(r,s,sign,ds)
                q=algebra(v,w,sign,ds)
                assert h==tuple(val*k for val,k in zip(q,ds))
                states[order].append((h,q))
                amount+=1
    corr=F(0)
    for i,j,k in product([-1,1],repeat=3):
        corr+=i*k*sum(tagged(tagged(tagged(p,p,i,ds),p,j,ds),p,k,ds))
    assert corr==(m+u*u)/2
print('Classical labels versus arithmetic blocks through six leaves:',amount,'branches.')
u,m=F(3,4),F(5,8)
print('Ignore middle sign, first times third:',(m+u*u)/2,'versus common rate',m)
