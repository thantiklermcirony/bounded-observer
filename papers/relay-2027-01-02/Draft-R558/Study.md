# A local check with two carried bits

A homogeneous implementation works for a **fixed** ring without a delocalized starting pair. The price of this example is $m=0$, two internal bits and one inspection at a supplied age. It tests a binary size promise. It cannot infer a general circumference or detect growth.

## An explicit spatial realization

Take two hard-core bosons on a cycle of length $L$, initially at two neighbouring sites. Every allowed nearest-neighbour hop has weight one and flips only the moving particle's bit. There is no potential. Take $\hbar=1$. A success means that the particles are adjacent and their bits disagree. The same rule can be evaluated from either particle at inspection. Count absence of contact as failure.

One may name the bits 1 and 2 temporarily. Start with $\Phi_+=(|00\rangle+|11\rangle)/\sqrt2$, preparable while adjacent. Both $X_1$ and $X_2$ exchange $\Phi_+$ with $\Psi_+=(|01\rangle+|10\rangle)/\sqrt2$. Thus on this symmetric code every hop writes the same logical flip without acting on the distant partner. To demand this identical update and an orthogonal output from a pure blank $b$ costs entanglement. The equation $X_1 b=X_2 b$ restricts $b$ to the span of $|++\rangle,|--\rangle$ in the $X$ basis. Orthogonality to $X_1 b$ forces equal coefficient magnitudes. Either carried bit alone is uniformly random in the computational basis.

**Independent blanks also suffice.** The product $|00\rangle=(\Phi_++\Phi_-)/\sqrt2$ has half its weight in the code. The dynamics and success projection commute with simultaneous flipping $X_1X_2$, whose eigenvalues on these two branches are opposite. Success is therefore at least half the coded probability. The simple product does not promise identical writes by either mover.

## The local preparation changes the numbers

The R556 transfer weight $2h$ follows in the translation-invariant sector when the two endpoint moves add coherently. Starting at a single edge populates other momenta. Use the full unordered site-pair adjacency matrix $H$ instead. Let $P$ project onto all adjacent pairs and let $s$ denote the initial edge. With the Bell blank the success probability is

```math
p(t)=\|P\sin(tH)s\|^2.
```

On an even cycle each hop changes the parity of the sum of occupied site indices. Every adjacent pair has odd sum, so the probability vanishes exactly for either blank. On 35 sites, $p(10)\simeq0.11939768$ and **$p(t)>0.08$ throughout $[9,11]$**. Thus 36 independent Bell trials or 74 independent product trials suffice for either error below 5% against size 36. Choose 35 on any success. This permits different predetermined times per trial. There is no persistent latch.

### Reproduce the lower bound

The integer check below scales every degree-160 Taylor sum by $F$. Since $`\|H\|\le4`$, the omitted vector has norm below $44^{161}/161!<10^{-12}$, hence probability error below $3\cdot10^{-12}$. On the marked walk the Hamiltonian norm is also at most four. The double commutator bounds $|p''|\le64$, so linear interpolation costs at most $8/64^2$. The grid floor $0.0821$ covers both errors.

~~~python
from itertools import combinations
from math import factorial
L, N, D = 35, 160, 64
sites = list(combinations(range(L),2))
index = dict(zip(sites,range(len(sites))))
adj = [i for i,(x,y) in enumerate(sites) if y-x in (1,L-1)]
B = [[index[tuple(sorted((r,(s+e)%L)))] for r,s in ((x,y),(y,x))
      for e in (-1,1) if (s+e)%L != r] for x,y in sites]
v = [1]+[0]*(len(sites)-1)
F = factorial(N)*D**N
coeff = []
for n in range(1,N+1):
    v = [sum(v[k] for k in row) for row in B]
    if n%2:
        w = (-1)**(n//2)*F//(factorial(n)*D**n)
        coeff.append([w*v[k] for k in adj])
assert 10**12*44**(N+1) < factorial(N+1)
for j in range(9*D,11*D+1):
    a = [0]*L
    for c in reversed(coeff):
        a = [x*j*j+y for x,y in zip(a,c)]
    S = j*j*sum(x*x for x in a)
    assert 10000*S > 821*F*F
    if j==10*D:
        assert 11939767*F*F < 10**8*S < 11939769*F*F
~~~

## Limits and precedents

The even-ring zero is fragile under changes to the move rules. For instance, allow the R556 size toggles without a bit flip. From $(1,L-1)$ make $L-3$ transfers to $(L-2,2)$ and shrink the second gap to one. This is an odd-hop contact at even initial $L$. For positive weights shortest such histories add at their leading Taylor order. A homogeneous local rival can also allow a particle to leap over its neighbour, flipping once and remaining adjacent. This creates false positives already at order $t^2$ in probability. Even the size-35 signal alone is compatible with other odd sizes.

Cycle motion, hard-core walks and phase effects on graph loops have substantial precedents. [Solenov and Fedichkin](https://arxiv.org/abs/quant-ph/0506096), [Qin et al.](https://arxiv.org/abs/1402.3349), [Harrison, Keating and Robbins](https://arxiv.org/abs/1101.1535), [Zimborás et al.](https://arxiv.org/abs/1208.4049). Local Hamiltonian propagation bounds permit small early tails. Here at least $L-2$ hops are needed for odd-hop contact at odd $L$, since the ordered gap must go from 1 to $L-1$. The resulting delay is consistent with locality. [Bravyi, Hastings and Verstraete](https://arxiv.org/abs/quant-ph/0603121).

This calculation adds internal states to the ring and supplies inspection, fresh preparations and a trial counter externally. It provides no mechanism for generating those resources from the original gap coordinates.
