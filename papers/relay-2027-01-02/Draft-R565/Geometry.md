# A distance seen by two clocks and a test without labels

**R565 · Five-door model · Written proof for review**  
[Fourier proof](paper/Uniformity.pdf) · [Exact and numerical checks](geometry.py) · [Transcript](geometry.txt)

Two readers can agree on which phase records are close while disagreeing about how long it takes to tell them apart. The coherent walk of [R561](../Draft-R561/Walk.md) needs order $1/d$ trips for appreciable response. Independent uniform door choices need order $1/d^2$. The same $d^2$ prices transverse perturbations in the [R560 ring](../Draft-R560/Microscopic.md). An observer without access to individual records can still test a predicted power law by a single binary measurement repeated over fresh runs.

Work on the commuting locus of the two-site, five-door model. Each of the $q$ joint eigenlabels has a phase list $x$ modulo a common phase, so set $x_5=0$. Multiple labels may have the same list. No spatial distance is stipulated. The calculations need unmarked ports with uniform access, a fixed configuration across trials and the stated preparations. The population results explicitly separate a Haar limit from stronger finite-size hypotheses.

## 1. What a trip measures

For two records set $z_j=e^{i(x_j-y_j)}$, $p=\sum_j z_j$ and

```math
\lambda=|p/5|^2,\qquad d=\sqrt{1-\lambda},\qquad
K=25d^2=\sum_{i<j}|z_i-z_j|^2.
```

This is a metric on phase lists. It is the Euclidean chord distance of the ten accessible return characters $e^{i(x_i-x_j)}$ divided by five. Equivalently it is the trace distance of the two rays with entries $e^{ix_j}/\sqrt5$, by diagonalizing their projector difference on their span. Zero distance identifies lists differing by a common phase. Changing site bases, relabeling the doors or reversing orientation preserves it. At the opposite site closed transports are simultaneously conjugate by the fifth door after reversing the naming of ordered pairs. The two readers must agree on which labels correspond.

* Choose the outward and inward doors independently and uniformly. Their conjugation channel multiplies the coherence $|a\rangle\langle b|$ by $\lambda(x_a-x_b)$. Prepare $(|a\rangle+|b\rangle)/\sqrt2$ and read its orthogonal minus combination after $t$ independent trips. Its probability is $(1-\lambda^t)/2$. The first quarter-response is $\lceil\log 2/[-\log(1-d^2)]\rceil$ for $`0<d<1`$, asymptotic to $(\log 2)/d^2$.
* The paired coherent walk has eigenangle $2\arcsin d$ on this sector. Compare the symmetric port amplitude with the invariant branch as in R561. The minus probability is $\sin^2(t\arcsin d)$ by the compressed recurrence. For small positive $d$ the first quarter-response is $\lceil\pi/(6\arcsin d)\rceil$. The two readouts require different control resources.
* At a regular commuting configuration the leading ring cost for a transverse perturbation $u_\perp$ of this pair is exactly $`25d^2\|u_\perp\|^2`$ by R560. The integer 25 follows from port normalization.

These agreements have a boundary. If the observer chooses the strongest individual return, its chord response per unit word length is $\max_{i,j}|z_i-z_j|$. A product of $r$ returns cannot do better per trip by telescoping. The infinitesimal norm here is the range of the five angles, which fails the parallelogram law on the first two coordinate vectors. Uniform averaging has physical content.

## 2. The determinant shares the tangent but resolves more

Use the [R564 scalar polynomial](../Draft-R564/Sign.md) $F=C-aX+bY$ at integration parameter $c=\cos t$, with $b=25/4$. For each unordered pair of disjoint edges of the complete five-door set, multiply their squared chords. Set

```math
H=\tfrac12\sum_{\{ij,kl\}\ {\rm disjoint}}|z_i-z_j|^2|z_k-z_l|^2.
```

Expansion gives $H=30-3X+Y$. The 15 terms each contribute four before division by two. Each edge has three disjoint partners and each four-index character occurs twice. Hence

$$
F=F_0+(a-3b)K+bH,\quad F_0=C-20a+30b,\quad
0\le H\le\min(K^2/4,3K).
$$

The first upper bound follows by including all edge pairs, and the second from $Y\le30$. Since $F_0\ge361/16$ and $a-3b\ge105/8$, no Fourier hypothesis is needed for strict positivity of $g(x-y)-g(0)$ at distinct records. Writing angle brackets for the normalized integration,

$$
2\left\langle\log(1+(a-3b)K/F_0)\right\rangle
\le g(x-y)-g(0)\le 2\left\langle\log(1+aK/F_0)\right\rangle.
$$

The leading term is $50\langle(a-3b)/F_0\rangle d^2+O(d^4)$. Theorem 1 of [the Fourier paper](paper/Uniformity.pdf) gives strict negativity at all nonconstant frequencies. Thus $\sqrt{g(x-y)-g(0)}$ itself is a metric by embedding into characters weighted by $\sqrt{-\widehat g(n)/2}$. The bounds give global comparability to $d$.

For $z=(-1,1,1,1,1)$ and $z=(i,-i,1,1,1)$ one obtains the same $K=16$ but respectively $H=0,12$. All the two-clock probabilities above agree at every time while the determinant distinguishes these pairs strictly. A second observable is needed. Uniformly sample disjoint edges and multiply two squared chord readings on the same pair. The mean times $15/2$ gives $H$.

## 3. A four-dimensional return law without selecting any pair

Prepare a normalized maximally entangled pair, send one half through $t$ independent uniform round trips and project onto the initial pair. This single yes/no reading requires a protected reference but no joint eigenbasis calibration. Its probability $B_t$ equals the average squared normalized trace of the resulting word. With $\mu=q^{-1}\sum_a\delta_{x_a}$ and $p_t(n)$ the probability of net tally $n$ after $t$ steps,

$$
B_t=\frac1{q^2}\sum_{a,b}\lambda(x_a-x_b)^t
=\sum_{n\in\mathbb Z^4}p_t(n)|\widehat\mu(n)|^2,\qquad
p_t(0)=25^{-t}\sum_{k_1+\cdots+k_5=t}\binom{t}{k_1,\ldots,k_5}^2.
$$

Indeed one tally increment is $e_i-e_j$, with $e_5=0$, so its characteristic function is $\lambda$. Zero tally means matching door counts. At finite $q$, $B_t$ decreases to the sum of squared multiplicity fractions of distinct phase lists, at least $1/q$. Any excess over $p_t(0)$ is a nonnegative weighted sum of squared word overlaps.

If the empirical lists tend weakly to Haar, then at fixed $t$ the probability tends to $p_t(0)$. As $t$ subsequently grows,

```math
p_t(0)\sim \frac{5^{5/2}}{16\pi^2}\,t^{-2}.
```

To see this, integrate $\lambda^t$ against normalized Haar. Only coincidence has $\lambda=1$. In four independent angles $\theta$,

$$
1-\lambda=\theta^T G\theta+O(|\theta|^4),\qquad
G=(5I-\mathbf1\mathbf1^T)/25,\qquad \det G=5^{-5}.
$$

Rescale by $\sqrt t$ near zero and dominate by a Gaussian. Outside a fixed neighborhood the integrand decays exponentially. The exponent is half the number of independent input phases. It concerns tally return, with no derivation of spacetime dimension or of propagation between the labels.

For independent launches the sample mean has variance at most $B_t/N$ after $N$ trials. Since $B_t\ge\max(p_t(0),1/q)$, Chebyshev gives relative error at most $\epsilon$ except with probability $\delta$ using $\lceil\min(q,1/p_t(0))/(\delta\epsilon^2)\rceil$ trials.

If each actual door is within operator norm $\xi$ of a common commuting model in chosen site frames, telescoping each word gives a norm error at most $2t\xi$. The triangle inequality for root-mean-square Bell amplitudes gives $|\sqrt{B_t^{\rm actual}}-\sqrt{B_t}|\le 2t\xi$. Thus $\xi=o(1/q)$ suffices for vanishing relative error out to times of order $\sqrt q$. The fixed-size consistency limit by itself supplies no simultaneous rate in $q$.

## 4. Finite word tests certify both coverage and return time

Take the Gram matrix of the [R560 word vectors](../Draft-R560/Finite.md) indexed by the box $[-m,m]^4$ for $m\ge1$. These use at most $4m$ trips per word. Let $\delta_m$ be the operator norm of its difference from identity, $D=(2m+1)^4$ and

```math
\eta_m=\sum_{0<\|n\|_\infty\le2m}|\widehat\mu(n)|^2,\qquad
\delta_m\le\sqrt{D\eta_m}.
```

The inequality counts entries in the squared Frobenius norm by their difference. The $\eta_m$ test only needs Bell probabilities of individual words, each using at most $8m$ trips. Choose a nonzero frequency uniformly from the $J=(4m+1)^4-1$ possibilities on each trial. The return probability is $\eta_m/J$. Under the null $\delta_m\ge b>0$, zero returns in $N$ independent trials has probability at most $\exp(-Nb^2/(DJ))$. This conservative finite test assumes selective routing and a fixed commuting configuration. The condition $\delta_m<1$ forces $D\le q$. It also implies the following quantitative claims.

**Holes and multiplicities.** For the covering radius $h=\max_x\min_a d(x,x_a)$,

$$
\frac{2}{5q^{1/4}}\le h\le
\sqrt{\frac85\frac{1+\delta_m}{1-\delta_m}
\left(1-\cos\frac{\pi}{m+1}\right)}.
$$

For the lower bound, each angular coordinate in $[-\pi,\pi]$ has absolute value at most $5\pi d/2$ by its fifth-door chord. Cover normalized Haar volume. For the upper bound, the Gram condition compares the squared empirical and Haar norms of any polynomial supported in the box within factors $1\pm\delta_m$. Center at any target $x$. In each of four coordinates take frequencies $k=0,\ldots,m-1$ with coefficients proportional to $\sin(\pi(k+1)/(m+1))$, normalized in squared sum. Let $P$ be their product evaluated at $\theta=y-x$. Multiplication by $e^{i\theta_j}-1$ stays in the box. Its squared Haar norm on $P$ is $2(1-\cos(\pi/(m+1)))$ by the sine addition formula with zero boundary values. Since $d^2\le\sum_{j=1}^4|e^{i\theta_j}-1|^2/5$, the empirical average of $d^2$ weighted by $|P|^2$ gives the stated bound. Finally a label repeated $s$ times contributes a rank-one term of norm $sD/q$ to the Gram matrix, hence $s\le q(1+\delta_m)/D$.

**Return window.** Uniformly for $1\le t\le m^2$ and $\delta_m<1$,

$$
1\le B_t/p_t(0)\le 1+\eta_m+C\exp(-c m^2/t)
$$

for absolute positive constants $c,C$. Split the tally into two independent halves. Each half of length $r$ has maximal atom at zero by integrating the nonnegative function $\lambda^r$. This atom is at most a constant times $(1+r)^{-2}$ by section 3. A coordinate increment has moment generating function at most $\cosh u\le e^{u^2/2}$ by symmetry and boundedness. Exponential Markov and union over coordinates give a tail at radius $s$ of at most $8e^{-s^2/(2r)}$. To sum to $n$, one half must have radius at least $`\|n\|_\infty/2`$. Bound the other by its maximal atom. Thus $`p_t(n)\le C' p_t(0)e^{-c'\|n\|_\infty^2/t}`$, enlarging constants for $t=1$.

Tile frequency space by translates of the box of side $2m+1$. In each box the sum of squared character averages is at most $1+\delta_m$ by applying the word synthesis matrix's adjoint to the normalized vector for the box center. The central box contributes at most $p_t(0)(1+\eta_m)$. Boxes at integer tile radius $j\ge1$ number $O(j^3)$ and have frequencies of radius at least $jm$. Summing their Gaussian bounds proves the claim.

Consequently, if $m$ is proportional to $q^{1/4}$, $\eta_m\to0$ and $\delta_m$ stays bounded below one, then the holes have optimal order $q^{-1/4}$. The Haar return asymptotic holds whenever $t\to\infty$ and $t=o(\sqrt q)$. At and beyond order $\sqrt q$, $B_t$ is of order $1/q$ by monotonicity, the window bound and the diagonal contribution. This is a crossover bound, without a universal crossover curve.

## 5. What the energy can certify

By Theorem 1, $w_n=-\widehat g(n)>0$ at every nonzero frequency. For a maximizing $q$-point list in [R564](../Draft-R564/Places.md) put $l=\lfloor q^{1/4}\rfloor$. Then

```math
\eta_m\ \le\
\frac{\sum_{\|n\|_\infty\ge l}w_n}
{\min_{0<\|n\|_\infty\le2m}w_n}.
```

Indeed the energy deficit from Haar is $\sum_{n\ne0}w_n|\widehat\mu(n)|^2$. Compare with the $q$ points $2\pi j(1,l,l^2,l^3)/q$, $`0\le j<q`$. For $`0<\|n\|_\infty<l`$ the integer dot product with $(1,l,l^2,l^3)$ is nonzero by reduction successively modulo $l$ and at most $l^4-1$ in magnitude. These coefficients vanish on the comparison list. For a near-maximizer add its energy shortfall to the numerator.

Write $n_5=-\sum_{i=1}^4 n_i$ and $d_{\rm root}(n)=\tfrac12\sum_{i=1}^5|n_i|$. This length lies between $`\|n\|_\infty`$ and $`4\|n\|_\infty`$ on the first four entries. Theorem 1 gives the missing lower bound $w_n\ge2000^{-J}/J$ with $J=\max(7,d_{\rm root}(n))$ and a tail bound $80(19/20)^l/l$ for root lengths at least $l\ge13$. Choose $m=\lfloor l/2048\rfloor$ and $`J_*=\max(7,8m)`$. Then

```math
\eta_m\le \frac{80J_*}{l}\,2000^{J_*}(19/20)^l .
```

The right side decays exponentially since $2000\cdot19^{256}<20^{256}$. Multiplication by the polynomial factor $D$ still gives convergence to zero. For sufficiently large $q$ this proves the hypotheses of section 4, and hence both the covering and return laws for **every** exact maximizing list. The bound is asymptotic and the constants are conservative. The box has no nonzero frequency at all until $q\ge2048^4$ with this choice of $m$.

In [R564](../Draft-R564/Places.md) this applies when $1/8\le\alpha<1/4$, taking the large-penalty limit at fixed $q$ first, then increasing $q$. The normalized energy of the limiting list differs from the ordered off-diagonal sum divided by $q^2$ by the constant $g(0)/q$. Choosing the same door for each outward and inward leg always yields the identity on the ideal model and $B_t=1$. Thus the access protocol matters.

**Failure test.** Take $q=2l^4$ and the uniform $l$-grid twice. All character tests with nonzero frequency of radius below $l$ vanish, and the energy deficit is exponentially small under the sign premise. Translate just the second copy by $\pi/l$ in one coordinate. Every such test still agrees. The first list has eventual return $2/q$, the second $1/q$. An arbitrarily tiny non-grid translation also gives $1/q$ but can delay that difference without bound. Near-optimal energy and even exact short-word orthogonality need not certify individual separation or its time scale. These are comparison configurations, not claims about exact maximizers.
