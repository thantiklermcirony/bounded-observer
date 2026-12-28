"""A prospective, hypothetical decision table. No recorded trials."""
from math import exp,expm1,fsum,lgamma,log,log1p,sqrt
from delay import cost

def tail(n,p,k):
    if p==0:return 0.
    if p==1:return 1.
    return fsum(exp(lgamma(n+1)-lgamma(i+1)-lgamma(n-i+1)
                    +i*log(p)+(n-i)*log1p(-p)) for i in range(k,n+1))
def lower(n,k,alpha):
    if k==0:return 0.
    a,b=0.,1.
    for _ in range(50):
        mid=(a+b)/2
        if tail(n,mid,k)<alpha:a=mid
        else:b=mid
    return max(0.,a-1e-10)
def rule(n,N,k,alpha=.05,bias=0.):
    # Applicable only for zero observed early discrepancies.
    # The caller must return zero if any early discrepancy is observed.
    F=-log(alpha/2)/N+(n-1)*bias
    f=max(0.,lower(N,k,alpha/2)-bias)
    q=max(0.,sqrt(f)-sqrt(F))**2
    return F,f,cost(q,4*F,n)/log(2)
if __name__=='__main__':
    print("Planning only. Hypothetical zero early errors, 75% late failures.")
    print("N per duration, bias bound, early upper, late lower, guaranteed bits")
    for N in (20,100,500,1000,4000):
        for bias in (0.,.001,.01):
            F,f,deficit=rule(6,N,3*N//4,bias=bias)
            assert 0<=deficit<=.75*log(6)/log(2)
            print("%4d %.3f %.7f %.7f %.6f"%(N,bias,F,f,deficit))
    # Check one-sided coverage at small N by enumeration.
    count=0
    for N in (4,8,16,32):
        limits=[lower(N,k,.025) for k in range(N+1)]
        for j in range(101):
            p=j/100
            k=next((i for i,x in enumerate(limits) if x>p),N+1)
            if k<=N:assert tail(N,p,k)<=.025+1e-12
            count+=1
    print(count,"binomial grid checks passed")
