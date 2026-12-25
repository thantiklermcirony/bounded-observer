"""Density-clock calculation in the symmetric occupation basis.
Shows model probabilities, not trial data. Pure Python 3.12.
"""
from math import comb, factorial, fsum, sqrt, pi
from cmath import exp
from functools import lru_cache

lam,eta=768768,1/256
B1=16/35
beta=pi/(2*lam*B1)
chi=lam*beta**2*(1024/3003)/8
nu=(2-4*chi+32*chi**2)**2
coeff=[0.]
c=1
for j in range(1,13):
    c*=(1.5-j)/j
    coeff.append(-lam*c*(4**(3*j)*factorial(3*j)**2/factorial(6*j+1)))

def phase(t):
    return fsum(coef*t**k for k,coef in enumerate(coeff) if k)

def norm(v):
    return sum(abs(t)**2 for t in v)

@lru_cache(maxsize=2)
def rows(n):
    C=[comb(n,k) for k in range(n+1)]
    M=[]
    for j,w in enumerate(C):
        K=[1,n-2*j]
        for k in range(1,n):
            num=(n-2*j)*K[k]-(n-k+1)*K[k-1]
            assert num%(k+1)==0
            K.append(num//(k+1))
        M.append([K[k]*sqrt((w/2**n)/C[k]) for k in range(n+1)])
    return M

def change(v):
    return [sum(a*b for a,b in zip(row,v)) for row in rows(len(v)-1)]

def y(v,r,weight=1.,total=None):
    # r multiplies Y on each of j active sites, diluted by the whole N
    n=len(v)-1
    if total is None:total=n
    t=change([(-1j)**(k%4)*a for k,a in enumerate(v)])
    t=change([exp(1j*weight*total*phase(r*(n-2*k)/total))*a for k,a in enumerate(t)])
    return [1j**(k%4)*a for k,a in enumerate(t)]

def model(n,weights=(1.,)*5):
    a,b,c,d,e=weights
    v=y([1.]+[0.]*n,beta,a)
    assert abs(norm(v)-1)<1e-11
    for k in range(n+1):
        u=eta*(n-2*k)/n
        v[k]*=exp(1j*n*(b*phase(u)+c*phase(-u)))
    v=y(v,-beta,d)
    assert abs(norm(v)-1)<1e-10
    latent=[abs(t)**2 for t in v]
    recorded=[0.]*(n+1)
    for j,p in enumerate(latent):
        if j==0 or p<1e-22:
            recorded[j]+=p
            continue
        t=y([1.]+[0.]*j,2*beta,e,n)
        assert abs(norm(t)-1)<1e-10
        for k,r in enumerate(t):
            recorded[k]+=p*abs(r)**2
    assert abs(sum(recorded)-1)<1e-10
    return latent,recorded

def limiting(j):
    return 0 if j%2 else comb(j,j//2)/2**j*(nu/(nu+1))**(j//2)/sqrt(1+nu)

def compare(n):
    a,b=model(n)
    odd=sum(b[1::2])
    interior=sum(b[2:-1:2])
    mean=sum(j*p for j,p in enumerate(b))
    tv=(sum(abs(p-limiting(i)) for i,p in enumerate(b))+
        1-sum(limiting(i) for i in range(n+1)))/2
    assert abs(a[0]-b[0])<1e-10
    assert odd<1e-9
    if n==64:assert .5539<interior<.555
    print(f'{n:4d} {b[0]:.7f} {interior:.7f} {mean/n:.7f} {tv:.7f}')
    return tv

if __name__=='__main__':
    print("N    P(empty)  P(even*)  fraction  TV(limit)")
    prev=2.
    for n in (4,8,16,32,64,128,256):
        v=compare(n)
        assert v<prev
        prev=v
    print("large N",f"{limiting(0):.8f}",f"{1-limiting(0):.8f}")
    for w in ((1.0001,1.0001,1.000099,.9999,1.0001),(1,1.0001,.9999,1,1)):
        a,b=model(64,w)
        print("middle skew %.1e   odd %.6f   even* %.6f"%(
            w[1]-w[2],sum(b[1::2]),sum(b[2:-1:2])))
    print("PASS")
