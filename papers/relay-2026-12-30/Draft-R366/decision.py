"""R366. Integer certificate for a single additional static setting. Standard library."""
from fractions import Fraction as Q
from math import comb, factorial

short=['XZIII','IZIII','IXIXI','IZYII','IIXXI','IZIZI','IIIXY']
long=['XZIII','IZIII','IXIII','IZYII','IIXXI','IIIZI','IIIXY']

def action(word,j):
    # Action of -i times a Hermitian Pauli string on basis state j.
    phase=-1
    for site,c in enumerate(word):
        m=16>>site
        if c in 'ZY' and j&m: phase+=2
        if c=='Y': phase+=1
        if c in 'XY': j^=m
    return j,phase%4

def bound(words,N=256):
    terms=words+['IXIII']*2
    assert len(terms)==9
    ops=[[action(w,j) for j in range(32)] for w in terms]
    # Input with writer +X and all other qubits +Z, scaled by sqrt(2).
    v=[(int(j in (0,16)),0) for j in range(32)]
    a=v.copy()
    den=1
    for k in range(1,N+1):
        b=[(0,0)]*32
        for op in ops:
            for (j,p),(x,y) in zip(op,v):
                u,w=((x,y),(-y,x),(-x,-y),(y,-x))[p]
                b[j]=(b[j][0]+u,b[j][1]+w)
        v=b
        coef=63**k
        a=[(8*k*x+coef*u,8*k*y+coef*w) for (x,y),(u,w) in zip(a,v)]
        den*=8*k
    assert den==8**N*factorial(N)
    p=Q(sum(x*x+y*y for x,y in a[::2]),2*den*den)
    # Unitary evolution gives the real-time Taylor remainder without exp(+norm).
    e=Q(9*63,8)**(N+1)/factorial(N+1)
    assert e<Q(1,10**30)
    return p-e*(2+e),p+e*(2+e)

def tail(p,n):
    return sum(comb(n,j)*p**j*(1-p)**(n-j) for j in range(n//2+1,n+1))

def main():
    high,low=bound(long),bound(short)
    for name,(a,b) in zip(('four links','three links'),(high,low)):
        unit=10**10
        r=int(a*unit)
        assert Q(r,unit)<a<=b<Q(r+1,unit)
        print('%s: 0.%010d < p(+Z) < 0.%010d'%(name,r,r+1))
    assert high[0]>Q(928,1000) and low[1]<Q(157,1000)
    for n in range(1,40,2):
        # Conditional error at each trial is at most this, including +/- 0.05.
        p=max(1-Q(928,1000),Q(157,1000))+Q(5,100)
        err=tail(p,n)
        if err<Q(1,100):
            print('Majority of %d, error < %.7f (per-trial adverse allowance 0.05)'%
                  (n,(int(err*10**7)+1)/10**7))
            break
    assert err<Q(1,100)

if __name__=='__main__':main()
