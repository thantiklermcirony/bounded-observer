# What can one law deliver at every site?

**Daniel John Murray · Bounded Observer R584 · Common Hamiltonian, written proof**  
[The original target](Network.md) · [Interaction order](Order.md) · [Lean reductions](Common.lean) · [Axiom report](Common-log.txt) · [Fixed tag checks](consensus.py) · [Rotating tag checks](rotation.py) · [Numbers](rotation.txt)

The best isolated contact runs into a conflict when every qubit is required to play that same role. Here we solve a different optimization for all the contacts together. The best mean and the best guaranteed individual score have the **same limit**. Reaching it at positive gain requires direct transitions between configurations that differ at a macroscopic fraction of their sites.

## 1. The question and the change of assumptions

Take $n$ qubits with identical independent resting occupation $`0<q<1/2`$. Write $N=\sum_i n_i$ for total occupation, $\rho\propto r^N$ with $r=q/(1-q)$, and set $T=\hbar=1$. There is one stationary Hamiltonian $H$, so $[H,N]=0$. Assume **global** passivity on $m\ge2$ copies. No joint unitary can lower their mean total energy at rest.

For each $i$ separately start with a fresh product, set site $i$ to one and ask for the probability $p_i$ that it is empty after one wait. Its cost $C_i$ is the expectation of $H$ for this loading minus that for setting the site to zero with the same remaining product state. At reward $\lambda>0$ write $G_i=\lambda p_i-C_i$. A bar denotes the average over sites. We optimize the mean score and, separately, the lowest score.

There is **no hard limit or fee for consecutive transfers here**. No separate apparatus, uncontrolled interior, imposed spatial layout, complexity penalty or bound on interaction order is given to the optimizer. Tests at different ports are alternative interventions on fresh specimens. They are not $n$ simultaneous operations on one specimen. Both the work protection and the task have changed relative to [Pressure](Pressure.md).

Write $f(y)=\sin^2(\min(y,\pi)/2)$ for $y\ge0$, and

```math
 F_m(\lambda)=\max_{0\le y\le\pi}\{\lambda f(y)-my\}.
```

Then

$$
 \boxed{
 \sup_H\min_i G_i\ \longrightarrow\ F_m(\lambda)
 \quad\text{and}\quad
 \sup_H\overline G\ \longrightarrow\ F_m(\lambda) .}
$$

Both errors are $O(n^{-1/2})$ for fixed $q,m,\lambda$. The idle Hamiltonian supplies zero. The onset price is $m y_0/f(y_0)$, where $y_0$ is the unique root in $(0,\pi)$ of $\tan(y_0/2)=y_0$. Indeed $y/f(y)$ diverges at zero, and its derivative changes sign once by strict convexity of the tangent. Above onset the unique maximizing width is $`y_*=\pi-\arcsin(2m/\lambda)`$, by differentiating the objective and comparing with zero. At onset both zero and $y_0$ maximize. With overhead $h>0$, the limiting break-even reward is $(h+my)/f(y)$ for $\tan(y/2)=y+h/m$. This is a one-wait price calculation. It supplies no lifetime theorem for a reused, closed system.

## 2. Upper bound without a graph

Let $l_j,h_j,E_j$ be the minimum, maximum and uniform mean energies on sector $N=j$, with $w_j=h_j-l_j$ and $W=\max_j w_j$. Passivity gives $l_{j+1}-h_j\ge(m-1)W$. Compare the most expensive vector of count $j$ and $m-1$ maxima of a widest sector with the cheapest vector of count $j+1$ and the corresponding minima. The more probable input cannot cost more, since swapping the two would extract work. This is a necessary condition. We check the stronger full condition separately in our construction.

For a loaded basis string $x$ of count $j$, the survival amplitude $\langle x|U|x\rangle$, $U=e^{-iH}$, is a convex combination of phases on an arc of width $w_j$. If $w_j\le\pi$, rotation by its midpoint makes the real part at least $\cos(w_j/2)$. The probability of changing string is at most $f(w_j)$, and emptying a loaded port requires a change. Thus for $J\sim\mathrm{Bin}(n-1,q)$,

$$
 \overline p\le \mathbb E f(w_{J+1}).
$$

Averaging over the chosen port makes the loaded and empty strings uniform within their respective sectors. Put $b_j=h_j-E_j\in[0,W]$. Then

```math
 \begin{aligned}
 \overline C&=\mathbb E(E_{J+1}-E_J)\\
 &\ge(m-1)W+\mathbb E(w_{J+1}+b_J-b_{J+1})\\
 &\ge(m-1)W+\mathbb E w_{J+1}-W a_n,
 \end{aligned}
```

where $a_n=\max_j\Pr(J=j)$. A unimodal list's distance in total variation to its unit shift equals its largest entry by telescoping. For fixed $q$, Stirling's formula gives $a_n=O(n^{-1/2})$. In particular $\overline C\ge(m-1)W$ follows directly from $E_{j+1}-E_j\ge l_{j+1}-h_j$. Consequently

$$
 \overline G\le F_m(\lambda)+W a_n,\qquad
 \overline G\le F_{m-a_n}(\lambda)\le F_m(\lambda)+\pi a_n .
$$

The second bound uses $m-1-a_n\ge0$ and $W\ge\mathbb E w_{J+1}$. Widths above $\pi$ never improve the comparison. This proves the upper bound at every finite size.

## 3. A fixed generator that changes which bits act as a label

Choose $`0<y\le\pi`$. The design uses a permutation $S$ of all strings with $S^2=I$ that preserves total count, and the Hamiltonian

$$
 H=myN-\tfrac y2(I-S).
$$

This is a single stationary matrix. In count $j$ its energies are in $[myj-y,myj]$. On $m$ copies every eigenvector with pooled count $c$ has energy in $[myc-my,myc]$. The next interval starts at the previous upper endpoint. Probabilities decrease with $c$ and are constant on each pooled count, so arranging the largest probabilities against the lowest energies already minimizes energy. This proves global passivity. Under evolution a nonfixed string jumps to its partner with probability $f(y)$ because $S$ is an involution.

Set $t=\lfloor n^{1/4}\rfloor$, $B=\lfloor n/t\rfloor$. Choose $B$ disjoint blocks of size $t$, numbered from zero. At total count $j$ use block $j\bmod B$ as **tag**. All remaining $d=n-t$ bits are data. This choice is encoded in $S$, with no measurement, clock switch or fresh shared randomness. Pair tag strings of equal weight arbitrarily, leaving at most one unpaired per weight.

At every data count $l\le d/2$ there is a bijection $\pi_l$ of the $l$-subsets of $d$ positions that sends each to a disjoint subset. Indeed link disjoint subsets on opposite copies of this list. Every vertex has the same positive degree. The edges leaving any set of left vertices must therefore reach at least as many right vertices. Take a largest matching. If a left vertex were unmatched, following alternating paths from it would reach no unmatched right vertex, since reversing such a path would enlarge the matching. All neighbors of the reached left set would then be matched back into that set excluding its starting vertex, a contradiction.

Swap paired tags, applying $\pi_l$ to data in the forward direction and its inverse in the reverse direction. Leave the string fixed if the tag is unpaired, $l>d/2$, or $j>qn+n^{3/4}$. All rules preserve $j$, tag weight and data weight, so they define an involution. On every moved string every occupied data position empties in its partner.

**Uniform control.** Condition on any specified port bit being either zero or one. The remaining total is $J$ as before. In an interval of length less than $B$ centered at its mean, at most one value of the total makes that port part of the tag. The probability of this event, allowing the two tails, is at most $a_n+O(n/B^2)=O(n^{-1/2})$ by Chebyshev. For any predetermined tag block the unpaired mass at rest is at most

$$
 \sum_{s=0}^t q^s(1-q)^{t-s}\le(1-q)^t/(1-r).
$$

Take a union bound over $B$ possible tags and divide by $q$ to allow either conditioning. This error decays faster than any inverse power. Exceeding $qn+n^{3/4}$ has probability $O(n^{-1/2})$ by Chebyshev, and eventually $`qn+n^{3/4}<d/2`$. This bounds the probability of a fixed point uniformly under either conditioning. A sharper bound used in the finite examples is $1/B+a_n$ for any one residue class of the total. Indeed any two such sums interlace. Their difference is a sum of increments over disjoint intervals of the binomial list extended by zero. Its total upward variation and total downward variation are each $a_n$. The mean of all the residue sums is $1/B$. The diagonal of $H$ is $myj-y/2$ except at fixed points where it is $myj$. Hence uniformly in $i$,

$$
 p_i=f(y)+O(n^{-1/2}),\qquad C_i=my+O(n^{-1/2}).
$$

Choosing the maximizing width proves both lower bounds. No externally selected tag remains privileged. For illustration [rotation.py](rotation.py) uses the same construction with a larger finite tag size to give more practical bounds. With $n=100{,}000$, $t=80$, $q=1/3$, $m=2$ and $\lambda=8$, the worst site guarantees over 2.1960 compared with an upper bound below 2.2352 on the best mean and a limiting optimum of 2.2281. These figures evaluate the inequalities without forming a matrix of that size. The construction treats each allowed energy matrix as available. Implementing its conditional permutation using simpler physical components is a separate problem.

## 4. Any positive gain needs interactions of growing scope

Let $b$ be the maximum number of ones changed to zeros in any nonzero matrix element of $H$. For terms acting on at most $k$ sites each, $b\le\lfloor k/2\rfloor$ by charge conservation. Define $`\|X\|_\rho^2=\mathrm{tr}\,\rho X^\dagger X`$. Then

```math
 2q p_i=\|[n_i,U]\|_\rho^2\le \|[n_i,H]\|_\rho^2 .
```

The first side counts the two directions of a bit change under the stationary law. Each has probability $q p_i$. For the inequality integrate the derivative of $e^{-i(1-s)H}n_i e^{-isH}$ over $0\le s\le1$. The factors preserve the norm since they commute with $\rho$. Summing over sites counts the Hamming distance between input $x$ and output $z$ of each matrix element, at most $2b$. The off-diagonal squared column sum is the energy variance in $x$, bounded by $W^2/4$ by centering at the sector midpoint. Therefore

```math
 4nq\overline p\le bW^2,\qquad
 \overline G>0\ \Longrightarrow\
 4nq(m-1)^2<b\lambda^2 .
```

For the second implication use $(m-1)W\le\overline C<\lambda\overline p$, square and use $\overline p^2\le\overline p$. If $k$ is fixed, even arbitrarily many such terms on any graph eventually give no advantage over idling. This consequence depends essentially on global passivity. Independent equal pairs can have a positive one-contact score for large reward under separate port tests. Their summed width can violate the global premise.

## 5. The exact scale of a direct transition at optimum

Assume $F_m(\lambda)>0$ and $\overline G\to F_m(\lambda)$. We prove a concentration statement for the **generator itself**. Use the distribution of off-diagonal entries with weights $\rho(x)|H_{zx}|^2$, $z\ne x$. Their total mass tends to $`y_*^2/4`$, and after normalization the fraction of bits flipped converges in probability to $2q$.

First $W$ is bounded by the cost bound. Section 2 shows that all three nonnegative quantities

$$
 (m-1)(W-\mathbb E w_{J+1}),\quad
 \mathbb E[F_m(\lambda)-\lambda f(w_{J+1})+mw_{J+1}],\quad
 \lambda(\mathbb E f(w_{J+1})-\overline p)
$$

sum to at most $F_m(\lambda)-\overline G+Wa_n\to0$. Uniqueness and compactness give $`w_{J+1}\to y_*`$ in probability, $`W\to y_*`$ and $`\overline p\to f(y_*)`$. The same width limit holds at rest since the count law there is a mixture of $J$ and $J+1$ with vanishing shift distance.

Put $R_x=1-|U_{xx}|^2$, $s(x,z)$ equal to the number of ones lost. Under the probability law $\rho(x)|U_{zx}|^2$ we have

$$
 \mathbb E\frac{s(x,z)}n=q\overline p,\qquad
 \frac{s(x,z)}n\le\frac{|x|}{n}\mathbf1_{z\ne x},\qquad R_x\le f(w_{|x|}).
$$

As $|x|/n\to q$ in mean, these inequalities squeeze the probability of a change of string to $`f(y_*)>0`$. Conditional on change, $s(x,z)/n\to q$ in probability since the nonnegative gap in the middle inequality tends to zero in mean. Also $f(w_{|x|})-R_x\to0$ in mean.

It remains to relate $U$ to $H$. Subtract the midpoint of each sector from $H$ to obtain $D$ and write $V=e^{-iD}$. This changes only a phase per sector in the dynamics. Eventually $W<\pi$. The inequalities

```math
 \cos(w_{|x|}/2)\le\mathrm{Re}\,V_{xx}\le |V_{xx}|=\sqrt{1-R_x}
```

force $`\mathrm{tr}\,\rho\cos D\to\cos(y_*/2)`$. Since $|D|\le W/2$ and cosine decreases strictly on $[0,\pi/2]$, the spectral distribution of $|D|$ under $\rho$ concentrates at $`y_*/2`$. By continuity on a common compact interval,

```math
 \left\| V-\cos(y_*/2)I+
 i\,\frac{2\sin(y_*/2)}{y_*}D\right\|_\rho\longrightarrow0.
```

Indeed the scalar expression vanishes at both endpoints $`\pm y_*/2`$. Off the diagonal, squared entry weights of these two approximants differ in total absolute mass by $o(1)$ by Cauchy–Schwarz. Since $|V_{zx}|=|U_{zx}|$ and $D_{zx}=H_{zx}$ there, the asserted total mass and concentration follow.

Thus the least possible asymptotic maximum direct flip fraction is exactly $2q$. The construction in section 3 never flips more than $2(qn+n^{3/4})$ bits. The [separate interaction order bound](Order.md) is stronger because a term can depend on bits it leaves unchanged. At $q=1/3$, the direct flip threshold is $2/3$ and the term support must be at least $7/9$ asymptotically. Whether the latter bound is sharp remains open.

## 6. Scope of verification

[Lean](Common.lean) checks the finite weighted price comparison, variance inequality, flip aggregation, strict threshold and a lower-bound calculation. The quantum reductions, matching, concentration proof and limits above are mathematical arguments on paper. [Fixed-tag calculations](consensus.txt) include dense tests with randomized globally ordered generators. [Rotating-tag calculations](rotation.txt) check the involution and count law, including the term-order inequality. Favorable large-size scores rely on a resource whose implementation is unpriced. That makes interaction order an explicit physical question in any attempt to infer dynamics from persistence.
