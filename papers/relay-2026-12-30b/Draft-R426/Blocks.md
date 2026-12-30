# A sharp counting test when a rank can select a whole permutation

**Daniel John Murray · Bounded Observer R426 · 30 December 2026 · Written result for review**

[Active mark](Active.md) · [Original question](../Draft-R425/Bridge.md) · [Check](blocks.py) · [Output](blocks.txt)

The mark can identify which of many sectors the machine is in. Suppose every sector can run its own arbitrary permutation. How far can that carry a reliable bit at equal density?

For a box with $m$ positions on each side of zero and common density $p$, the sharp leading distance is

```math
 D_*=\sqrt{\frac{1-p}{2p}\,m\log m}.
```

The two uncertain signal bands and the entire final quarter of the read window can coexist with this logarithmic gain. A converse that uses only rank conservation and counting cannot recover the passive $\sqrt m$ scale. **Whether a local generator can coordinate the different ranks this well is open here.**

## 1. The relaxed experiment

Use the same forced particle at zero, left density $p$ and right density $q$ as in [Bridge](../Draft-R425/Bridge.md), with $1/4\le q\le p\le3/4$. Keep particle number, rank from the right, a truthful side flag, a single visit, no further memory and a fixed possibly randomized interpretation. The only varying term is $(J/4)d n_0$, with $n_0$ the occupancy qubit at zero. Use $|d|\le1/8$ and $|d-1|\le1/8$ throughout $[3T/4,T]$.

Allow one **global** drift, block diagonal in particle number and rank. Label the particles in order at each endpoint of every transition. There is no requirement that the transition be resolved into neighboring hops. The flag is one exactly when the specified rank is at a position at least $D$, with $1\le D\le m$. It can be implemented by flipping a blank flag whenever the two endpoint predicates differ. Conjugating by the predicate-controlled flip gives that rule on every matrix element and preserves the drift norm.

Thus $D$ is the location of a count threshold. It is no longer the number of interactions to reach the reader. This note bounds the **box size**, with no substitution $m=O(JT)$ for the nonlocal machine.

## 2. Exactly how many sources fit?

Let $j$ and $l$ be the initial counts on the right and strictly left. Then $j\sim{\rm Bin}(m,q)$ and $l\sim{\rm Bin}(m,p)$ independently. The rank is $j+1$, and the total particle number is $j+l+1$. These conserved labels uniquely specify $j,l$. Within that sector the initial state is uniform on
$$
 S=\binom mj\binom ml
$$
source words. Set $s=D-1$. The number of words across the cut with occupancy $e=0,1$ at zero is
$$
 W_e=\sum_{x\ge0}\binom{m-s}{j+1+x}\binom{m+s}{l-e-x},
 \qquad V_e=\binom{2m}{j+l+1-e}-W_e
$$
where $V_e$ counts words short of the cut and invalid binomial coefficients vanish. All source words belong to $V_1$.

For any unitary preserving these labels, the crossing probability is bounded by

```math
 F_{\rm all}=\mathbb E\min\{1,(W_0+W_1)/S\}.
```

Indeed, in each sector the evolved state is an orthogonal projection of rank $S$ divided by $S$. Its weight on the crossing subspace is at most the dimension of that subspace divided by $S$. At a single prescribed instant this ceiling is exactly attainable by swapping disjoint pairs of basis states.

For simultaneous signal control pair the first $\min(S,W_0)$ source words in lexicographic order with the same number of distinct empty-center crossing words. Do this for every sector before launch. Identical uncolored words in different ranks represent orthogonal physical states. The paired fraction is

```math
 F_{\rm pair}=\mathbb E\min\{1,W_0/S\}.
```

On every pair use the [two-state switch](../Draft-R424/Pairing.md)

```math
 H_d=\frac J4\begin{pmatrix} d&g\\g&0\end{pmatrix},\qquad g=1/\sqrt{12}.
```

Unpaired states retain only the signal term. One drift of norm $Jg/4$ suffices by direct sum. Take $`t_*=\pi/(2g)`$ and $`JT/4=8t_*/7`$. The total crossing probability is exactly

```math
 F_{\rm pair}\,\rho^{-2}\sin^2(\pi u\rho/2),
 \qquad \rho=\sqrt{1+3d^2},\qquad u=Jt/(4t_*)\in[6/7,8/7].
```

On the low band $|u\rho-1|\le0.17$, on the high band $|u\rho-2|\le0.51$. The factor multiplying $F_{\rm pair}$ exceeds $0.88$ in the first case and is below $0.20$ in the second by $|\sin x|\le|x|$ and $\pi<22/7$.

For example at $p=q=1/2$, $m=512$ and $D=40$, exact integer counting gives $`0.37<F_{\rm pair}<0.38`$. Report low on crossing and otherwise report low with probability $19/50$. The low and high errors are bounded by $(31/50)(1-0.88\cdot0.37)$ and $19/50+(31/50)0.20\cdot0.38$, respectively. Both are below $0.44$. The selection uses one time-independent drift, with no observation of the launch word.

## 3. A sharp transition and its width

All logarithms are natural. Write $\Delta=p-q$ and $r=(p+q)/2$. Allow the densities to vary with $m$, and suppose
$$
 r\to r_0,\qquad
 \Delta\sqrt{m/\log m}\to\kappa<\infty .
$$
Define

```math
 D_*=\frac{\Delta m+\sqrt{\Delta^2m^2+2r(1-r)m\log m}}{2r},
 \qquad
 a=\frac{\kappa+\sqrt{\kappa^2+2r_0(1-r_0)}}{2r_0}.
```

For $`D=D_*+b\sqrt m+o(\sqrt m)`$ with fixed real $b$, both $F_{\rm pair}$ and $F_{\rm all}$ tend to
$$
 f(b)=\Phi\left(-\frac{(2r_0 a-\kappa)b}
                          {a\sqrt{2r_0(1-r_0)}}\right),
$$
where $\Phi$ is the standard normal distribution function. At equal fixed densities this reduces to $\Phi(-b\sqrt{2p/(1-p)})$. By monotonicity in $D$, both fractions tend to one at $`(D-D_*)/\sqrt m\to-\infty`$ and to zero at $`(D-D_*)/\sqrt m\to+\infty`$.

**Proof.** Work first where $|j-qm|,|l-pm|\le C\sqrt m$ for any fixed $C$. The omitted probability can be made arbitrarily small by increasing $C$. The log of the ratio of the unshifted binomial products is
$$
 \log\frac{\binom{m-s}{j}\binom{m+s}{l}}{S}
 =\sum_{i=0}^{s-1}
 \left[\log\left(1-\frac{j}{m-i}\right)
       -\log\left(1-\frac{l}{m+i+1}\right)\right]
 =-\frac{s(j-l)+rs^2}{m(1-r)}+o(1).
$$
Expand each logarithm around $r$ in its occupancy argument. The first-order difference of the arguments is $(j-l+r(2i+1))/m$ up to $O(\log m/m)$ per summand. The quadratic remainders obey the same bound and $s=O(\sqrt{m\log m})$. Shifting $j$ to $j+1$ and $l$ to $l-e$ for the first summand in $W_e$ costs only a bounded log factor.

The ratio of consecutive summands in $W_e$ is decreasing and equals
$$
 \frac{m-s-j-1-x}{j+2+x}
 \frac{l-e-x}{m+s-l+e+1+x}.
$$
Uniformly for $0\le x\le\sqrt{m/\log m}$, one minus this ratio is
$$
 \left(\frac{2r_0 a-\kappa}{r_0(1-r_0)}+o(1)\right)\sqrt{\frac{\log m}{m}} .
$$
This follows by subtracting the numerator from the denominator. The leading difference is $m(j-l)+s(j+l)$, and the remaining terms are $O(m(1+x))$. The coefficient is strictly positive. Comparing with geometric sums from above over the whole tail and from below over the displayed range gives a factor of order $\sqrt{m/\log m}$ relative to the first term. Hence for either $e$,
$$
 \log(W_e/S)=
 \tfrac12\log m-\tfrac12\log\log m
 -\frac{s(j-l)+rs^2}{m(1-r)}+O(1).
$$

By the ordinary central limit theorem for independent bounded summands,
$Z_m=(j-l+\Delta m)/\sqrt m$ converges in law to a centered normal $Z$ of variance $2r_0(1-r_0)$. The definition of $`D_*`$ sets $`rD_*^2-\Delta m D_*=(1-r)m\log m/2`$. Substitute and divide the last display by $\sqrt{\log m}$. Both normalized logs converge jointly to the same variable
$$
 -\frac{(2r_0a-\kappa)b+a Z}{1-r_0}.
$$
The bounded-deviation restriction can now be removed by taking $C$ large. The limit has no mass at zero. Where the normalized logs stay above any positive margin both capacity ratios diverge, and below a negative margin both vanish. Letting the margin shrink proves the asserted limits. The term involving $\log\log m$ explains why a modest box need not give one half at $`D_*`$.

## 4. The exact limiting decision error with uncertain signals

The two-state switch already shows the leading distance for error $0.44$. We can also approach the counting ceiling itself throughout the read window, using unused words as an internal clock. No extra physical register is needed for this step.

In one sector choose odd $n\ge3$ and $B=(n+1)/2$. For each selected launch word allocate $2(n+1)$ distinct words in that sector. Use an index $k=0,\ldots,n$ and both occupancies of zero. Require crossing exactly when $k\ge B$. The chosen source is the occupied-center word at $k=0$. Exclude every other source from that allocation. Disjoint allocations for **all** sources are possible whenever
$$
 W_0,W_1,V_0\ \ge BS,\qquad V_1-S\ge (B-1)S .
$$
Use all sources in sectors meeting the test and leave the other sectors diagonal. These are finite lookup rules.

In the transition regime of Section 3 let $n$ be odd of order $\log m$. The fraction of sources in sectors passing the test tends to $f(b)$. For $W_0,W_1$ this follows from the normalized-log limit and $\log n=o(\sqrt{\log m})$. For $V_e$ the short count is smallest at $D=1$. There it includes
$$
 \binom m{j-y}\binom m{l+1-e+y},\qquad 0\le y\le\sqrt{m/\log m}.
$$
On the same bounded-deviation event as before, the first term is comparable to $S$ and every consecutive ratio in this range is $1+O(\sqrt{\log m/m})$. There are order $\sqrt{m/\log m}$ such terms, each bounded below by a positive constant times $S$. This suffices for both short counts. This argument also gives full allocation with probability tending to one below the transition by monotonicity of the long counts.

On each allocated set use $Z=2n_0-I$ as the logical Pauli $Z$ and $X$ as the flip of the two occupancy labels at fixed $k$. Let $L$ be the tridiagonal clock of [Spin](../Draft-R423/Spin.md), with entries $\sqrt{k(n+1-k)}/n$ between $k-1$ and $k$. Take the drift

```math
 \frac J8\,[X-Z+10^{-3}LZ].
```

After adding the same $(J/4)d n_0$ as before and dropping a scalar, this is $(J/8)[X+(d-1+10^{-3}L)Z]$. The drift norm is at most $2.001J/8$ on the full direct sum. All transitions retain the true rank and the flag convention of Section 1. At $JT=18400n$ the clock has the [Spin](../Draft-R423/Spin.md) dimensionless duration $2300n$. Its upper-half probability is at least $1-256e^{-0.065n}$ on the low signal band and at most $256e^{-0.065n}$ on the high signal band, uniformly through the final quarter. The sign reversal of the large clock input is harmless. The proof uses the absolute linear rotation angle and identical bounds on both residual branches for either sign.

Thus the two crossing probabilities approach $f(b)$ and zero. The asymptotic minimum worst-case error, with a fixed randomized interpretation and horizon free to choose, is
$$
 \boxed{\frac{1-f(b)}{2-f(b)}} .
$$
Indeed, if the lit flag favors one answer, write $z$ for the probability of that answer on a blank. The other signal's error is at least $z$ and the favored signal's error is at least $(1-z)(1-F_{\rm all})$. Minimize their maximum. The construction attains the limit by reporting low on a lit flag and using the displayed limiting error as the blank probability. In particular the limiting error crosses $0.44$ at $f=3/14$. For any strict slack, a sufficiently large **fixed** clock size followed by sufficiently large $m$ also suffices. Nothing here requires a precisely timed pulse.

## 5. Scope of the logarithmic gain

At fixed target error $0.44$, the maximum distance in the relaxed box has order
$$
 \sqrt{m\log m}+\Delta m
$$
uniformly over the stated densities. Section 3 covers bounded $\Delta\sqrt{m/\log m}$ by subsequences. If that ratio diverges, take $D=\lfloor\Delta m/4\rfloor$. For an empty center and uniform words of total $j+l+1$, the far count has mean $(m-s)(j+l+1)/(2m)$ and variance at most $m$ by sampling without replacement. With probability tending to one over $j,l$, the mean exceeds $j+1$ by at least $\Delta m/5$. Hence $W_0/\binom{2m}{j+l+1}$ tends to one in probability. Meanwhile $S/\binom{2m}{j+l+1}=O(1/\sqrt m)$ on typical sectors. Indeed $S/\binom{2m}{j+l}$ is at most the central split mass, $O(1/\sqrt m)$ by Stirling's formula for totals in the interior, and shifting the total by one costs a bounded factor. Thus the paired fraction tends to one. The reverse order bound is the [active rank comparison](Active.md) applied to the entire box, with no locality truncation needed. Equivalently the necessary and sufficient box radius has order $D^2/(\log(D+1)+\Delta D)$ as $D$ grows.

The rank can select exponentially many prearranged matrix entries here. A local controller would have to generate appropriate motion through a shared family of bounded-range terms. These constructions settle the count available to rank blocks and leave that physical implementation unresolved.

The [script](blocks.py) enumerates small marked words, checks a direct-sum Hamiltonian and a clock embedding, and computes the half-density table by integer binomial sums. The [table](blocks.txt) concerns finite boxes. The limit and the resource claims are written arguments. No empirical or formal verification is claimed.
