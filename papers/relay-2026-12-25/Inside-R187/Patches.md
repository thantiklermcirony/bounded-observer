# Can four nearby records distinguish one scale from many?

**Daniel John Murray · Bounded Observer · R187 · Local count statistics**

[Guide](README.md) · [Five-window dynamics](Prior.md) · [One-mode limit](Prior.md) · [Rational checks](patches.py) · [Transcript](patches.txt)

Take two predetermined pointers from each of two candidate regions. If exactly two of the four changed, how often were both in the same region?

* Under **any permutation-invariant law** on the records the answer is one third, even with an unknown distribution for the total count.
* For **two independent 64-constituent regions** running the R186 reduced schedule, the answer exceeds 0.557 throughout its stated timing tolerance.
* With growing regions the ratio remains informative, but seeing two changes becomes rare. With two samples per region of size $n$, the threshold for excluding every exchangeable explanation scales as $n^2$ independent regions. A fixed false-positive floor raises that cost to the fourth power.

This distinguishes spatial structures with identical one-record statistics. It requires known sampling locations and access to many independent realizations. It cannot by itself identify gravity as the source of the structure.

## 1. An alternative with finite propagation

Assume a partition into independent patches of $n$ constituents. Each patch has its own initial blank state, homogeneous scale, five R186 operations and count $K_n$. Use the tensor product of these evolutions. This is an alternative dynamics. Applying a single square root to the sum of all energies would generally couple the patches.

R186 describes occupations of a symmetric mode. To discuss locations, **add** a realization by labelled sites with the same permutation-symmetric evolution within each patch and independently readable pointers. Assume a partition fixed during each schedule. An example of a causal implementation of the internal unitaries is a line of sites with nearest-neighbour gates. For each window diagonalize the local generator. Its eigenvalues belong to $`\{-1,0,1\}`$. Add them coherently into a moving register modulo $2n+1$ by local additions and adjacent swaps. The final residue specifies the signed sum uniquely. Apply the prescribed integrated phase as a diagonal gate on the register, reverse the additions and swaps, and undo the local basis changes. The scratch registers return to zero on every eigenstring, hence also on superpositions.

This uses $2(n-1)$ link traversals per window and a scratch space of dimension $2n+1$ per site in this construction. It assumes scheduled gates and calibrated phases. It reproduces the final unitary, with no derivation of the underlying gravitational law or of autonomous local controls. At bounded link speed and fixed link length the construction takes growing time for growing patches. More generally, from independent site inputs a depth-$`d`$ nearest-neighbour circuit gives independent outputs at graph distance greater than $2d$, by disjoint backward supports. Positive connected correlations there would rule out that depth under those input assumptions. Pre-existing correlations or shared external noise can invalidate the inference.

For a preselected sample of $k$ distinct sites in one patch, the count $C$ has exact law

$$
 \Pr(C=c)=\sum_{j=0}^n \Pr(K_n=j)
 \frac{\binom jc\binom{n-j}{k-c}}{\binom nk}.
$$

Impossible binomial coefficients vanish. Across independent patches the generating functions multiply. Empty and fully changed patches are included. Sampling conditional on finding a change gives a different law.

## 2. From norm convergence to pair probabilities

For the calibrated unperturbed dynamics write $\nu=(2-4\chi+32\chi^2)^2$ as in [R186](Prior.md). Its limiting probability generating function is $[1+\nu(1-t^2)]^{-1/2}$. We need the stronger statements

```math
 \mathbb E K_n\longrightarrow \nu,\qquad
 \mathbb E(K_n)_2\longrightarrow m_2=3\nu^2+\nu,\qquad
 \sup_n\mathbb E K_n^r<\infty
```

for each fixed positive integer $r$. Here $`(u)_r`$ denotes a falling factorial. Total variation convergence alone would allow rare events at $K_n=n$ to spoil these claims.

**Proof.** In the symmetric data basis let $J$ count ones and $W=(1+J)^r$. After pulling out the ideal rotations as in R186, each of the three remaining data phases has generator

$$
 H_n=\sum_{h\ge2} c_h S^h/n^{h-1},\qquad S=X_n\ \text{or}\ Y_n .
$$

The square-root series for the weak controls starts here after constant and linear subtraction. The matched middle pair starts at second order by cancellation. The coefficients decay geometrically since the pulse amplitudes are strictly below one and the profile is bounded by one. This uses exact calibration.

The matrix $S$ only connects neighbouring counts, $`\|S\|\le n`$, and $`\|S|j\rangle\|^2\le 2n(j+1)`$. Peeling off both end factors gives

```math
 |(S^h/n^{h-1})_{jl}|\le2\sqrt{(j+1)(l+1)},\qquad |j-l|\le h
```

with zero entries outside this band. Put $a=\max(j+1,l+1)$ and $b=\min(j+1,l+1)$. Then $a/b\le1+h$ and $a^r-b^r\le rh a^{r-1}$. Each entry of
$W^{-1/2}[W,S^h/n^{h-1}]W^{-1/2}$
has magnitude at most $2rh(1+h)^{(r-1)/2}$. There are at most $2h+1$ entries per row or column. Summing against $|c_h|$ gives a uniform operator bound $C_r$. During a unit duration generated by $H_n$ the absolute derivative of $\langle W\rangle$ is at most $C_r\langle W\rangle$. Starting in the vacuum and composing the three bounds keeps each moment finite uniformly in $n$. The copy preserves $J$ and can change at most $J$ blank pointers. The next moment thus controls every fixed moment's tail. R186 convergence now permits differentiation of the limiting law for the stated moments. $\square$

For fixed distinct sites of one patch set $p=\Pr(1)$ and $q=\Pr(11)$. Symmetry gives

```math
 p=\frac{\mathbb E K_n}{n},\quad q=\frac{\mathbb E(K_n)_2}{n(n-1)},\quad
 q-p^2\sim\frac{2\nu^2+\nu}{n^2}.
```

With one site per patch the data are **exactly** independent Bernoulli draws of parameter $p$. Any mixture class allowing this fixed common rate contains the answer. The exactly blank R186 control is a much narrower hypothesis.

## 3. A local test and a finite guarantee

Pair up independent patches and sample $k\ge2$ sites per patch. Call a block eligible if its two samples contain exactly two changes in total. Under any exchangeable null, conditional on eligibility the probability of finding both on one side is

$$
 h_0=\frac{2\binom k2}{\binom{2k}2}=\frac{k-1}{2k-1}.
$$

Given all block totals, placements in different blocks are independently uniform under global exchangeability. This follows by counting the compatible binary strings. One can also use fresh trials with the conditional placement rule given their past. No global count is required.

For identical independent patches put $P_j=\Pr(C=j)$. Eligibility has probability $2P_2P_0+P_1^2$ and the odds for both changes on one side are $2P_2P_0/P_1^2$. For $k=o(n)$ these odds divided by the null odds tend to $m_2/\nu^2=3+1/\nu$. Indeed $`\mathbb E(C)_j=(k)_j\mathbb E(K_n)_j/(n)_j`$. The third factorial moment is $O((k/n)^3)$, so

```math
 P_2\sim\frac{(k)_2 m_2}{2n^2},\qquad
 P_1\sim k\nu/n,\qquad P_0\to1 .
```

For $k=2$ write $r=p-q$ for each ordered split and $z=1-2p+q$ for both blank. Then $h=qz/(qz+2r^2)$ and $qz-r^2=q-p^2$. The event of both chosen sites changing on one side counts even if those are all the sites one read from that patch. Four blanks or four changes are ineligible and count against the trial budget.

**Finite example.** In the [R186 reference operation](Prior.md), put $a=\cos(4/n)^{n-1}$ and $b=(1+\cos(8/n)^{n-2})/2$. These are the one-site and two-site $Z$ expectations. Reversing two signs in the $X$ basis leaves the phase unchanged for opposite signs and gives an $8/n$ coefficient on the remaining fair signs for equal signs. Thus

$$
 q_0=(1-2a+b)/4,\qquad r_0=(1-b)/4,\qquad z_0=(1+2a+b)/4.
$$

At $n=64$ these are about $0.00984,0.04809,0.89399$. A vector error bounded by $0.010$ changes each projected norm by at most $0.010$. Bounding the square roots of the probabilities first gives

```math
 q>0.007953,\quad z>0.875178,\quad 0.043801<r<0.052573 .
```

Using the unrounded enclosures in [the replay](patches.py), eligibility exceeds $0.0215$ and the conditional same-side probability exceeds $0.557$. The same bounds apply for two different schedules within tolerance by bounding $q_1 z_2+z_1 q_2$ and $4r_1r_2$ separately. These claims require conditional independence between patches at fixed schedules. The tolerance is the specified **window-weight** error of R186, including its tighter signed-area condition.

Preassign 8,000 four-pointer blocks. Require at least 128 eligible blocks and at least 56 same-side results among the first 128 eligible. With $\mathrm{Bin}(m,u)$ a binomial draw, the null rejection probability is at most $\Pr(\mathrm{Bin}(128,1/3)\ge56)<0.009$. Under independent patch blocks the miss probability is bounded by

$$
 \Pr(\mathrm{Bin}(8000,0.0215)<128)+\Pr(\mathrm{Bin}(128,0.557)<56)<0.003 .
$$

Condition on the eligibility indicators for the second bound. An incomplete dataset can be declared inconclusive with no rejection. The power assumes complete data. Each comparison reads four records. The complete budget is 32,000 sampled pointers across 16,000 patches or equivalent independent preparations.

## 4. A sharp separation threshold

Take $M$ independent equal patches, $2\le k=o(n)$ preselected sites per patch and $n\to\infty$. Write $\mathcal E$ for all exchangeable distributions on the $Mk$ binary observations, $P$ for their patch law, and

$$
 L_n=Mk(k-1)/n^2 .
$$

Then the distance to the closest exchangeable population satisfies

```math
 \inf_{Q\in\mathcal E}\|P-Q\|_{\rm TV}\longrightarrow
 \begin{cases}
 0 & L_n\to0,\\
 \|\mathrm{Pois}(L m_2/2)-\mathrm{Pois}(L\nu^2/2)\|_{\rm TV}
     & L_n\to L\in(0,\infty),\\
 1 & L_n\to\infty .
 \end{cases}
```

By comparison, seeing *any* change against an exactly blank control has the lower threshold $Mk/n$. At $Mk/n\to u<\infty$ the probability of no changes tends to $e^{-u\nu}$ by §3. If $Mk/n\to\infty$ this probability vanishes. The same cheaper comparison works against the **specific calibrated single-scale** model with $Mn$ constituents. Its $Mk$ sampled pointers have total expectation $(k/n)\mathbb E K_{Mn}\to0$ by §2, so even one change becomes unlikely. This simple prediction requires absolute calibration. In the interval $Mk/n\to\infty$ but $L_n\to0$, both calibrated alternatives can be rejected while the spatial partition remains statistically indistinguishable from a suitable independent rate.

**Small and large exposure.** Compare each patch with $k$ independent Bernoulli draws of the same marginal $p$. Both laws have identical mean counts. Their total variation distance is $`O((k)_2/n^2)`$, since the second factorial moments bound the contributions of counts above one to both mass and mean, and positions given a count are uniform. Coupling the $M$ samples proves the zero limit. At large exposure the local test in §3 has a diverging expected number of eligible blocks. The alternative conditional proportion exceeds the known null proportion by a fixed positive amount uniformly for $k\ge2$ in this regime. Require a growing minimum number of eligible blocks below, for example, half the alternative expectation, then threshold their same-side proportion halfway between the predictions. Binomial concentration under the alternative and conditional concentration under every null make both errors vanish. One leftover patch can be ignored.

**Critical exposure, upper bound.** Compare again to independent Bernoulli draws. Under either law the probability of any patch containing three or more sampled changes is $O(M(k/n)^3)=o(1)$. Conditional on no such event, patches remain independent. The number $D$ of patches with exactly two sampled changes is binomial and tends in total variation to the respective Poisson law in the display, by pointwise convergence of its probabilities. Given $D$, its locations are uniform. The remaining patches have zero or one change, with single-change probabilities $u,v$ in the two models satisfying

$$
 u,v\sim k\nu/n,\qquad |u-v|=O((k/n)^2).
$$

The latter follows by the matched first moment and the second factorial bound. For one such Bernoulli draw the sum of squared differences of square roots of the two probabilities is $O((k/n)^3)$. For products it is at most the sum of the individual bounds, by multiplication of the affinities $\sum_i\sqrt{P_i Q_i}$. Cauchy-Schwarz bounds total variation by the square root of this sum. The remaining data thus differ by $o(1)$ uniformly in $D$, including the uniform placements within patches. This gives the upper bound.

**Critical exposure, lower bound.** Let $T$ be the total observed changes. Under the patch law $\mathbb E T=Mkp\to\infty$ and $\mathrm{Var}(T)=O(Mk/n)$ by the second factorial bound. With probability tending to one, $|T-Mkp|\le(Mkp)^{2/3}$. Under any exchangeable law, given $T=t$ in this band, the placements are uniform and for fixed $j$ one has

```math
 \mathbb E[(D)_j\mid T=t]
 = (M)_j\binom k2^j
 \frac{(t)_{2j}(Mk-t)_{(k-2)j}}{(Mk)_{kj}}
 \longrightarrow (L\nu^2/2)^j .
```

To see uniformity, first prescribe the $2j$ changed sites, with probability $`(t)_{2j}/(Mk)_{2j}`$. Forbid any others in those $j$ patches. Conditional failure of the latter restriction is at most $j(k-2)(t-2j)/(Mk-2j)=O(k/n)$. The remaining factors give the displayed limit. These factorial moments imply Poisson convergence. The first moment gives tightness and the next higher moments give uniform integrability. Any limit with moments $\mu^j$ has $\mathbb E(1+s)^D=e^{\mu s}$ by nonnegative expansion for $s\ge0$, which identifies it. This holds along every sequence in the band, hence uniformly.

Use the event that $T$ is in the band and $D$ lies in the set where the first Poisson mass exceeds the second. Its probability difference is at least the stated distance in the limit for every exchangeable null. This proves optimality. **A pooled count enters this optimality argument.** The four-site comparison attains the separation threshold for $k=2$ without that access. At the illustrative rounded strength $\nu=4$ and $L=1/20$ the two Poisson means are $1.3$ and $0.4$, giving a distance between $0.397788$ and $0.397789$.

## 5. A false-positive floor changes the power law

Keep two sampled sites per patch. Let independent identical binary detectors report a change with probability $a$ on a blank and $b$ on a change, with $`0\le a<b\le1`$. The observed marginal and covariance become

$$
 u=a+(b-a)p,\qquad d=(b-a)^2(q-p^2),\qquad t=u(1-u).
$$

Assume $`0<u<1`$ and large $n$ with $d>0$. Compared with independent Bernoulli draws of parameter $u$, the four ordered pair masses differ by $(d,-d,-d,d)$. Their chi-squared divergence, the sum of squared differences divided by the independent masses, equals $d^2/t^2$. For $M$ independent patches the null second moment of the likelihood ratio is $(1+d^2/t^2)^M$. If $Md^2/t^2$ stays bounded, Cauchy-Schwarz forces the power of every vanishing-size test to tend to zero against the patch model. When this quantity vanishes the distance tends to zero as well.

Conversely $d=O(t^2)$ uniformly in the detector parameters in this regime. Indeed $u\ge(b-a)p$, $1-u\ge(b-a)(1-p)$ and $(q-p^2)/[p^2(1-p)^2]$ remains bounded. For the four-pointer block set $B=3(t-d)^2+d$. Eligibility has probability $2B$, and its conditional same-side advantage over one third is $2d/(3B)$ by §3. Here $B$ is of order $t^2$ since $t\to0$ implies $d/t\to0$ and $B$ stays positive when $t$ is bounded below. The expected eligible count times the squared advantage therefore has order $Md^2/t^2$. When it diverges the conditional proportion test with calibrated threshold has both errors tending to zero.

Thus for fixed sensitivity $b>0$ and false-positive probability $a$ bounded away from $b$, the critical number of regions has order

$$
 n^4(a+1/n)^2 .
$$

The cost is quadratic when $a=O(1/n)$ and quartic at a fixed positive floor. The detector model includes all observed outcomes. Discarding blank sites, selecting patches after viewing their counts or sharing uncalibrated detector drift can violate the comparison.

## 6. When the boundary itself changes

Suppose a partition into equal patches is redrawn before each run independently of the record dynamics. If sites $i,j$ share a patch with probability $s_{ij}$, then

$$
 \mathrm{Cov}(X_i,X_j)=(q-p^2)s_{ij}
$$

for the true binary changes. The detector factor in §5 multiplies this covariance. Known nonzero contrast permits recovery of the co-membership probabilities by repeated labelled measurements. On a ring of at least two patches with a uniformly shifted partition into consecutive runs of length $n$, $s_{ij}=\max(1-\ell/n,0)$ at shortest distance $\ell$. There are exactly $\ell$ offsets separating the two for $`\ell<n`$. A fixed partition gives a step between within-patch and across-patch pairs instead.

The pair law does not fix the whole distribution of partitions. On six sites partitioned into pairs, a uniform draw from all 15 perfect matchings and a uniform draw from a five-round schedule covering every pair once both give $s_{ij}=1/5$. Such a schedule pairs a distinguished site with $r$ and the others as $r\pm1$ and $r\pm2$ modulo five, for $r=0,\ldots,4$. Moreover a wholly uniform random relabelling of equal patches makes the entire array exchangeable. An observer without spatial information then loses this test even with complete counts.

A site-dependent classical bias shared inside each region can also create the positive pair signal. In fact any pair with $p^2\le q\le p$ and $p>0$ is reproduced by choosing bias $q/p$ with probability $p^2/q$ and zero otherwise. Higher-order or independently calibrated comparisons are essential for excluding such explanations. See [R186 on loss and common mixtures](Prior.md). Boundaries moving during the five windows, interactions between patches and a derivation of patch size from gravity remain open.
