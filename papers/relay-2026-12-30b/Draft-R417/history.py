"""What changes if the observer can add a single event? No third-party code."""
from collections import Counter, defaultdict
from itertools import combinations
from math import comb

def gaps(history):
    return tuple(sorted(b-a for a,b in combinations(history,2)))

def recover(before,after,next_time):
    added=Counter(after)-Counter(before)
    assert Counter(before)+added==Counter(after)
    return tuple(sorted(next_time-g for g in added.elements()))

A=(0,1,4,10,12,17)
B=(0,1,8,11,13,17)
assert A!=B and A!=tuple(17-j for j in reversed(B))
assert gaps(A)==gaps(B)
print('Before append:',gaps(A))
for h in A,B:
    k=gaps(h+(18,))
    assert recover(gaps(h),k,18)==h
    print('New gaps:',sorted((Counter(k)-Counter(gaps(h))).elements()),'recovered',h)

# All six-element histories with a fixed origin on {0,...,17}.
prior=defaultdict(set)
seen=set()
for suffix in combinations(range(1,18),5):
    h=(0,)+suffix
    transcript=(gaps(h),gaps(h+(18,)))
    assert recover(*transcript,18)==h
    prior[transcript[0]].add(h)
    seen.add(transcript)
assert len(seen)==comb(17,5)==6188
print('Distinct readouts now / with one append:',len(prior),len(seen))
print('Minimum fixed bits now / with one append:',*( (len(t)-1).bit_length() for t in (prior,seen)))
