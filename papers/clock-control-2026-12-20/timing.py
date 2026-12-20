"""Paired timing test. Exact finite histories from the moving-front construction.

The reference waveform is independently driven into the same stable channel.
This is a synthetic check. Both hypotheses refer to the input of the channel.
"""
from itertools import combinations, product
from collections import Counter
import fronts as f

def shift(x,n):
    return tuple(x[(t-n)%len(x)] for t in range(len(x)))

def choose(reference, measured, error):
    """Return every surviving delay. Neither and both are valid outcomes."""
    return tuple(h for h in (0,1)
                 if all(abs(a-b)<=2*error
                        for a,b in zip(shift(reference,h),measured)))

def channel(x,d):
    # A common unknown latency plus nonlinear temporal filtering.
    return tuple(max(-24,min(24,2*a+b)) for a,b in zip(shift(x,d),shift(x,d+1)))

def run():
    results=Counter()
    E=1
    smallest=None
    histories=[]
    for J in f.FACES:
        if f.normal(J)[0]!=-1:
            continue
        for a,b in combinations(f.TESTS,2):
            if f.row(a,J)!=f.row(b,J):
                continue
            # The reference is the plateau jump after removing the first
            # plateau baseline. Inspect the largest physical component change.
            delta=f.plus(f.flux(f.labels(b)),f.times(-1,f.flux(f.labels(a))))
            jump=max((delta[i][j] for i,j in f.PAIR),key=abs)
            assert jump
            histories.append((0,)*13+(jump,)*13)
    assert len(histories)==40
    for x,d in product(histories,range(5)):
        clean=channel(x,d)
        # Without a matched reference the two physical hypotheses can be
        # exchanged for a change in the unknown device delay on every record.
        assert channel(shift(x,1),d)==channel(x,d+1)
        for h in (0,1):
            y=channel(shift(x,h),d)
            assert y==shift(clean,h)
            t=max(range(len(clean)), key=lambda i:abs(clean[i]-clean[i-1]))
            for a,b,c in product((-1,0,1),repeat=3):
                # All 27 integer errors on the decisive pair and one sample.
                ref=list(clean)
                ref[t]+=a
                ref[t-1]+=b
                obs=list(y)
                obs[t]+=c
                gap=abs(ref[t]-ref[t-1])
                assert gap>4*E
                smallest=min(smallest,gap) if smallest is not None else gap
                assert choose(ref,obs,E)==(h,)
                results[h]+=1
    assert results=={0:5400,1:5400}
    print("40 moving fronts x 5 common latencies x 2 hypotheses x 27 local errors.")
    print("Unique immediate",results[0],"unique delayed",results[1],"minimum observed decisive gap",smallest)
    # Sharp ambiguity, for any binary pattern including the tested histories.
    r=(0,)*13+(4,)*13
    y=(2,)*26
    latent=tuple(1+x//2 for x in r)
    assert max(abs(a-b) for a,b in zip(r,latent))==1
    for h in (0,1):
        assert max(abs(a-b) for a,b in zip(y,shift(latent,h)))==1
    assert choose(r,y,1)==(0,1)
    assert choose(r,(9,)*26,1)==()
    print("At 4 times the error budget both delays fit the same entire records.")
    print("A separate incompatible record rejects both delays.")
if __name__=="__main__":
    if not __debug__:raise SystemExit("Enable assertions.")
    run()
