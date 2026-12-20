"""Reproduce the finite calculations in Claude_Conjectures_Audit.pdf.
Python 3.9 or later. Only the standard library is used. No network access.

Inputs are transcribed aggregate counts from the conjecture pages at
https://conjectures.claude.com/genome-gazing/{number}, 18 December 2026.
These checks do not reanalyse sequencing reads, participant data or images.
The counts are treated as correct for each calculation. No output from this
script is a probability that a biological conjecture is true.
"""
from fractions import Fraction as F
from math import comb, ceil


def fisher(a, b, c, d, two_sided=True):
    """Exact conditional tail for a 2 by 2 table with fixed margins."""
    n, top, left = a+b+c+d, a+b, a+c
    weights = {j: comb(left,j)*comb(n-left,top-j)
               for j in range(max(0,top+left-n),min(top,left)+1)}
    numer = sum(w for j,w in weights.items()
                if (w <= weights[a] if two_sided else j >= a))
    return F(numer, comb(n, top))


def lower_tail(n, k, p):
    """Exact binomial lower tail under the stated illustrative sampling law."""
    return sum(comb(n,j)*p**j*(1-p)**(n-j) for j in range(k+1))


def hotspot():
    # #152, figures 1 and 4 and supporting evidence on parent-of-origin.
    # k = already paternal inside. x,y = additional maternal inside/outside.
    a, n, b, m, known_paternal_out = 41, 78, 107, 740, 244
    uo = m - b - known_paternal_out
    assert 2*a > n and 2*(a-1)>n and 2*(a-2)==n
    print('#152. Minimum maternal share inside', float(F(a,n)))
    print('Possible outside shares', float(F(b,m)),float(F(b+uo,m)))
    print('Conservative traced odds ratio and two-sided Fisher p',
          float(F(a*known_paternal_out,4*b)), float(fisher(41,4,107,244)))
    reversal = []
    for k in range(1,5):  # 33 to 36 sites are untraced inside
        ui=n-a-k
        for x in range(ui+1):
            for y in range(uo+1):
                if n*(b+y) >= m*(a+x):
                    reversal.append((F(y,uo)-F(x,ui),k,x,y))
    gap,k,x,y = min(reversal)
    assert (gap,k,x,y)==(F(772,1167),4,11,387)
    assert min(case[3] for case in reversal)==282
    assert max(case[2] for case in reversal)==11
    print('Minimum gap among untraced fractions',gap,'=',float(100*gap),'percentage points')
    print('Attained at k, x, y =',k,x,y)
    print('Minimum y for outside >= inside (maximum available is 389)')
    for x in [0,1,5,10,11,12]:
        print('x =',x,'  y >=',ceil(F(m*(a+x),n)-b))
    assert F(53,78)>F(496,740) and F(52,78)<=F(496,740)
    assert F(41,78)>F(388,740) and F(41,78)<=F(389,740)
    # A sufficient partial reclassification in either direction.
    print('Guaranteed contrast after 12 additional maternal calls inside,')
    print('or 108 additional paternal calls outside, with all old calls fixed.')


def predictions():
    print('#273. Joint loss fraction',float(F(14,78)),'cutoff count',ceil(F(78,4)))
    print('Illustrative independent binomial p', float(lower_tail(78,14,F(1,4))))
    assert 14 < ceil(F(78,4)) == 20
    print('#50. Observed share',float(F(15,38)), 'half requires',19)
    print('#144. Empirical share',float(F(2,1400)))
    print('Illustrative P(X <= 2) at independent p = 0.014 and 0.024')
    for p in [F(14,1000),F(24,1000)]:
        print(float(p),float(lower_tail(1400,2,p)))
    print('#26. Pooled odds ratio and upper-tail Fisher p',
          float(F(57*94,6*29)),float(fisher(57,6,29,94,False)))
    # Exhaustive toy outcomes. Tuples record seamless, deletion, destroyed.
    histories=[(90,10,0),(0,10,90)]
    assert all(sum(z)==100 for z in histories) and len({z[1] for z in histories})==1
    print('#25. Matching predicted peptides among selected intact sequences',595/706)
    print('#281. Adult reference RNAs encoding approximately the shorter form',695/759)
    print('#294. Fraction of opposite charges for contact and control pairs',503/522,223/394)


def observers():
    # #290, descriptive group frequencies, not a future risk estimate.
    r,s=F(20,27),F(1,58)
    q=(r+s)/2
    assert max(abs(r-q),abs(s-q))==(r-s)/2
    print('#290. Best common fit, smallest worst absolute error',float(q),float((r-s)/2))
    # #233, an abstract two-current map, not a fitted head model.
    currents=[(1,0),(0,1)]
    assert [u+v for u,v in currents]==[1,1]
    assert [u-v for u,v in currents]==[1,-1]
    # #207, an example observation filter, not an estimated survival rate.
    seen_in_frame=F(1,3)/(F(1,3)+F(2,3)*F(1,4))
    assert seen_in_frame == F(22,33)
    print('#207. In-frame fraction after illustrative selection',seen_in_frame)


if __name__ == '__main__':
    hotspot()
    predictions()
    observers()
    print('All arithmetic checks passed.')
