"""Exact integer checks of the transfer cost. Python standard library only."""
from itertools import combinations_with_replacement, product
from functools import lru_cache
from math import comb


@lru_cache(None)
def charges(n, m):
    # Every possible joint sector. Sorting copy labels changes no extrema.
    return [(sum(v), v) for v in combinations_with_replacement(range(n+1), m)]


def passive(sectors, m):
    # Compare the extremal possible energies at each total excitation.
    # No width or gap formula from the conjecture enters this calculation.
    n = len(sectors)-1
    span = m*n+1
    high = [-1]*span
    low = [1+m*max(b for a,b in sectors)]*span
    for k, q in charges(n,m):
        a = b = 0
        for j in q:
            a += sectors[j][0]
            b += sectors[j][1]
        if a < low[k]: low[k] = a
        if b > high[k]: high[k] = b
        if k > 0 and high[k-1] > low[k]: return False
        if k+1 < span and high[k] > low[k+1]: return False
    return all(high[k] <= low[k+1] for k in range(span-1))


def full(n, required, cap):
    # All profiles supported in [0,cap], including unordered spectra.
    # Count all additive shifts here, compare using true global widths.
    ends = [(a,a) for a in range(cap+1)]
    slots = [ends]
    for j in range(1,n):
        slots.append([(a,b) for a in range(cap+1)
                      for b in range(a+required[j-1],cap+1)])
    slots.append(ends)
    yield from product(*slots)


def ordered(n, required, cap):
    # Single-copy passivity follows by fixing all other copies identically.
    # After setting the sector-0 energy to 0, subtract the minimum widths.
    # The remaining endpoints are an arbitrary weakly increasing list.
    offsets = [0]
    for w in required:
        offsets += [offsets[-1], offsets[-1]+w]
    offsets.append(offsets[-1])
    for u in combinations_with_replacement(range(cap-offsets[-1]+1),2*n-1):
        v = [0]+[u[i-1]+offsets[i] for i in range(1,2*n)]
        yield tuple([(0,0)]+[(v[2*j-1],v[2*j]) for j in range(1,n)]+[(v[-1],v[-1])])


def saturating(n, m, w, j):
    if j is None:
        return tuple(((m*k-int(k>0))*w,(m*k-int(k==n))*w) for k in range(n+1))
    return tuple((((m-1)*k+int(k>j))*w,((m-1)*k+int(k>=j))*w) for k in range(n+1))


def search(n,m,w,one=None,unordered=False):
    required = [w if one is None or j==one else 0 for j in range(1,n)]
    expected = (n*(m-1)+sum(x>0 for x in required))*w
    cap = expected+1
    gen = full if unordered else ordered
    seen = ok = 0
    smallest = cap+1
    best = set()
    for sectors in gen(n,required,cap):
        seen += 1
        if not passive(sectors,m):continue
        ok += 1
        lo = min(a for a,b in sectors)
        width = max(b for a,b in sectors)-lo
        if width < smallest:
            smallest = width
            best.clear()
        if width == smallest:
            best.add(tuple((a-lo,b-lo) for a,b in sectors))
    if unordered:
        size = (cap+1)**2
        for d in required:size *= comb(cap+2-d,2)
    else:
        size = comb(cap-sum(required)+2*n-1,2*n-1)
    assert seen==size
    assert smallest==expected and best=={saturating(n,m,w,one)}
    print('%7s %2d %2d %2d %4s %8d %6d %5d %6d' %
          ('all' if unordered else 'ordered',n,m,w,'all' if one is None else one,
           seen,ok,smallest,len(best)))
    return seen


def projector(n, single, controlled=False):
    # Sparse computational columns of twice the endpoint projection.
    swap_mask = (1<<(n-1)) | 1
    mat = []
    for x in range(1<<n):
        endpoints = (x >> (n-1)) + (x & 1)
        s = -1 if controlled and (x&2) else 1
        if endpoints==1:mat.append({x:1, x^swap_mask:s})
        elif endpoints==2 and not single:mat.append({x:2})
        else:mat.append({})
    for x,col in enumerate(mat):
        square = {}
        for y,a in col.items():
            assert y.bit_count()==x.bit_count() and mat[y][x]==a
            for z,b in mat[y].items():square[z]=square.get(z,0)+a*b
        assert square=={y:2*a for y,a in col.items()}
    return mat


def check_operator(n,m,j):
    twice = projector(n,j is not None)
    lo = [None]*(n+1)
    ranks = [0]*(n+1)
    inputs = 0
    for x,col in enumerate(twice):
        k = x.bit_count()
        if j is None: shift,sign = m*k,-1
        else: shift,sign = (m-1)*k+int(k>j),int(k==j)
        lo[k]=shift,sign
        ranks[k]+=col.get(x,0)
        if x>>(n-1)==1 and x&1==0 and (j is None or k==j):
            # On any occupied-sender, empty-receiver input, 2P-I exactly swaps.
            y = x^((1<<(n-1))|1)
            assert col=={x:1,y:1} and twice[y]==col and sign!=0
            inputs += 1
    assert inputs==(2**(n-2) if j is None else comb(n-2,j-1))
    sectors = []
    for k,(shift,sign) in enumerate(lo):
        vals=[]
        assert ranks[k]%2==0
        if ranks[k]>0:vals.append(shift+sign)
        if ranks[k]<2*comb(n,k):vals.append(shift)
        sectors.append((min(vals),max(vals)))
    sectors = tuple(sectors)
    assert sectors==saturating(n,m,1,j)
    assert passive(sectors,m) and not passive(sectors,m+1)
    return inputs


def interval(n,m,j,h):
    # Charge k=j+t. Each test sector has two levels separated by one.
    length=h-j+1
    d=1+(m-1)*(length-1)
    levels=[]
    for t in range(-j,n-j+1):
        e=m*t
        if t<0:e-=t//d
        if t>=length:e-=(t-length)//d
        levels.append((e,e+int(0<=t<length)))
    shift=levels[0][0]
    return tuple((a-shift,b-shift) for a,b in levels)


def extra_checks():
    count=0
    for n in range(2,12):
        for m in range(1,6):
            for j in range(1,n):
                for h in range(j,n):
                    s=interval(n,m,j,h)
                    d=1+(m-1)*(h-j)
                    assert s[-1][1]==n*m-1-(j-1)//d-(n-h-1)//d
                    assert passive(s,m) and not passive(s,m+1)
                    assert all(b-a==int(j<=k<=h) for k,(a,b) in enumerate(s))
                    if j==h:assert s==saturating(n,m,1,j)
                    if j==1 and h==n-1:assert s==saturating(n,m,1,None)
                    count+=1
    print('Contiguous interval constructions, n=2..11 m=1..5:',count)
    # Check minima by the raw passivity test over every ordered integer
    # profile no wider than the proposed optimum. No gap pruning.
    regimes=[(4,2,(1,2),7),(4,2,(1,3),6),(4,2,(2,3),7),
             (5,2,(1,2),8),(5,2,(2,3),9),(5,2,(3,4),8),
             (5,2,(1,2,3),9),(6,2,(2,3,4),11),(4,3,(1,2),11)]
    for n,m,tests,expected in regimes:
        required=[int(k in tests) for k in range(1,n)]
        low=expected+1
        seen=0
        for s in ordered(n,required,expected):
            seen+=1
            if passive(s,m):low=min(low,s[-1][1])
        assert low==expected
        print('Extra search n=%d m=%d tested=%s profiles=%d min-B=%d' %
              (n,m,tests,seen,low))
    parity=0
    for n in range(2,13,2):
        for m in range(1,6):
            s=tuple((((2*m-1)*k-k%2)//2,((2*m-1)*k+k%2)//2)
                    for k in range(n+1))
            assert passive(s,m) and not passive(s,m+1)
            assert s[-1][1]==n*m-n//2
            parity+=1
    print('Even n, odd charges only, n=2,4,..12 m=1..5:',parity)


def main():
    if not __debug__:raise RuntimeError('Run with assertions enabled')
    print(' search  n  m  w    j profiles viable min-B optima')
    total = 0
    for args in [(2,1,1),(2,2,1),(2,4,2),(3,1,2),(3,2,1),(3,3,1)]:
        total+=search(*args,unordered=True)
    for args in [(3,3,2),(4,2,2),(4,3,1),(5,3,1),(6,2,1),(8,1,2)]:
        total+=search(*args)
    for n,m,w in [(3,2,1),(4,3,1),(5,2,1)]:
        for j in range(1,n):
            total+=search(n,m,w,j,n==3)
    print('Profiles across these searches:', total)
    cases=inputs=0
    for n in range(2,10):
        for m in range(1,5):
            for j in [None,*range(1,n)]:
                inputs+=check_operator(n,m,j)
                cases+=1
    print('Extremizers passive at m, fail at m+1:', cases)
    print('Sender-one receiver-zero basis checks:', inputs)
    bad=((0,0),(1,2),(3,4),(100,100))
    assert passive(bad,1) and not passive(bad,2)
    print('Adjacent gap test insufficient: n=3 m=2, charge 3 energy 100 > charge 4 energy 6')
    plus=projector(3,False)
    signed=projector(3,False,True)
    assert [col.get(x,0) for x,col in enumerate(plus)]==[col.get(x,0) for x,col in enumerate(signed)]
    for m in range(1,5):
        coherence=[]
        for r in (0,1):
            a,b,c=2*r,4+2*r,1+2*r
            # At wT=pi the action is (-1)^(m N) (I - 2P).
            assert signed[a]=={} and set(signed[b])=={b,c} and signed[b][b]==1
            even=(-1)**(m*r)
            odd=-signed[b][c]*(-1)**(m*(r+1))
            assert abs(even)==abs(odd)==1
            coherence.append(even*odd)
        assert sum(coherence)==0
    print('Three-cell control: perfect binary arrival, zero residual coherence for a fair spectator')
    extra_checks()


if __name__=='__main__':
    main()
