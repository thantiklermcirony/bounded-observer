"""Exact common source budget for all imbalances 1..d, d <= 25.
Python 3 integer arithmetic, no LP solver, sampling, file or network access.
Polynomials are ascending lists of integer coefficients.
"""
from math import comb
from itertools import product


def plus(k):
    return [1]+[0]*(k-1)+[1]


def mul(a,b):
    p = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                p[i+j] += x*y
    return p


def div(a,b):
    assert b[0] == 1
    rem = list(a)
    q = []
    terms = [(i,y) for i,y in enumerate(b) if y]
    for k in range(len(a)-len(b)+1):
        x = rem[k]
        q.append(x)
        if x:
            for i,y in terms:
                rem[k+i] -= x*y
    assert not any(rem)
    return q


def cyclotomics(d):
    # Phi_(2i) from 1+t^i by stripping smaller factors.
    phi = [[]]
    for i in range(1,d+1):
        f = plus(i)
        for j in range(3,i+1,2):
            if i%j == 0:
                f = div(f,phi[i//j])
        phi.append(f)
        yield f


def strip(d):
    m = d//3
    C = [1]*(m+1)
    for j in range(m+1,d+1):
        C = mul(C,plus(j))
    return C


# UP gives the low half (including the midpoint) of a symmetric multiplier.
# LOW gives triples (j,k,positive weight) for a certificate at N-1.
# These witnesses were found by optimization. Only integer identities below
# are needed to check them. For d<20 the simple strip provides the upper bound.
UP = {
    20: [1, 6, 18, 39, 71, 114, 166, 224, 281, 327, 353],
    21: [27605747091, 138028735455, 358874712183, 745355171457, 1380287354550, 2263671261462, 3395506892193, 4775794246743, 6266504589657, 7674397691298, 8845684743025, 9625000677690, 9895565680675],
    22: [356460601711, 1782303008555, 4990448423954, 11406739254752, 22457017907793, 38854205586499, 61667684096003, 90897453436305, 124761210598850, 160763731371661, 195127354607132, 223338895955022, 241929855543104, 248493469248072],
    23: [4503396317, 27020377902, 85564530023, 207156230582, 427822650115, 774584166524, 1269957761394, 1927453623676, 2724554771785, 3607220449917, 4496186661893, 5286554555846, 5877421724220, 6194874264292],
    24: [1, 6, 19, 46, 95, 172, 282, 428, 606, 807, 1017, 1215, 1378, 1486, 1524],
    25: [1, 6, 19, 46, 95, 173, 288, 447, 652, 902, 1189, 1497, 1805, 2086, 2312, 2459, 2510],
}
LOW = {
    3: [(1, 1, 1)],
    4: [(1, 1, 1)],
    5: [(1, 1, 1)],
    6: [(1, 7, 1), (2, 2, 5)],
    7: [(1, 5, 1), (2, 2, 4)],
    8: [(1, 5, 1), (2, 2, 4)],
    9: [(1, 18, 2), (2, 3, 8), (3, 3, 133)],
    10: [(1, 22, 1), (2, 3, 5), (3, 3, 105)],
    11: [(1, 18, 1), (2, 3, 5), (3, 3, 70)],
    12: [(1, 21, 1), (3, 3, 465), (3, 4, 4), (4, 4, 463)],
    13: [(1, 17, 2), (1, 19, 1), (3, 3, 885), (3, 4, 11), (4, 4, 879)],
    14: [(1, 9, 2), (2, 3, 8), (2, 10, 5), (3, 3, 21), (4, 4, 40), (4, 5, 4)],
    15: [(1, 5, 19468), (1, 47, 37), (2, 3, 46560), (2, 6, 19209), (2, 12, 3405), (3, 3, 60183), (3, 12, 16341), (4, 5, 87256)],
    16: [(1, 5, 205176), (1, 55, 222), (2, 3, 1133294), (2, 6, 201846), (2, 12, 35380), (3, 12, 174721), (4, 5, 281667), (5, 5, 644190)],
    17: [(1, 5, 61686), (1, 47, 111), (2, 3, 148744), (2, 6, 59577), (2, 12, 10688), (3, 3, 179604), (3, 12, 50237), (4, 5, 268755)],
    18: [(1, 15, 13810), (1, 23, 982), (2, 3, 134215), (2, 24, 14813), (3, 3, 488997), (3, 5, 59273), (4, 4, 28581), (4, 6, 626116), (6, 6, 189539)],
    19: [(1, 3, 535421), (1, 15, 27620), (1, 23, 1964), (2, 3, 742593), (2, 24, 29626), (4, 4, 55198), (4, 5, 88920), (4, 6, 837321), (6, 6, 793989)],
    20: [(1, 5, 18751881), (1, 59, 421), (3, 3, 76592883), (3, 4, 55993), (3, 15, 18733357), (4, 4, 131926389), (4, 15, 19588134), (5, 5, 103861928), (5, 6, 131963437), (5, 16, 28092247), (7, 7, 45976300)],
    21: [(1, 73, 27), (2, 3, 109718), (3, 9, 189304), (3, 16, 300993), (4, 4, 1924208), (4, 5, 2112540), (4, 6, 603579), (4, 17, 202966), (6, 6, 2413452), (7, 7, 3128531), (7, 8, 601716), (8, 9, 1427701)],
    22: [(1, 28, 78843), (1, 81, 843), (2, 3, 5814459), (3, 5, 1206648), (3, 16, 5602776), (4, 4, 45022636), (4, 17, 4963898), (5, 5, 41642445), (5, 6, 23730965), (6, 6, 38448248), (6, 7, 68174518), (6, 8, 10806279), (9, 9, 36413356)],
    23: [(1, 28, 9187591003164), (1, 65, 180022074468), (1, 112, 11882774583), (2, 7, 653383298176299), (3, 16, 638056724072751), (4, 4, 5116022212765288), (4, 5, 5521088834381958), (4, 6, 1371579888961167), (4, 17, 563800402096232), (5, 6, 806395214390231), (6, 6, 4887218012696537), (7, 7, 7100843334589588), (8, 8, 1228808393637159), (8, 9, 4140673164855826)],
    24: [(1, 87, 61), (3, 4, 72593714), (3, 16, 35691632), (3, 17, 54130595), (4, 4, 309708106), (4, 6, 451389783), (4, 18, 33378763), (5, 5, 470959774), (5, 18, 9638), (6, 6, 233759616), (6, 7, 891267681), (8, 8, 618384431), (9, 9, 437576192), (10, 10, 315541183)],
    25: [(1, 105, 1556), (2, 3, 4780558830), (3, 10, 7699270559), (4, 5, 1825516182), (5, 5, 16693850104), (5, 21, 783251127), (6, 6, 19868652940), (6, 20, 2241187593), (6, 21, 1220628488), (6, 22, 556022792), (7, 7, 25099563587), (7, 8, 15376504643), (7, 9, 3217632917), (8, 10, 2001478054), (9, 9, 2705341130), (9, 11, 5357028768)],
}

def upper(C,d):
    # Integer counts per layer, with 2^w fair auxiliary labels per bath word.
    N = len(C)-1
    assert C[0] > 0 and C==C[::-1]
    w = (C[0]-1).bit_length()
    for k,x in enumerate(C):
        assert 0<=x<=comb(N,k)*2**w
    for j in range(1,d+1):
        p = div(C,plus(j))
        assert min(p)>=0 and mul(p,plus(j))==C
    return w


def lower(L,d,N):
    # Rule out degree N-1. A nonzero solution can be normalized to have
    # a symmetric multiplier of exact degree r and constant term one.
    r = N-len(L)
    if r < 0:
        return 'degree'
    total = [0]*(1+r//2)
    for j,k,w in LOW[d]:
        assert 1<=j<=d and 0<=k<=N-1-j and w>0
        B = div(L,plus(j))
        for i in range(r+1):
            if 0<=k-i<len(B):
                total[min(i,r-i)] += w*B[k-i]
    assert total[0]<0 and not any(total[1:])
    return str(total[0])


def prove():
    print('d  lcm  strip  min  fair  negative certificate at min-1')
    L=[1]
    for d,f in enumerate(cyclotomics(25),1):
        L=mul(L,f)
        C=strip(d)
        assert upper(C,d)==0
        U=len(C)-1
        if d in UP:
            half=UP[d]
            odd=d in (20,23)
            C=mul(L,half+(half if odd else half[:-1])[::-1])
        w=upper(C,d)
        N=len(C)-1
        obstruction=lower(L,d,N)
        print(f'{d:2d} {len(L)-1:4d} {U:6d} {N:4d} {w:5d}  {obstruction}')
    for d in (31,48,64):
        assert upper(strip(d),d)==0
    print('PASS: integer capacities and coefficient identities, extra strips 31,48,64.')


def bijection(d):
    # Explicitly pair accepted words for each j. Target 1 costs j extra walls.
    C = strip(d)
    N = len(C)-1
    levels = [[] for _ in C]
    m=d//3
    for word in product((0,1),repeat=N):
        if tuple(sorted(word[:m])) != word[:m]:
            continue
        k=m
        for j in range(m+1,d+1):
            if len(set(word[k:k+j]))>1:
                break
            k+=j
        else:
            levels[sum(word)].append(word)
    assert [len(x) for x in levels]==C
    for j in range(1,d+1):
        P=div(C,plus(j))+[0]*j
        moves={}
        for k in range(N+1-j):
            lo=levels[k][:P[k]]
            hi=levels[k+j][P[k+j]:]
            assert len(lo)==len(hi)
            for a,b in zip(lo,hi):
                moves[(1,a)]=(0,b)
                moves[(0,b)]=(1,a)
        assert len(moves)==sum(C)
        for (x,word),(y,other) in moves.items():
            assert sum(word)+j*x==sum(other)+j*y
            assert moves[(y,other)]==(x,word)
    print(f'd={d} accepted {sum(C)}/{2**N} words by count. All j pairings reversible.')


def capped_walk(d,N):
    # Dynamic counts by (current threshold, displacement, number of ones).
    pending = {(1,0,0):1}
    for _ in range(N):
        after = {}
        for (j,x,k),copies in pending.items():
            for bit in (0,1):
                y = x+2*bit-1 if j<=d else 0
                key = (j+1,0,k+bit) if abs(y)==j else (j,y,k+bit)
                after[key] = after.get(key,0)+copies
        pending = after
    C = [pending.get((d+1,0,k),0) for k in range(N+1)]
    assert sum(pending.values())==2**N and upper(C,d)==0
    assert 2*sum(C)>=2**N
    print(f'd={d} cap {N}: accepted {sum(C)/2**N:.8f} at b=1/2, exact quotient checks.')


if __name__=='__main__':
    prove()
    for degree in (3,4,5,6):
        bijection(degree)
    for degree in (3,4,5):
        capped_walk(degree,2*sum(j*j for j in range(1,degree+1)))
