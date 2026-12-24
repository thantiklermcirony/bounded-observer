"""A high-order product audit, perfect majority, and exponentially small global distance.
Only the display logarithms use floating point. All certificates use integers."""
from math import comb,prod,factorial,log2

def certify(n,t,step,lo,hi):
    c=[1]
    for i in range(n):c.append(c[-1]*(n-i)//(i+1))
    w=[v*3**i for i,v in enumerate(c)]
    assert sum(w)==4**n
    nodes=[3*n//4+(i-t//2)*step for i in range(t+1)]
    assert lo<=min(nodes) and max(nodes)<hi and lo>n//2
    mult=step**t*factorial(t)
    size=mult*4**n
    P=[mult*x if lo<=i<=hi else 0 for i,x in enumerate(w)]
    factors=[(-1)**(t-i)*comb(t,i) for i in range(t+1)]
    for h in [*range(lo),*range(hi+1,n+1)]:
        f=prod(h-k for k in nodes)
        for j,i in enumerate(nodes):P[i]+=w[h]*factors[j]*(f//(h-i))
    assert min(P)>=0 and sum(P)==size and sum(P[:n//2+1])==0
    # Product audits via factorial moments. The next test is included.
    matched=[]
    for k in range(t+2):
        matched.append(4**k*sum(a*comb(h,k) for h,a in enumerate(P) if a)==size*comb(n,k)*3**k)
    assert all(matched[:-1]) and not matched[-1]
    # The heaviest individual word lies at the upper retained shell.
    assert P[hi]==mult*w[hi]
    assert all(a<=mult*3**hi*b for a,b in zip(P,c))
    diff=sum(abs(x-mult*y) for x,y in zip(P,w))
    assert 0<diff
    tvbits=(2*size).bit_length()-diff.bit_length()
    if diff<<tvbits>=2*size:tvbits-=1
    assert (diff<<tvbits)<2*size<=(diff<<(tvbits+1))
    # Exact resource in whole clean bits from a uniform degenerate register.
    a=3**hi;b=3**n
    K=a.bit_length()-n;K0=b.bit_length()-n
    assert 2**(K+n-1)<a<2**(K+n) and 2**(K0+n-1)<b<2**(K0+n)
    print("n %d  t %d  stride %d  range %d to %d"%(n,t,step,lo,hi))
    print("TV < 2^(-%d)  exact minimum whole clean bits %d vs product %d   saving %d"%(tvbits,K,K0,K0-K))
    print("Fractional caps %.7f vs %.7f"%(hi*log2(3)-n,n*log2(3)-n))
    return K,K0,tvbits

if __name__=="__main__":
    assert certify(4096,16,16,2049,3444)==(1363,2397,105)
    certify(4096,64,7,2049,3565)
    assert certify(4096,128,5,2049,3600)==(1610,2397,52)
