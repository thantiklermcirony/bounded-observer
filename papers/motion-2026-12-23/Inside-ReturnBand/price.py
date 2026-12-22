"""Exact energy distributions for identical intermediate eigenray return rates."""
from fractions import Fraction as Q
from bands import verify,cost
from blind import autocorr

def branches(m):
    k=(m-1).bit_length()
    D={}
    for j in range(m):
        a=Q(j,m)
        d={a:Q(1)}
        for b in range(k):
            delta=Q(2**b,m)
            # Switching the bit from 0 to 1 lowers the mean by delta.
            p=(1+delta)/2 if not (j>>b)&1 else (1-delta)/2
            new={}
            for x,z in d.items():
                new[x]=new.get(x,0)+z*(1-p)
                new[x+1]=new.get(x+1,0)+z*p
            d=new
        D[a]=d
    return D

def main():
    for m in range(2,66):
        D=branches(m)
        verify(D,3)
        assert len({autocorr(d) for d in D.values()})==1
        k=(m-1).bit_length()
        span=max(max(d) for d in D.values())-min(min(d) for d in D.values())
        assert span==k+1-Q(1,m)
        if m in (2,3,4,5,7,8,9,16,17,32,33,64,65):
            print('phases',m,'ordinary',cost(D,3),'blind',span,'nonconstant factors',k)
    print('64 alphabets. Exact moments, common return autocorrelation and width verified.')
    # A yes/no test on a degenerate code can hide opposite logical amplitudes.
    p=[Q(j,10) for j in (1,5,2,2)]
    pairs=[dict(enumerate(p)),dict(enumerate(p[::-1]))]
    assert autocorr(pairs[0])==autocorr(pairs[1])
    m=[[sum(w*x**k for x,w in d.items()) for k in range(3)] for d in pairs]
    assert m[0]==m[1]
    amp=[sum((-1)**x*w for x,w in d.items()) for d in pairs]
    assert amp==[Q(-2,5),Q(2,5)]
    print('Degenerate identity control. Halfway code return',amp[0]**2,'balanced eigenray return',(sum(amp)/2)**2)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()
