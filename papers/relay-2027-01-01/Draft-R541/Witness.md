# How much can the choice of a list hide?

An observer inspects eight or nine of thirteen batches. The list may share its preparation history with the evidence, even through entanglement. One additional binary test on the list register gives a sharp bound on how far that dependence can lower the expected audit score.

[Exact checks](witness.py) · [Transcript](witness.txt)

## Two settings on the same preparation

Use the zero-false-answer reader from Bounded Observer R540, *How many reports have to agree?* A hit gives the true sign. Write $X$ for the set of hits if all thirteen fixed local tests were performed, $t=|X|$ and $q=\Pr(X=\varnothing)$. With a fair guess on complete erasure the full rule succeeds with probability $1-q/2$. We allow the hit rates to drift.

The register has one orthonormal vector $|S\rangle$ for each of the $M=\binom{13}k$ lists of size $k$. Work with an arbitrary finite joint state before either setting. Assume local tests on distinct batches, a separate register, and no feedback from the choice into the evidence. We need the following two expectations.

* **Audit.** Read $S$ in its list basis and score $g_j$ for $j=|S\cap X|$. Only the selected batches need to be read. Let $s$ be an upper bound on this expected score.
* **Verification.** Test the register against $|u\rangle=M^{-1/2}\sum_S|S\rangle$. Let $\delta$ be the rejection probability for this one binary test. A calibrated inverse preparation of $u$ followed by a test for its starting state implements it.

These settings generally interfere. A single acceptance gives no estimate of $\delta$. Population estimates require comparable preparations and a justified assignment of settings. Applying the projective test first and retaining only passes would instead prepare a product with $u$ on the passed branch, possibly changing the distribution of $X$. At $\delta=0$ the original register is already pure and independent of every extension.

Use the unrestricted scores from R540, *When does the inspection survive error?*, §2. Entries start at $j=0$. Here $p=a/b$ is a proportion of lists, distinct from the reference hit rate $27/128$.

| $k$ | $g$ | $a$ | $b$ | $p$ | $`t_*`$ |
|---:|---|---:|---:|---:|---:|
| 8 | $(161,70,135,70,161,0,315,0,273)/315$ | $1/3$ | $13/15$ | $5/13$ | 12 |
| 9 | $(210,0,105,30,105,12,138,0,112,210)/210$ | $4/13$ | $1$ | $4/13$ | 1 |

## The exact boundary

Choose any $0\le q_0<1$. If $q\ge q_0$, put

$$
h=\frac{s-q_0 g_0}{1-q_0}.
$$

Negative $h$ is impossible. Otherwise set $x=\min(p,h/b)$. The **least possible rejection** is

$$
\Delta(q_0,s)=(1-q_0)
\left(\sqrt{p(1-x)}-\sqrt{(1-p)x}\right)^2 .
$$

In particular, a cap $h\ge a$ requires no rejection at all. When $q=1$ the score is always $g_0$. For any fixed $q<1$ the same formula with $q_0=q$ gives the exact minimum.

For $q_0=1/20$, take $s$ equal to the reference expectation of $g$ under $\mathrm{Bin}(k,27/128)$. Here are the rounded boundaries. The last column concerns the alternative test below.

| $k$ | Score cap | Uniform rejection | Mean pair rejection |
|---:|---:|---:|---:|
| 8 | 0.3418223932 | $2.36695819\times 10^{-7}$ | $1.97246516\times 10^{-8}$ |
| 9 | 0.3400148387 | $6.50884738\times 10^{-6}$ | $5.42403948\times 10^{-7}$ |

Rejection **strictly below** the corresponding exact boundary guarantees success above $`97.5\%`$. Use the formula or the strict rational intervals in the transcript near equality. The examples attain the reference score. They need not reproduce the whole binomial law or the original single-batch states.

## Why arbitrary extensions are covered

For analysis apply all local hit tests and keep the subnormalized register states $\tau_X$ for each pattern. Their traces sum to one. Forgetting the pattern leaves the original register marginal. The expected score is $\sum_X\mathrm{tr}(\tau_X G_X)$ where $G_X$ is diagonal with entries $g_{|S\cap X|}$. This follows because summing over unread outcomes inserts identity effects. Neither a classical preparation nor simultaneous observation of the two register settings is needed.

For fixed $X$, let $m,v$ be the first and second moments of $g$ under a hypothetical uniform list. Its count probabilities are

$$
H_{jt}=\frac{\binom tj\binom{13-t}{k-j}}{\binom{13}k}.
$$

For each row $t=0,\ldots,13$ the [finite calculation](witness.txt) gives $m\ge a$ and $m^2\ge p v$. For $z\ge0$, Cauchy–Schwarz applied to $\sqrt{g/(1+zg)}$ and $\sqrt{g(1+zg)}$ gives

$$
\mathbb E\frac{g}{1+zg}
\ \ge\ \frac{m^2}{m+zv}
\ \ge\ \frac{a}{1+zb}.
$$

Hence $\langle u|(I+zG_X)^{-1}|u\rangle\le 1-p+p/(1+zb)$. A second Cauchy–Schwarz inequality, inserting the inverse square root and square root of $I+zG_X$ into $\langle u|w\rangle$ for any vector $w$, yields

$$
|u\rangle\langle u|\ \le\
\left(1-p+\frac p{1+zb}\right)(I+zG_X).
$$

Separate mass $q_0$ from the empty block, allowing it acceptance at most $q_0$. On the normalized remainder, including any excess empties, the score is at most $h$. Its acceptance is at most $(1+zh)(1-p+p/(1+zb))$. For $`0<h<a`$, write $y=1+zb$. This bound is

$$
(1-x+xy)(1-p+p/y).
$$

At $y=\sqrt{p(1-x)/((1-p)x)}$ it equals $(\sqrt{px}+\sqrt{(1-p)(1-x)})^2$. Use $y\to\infty$ for $h=0$ and $y=1$ for $h\ge a$. Subtracting from one and weighting the remainder proves the claim.

## One exceptional position attains the bound

With probability $q_0$ use the empty pattern and $u$. Otherwise choose one exceptional position uniformly. For eight, every position except that one hits. For nine, only that one hits. A list omitting the exceptional position scores $b$ in both cases, with count eight or zero respectively. A list containing it scores zero, with count seven or one. The two classes have uniform proportions $p$ and $1-p$.

Let $u_H,u_L$ be normalized uniform vectors on these high and low classes. Prepare the register as $`\sqrt{x}\,u_H+\sqrt{1-x}\,u_L`$. The nonempty score is $bx\le h$ and its acceptance is exactly the squared overlap above. Averaging over the exceptional position gives a uniform list histogram by permutation symmetry. R540's products of normalized hit and erasure restrictions realize each pattern with no wrong decisive answer. The extremizer needs only classical correlation between the pattern and the choice of register state.

## A test using pairs of positions

Write $U_{ij}$ for the swap of two positions in a list. The mean probability of an antisymmetric result over the 78 pairs is the expectation $d$ of the single effect

```math
\frac{L}{156},\qquad L=\sum_{i<j}(I-U_{ij}).
```

One implementation uses a protected uniform pair choice independent of the register. Another coherently controls the test from a fresh uniform superposition of pairs, reading only the result bit. Both require calibrated operations. A fixed known pair by itself leaves many nonuniform states invariant.

Here is a direct gap proof for this Johnson graph Laplacian. For each $r$-subset $A$, put $`f_A(S)=\mathbf1_{\{A\subseteq S\}}`$. Their spans $V_r$ are nested, since summing over one-element extensions of an $(r-1)$-set counts it $k-r+1$ times on a containing list. The constants form $V_0$ and $V_k$ is the full space. Counting swaps when a list misses zero, one, or at least two elements of $A$ gives

```math
Lf_A=r(14-r)f_A-(k-r+1)\sum_{i\in A} f_{A\setminus\{i\}} .
```

Indeed the values in those cases are $r(13-k)$, $-(k-r+1)$ and zero. Self-adjointness now gives eigenvalue $r(14-r)$ on $V_r\cap V_{r-1}^{\perp}$ for $1\le r\le k$. The smallest positive value is 13. Consequently

$$
d\ge\delta/12\ge\Delta(q_0,s)/12.
$$

The two-class vectors above lie in $V_1$ since they depend on one position. Both inequalities are equalities for that construction.

Finally, every register diagonal in the list basis has $\delta=1-1/M$ and $d=k(13-k)/156$. Each mask is changed by exactly $k(13-k)$ swaps. Even a perfectly independent classical sampler gives these large values. The tests certify a sufficient physical way to supply a list. A uniform histogram alone leaves the correlation with evidence unresolved.
