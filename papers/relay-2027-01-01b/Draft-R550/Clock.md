# Can the observer build a quarter turn?

**Daniel John Murray · Bounded Observer R550 · 1 January 2027 · Written mathematics for review**

[Exact checks](clock.py) · [Transcript](clock.txt)

R549 asks whether a laboratory could add a perfect reference without changing its old scores. The observer here can only repeat, reverse and combine operations already available. This produces three possibilities. A finite word can be perfect, finite words can approach perfection without reaching it, or a positive error can remain at every word length.

For example, take two commuting operations on two levels,
$$
U=\mathrm{diag}(i,-i),\qquad V=\mathrm{diag}(1,i).
$$
The joined word $U^2$ is $-I$, yet $U$ has zero trace and fails the reference test. Neither operation alone can make a reference. Together they give $UV^2=iI$ in **three uses**, and no shorter word works. The same calculation below gives a sharp cost bound for any number of controls with a common period.

## 1. What the observer has

Work with a single trace model of size $d\ge2$ and $m\ge1$ commuting unitaries $U_1,\ldots,U_m$. A controlled use of a generator or its inverse costs one. A word with net powers $n\in\mathbb Z^m$ has shortest cost for those powers $`\|n\|_1=\sum_\ell |n_\ell|`$. We keep the phases of the actual operations. Multiplication by a scalar phase is allowed only if the controls produce it.

Write $U(n)=\prod_\ell U_\ell^{n_\ell}$ and $`z(n)=d^{-1}\mathrm{Tr}\,U(n)`$. A bag of words scores $`r=\mathrm{Re}\,\prod z(n)`$, with repetitions. The R549 reference defect is

```math
E(n)=1+r(\{n,n\})=1+\mathrm{Re}(z(n)^2).
```

This is a pair of separate loops. It lies between zero and two. It vanishes exactly at $U(n)=\pm iI$, since only $\pm i$ in the unit disk have square with real part $-1$, and equality of the trace modulus with $d$ requires all eigenvalues to coincide.

**If the joint records still mix distinct models**, first apply the R549 separation result under its hypotheses, including common real singletons on joined words. Two distinct positive-weight real tables of weights $p,q$ have defects whose sum is at least $4(d-1)/d^2$ for every candidate. The averaged defect is then at least $\min(p,q)4(d-1)/d^2$. Arbitrarily good synthesis already excludes such a pair. The rest of the paper studies the remaining control problem for one table.

## 2. Recovering the phases from real scores

Simultaneous diagonalization gives $s$ distinct rows of phases in turns, an $s$ by $m$ matrix $A$ with entries modulo one. Row $j$ occurs on a fraction $p_j>0$ of the levels. Thus

```math
z(n)=\sum_{j=1}^s p_j\exp(2\pi i(An)_j).
```

It matters which phases appear **together on the same level**. Separate eigenvalue lists for each control may lose that pairing.

If the rows are not given, exact scores of short words determine them up to reordering and one simultaneous sign change. Take all $H=\binom{m+d}{d}-1$ nonempty words with nonnegative powers and length at most $d$, one per exponent vector. Read their singleton scores $`a_n=\mathrm{Re}\,z(n)`$. Writing $`b_n=\mathrm{Im}\,z(n)`$ gives

```math
b_n b_u=a_n a_u-r(\{n,u\}).
```

Read diagonal pairs until a nonzero $b_u^2$ appears, choose its positive square root and read pairs with this $u$ for every later word. Earlier imaginary parts were zero. If no such word appears all these traces are already real. At most $H$ pair scores suffice in addition to the singletons.

For indeterminates $t_\ell$ form $B(t)=\sum_\ell t_\ell U_\ell$. The recovered traces give $`\mathrm{Tr}\,B(t)^k`$ by multinomial expansion for $1\le k\le d$. Newton's identities determine the characteristic polynomial. Its monic linear factors in $X$ are
$$
X-\sum_\ell t_\ell\exp(2\pi i A_{j\ell})
$$
with the level multiplicities. Unique factorization recovers the rows. Choosing the opposite imaginary convention conjugates all factors, which leaves the reference question unchanged.

For the opening example the exact readings are

| Word $n$ | Singleton | Second word $u$ | Pair score | Recovered $z(n)$ |
|---|---:|---|---:|---:|
| $U$ | $0$ | $U$ | $0$ | $0$ |
| $V$ | $1/2$ | $V$ | $0$ | $(1+i)/2$ |
| $U^2$ | $-1$ | $V$ | $-1/2$ | $-1$ |
| $UV$ | $1/2$ | $V$ | $0$ | $(1+i)/2$ |
| $V^2$ | $0$ | $V$ | $0$ | $0$ |

Here $V$ supplies the first nonzero imaginary part. The characteristic polynomial of $tU+wV$ factors as $(X-it-w)(X+it-iw)$. Thus the joint eigenvalue pairs are $(i,1)$ and $(-i,i)$ in this convention. The requested $UV^2$ has length three, beyond every word read in the table. Its predicted pair score is $-1$. Checking that prediction directly would test the implementation.

**Length $d$ can be essential.** Give a single unitary the $d$ distinct eigenvalues $\exp(2\pi i(j+\alpha)/d)$ for $`0\le j<d`$. Every nonzero power of absolute value less than $d$ has trace zero. Even arbitrarily large bags of those short words, allowing identities, cannot distinguish different $\alpha$. A scalar power must be a multiple of $d$, at which the trace reduces to the clock with angle $\alpha$ per block of $d$ uses. At $\alpha=0$ it is blocked, at $1/4$ it is exact, and at irrational $\alpha$ it approaches the target without attaining it, by section 4.

## 3. Exact synthesis and a sharp finite cost

Let $\beta=(1/4,\ldots,1/4)^T$. Exact synthesis means
$$
An=\beta\pmod1\quad\text{for some }n\in\mathbb Z^m.
\tag{1}
$$
The other sign is equivalent by negating the word. For exact phase data supplied as $A=A_0+\sum_{a=1}^r\theta_a A_a$ with rational matrices and $1,\theta_1,\ldots,\theta_r$ rationally independent, this is precisely
$$
A_a n=0\quad(1\le a\le r),\qquad A_0 n-\beta\in\mathbb Z^s.
$$
Only integer linear equations remain after introducing the integer offsets and clearing denominators. This reduction assumes a certified description of the phases. A printed decimal does not certify rational independence.

Suppose $QA$ has integer entries. Then $4\mid Q$ is necessary, and reducing every exponent modulo $Q$ gives a finite search for the minimum cost. If the target is possible the shortest word costs at most
$$
\boxed{\ (2m-1)Q/4\ }.
\tag{2}
$$
The bound is attained for every $m$ and every $Q$ divisible by four, allowing dimension at least $\max(2,m)$.

To prove it, take any solution modulo $Q$. At least one coordinate of this exponent vector has additive order divisible by four in $\mathbb Z/Q\mathbb Z$, since its image has order four and the vector order is the least common multiple of its coordinate orders. Multiply the whole vector by a uniformly chosen odd residue modulo $Q$. Every resulting word reaches one of the two signs. For the selected coordinate of order $h$, adding $h/2$ to the multiplier preserves odd parity and shifts that coordinate by $Q/2$. The two shortest absolute residues sum to $Q/2$. Thus the mean cost of this coordinate is $Q/4$, and each other coordinate costs at most $Q/2$. Some word meets the average bound.

For equality take rows giving phases $n_1/Q$ and $(n_j-n_1)/Q$ for $2\le j\le m$, repeating a row if necessary. The first coordinate must be $\pm Q/4$ and every later one must be $Q/2$ modulo $Q$. This gives (2). The opening example is the case $m=2,Q=4$.

**A finite upper bound with irrational entries.** If the integer solutions of $A_a n=0$ for all $a>0$ have a given integer basis $v_1,\ldots,v_b$, restrict to those words. Their remaining phases $A_0v_i$ are rational. If $b=0$ the target is impossible. Otherwise choose a common denominator $Q$ for these phases. The same averaging proof with costs $`c_i=\|v_i\|_1`$ gives a bound of $(Q/2)\sum_i c_i-(Q/4)\min_i c_i$ whenever a solution exists. Cancellation when concatenating the basis words can only help.

## 4. The closure test and a lower bound for short words

For a real number $x$ write $`\|x\|_{\mathbb T}`$ for distance to the nearest integer. An integer vector $k\in\mathbb Z^s$ records the phase combination $k^TAn$. It is invariant modulo one for every word precisely when $A^Tk$ has integer entries.

**Closure criterion.** The infimum of $E(n)$ is zero if and only if
$$
\boxed{\quad A^Tk\in\mathbb Z^m\ \Longrightarrow\ \sum_j k_j\equiv0\pmod4
\quad(k\in\mathbb Z^s).\quad}
\tag{3}
$$
This is the character form of Kronecker approximation for this target. The following proof also gives finite lower and upper certificates.

For every nonzero $k$ put

```math
\delta_k=\left\|\tfrac14\sum_j k_j\right\|_{\mathbb T},
\qquad
\rho_k=\max_\ell\|(A^Tk)_\ell\|_{\mathbb T}.
```

Every word of cost at most $C$ satisfies

```math
\boxed{\quad
E(n)\ \ge\
\frac{8(\delta_k-C\rho_k)_+^2}{\sum_j k_j^2/p_j},
\qquad (x)_+=\max(x,0).
\quad}
\tag{4}
```

Thus a single invariant violating (3) rules out arbitrary accuracy. An almost invariant combination can rule out short words even if longer ones eventually succeed.

To prove this, write $z=a+ib$ and choose the nearer of $i,-i$ by the sign of $b$. Let $u_j$ be the signed residual in turns from that common target, reduced to $[-1/2,1/2]$. The weighted squared chord error is

```math
D=\sum_j p_j\,4\sin^2(\pi u_j)=2(1-|b|).
```

Since $a^2+b^2\le1$, we have $D/2\le E=1+a^2-b^2\le2D$. Therefore
$$
8\sum_j p_j u_j^2\le E\le8\pi^2\sum_j p_j u_j^2 .
$$
The upper bound also holds using either prescribed sign since the nearer sign minimizes $D$. The triangle inequality on the circle gives $\delta_k\le C\rho_k+|\sum k_j u_j|$. Weighted Cauchy–Schwarz proves (4).

For example, with two equal levels whose generator phases add to within $1/10{,}000$ of a whole turn, $k=(1,1)$ gives $E\ge 8/25$ through $1{,}000$ uses. If the sum is exactly a whole turn, the trace is real and directly gives the stronger $E\ge1$. Formula (4) is a general certificate and can have slack.

## 5. A finite upper certificate for a chosen accuracy

Fix $0<\eta<1/2$ turns. Choose $N\ge2$ so that
$$
\cos^{2N}(\pi\eta)\le c_N/2,\qquad
c_N=\left(\binom{2N}{N}/4^N\right)^s.
$$
Such an $N$ exists since $c_N\ge(2N+1)^{-s}$. Among the finitely many integer vectors with $\max_j|k_j|\le N$ and $\sum k_j\equiv2\pmod4$, take $\gamma=\min\rho_k$. If $\gamma>0$, take any integer
$$
L>1/(\gamma\sqrt{2c_N}).
$$
Then a word of cost at most $m(L-1)$ comes within $\eta$ of $+i$ in **every** row and has $E\le8\pi^2\eta^2$. Under (3) all these finite minima are positive, proving sufficiency. Conversely an invariant with odd sum also gives one with sum two modulo four by doubling. Thus checking the latter residue class over all sizes suffices.

Here is the averaging argument. Set $F(x)=\prod_j\cos^{2N}(\pi x_j)$. Its Fourier coefficients are nonnegative by the binomial expansion, sum to one and vanish outside the indicated box. Its constant coefficient is $c_N$. Let each $n_\ell$ independently be the difference of two independent uniform integers in $0,\ldots,L-1$. At frequency $k$ the expected exponential of $k^TAn$ is

```math
\prod_{\ell=1}^m
\left|\frac1L\sum_{t=0}^{L-1}e^{2\pi i t(A^Tk)_\ell}\right|^2.
```

It is nonnegative and, if $\rho_k>0$, at most $1/(4L^2\rho_k^2)$ by the geometric sum and $`|\sin\pi x|\ge2\|x\|_{\mathbb T}`$. In the average of $F(An-\beta)$, taking real parts multiplies this factor by $\cos(\pi\sum k_j/2)$. Only sums equal to two modulo four contribute negatively. The average is therefore at least $c_N-1/(4L^2\gamma^2)>c_N/2$. If any row misses by at least $\eta$, the product is at most $c_N/2$. Some word in the averaging box must succeed.

For the opening example with $\eta=1/10$ the [calculation](clock.py) verifies $N=64$, $\gamma=1/4$ and $L=41$. The resulting cost bound is 80 uses, versus the true minimum of three for an exact reference. The finite bound demonstrates existence and is often conservative.

## 6. Why there is no uniform stopping length

Even one control can take arbitrarily long. For $M\ge1$ take the scalar operation with phase $1/2+1/(4M)$ turns on all $d$ levels. The first exact word costs $M$. More precisely,
$$
E(n)=2\cos^2(\pi n/(2M)),\qquad
\min_{E(n)\le\epsilon}|n|
=\left\lceil\frac{2M}{\pi}\arccos\sqrt{\epsilon/2}\right\rceil
\quad(0\le\epsilon<2).
$$
This follows from monotonicity up to the first minimum. For fixed $d$ and even a fixed nontrivial tolerance, failure of a search up to any prescribed length need not mean that synthesis is impossible.

**A precision limitation.** Compare three scalar controls with phases
$$
1/2,\qquad 1/2+1/(4M),\qquad 1/2+\sqrt2/(4M).
$$
The first has defect two for all words, the second reaches zero, and the third has infimum zero without an exact word by (1) and (3). Yet all their finitely bounded records approach one another. If matched phase rows with unchanged weights differ by at most $\xi$ turns per entry, a word of cost $C$ changes its normalized trace by at most $2\pi C\xi$. Telescoping gives a score error of at most $2\pi\xi$ times the total cost of the words in a bag. No fixed finite precision on a bounded set of such readings separates the three cases uniformly.

There are useful finite statements with error bars. A proposed word's pair defect changes by at most $4\pi C\xi$. In (4) use the measured $\rho_k$ plus $\xi\sum_j|k_j|$ as an upper bound. In section 5 subtract that same allowance from each measured $\rho_k$ before taking the minimum. A strictly positive lower bound still certifies a word. These statements assume matched phase intervals. Inferring such intervals from noisy real records is a separate inverse problem.

Reversal is a resource in the cost model. For example scalar phases $\theta$ and $\theta+1/4$ with irrational $\theta$ give an exact reference by reversing the first and using the second. No nonempty word with only forward uses can do so, since its phase contains a positive integer multiple of $\theta$. All claims about the cost of a word count single-generator calls on one target. The R549 pair experiment uses the word separately on two targets.

## Context and scope

The short-word reconstruction uses classical multisymmetric power sums. See [Vaccarino, Theorem 1](https://arxiv.org/pdf/math/0405490#page=3). [Chan and Zhan, Theorems 5.1–5.2](https://arxiv.org/pdf/2105.03762#page=12) give the one-parameter Kronecker test and apply phase relations to discrete-time state transfer. Here the phase itself is the observable target, so one cannot discard a common scalar. [Klopsch and Lev, Theorem 2.1](https://arxiv.org/pdf/0911.2908#page=3) treat the diameter of finite abelian groups with inverse steps. Formula (2) treats a specified order-four target and counts the given controls.

The argument assumes coherent implementation of the word with its phase preserved and access to the stated score experiment. It does not infer that access from an ordinary uncontrolled unitary channel. All examples are synthetic. This is written mathematics for review, with no priority claim.
