"""Constructive arithmetic for equal-norm two-plus-two charge pairs."""
from collections import defaultdict
from itertools import product
from math import gcd

def norm(z):return sum(a*a for a in z)
def dot(z,w):return sum(a*b for a,b in zip(z,w,strict=True))

def sectors(m,n,t):
    K=m*m+n*n
    assert gcd(m,n)==1 and K%2 and t%2==0
    assert (t*n-m)%K==0 and (t*m+n)%K==0
    result=[]
    for x,y,h in [(m,-n,1),(n,m,1),(m,n,-1),(-n,m,-1)]:
        r=(h*x+t*y)//K; s=(h*y-t*x)//K
        assert (K*r-t*y,K*s+t*x)==(h*x,h*y)
        assert (r-x)%2==0 and (s-y)%2==0
        if K>1:assert max(abs(x),abs(y))<K
        col=((x+r)//2,(y+s)//2,(x-r)//2,(y-s)//2)
        result.append((x,y,h,r,s,col))
    sig=(1,1,-1,-1)
    for i,ci in enumerate(result):
        for j,cj in enumerate(result):
            v=sum(a*b*c for a,b,c in zip(sig,ci[-1],cj[-1]))
            assert v==(sig[i] if i==j else 0)
    return result

def design(z,w):
    if norm(z)!=norm(w):raise ValueError('Unequal squared charges')
    if z==w==(0,0):return (1,0,0,0,0,0)
    # Try a quarter-turn relabelling of w until the reduced tangent has opposite parity.
    for phase in range(4):
        x,y=z;u,v=w
        m=norm(z)+dot(z,w);n=y*u-x*v
        if m:
            d=gcd(m,n);m//=d;n//=d
            if (m+n)%2:
                K=m*m+n*n
                a=(x+u)//(2*m);b=(y+v)//(2*m)
                assert (m*a-n*b,n*a+m*b)==z
                assert (m*a+n*b,-n*a+m*b)==w
                t=(m*pow(n,-1,K))%K if K>1 else 0
                if t%2:t-=K
                return (m,n,t,a,b,phase)
        w=(-v,u)
    raise ArithmeticError('No unit rotation found')

def check(z,w):
    m,n,t,a,b,phase=design(z,w)
    cols=sectors(m,n,t)
    labels=tuple(x*a+y*b for x,y,*_ in cols)
    for _ in range(phase):w=(-w[1],w[0])
    assert labels==z+w
    assert gcd(a,b)==gcd(*z,*w)
    return m*m+n*n,phase

if __name__=='__main__':
    for z,w in [((3,4),(5,0)),((5,12),(13,0)),((8,15),(17,0)),((1,8),(4,7)),((1,1),(1,-1)),((0,0),(0,0))]:
        check(z,w)
        print(z,w,'-> (m,n,t,a,b,quarter turns of left)',design(z,w))
    assert design((3,4),(5,0))==(2,1,2,2,1,0)
    groups=defaultdict(list)
    for z in product(range(-32,33),repeat=2):groups[norm(z)].append(z)
    total=rotated=0; costs=set()
    for group in groups.values():
        for z,w in product(group,repeat=2):
            K,k=check(z,w)
            total+=1;rotated+=int(k!=0);costs.add(K)
    print(f'{total} ordered pairs in [-32,32]^4. {rotated} needed relabelling under this convention.')
    print('Distinct K:',len(costs),'largest',max(costs))
    try:design((3,4),(5,1))
    except ValueError:print('Unequal example refused.')
    else:raise AssertionError('Unbalanced charges accepted')
