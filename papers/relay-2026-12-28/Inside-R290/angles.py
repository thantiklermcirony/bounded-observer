"""Independent integer-polynomial check for rational angles h*pi/M.

Im((cot chi+i)^M), removing a factor cot chi when M is even,
has one root in y=cot^2 chi for every 0<h<M/2. Separate by reduced
denominator via exact division. Primitive parts have positive leading
coefficient. No numeric fitting, symbolic package or circuit assumptions.
"""
from math import gcd,comb,isqrt
from functools import lru_cache

def multiply(f,g):
    c=[0]*(len(f)+len(g)-1)
    for i,u in enumerate(f):
        for j,v in enumerate(g):
            c[i+j]+=u*v
    return tuple(c)

def quotient(f,g):
    r=list(f)
    z=[]
    for i in range(len(f)-len(g)+1):
        x,y=divmod(r[i],g[0])
        assert not y
        for j,w in enumerate(g):
            r[i+j]-=w*x
        z.append(x)
    assert not any(r)
    assert multiply(z,g)==tuple(f)
    return tuple(z)

@lru_cache(None)
def witness(M):
    assert M>=3
    f=[(-1)**j*comb(M,2*j+1) for j in range((M+1)//2)]
    g=gcd(*f)
    p=tuple(u//g for u in f)
    for d in range(3,M):
        if M%d==0:p=quotient(p,witness(d))
    assert gcd(*p)==1 and p[0]>0
    assert len(p)-1==sum(gcd(i,M)==1 for i in range(1,(M+1)//2))
    return p

def allowed(m):
    if m%2==0:return True
    for p in range(3,isqrt(m)+1,2):
        if m%p:continue
        while m%p==0:m//=p
        return m!=1
    return False

if __name__=='__main__':
    count=total=0
    for m in range(3,201):
        p=witness(m)
        assert (p[0]==1)==allowed(m)
        total+=len(p)-1
        count+=allowed(m)
    print("Denominators 3..200:",count,"allowed,",198-count,"excluded.")
    print("Separated",total,"primitive directions by exact division.")
    print(" M    primitive factor in descending powers of y")
    for m in (3,4,5,6,7,8,9,10,11,12,15,21,25):
        print(f"{m:2d}   ",*witness(m))
    assert witness(15)==(1,-28,134,-92,1)
