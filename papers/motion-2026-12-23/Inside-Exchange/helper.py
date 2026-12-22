"""The one-helper, two-site model. Discrete walk and finite-graph checks."""
from itertools import permutations,combinations
from collections import Counter
from itertools import accumulate

def nonzero_cycle(levels):
    seen={}
    for start in levels:
        if start in seen:continue
        seen[start]=0
        stack=[start]
        while stack:
            x=stack.pop()
            for y in levels:
                if abs(x-y) not in (4,6,7):continue
                new=seen[x]+int(y-x==7)-int(y-x==-7)
                if y not in seen:
                    seen[y]=new
                    stack.append(y)
                elif seen[y]!=new:return True
    return False

def spectra():
    # A useful cycle with five distinct levels must have these signed gaps,
    # up to reversal, by the short-relation lemma.
    seq=Counter()
    for pattern in set(permutations((7,7,-6,-4,-4))):
        E=list(accumulate(pattern,initial=0))
        assert E[0]==E[-1] and len(set(E))==5
        levels=tuple(sorted(v-min(E) for v in E[:-1]))
        assert nonzero_cycle(levels)
        seq[levels]+=1
    print('Five-level spectra up to translation and their spans')
    for s in sorted(seq,key=lambda s:(s[-1],s)):
        print(s,s[-1])
    assert min(x[-1] for x in seq)==8
    assert {x for x in seq if x[-1]==8}=={(0,1,4,7,8)}
    # Any real spectrum breaks up by fractional part. Each component of span
    # below eight embeds by translation into this interval.
    small=[s for k in range(1,9) for s in combinations(range(8),k)]
    assert len(small)==255 and not any(map(nonzero_cycle,small))
    # At width eight, identify every inclusion-minimal spectrum.
    q=[s for k in range(9) for s in combinations(range(9),k) if nonzero_cycle(s)]
    minimal=[s for s in q if not any(set(t)<set(s) for t in q)]
    print('At span eight or less, inclusion-minimal integer spectra',minimal)
    assert (0,1,4,7,8) in minimal

def route():
    # A path in the graph of one helper and five labelled clock bits.
    levels=(0,1,4,7,8)
    path=[(0,1,1,0,0,0),(7,0,1,0,0,0),(1,0,1,1,0,0),
          (8,0,0,1,0,0),(4,0,0,1,1,0),(0,0,0,1,1,1)]
    for state in path:
        assert state[0] in levels
        assert sum(a*b for a,b in zip((1,7,7,6,4,4),state))==14
    assert all(sum(i!=j for i,j in zip(x,y))==2 for x,y in zip(path,path[1:]))
    print('Fixed energy 14. Columns show the helper, two sevens, one six and two fours.')
    for row in path:print(*row)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    spectra()
    route()
