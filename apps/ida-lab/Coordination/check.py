"""Tiny exhaustive checks for a return card revealing either coordinate."""
from itertools import product
from collections import Counter
from fractions import Fraction


def recoverable(n,table):
    # Given the revealed position, revealed value and saved state, a decoder
    # can select one ordered pair per distinct triple. All pairs are uniform.
    signatures=set()
    for a,b in product(range(n),repeat=2):
        state=table[n*a+b]
        signatures.add((0,a,state))
        signatures.add((1,b,state))
    return len(signatures)


def audit():
    for n in (2,3):
        dist=Counter(recoverable(n,t) for t in product(range(n),repeat=n*n))
        assert dist[2*n*n]=={2:2,3:12}[n]
        print('Alphabet',n,'tables',sum(dist.values()),'perfect',dist[2*n*n])
    for n in range(2,33):
        pairs=list(product(range(n),repeat=2))
        for m in range(1,n+1):
            table=[min((a+b)%n,m-1) for a,b in pairs]
            assert recoverable(n,table)==2*n*m
        assert recoverable(n,[a for a,b in pairs])==n*n+n
        for a,b in pairs:
            z=(a+b)%n
            assert (z-a)%n==b and (z-b)%n==a
    print('All 527 budgets at alphabet sizes 2 to 32 attain the bound.')
    for m in (1,2,4,8):
        print('Eight symbols,',m,'states, known or delayed cue',Fraction(m,8))
    print('Eight symbols, one fixed coordinate only, delayed cue',Fraction(9,16))
    print('Synthetic calculations. No measurement of a person.')


if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable assertions')
    audit()
