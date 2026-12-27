[Reading edition](../README.md) · [R298 overview](../R298.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R298/Cycle.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R298/index.html)

# Coherent emission and the clock that can imitate a counting law

Daniel John Murray · Bounded Observer · R298 · 27 December 2026 UTC

[Guide](README.md) · [Proof core](../../../papers/relay-2026-12-28/Inside-R298/Record.lean) · [Replay](../../../papers/relay-2026-12-28/Inside-R298/cycle.py) · [Results](../../../papers/relay-2026-12-28/Inside-R298/cycle.txt)

R297 asked whether losing a given energy in one packet or two counts the same states. It deliberately removed coherence and randomized each sector between contacts. Here **the packet and the body evolve together without intervention until a single read**. How many successful comparisons can an observer trust?

**Finite theorem.** Let $M$ count the distinct active phase differences across the two smaller packet experiments together. If the forward odds product holds at every length $1,\ldots,M$, then

1. it holds at every integer length,
2. the direct signal has a complete return within the first $M$ lengths, and at least one split signal has exactly its return period,
3. if all active split phase differences are strictly below $2\pi/3$ in principal magnitude, the direct emission probability vanishes at every integer length.

A single active split phase at the boundary can be part of a genuine nonzero three-cycle. It passes every product comparison. A narrow device with three split phases including zero can pass twice and fail on the third. No finite dimension bound on the direct device enters the count $M$, although all devices here are finite.

## 1. From finite state counts to frequencies

Let $d_0>d_1>d_2>0$ be the body dimensions at three mass levels. Write $q=d_1/d_0$, $r=d_2/d_1$, $s=d_2/d_0=qr$. Use three separate calibrations. On any edge there are two complementary sectors $P,Q$ of ranks $n,m$ in the same total energy shell. The packet is resolved to a single state and the ratio $a=m/n$ is respectively $q,r,s$. Start in $P/n$ and use a fixed unitary $U$ per edge. This is a reversible finite action of the kind reconstructed by the project's one law. The sectors, preparation, isolation and repeated contact are additional assumptions.

The emission probability after $k$ contacts is $p_a(k)=\mathrm{tr}(QU^kP U^{-k})/n$. Its maximum is at most $a<1$. Set $B=P-\frac{n}{n+m}I$ and

$$
 c_a(k)=\frac{\mathrm{tr}(BU^k B U^{-k})}{\mathrm{tr}(B^2)}.
$$

Since $\mathrm{tr}(B^2)=nm/(n+m)$,

$$
 p_a(k)=\frac{a}{1+a}(1-c_a(k)),\qquad
 O_a(k)=\frac{p_a(k)}{1-p_a(k)}=a\frac{1-c_a(k)}{1+a c_a(k)} .
$$

The two formulas look just like the stirred ones with a new correlation in place of a power of one real number. Here the correlation is a sum of phases. In an eigenbasis of $U$ with eigenvalues $u_i$, give $u_i\overline u_j$ probability $|B_{ij}|^2/\mathrm{tr}(B^2)$. This measure on the unit circle is symmetric under inversion. Its $k$-th moment is $c_a(k)$. Equal phases are combined, and phases carrying zero weight are ignored. Global phase of the gate cancels. A finite mixture of fixed gates with the same dimensions and length-independent mixing probabilities works too, by combining the phase measures before computing odds.

Use independent random phases $X,Y,Z$ from the two split measures and the direct one in that order. Independence here is how we multiply separately calibrated means. Set $`S=\mathrm{supp}\,X\cup\mathrm{supp}\,Y`$, $M=|S|$. If the two split gates have at most $b,c$ distinct eigenvalues, then $M\le1+b(b-1)+c(c-1)$ for fixed gates. No spatial coordinates or continuum of contact times has been inserted.

## 2. Why the finite test closes

Our test is $O_s(k)=O_q(k)O_r(k)$. Clearing positive denominators turns it into the following identity for $f(t)=t^k$,

```math
\begin{aligned}
 (1+q)\mathbb E f(X)+(1+r)\mathbb E f(Y)
 &=(1-s)\mathbb E f(XY)+(1+s)\mathbb E f(Z)\\
 &\quad+q(1-r)\mathbb E f(XZ)+r(1-q)\mathbb E f(YZ)\\
 &\quad+2s\mathbb E f(XYZ).
\end{aligned}
```

At $k=0$ it is automatic. Negative powers follow by conjugation. Therefore if the first $M$ comparisons pass, the identity holds for every Laurent polynomial of degrees $-M$ through $M$. Choose

$$
 f(t)=\left|\prod_{\alpha\in S}(t-\alpha)\right|^2 .
$$

On the unit circle $\overline t=t^{-1}$, so these degrees suffice. The left side is zero. All five terms on the right have positive coefficients and nonnegative integrands. Every phase on the right must lie in $S$. The two measures are now supported on the same finite set. Equality of their moments through $M-1$ fixes every weight by Lagrange interpolation. Thus the identity holds at all lengths. The formal proof uses an equivalent recurrence to extend the moments.

In particular $`\mathrm{supp}\,Z\subseteq S`$ and $`S\mathrm{supp}\,Z\subseteq S`$. Inversion symmetry implies that the subgroup $H$ generated by $`\mathrm{supp}\,Z`$ lies in $S$. This finite subgroup of the circle consists of the $p$-th roots of unity with $p=|H|\le M$. Every element is a $p$-th root by the finite group order theorem and there are exactly $p$ such roots.

A weighted mean of unit phases equals one only when each active phase equals one. So $p$ is the first positive length at which the direct emission vanishes. It is the exact period, since any period returns the probability to zero and every phase returns at $p$. At $p$ at least one split probability is zero. Its active phases therefore have orders dividing $p$. Its first return cannot be earlier, as this would force an earlier direct return. The remaining split leg may have no exact return.

## 3. The sharp angle and the link to R296

For a unit phase with real part $b$ the real part of its square is $2b^2-1$. Whenever $`-1/2<b<1`$, this strictly decreases the real part. In a finite cycle contained in $\Re t>-1/2$, choose a phase of minimum real part. Squaring it proves that the minimum is one. Consequently **nonzero direct emission passing every comparison requires an active split gap of at least $2\pi/3$**.

Use the unnormalized loss of R296, $`\Delta(U)=n+m-\Re\mathrm{tr}\,U`$. If both split gates have $\Delta<1$, every pair of eigenphases has principal separation less than $2\pi/3$. Two phases at separation $\phi\in[0,\pi]$ contribute at least $2-2\cos(\phi/2)$ to the loss by the length of their vector sum. The loss needs a phase convention. The gap test is independent of it.

R296 had a sharp threshold $3/2$ for removing invisible, zero-time words on a whole interval of ordered waits. Here the threshold is $1$ for excluding a nontrivial product-law cycle by a trace bound on just two gates. An order of waits does not set the mixing dynamics. If R296 supplies a continuous generator and the contact can be shortened without changing it, the gaps eventually become small.

## 4. Three devices that separate the conclusions

**A three-cycle at equality.** Use body dimensions $4,2,1$. On each edge couple a single initial basis state and one packet basis state by the two-dimensional block

```math
 U=\cos(\theta/2)I-i\sin(\theta/2)
 \begin{pmatrix}\sqrt{1-b^2}&b\\b&-\sqrt{1-b^2}\end{pmatrix},
```

with identity elsewhere. Then $p(k)=b^2\sin^2(k\theta/2)/n$. Choose $\theta=2\pi/3$ and select $b^2=4np(1)/3$.

| Edge | First probability | First odds |
|---|---:|---:|
| $4\to2$ | $1/8$ | $1/7$ |
| $2\to1$ | $1/4$ | $1/3$ |
| $4\to1$ | $1/22$ | $1/21$ |

Every gate has $\Delta=1$. The first two readings match each other, then all three go to zero. The pattern repeats. The odds obey the product rule exactly but they do not equal the ratios $1/2,1/2,1/4$. At a half-tick the same generator changes all three probabilities by a factor $1/3$ relative to the first tick. This breaks the product comparison.

**The third look really can matter.** Use the same dimensions and blocks. Put $h=2+2\cos\theta$, so $p(2)=hp(1)$ and $p(3)=(h-1)^2p(1)$. On both split legs set $p(1)=1/20$ and $h=3/2$. On the direct leg use $p(1)=1/362$ and set $h$ so that its second probability is $9/(37^2+9)$. All $b^2=np(1)/(1-h/4)$ lie in $[0,1]$. All three losses are below one. The split support has three values. Both first comparisons pass. At three the direct odds exceed the split product by $2671791099/533497536941$. Thus two successes cannot replace three in general for $M=3$.

**One split record may keep drifting.** Use dimensions $8,4,2$. Couple every available pair. On the first split edge take $\theta=\pi,b^2=1/2$ for all four pairs, and on the direct edge $\theta=\pi,b^2=2/5$ on both. Odd times give emission $1/4,1/10$ respectively. Both vanish at even times. On the second split edge use two pairs with $b=1$ and gaps $\pi/\sqrt2$ and $\pi-\pi/\sqrt2$. At odd times their sine squares sum to one, giving $1/4$. At even times this edge has probability $\frac12\sin^2(k\pi/(2\sqrt2))$, with no positive even return. The product test passes at all integer times. This is why the theorem singles out only one of the two legs.

## 5. Removing the clock alias

For finite Hermitian generators, positive exchange from a coupled sector starts quadratically. For $U(t)=\exp(-itK)$,

```math
 p(t)=\frac{t^2}{n}\|QKP\|_{\rm HS}^2+O(t^4).
```

The absence of odd terms follows from the symmetric phase weights. If the quadratic coefficient vanishes, $QKP=0$ and Hermiticity makes the sector invariant at every time. Otherwise the direct odds start at second order while the split product starts at fourth. Equality on any open interval would give equality everywhere by real analyticity and the strictly positive denominators. This cannot happen for a nonzero direct exchange. Sampling only the integer clock can erase this distinction.

[Early](Early.md) strengthens this to two finite times. With a common generator width of at most $\pi/2$ per step the first two tests already cannot both pass with positive direct emission. The allowance can be exceeded by arbitrarily little for sufficiently weak signals. [Robust](Robust.md) treats finite discrepancies when the phase lines are unresolved. [Modes](Modes.md) treats a different physical model, where a fixed dissipative operation is repeated. It explains how even a completely fixed apparatus can hide the state count in conserved components.

## 6. What the result tests

A count of forward emissions alone cannot establish a dimension law without a dynamical premise. In the binary reset model the product comparison can diagnose equilibration. Under coherent powers a nonzero all-length pass requires exact returns. Under some irreversible channels it can describe a smaller apparent set of states. These alternatives give an experimental reason to retain the individual rates, test a different interval and, when possible, prepare the reverse transition.

[Lean](../../../papers/relay-2026-12-28/Inside-R298/Record.lean) checks 17 statements including the cleared equation, mixed moments, polynomial support argument, recurrence, group period bound and the minimum-real-part argument, three-length inequality and a rational certificate for the experimental discrepancy in Robust. The hypotheses for the signed atoms are verified algebraically in the paper. The translation from physical preparations to atoms, examples and conclusions about observed periods are paper arguments. [The script](../../../papers/relay-2026-12-28/Inside-R298/cycle.py) constructs the unitaries, recovers their phase moments and checks exact rational examples. No experimental data or selection of a unique contact Hamiltonian is claimed.
