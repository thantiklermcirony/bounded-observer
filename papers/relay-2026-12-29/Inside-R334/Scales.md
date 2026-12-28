# Reading a difference without keeping every scale

[Guide](README.md) · [Arithmetic checks](scales.py) · [Saved results](scales.txt)

Let $c_i$ count commands of type $i$ in a word of length at most $T$. Start at equal radii. Command $i$ multiplies the other two radii by a fixed $q>1$. Write $a_i=q^{c_i}$. Removing the common scale leaves radii $1/a_i$, so the target law is

$$
p_i=\frac{2}{\pi}\arctan\frac{a_i}{\sqrt{a_1a_2+a_2a_3+a_3a_1}}.
$$

**Upper bound.** For fixed $q>1$ and fixed $0<\varepsilon<1$, a common pure launch, three fixed commuting unitaries and one fixed final three-outcome POVM suffice in dimension

$$
d\le T^{2(1-\varepsilon)+o(1)}
$$

for total variation error at most $\varepsilon$ on every word of length at most $T$. For $1/3\le\varepsilon\le2/3$ a second construction gives

$$
d\le T^{2-3\varepsilon+o(1)}.
$$

These bounds also apply to worst absolute error per outcome. They count internal Hilbert dimension. The device can be designed for the deadline. The construction gives no bound on the cost of synthesizing its controls or its readout. The overheads can be large for finite deadlines. Neither exponent is claimed optimal.

## Registers and update

A register for an isolated binary digit of a count would need to know about carries. Instead keep some phase measurements of the entire count at different resolutions. Each measurement updates by a fixed phase per command. The useful resolution for comparing two counts is set by their **difference**. A deliberately randomized calibration makes a missed resolution less costly.

Write $L=\lceil\log_2(T+1)\rceil$, $b=\lceil\sqrt L\rceil$, $B=2^b$, $N=\lceil L/b\rceil$. We consider sufficiently large deadlines. Choose an offset $s$ uniformly in $0,\ldots,b-1$. The units at scales $0,\ldots,N$ are

$$
u_0=1,\qquad u_j=2^{jb+s}\quad (1\le j\le N).
$$

Always keep scales zero and one. Among $2,\ldots,N$ choose a uniform subset of size $m$, independently of $s$. Let $\rho=m/(N-1)$. Also choose a common multiplier $\lambda$ independently from a finite list in $[1,2]$ constructed below. All choices are internal to the launch.

Put $H=N^3$, $C=8H$. At positive scales take $M=16B$, $R=CM$ and $\lambda_j=\lambda$. At scale zero use $M_0=16B^2$, $R_0=CM_0$ and $\lambda_0=1$. Write $R_j=R$ for positive $j$. For each kept scale have two registers for $z_1=c_1-c_3$ and $z_2=c_2-c_3$. Set $z_3=0$. A register for $z$ has state

```math
|\phi_j(z)\rangle=\frac1{\sqrt{R_j}}\sum_{\ell=0}^{R_j-1}
\exp\!\left(\frac{2\pi i\ell C\lambda_j z}{R_j u_j}\right)|\ell\rangle.
```

The Hilbert space is a direct sum over offset, subset and multiplier labels. Each summand is a tensor product of the indicated registers. Launch the equal superposition over summands, with all $z=0$. The three commands add the fixed increments $(1,0),(0,1)$ or $(-1,-1)$ by diagonal phases in each summand. The final measurement resolves the summand and Fourier labels, then assigns a fixed probability vector to each label tuple. Equivalently its three effects are diagonal in this final orthonormal basis with those probabilities as entries. There is one terminal POVM, with no intermediate measurement, changing control, external random seed or access to the counts at the end.

## Reading a scale

Measuring in the basis $R_j^{-1/2}\sum_\ell\exp(2\pi i\ell y/R_j)|\ell\rangle$ gives a label $y$ near $x=C\lambda_j z/u_j$ modulo $R_j$. Write $t$ for their circular distance. At $`0<t\le R_j/2`$ the geometric sum gives

$$
\Pr(y)\le\frac{1}{R_j^2\sin^2(\pi t/R_j)}\le\frac1{4t^2}.
$$

At most two labels have $`h\le t<h+1`$ for each integer $h\ge H$. Summation gives $\Pr(t\ge H)\le1/[2(H-1)]$. Integral $x$ is read exactly modulo $R_j$. Conditional on any summand the probability that any kept register misses tolerance is at most $(m+2)/(H-1)$.

Form all pair differences of the labels, taking label three to be zero. Reduce each to its signed representative modulo $R_j$, then divide by $C$. For the count difference $D=c_i-c_k$ the result is within $1/4$ of $\lambda_jD/u_j$ on the circle of circumference $R_j/C$ whenever measurements are good. Scale zero is exact modulo $M_0$.

For each unordered pair inspect retained scales from largest $j$ down. Use the first estimate of absolute value at least $1/2$. Report its sign, and at scale zero also its exact magnitude. A crossing at $j>0$ is labelled far. With no crossing report a tie. Reverse the reported sign for the reverse comparison.

## A present scale settles the comparison

For $D\ne0$ let $`j_*`$ be the largest index with $`u_{j_*}\le |D|`$. It exists and is less than $N$. If $`j_*\ge1`$ then $`|D|/u_{j_*}<B`$, and at all scales $`j\ge j_*`$ the true scaled value has magnitude less than $2B$. If $`j_*=0`$, then $`|D|<B^2`$ and scale zero accommodates this range. In either case all inspected scales down through $`j_*`$ are safe from wraparound. On good measurements, any crossing there has the correct sign and by $`j_*`$ a crossing is certain if retained. Every far report in this safe range implies $|D|\ge u_j/8\ge B/8$. For $D=0$ every good estimate is below threshold.

## A missing scale still has a chance

Fix a nonzero $D$ before the launch. A required scale can be missed only if $`j_*\ge2`$. Put $h=\lceil\sqrt b\rceil$. Apart from at most $h$ of the $b$ offsets, whenever $`j_*\ge2`$ we have $`|D|/u_{j_*}\ge 2^h`$. Indeed $`\lfloor\log_2 |D|\rfloor-j_* b-s`$ is the residue of $\lfloor\log_2 |D|\rfloor-s$ modulo $b$. On such a good offset, if the required scale is missing let $j'$ be the largest retained index below it. This is positive because scale one is always kept. Then $t=|D|/u_{j'}\ge B2^h$.

Every earlier crossing at a coarser scale is correct. If none occurs, the next inspected estimate is for $j'$. Its sign is guaranteed correct on good measurements when

$$
\lambda t\bmod M\ \in [1,M/2-1].
$$

This event also works for negative differences by reflection. The true difference is large enough for a far report. With continuous uniform $\lambda\in[1,2]$, the variable $\lambda t$ is uniform on an interval of length $t$. Complete periods, leaving a remainder shorter than $M$, give probability at least

```math
\frac12-\frac2M-\frac{M}{t}
\ \ge\ \frac12-\frac2M-16\,2^{-h}.
```

**Finite list.** Set $\eta=1/N$. For all possible positive $t=|D|/u_{j'}$ at once a uniform list of $K=O(N^2\log(TbN+2))$ multipliers achieves the continuous lower bounds up to an additional loss $\eta$. To see this, sample $K$ independent uniform multipliers. For a single event with indicator $X$, the log moment generating function of $\mathbb E X-X$ vanishes with its first derivative at zero. Its second derivative is a tilted Bernoulli variance, at most $1/4$. Therefore the function is at most $v^2/8$ at $v\ge0$. Exponentiating and applying Markov's inequality with $v=4\eta$ bounds a downwards frequency deviation by $\exp(-2K\eta^2)$. There are at most $TbN$ events. Choose $K$ so their union bound is strictly below one. This proves existence. Boundary coincidences have measure zero, so a finite rational list also exists by perturbation. The same list and the same multiplier draw suffice for both differences. Independence between their successes is unnecessary.

Thus for each fixed comparison the probability of failing the sufficient conditions, apart from measurement errors, is at most

```math
\beta = h/b+(1-\rho)\left(1/2+2/M+16\,2^{-h}+\eta\right).
```

This bound is uniform over words. The successful summands can differ from one word to another.

## From comparisons to probabilities

Select a site with no reported loss, breaking ties by fixed label. If none exists use any fixed output. Set its weight to one. Assign a tied site weight one, a site lower by an exact amount $D>0$ weight $q^{-D}$, and a site reported far below weight zero. Evaluate the target law on these weights, taking the limiting point mass if only one remains positive.

Fix a true maximum site in advance for the proof. Only its two comparisons need to succeed. Every smaller site then loses to that maximum. Any tied maximum has identical differences to the same rivals, so the same offset, subset and multiplier success conditions suffice for it as well. On good measurements every selectable site is therefore a true maximum and all its comparisons are valid. Errors between the two losers do not matter.

The output is the exact law after dropping at most two weights of relative size at most $q^{-B/8}$. Each dropped site had probability at most $(2/\pi)q^{-B/16}$ by keeping just its product with the maximum in the denominator and using $\arctan x\le x$. All retained probabilities increase weakly. Total variation is therefore at most the dropped mass. A union bound on the two comparisons and convexity of total variation give the finite certificate

$$
\mathrm{TV}\le 2\beta+\frac{m+2}{H-1}+\frac4\pi q^{-B/16},
\qquad d=bK\binom{N-1}{m}R_0^2 R^{2(m+1)}.
$$

Take $m=\lceil(N-1)(1-\varepsilon+b^{-1/4})\rceil$ for sufficiently large $T$. All error terms beyond $1-\rho$ are $o(b^{-1/4})$. Since $\log_2\binom{N-1}m\le N$, $\log_2 R=b+O(\log N)$ and $bN=L+o(L)$, the first exponent follows. For shorter deadlines an exact cyclic counter can be used.

## A cheaper construction for larger error

Choose one of the three unordered pairs uniformly in the launch and use just one register per retained scale for the signed difference in that pair. The desired pair law $s^{ik}$ sets the weight of the unchosen site to zero. In particular $s_i^{ik}\ge p_i$ and $s_k^{ik}\ge p_k$. The average $\bar s$ over the three pairs obeys $\bar s_i\ge(2/3)p_i$ for every site.

In every pair branch, the single comparison succeeds with probability at least $\gamma=1-\beta-(m+2)/[2(H-1)]$. On success the output is within $\delta=(2/\pi)q^{-B/16}$ of the pair law. For the analysis, split off exactly mass $\gamma$ of the successful outcomes in each branch, allowing fractional weights. Replacing the conditional output on that mass by the pair law changes total variation by at most $\delta$. The modified output contains the component $\gamma\bar s$, so its overlap with $p$ is at least $2\gamma/3$, where overlap means the sum of componentwise minima. Thus

$$
\mathrm{TV}\le 1-2\gamma/3+\delta,
\qquad d=3bK\binom{N-1}{m}R_0 R^{m+1}.
$$

The leading error is $(2-\rho)/3$. For fixed $1/3<\varepsilon<2/3$ take $m=\lceil(N-1)(2-3\varepsilon+b^{-1/4})\rceil$ for large $T$. At $\varepsilon=1/3$ use three summands, each with one exact difference counter modulo $2T+1$, in dimension $3(2T+1)$. The readout then gives $\bar s$ exactly. At error $2/3$ or greater a constant uniform law needs only one dimension with a POVM.

## Arithmetic checks

The [standard-library check](scales.py) verifies sufficient sign and wrap conditions on a small grid of count differences and multipliers. It separately bounds the dimension using rational inequalities for $q=2$ and deadlines $T=2^{N^2}-1$. For example, with $N=4096$ and error $1/10$ the two-register certificate gives $d\le T^{1.88358}$. Those enormous deadlines illustrate the overhead of this proof. The check does not instantiate the large unitaries or find the multiplier list. The construction is an existence argument.
