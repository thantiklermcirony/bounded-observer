"""Find first one-sided count threshold with both errors at most 1%.
Exact integer tails. Ideal independent trials and two fully specified models."""
from math import comb

def threshold(a,b,c,d,cap):
    for n in range(1,cap+1):
        # Denominator for the null probability
        denominator=b**n
        low=a**n
        high=c**n
        # Compute smallest threshold admissible under H0, descending from n+1.
        p0=0
        p1=d**n
        t=n+1
        while t>0 and 100*(p0+low)<=denominator:
            p0+=low
            p1-=high
            t-=1
            low=low*t*(b-a)//((n-t+1)*a)
            high=high*t*(d-c)//((n-t+1)*c)
        if 100*p1<=d**n:
            assert p0==sum(comb(n,k)*a**k*(b-a)**(n-k) for k in range(t,n+1))
            assert p1==sum(comb(n,k)*c**k*(d-c)**(n-k) for k in range(t))
            return n,t,p0/b**n,p1/d**n
    raise ValueError('Increase search range')

if __name__=='__main__':
    for tag,(a,b,c,d) in [('fixed',(1,2,5,6)),('random',(3,4,5,6))]:
        n,t,f0,f1=threshold(a,b,c,d,1000)
        print('%s: at least %d of %d hits, false positive %.8f, false negative %.8f'%(tag,t,n,f0,f1))
