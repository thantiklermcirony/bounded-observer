# A weak direct link does not remove the width threshold

Daniel John Murray · Bounded Observer · R294 · 27 December 2026 UTC

[Guide](README.md) · [Four positions](Half.md) · [Imperfect ticks](Error.md) · [Calculation](bands.py) · [Results](bands.txt)

R293 imposed zero coupling between opposite clock positions. Here allow every coupling. The short-time coefficient and the full probability of appearing opposite can both be calculated below an explicit width. This also gives an observable way to test the interaction assumption.

## One number controls the curve

Use $N\ge4$ even positions with $d$ levels each. Let $K=HT/\hbar$ have width at most $B$, put $a=2\pi/N$ and assume $e^{-iK}$ advances all states one position. Define

```math
 R(u)=\frac1{Nd}\sum_j\|P_{j+N/2}e^{-iuK}P_j\|_F^2,\qquad
 q=\frac1{Nd}\sum_j\|P_{j+N/2}K P_j\|_F^2 .
```

These use uniform starts and maximally mixed internal states. Expanding the exponential gives $q=\lim_{u\to0}R(u)/u^2$. Positivity makes $q=0$ equivalent to every opposite block vanishing.

For $B<2\pi+2a$ there is a **single** number $0\le h\le1$ such that for $0\le u\le1$

$$
 R(u)=\frac{\sin^2(\pi u)}{N^2}
 \left[\sec^2(\pi u/N)+8h\cos(2\pi u/N)\right],
 \qquad q=(\pi/N)^2(1+8h).
$$

In particular $q\ge(\pi/N)^2$. A small nonzero coupling still cannot produce an exact tick below this width. The bound here averages squared couplings across all hidden levels. For $B<2\pi+a$, $h=0$ is forced, so even the whole curve is fixed. For $B\ge 2\pi+a$ but below the displayed threshold the range of $h$ for a specific lap can depend on which sectors fit.

## Proof

Decompose by lap eigenphase and Fourier transform as in [the four-position proof](Half.md). In each sector choose the lowest energy as the first residue. Up to a common additive constant, the blocks are

$$
 K_j=jaI+2\pi D_j,\qquad D_0=P,\quad D_1=Q,\quad D_j=0\ (j\ge2)
$$

for orthogonal projectors $P,Q$ which need not commute or have orthogonal ranges. This follows because each additional lift costs a whole turn. Reindexing introduces at most a common phase in the opposite amplitude. For $B<2\pi+a$ even $Q$ must vanish.

Put $b=e^{-iau}$ and $z=e^{-2\pi iu}$. Sum the alternating Fourier terms. Apart from a common unit phase the opposite amplitude is

$$
 \frac{1-z}{N}\left(\frac I{1+b}-P+bQ\right).
$$

Write $\tau$ for normalized trace inside the sector. Squaring the bracket in Hilbert–Schmidt norm and normalizing gives

```math
 |1+b|^{-2} + 2\cos(au)\,\tau[Q(I-P)].
```

Indeed $2\mathrm{Re}(1/(1+b))=1$, and the coefficient of $Q$ after using $Q^2=Q$ is $2\cos(au)$. The trace of $Q(I-P)$ equals that of $Q(I-P)Q$, between zero and the sector dimension before normalization. Average these numbers with weights $d_\phi/d$ to get $h$. This proves the curve and its short-time coefficient. For the opposite position the prefactor $\cos(2\pi u/N)$ is nonnegative on the indicated interval.

An exact test can compare the values of $h$ inferred at two distinct intermediate times when the coefficient of $h$ is nonzero. The equality requires uniform hidden inputs, a static generator, perfect advancement and the stated width bound together. The two measurements alone cannot diagnose which condition failed. [The replay](bands.txt) includes 270 examples with independent changes of basis in every position.

## Exact cost when the energy budget is relaxed

Let $A$ be the shortest arc containing the lap phases. Feasibility of the shift alone is $NB\ge 2\pi(N-1)+A$ by packing consecutive lifts, as for four positions. Assume each lap multiplicity $d_\phi$ is even. Define $M(w)$ as the greatest sum of those multiplicities on a closed circular arc of length $w$, zero if $w<0$ and all $d$ for $w\ge2\pi$. For every feasible budget,

$$
 \boxed{q_{\min}=(\pi/N)^2\left(1-M(NB-2\pi(N+2))/d\right)} .
$$

Only sectors spanning at least $2\pi+2a$ can have a lower coefficient. Their minimum energies multiplied by $N$ fit inside the specified arc modulo a turn. All other sectors have the floor just proved.

To attain zero within an eligible sector, use two-dimensional pairs. Let $P_0,P_1,P_2$ be the projectors onto real rays at angles $0,2\pi/3,4\pi/3$. Their sum is $3I/2$. Use integer-spectrum offsets $D_0=P_0,D_1=I-P_2,D_2=P_1$ and zero elsewhere. The alternating sum of the $D_j$ is $I/2$, cancelling $\sum_j(-1)^j j/N=-1/2$. Thus the opposite generator block is zero and the width is exactly $2\pi+2a$. Place those lifts along a maximizing arc and use consecutive lifts elsewhere. When no wide sector fits, the feasibility construction suffices.

At budgets admitting no zero opposite block this bound also describes the smallest possible **maximum operator norm** of such a block for all-even multiplicities. It is $\pi/N$. The reason is that some sector must pay the full normalized square floor, hence some block there has operator norm at least $\pi/N$. Consecutive lifts attain that norm everywhere in the sector. With sufficient width the minimum is zero. These statements permit all other links freely. For odd multiplicities the lower bound on $q$ still holds, but this construction no longer shows equality.
