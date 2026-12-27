"""Closed formulas for the binary interactive experiment in Record.md."""
from math import log2


def point(n,k,i):
    D,K=2**k,2**n
    a=D/K
    H=2**min(k,n-k)
    low=1-H*a
    high=1-a
    err=low+(high-low)*i/100
    peak=a+err
    tail=(1-peak)/max(H-1,1)
    S=-peak*log2(peak)
    if tail>0:
        S-=(H-1)*tail*log2(tail)
    L=max(0.,k-S)
    C=2*S
    exchanged=k+S
    guess=a*peak
    purity=(peak**2+(H-1)*tail**2)/D
    assert abs(L+C-exchanged)<1e-12 and exchanged<=n+1e-12
    assert abs(1-min(peak,a)-(H-1)*min(tail,a)-err)<1e-12
    assert abs(guess-a*min(1,a+err))<1e-12
    assert guess>=1/K and purity>=1/K
    return [low,high,err,guess,L,C,exchanged,purity]


def samples():
    # A fixed index gives a rectangular table, including a zero-cell bath.
    return {'profiles':[[point(n,k,i) for i in range(101)]
                        for n in range(1,9) for k in range(n+1)]}
