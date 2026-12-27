"""Fresh-input and fixed intra-block coherence comparisons. See Decision.md."""
from math import sin,cos,sqrt,exp,expm1,log,log1p,pi,ceil
from functools import lru_cache

def fresh(n,theta=.01,p=.5):
    return (1+sqrt(-expm1(n*log1p(-4*p*(1-p)*sin(theta/2)**2))))/2
def depth(n,b,theta=.01):
    if min(n,b)*theta>=pi:return 1.
    a,t=divmod(n,b)
    return (1+sqrt(-expm1(2*(a*log(cos(b*theta/2))+log(cos(t*theta/2))))))/2
def required(n,level):
    return next((b for b in range(1,n+1) if depth(n,b)>=level),None)
def bottom(n,theta=.01):
    return (1+sin(min(pi,n*theta)/2))/2
def deadline(p,theta=.01):
    assert .5<p<1
    return ceil(log(1-(2*p-1)**2)/(2*log(cos(theta/2))))

if __name__=='__main__':
    for b in [1,2,7,13,81,160,311,314]:
        @lru_cache(None)
        def dp(n):
            if n==0:return 1.
            return min(dp(n-r)*cos(.005*r) for r in range(1,min(b,n)+1))
        for n in range(1,316):
            expected=(1+sqrt(max(0,1-dp(n)**2)))/2
            assert abs(depth(n,b)-expected)<1.e-10
    print('2520 block checks against exhaustive optimal split recursion passed.')
    print('contacts   Bell ceiling   fresh ceiling   depth 50 ceiling   any strategy ceiling')
    for n in (1,10,100,250,300,314,315):
        assert abs(depth(n,1)-fresh(n))<1.e-11
        print('%5d        %.9f    %.9f     %.9f          %.9f'%(n,fresh(n,p=.25),fresh(n),depth(n,50),bottom(n)))
    print('success   necessary fresh uses    necessary block size at 315 uses')
    for p in (.75,.90,.99,.999,.9999):
        a=deadline(p);b=required(315,p)
        assert fresh(a-1)<p<=fresh(a)
        assert depth(315,b-1)<p<=depth(315,b)
        print('%.5f   %10d              %8d'%(p,a,b))
    print('No finite fresh-use count has unit success in this promise.')
