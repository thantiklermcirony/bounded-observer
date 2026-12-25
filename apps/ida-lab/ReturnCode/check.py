"""IDA return code. Standard library only. No participant data are bundled."""
from collections import defaultdict, Counter
from fractions import Fraction
from itertools import product
from argparse import ArgumentParser
from math import comb


def cell(target, saved, capacity):
    """Check the optimum separately for every displayed note."""
    buckets = defaultdict(Counter)
    for digits in product(range(8), repeat=4):
        note = tuple(digits[i] for i in saved)
        answer = tuple(digits[i] for i in target)
        buckets[note][answer] += 1
    residual = 8 ** len(set(target) - set(saved))
    valid = 0
    for counts in buckets.values():
        assert len(counts) == residual and len(set(counts.values())) == 1
        # For each note retain an index in a fixed codebook, guessing index
        # zero for answers outside it. This attains the counting ceiling.
        book = sorted(counts)[:capacity]
        valid += sum(n for x,n in counts.items() if book[book.index(x) if x in book else 0] == x)
    result = Fraction(valid, 8**4)
    assert result == min(1, Fraction(capacity, residual))
    return residual, result


def audit(n, rows, margin):
    """Fixed N. AA, AB, BA, BB (target first). All inputs are counts."""
    if type(n) is not int or not 1 <= n <= 5000 or len(rows)!=4 or any(
        len(row)!=3 or any(type(x) is not int or x < 0 for x in row) for row in rows
    ) or sum(map(sum, rows)) != n:
        raise ValueError("Require 1..5000 assignments with yes, no and unknown counts in all four cells")
    if not isinstance(margin,Fraction) or margin < 0 or margin >= 1 or margin.denominator>1000:
        raise ValueError("Require a prespecified margin from zero up to but excluding one, denominator <=1000")
    a,b,c,d = rows
    low = a[0]+b[1]+c[1]+d[0]
    high = low+sum(row[2] for row in rows)
    # Exact probabilities at the proposed boundary. Include worst completions.
    p = (1+margin)/2
    k,l = p.numerator, p.denominator-p.numerator
    den = p.denominator**n
    term = l**n
    left = right = 0
    for i in range(n+1):
        if i <= high: left += term
        if i >= low: right += term
        if i < n: term = (term * (n-i)*k)//((i+1)*l)
    verdict = ('above' if 40*right <= den else
               'below' if 40*left <= den else 'unresolved')
    return low,high,Fraction(left,den),Fraction(right,den),verdict


def check():
    for goal in ((0,1),(2,3)):
        for note in ((0,1),(2,3),(0,3),(1,2)):
            for m in (1,2,3,4,7,8,9,32,63,64,65):
                cell(goal,note,m)
    print('88 checks of 4096 input pairs. Both targets, four note masks and eleven state budgets.')
    for kept,saved in enumerate(((2,3),(0,3),(0,1))):
        size,rate = cell((0,1),saved,4)
        print(kept,'target digits saved,',size,'answers possible, best with four states',rate)
    margin=Fraction(1,10)
    for n in range(1,21):
        for wins in range(n+1):
            for unknown in range(n-wins+1):
                _,_,left,right,_ = audit(n,[(wins,n-wins-unknown,unknown)]+[(0,0,0)]*3,margin)
                mass=[Fraction(comb(n,i)*11**i*9**(n-i),20**n) for i in range(n+1)]
                assert left == sum(mass[:wins+unknown+1])
                assert right == sum(mass[wins:])
    print('Exact binomial tails verified by direct sum for all score and missing counts through n=20.')
    for a,b,c,d in product((0,1),repeat=4):
        wins = a+1-b+1-c+d
        assert Fraction(wins,4)==(1+Fraction(a+d-b-c,2))/2
    for name,rows,expected in [
        ('Useful',[(160,40,0),(100,100,0),(100,100,0),(160,40,0)],'above'),
        ('Only A is easier',[(160,40,0),(160,40,0),(100,100,0),(100,100,0)],'below'),
        ('Missing reports',[(120,40,40),(100,100,0),(100,100,0),(120,40,40)],'unresolved')]:
        lo,hi,_,_,result=audit(800,rows,margin)
        print('Invented:',name,lo,hi,result)
        assert result == expected
    for bad in ([(-1,2,0)]*4,[(1,0,0)]*3,[(0,0,0)]*4):
        try: audit(4,bad,margin)
        except ValueError: continue
        raise AssertionError('bad table passed')
    print('Synthetic arithmetic only. No human outcome measured.')


if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable assertions')
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--counts', type=int, nargs=13, help='N then yes no unknown for AA AB BA BB')
    parser.add_argument('--margin', type=Fraction, default=Fraction(1,10))
    args=parser.parse_args()
    if args.counts is None:
        check()
    else:
        n,*v=args.counts
        rows=[tuple(v[i:i+3]) for i in range(0,12,3)]
        lo,hi,left,right,result=audit(n,rows,args.margin)
        for name,(yes,no,missing) in zip(('AA','AB','BA','BB'),rows):
            print(name,'yes',yes,'no',no,'unknown',missing,'assigned',yes+no+missing)
        print('Score range',lo,hi,'of',n,'under all completions')
        print('Worst lower and upper tails at margin (rounded)',float(left),float(right))
        print('Primary ease comparison only, margin',args.margin,'result',result)
        print('Review safety, withdrawal, actual return, quiet control and transfer separately.')
