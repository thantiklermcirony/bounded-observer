[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Matter/Plaquette.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The information in a failed return

[The previous two-use test](../Internal-Paths/Channel.md) · [Electric source](../Reference/Record.md) · [Calculation](../../collection/Inside-Matter/plaquette.py) · [Values](../../collection/Inside-Matter/plaquette.txt)

A charge goes around a loop and tries to recombine with its partner. The probability of returning to the neutral state can be **exactly the same** for two and three colours. Even the probabilities for one and two uninterrupted trips can agree.

A useful extra bit is whether the pair failed to return on the first trip and succeeded on the second. This measurement needs one pair, the same loop twice and a detector that leaves the unsuccessful branch intact. The result survives an arbitrary distribution of fixed loop matrices, including a deformation far from the constant electric vacuum. For a particular quantum electric vacuum it even survives a free waiting time between the trips.

## 1. One question with overlapping answers

Take a closed chain of group links. Fixing a spanning tree to identity leaves one holonomy $g$ in $SU(n)$ up to conjugation, with $n=2$ or $3$. Equivalently contract the link product along the path without fixing any frame. These are the colour blocks of the [two candidate families](../Collective/Rival.md). Scalar central phases, complex conjugation and repeated identical copies do not change the following probabilities.

Supply a source and its conjugate in the normalized singlet $|\Omega\rangle=n^{-1/2}\sum_i|i,\bar i\rangle$. For one traversal the moving member acquires $g$ while its partner stays at the base point. Let $P=|\Omega\rangle\langle\Omega|$. The return amplitude is $a=\mathrm{tr}(g)/n$, hence return probability $r=|a|^2$. Both the preparation and the test are invariant under a common local change of gauge. In the matrix language of [the electric model](../Reference/Record.md), $P$ acts by $F\mapsto I\mathrm{tr}(F)/n$, which preserves covariance under conjugation. A pointer can coherently record the test with the unitary $P\otimes X+(I-P)\otimes I$, where $X$ flips a local degenerate bit.

A class of input distributions is the single Wilson plaquette weight

```math
d\mu_\beta(g)=Z_\beta^{-1}\exp\!\big(\beta\mathrm{Re}\,\mathrm{tr}(g)/n\big)\,dg,\qquad \beta\ge0.
```

Here $dg$ is probability Haar measure. This convention discards an additive constant from the [Wilson action, equation 1](https://arxiv.org/pdf/1409.8442#page=1). This is a classical distribution, also realized for multiplication observables by the pure gauge wavefunction $\sqrt{d\mu_\beta/dg}$. A quantum Hamiltonian with a group Laplacian plus a Wilson potential need not have this ground-state density or this thermal diagonal. No claim about the potential's microscopic origin follows from this choice.

**Exact one-reading range.** With unknown finite $\beta$ the possible mean return probabilities are $[1/n^2,1)$. For the lower end, $`|\mathrm{tr}\,g|^2=1+\chi_{\rm tl}(g)`$, where the second term is the character of conjugation on traceless matrices. Haar integration projects any unitary representation to its invariant subspace by averaging. The traceless part has no invariant vector, since the only matrices commuting with the full defining representation are scalars. Consequently the Haar return is $1/n^2$. Expanding the Wilson exponential in powers of the sum of the defining and dual characters adds only nonnegative coefficients to the integral against $\chi_{\rm tl}$, since products are tensor characters. The second-order cross term includes the traceless conjugation representation paired with its dual, so the increase over the Haar mean is strict for $\beta>0$. Finally the exponential concentrates at the unique maximum $g=I$ as $\beta\to\infty$. Finite weights have full support. Continuity fills the interval without a monotonicity hypothesis.

The overlap is $[1/4,1)$. For example, a three-colour loop gives the two-colour Haar mean $1/4$ at some $\beta$ strictly between **5.875574 and 5.875575**. Section 6 gives an exact rational bracket. Independent one-bit returns on fresh loops therefore need not identify the colour number, even with arbitrarily many trials.

## 2. A local two-turn comparison

Use two schedules with identical field preparation. Sample both on fresh trials. Within each trial keep the loop fixed, or take the limit in which the gauge field does not evolve between traversals. Write $b=\mathrm{tr}(g^2)/n$, $s=|b|^2$ and $U=g\otimes I$.

* **Uninterrupted.** Traverse twice and test the singlet once. Success has probability $s$.
* **Interrupted.** Traverse once, record the two-outcome projection $P,I-P$, traverse again and test the singlet. A one labels success. The first return has probability $r$, two returns have probability $r^2$ and a failure followed by a return has probability $f=|b-a^2|^2$.

The last identity uses the unnormalized amplitude $\langle\Omega|U(I-P)U|\Omega\rangle=b-a^2$. The record forgets which nonsinglet direction was present. Measuring those directions individually, losing the charge after a failed recombination or replacing it with a new one can destroy this identity. For a coherent quantum loop, each complete history acts pointwise in $g$ under this sudden approximation. Its unconditional probability is the integral of the squared amplitude. The first measurement changes the conditional field distribution. The **joint** frequencies already include that backreaction.

The signed statistic for a fixed loop is

$$
\boxed{T=1+4r-8r^2+3s-5f.}
$$

Score the uninterrupted trial by 3 on success and zero on failure. Score the interrupted trial using the table, then add the two sample means.

| First, second | 00 | 01 | 10 | 11 |
|---|---:|---:|---:|---:|
| Score | 1 | −4 | 5 | −3 |

Since $f=s+r^2-2\mathrm{Re}(a^2\bar b)$ this gives exactly the [previous phase-independent polynomial](../../collection/Internal-Paths/Blind.lean#L156). The earlier parallel implementation used two entangled pairs and a joint measurement. Here the same polynomial is read from the timing of two local projections on a single pair. Its coefficients require no knowledge of the dimension being inferred.

**Sign.** For two eigenvalues $T=-(1-r)^2$. For three, $T=1-|2a^2-b|^2$. To see why the latter is nonnegative put $c=2a^2-b$. For the three unit eigenvalues $x_i$, direct expansion gives $\sum_i|2a-x_i-c\bar x_i|^2=3(1-|c|^2)$. At equality every $x_i$ is a root of $X^2-2aX+c$. Two distinct roots with mean $a$ cannot occur with equal multiplicity among three entries. Thus three colours give a strictly positive score and two give a strictly negative one, except for scalar matrices. See the [three-entry](../../collection/Internal-Paths/Blind.lean#L84) and [two-entry](../../collection/Internal-Paths/Blind.lean#L110) formal proofs.

Averaging **the scores** preserves the sign for any shared distribution giving positive weight to nonscalar loops. Substituting the square of the marginal mean for the two-return frequency is generally invalid. In particular this protocol gives a decision without estimating $\beta$.

| Wilson $\beta$ | Mean return for 2 | Mean return for 3 | Mean $T$ for 2 | Mean $T$ for 3 |
|---:|---:|---:|---:|---:|
| 0 | 0.25000 | 0.11111 | −0.62500 | 0.67901 |
| 4 | 0.50646 | 0.17651 | −0.30735 | 0.57378 |
| 8 | 0.69278 | 0.34170 | −0.13837 | 0.35288 |
| 16 | 0.82978 | 0.58626 | −0.04430 | 0.12789 |
| 64 | 0.95422 | 0.88038 | −0.00344 | 0.00942 |

For $M$ independent trials, allocate $M/4$ to the uninterrupted run and $3M/4$ to the interrupted run. The outcome ranges are 3 and 9. The one-sided Hoeffding bound on choosing the wrong sign is $\exp[-M|\mathbb E T|^2/72]$. For the Haar examples the scores are $-5/8$ and $55/81$, so 556 trials suffice for a bound below 5% in either case. This is a sufficient count for these preparations. A distribution arbitrarily close to scalar transport gives no uniform finite guarantee. If each schedule's actual outcome distribution is within total variation $\eta$ of its ideal law, the mean can move by at most $12\eta$. This requires a separate dynamical error bound to use in a specific apparatus.

**An instructive pair.** Set $x=(1+\sqrt6)/5$. Use eigenvalues $e^{\pm i\theta}$ with $\cos\theta=x$ in two colours. In three use $1,e^{\pm i\phi}$ with $\cos\phi=(3x-1)/2$. Both have $a=x$. The difference in their two-turn return probabilities is $(x-1)^2(5x^2-2x-1)=0$. All their single-turn and double-turn return statistics agree if the observer only follows successful intermediate returns. Their failure-then-success probabilities differ, $0.274619$ versus $0.183079$. Their scores are $-0.274619$ and $+0.183079$. [Numerical check using complete projectors](../../collection/Inside-Matter/plaquette.txt).

## 3. What irreducible transport protects

The two-turn test has an exact extension beyond a static field. Start with the pure electric constant vacuum on the group. Treat each traversal as the unitary multiplication of [the electric model](../Reference/Record.md), with free electric evolution for an arbitrarily long time between the two traversals. After one winding, every component of the pair and field together is a linear combination of entries of the fundamental matrix. Those entries share a single electric Casimir. Both $P$ and $I-P$ preserve this linear span. The intervening evolution therefore contributes only a common phase, even if the first result controls how long the apparatus waits. Both schedules and their sign remain exact.

There is a further useful special case. If the holonomy wavefunction has an arbitrary real multiplication potential and the kinetic term can be neglected during the delay, the potential gives the same phase pointwise to the whole history. Probabilities again survive. When both the electric Laplacian and a nonconstant potential act at once, neither argument suffices. The two-turn test has not been proved for that general delay. These statements concern the waiting time. Implementing an instantaneous winding, moving a charge with local interactions in finite time and preparing the pair are different physical tasks.

## 4. A fallback when failed returns cannot be preserved

Allow only success histories, with the singlet tested at the end of each block. Stop at the first failure. Three schedules, each with at most three windings, now suffice in the frozen-loop model. Write $t=|\mathrm{tr}(g^3)/n|^2$. Each successive successful projection restores the source pair to the singlet.

| Windings before successive tests | Unconditional probabilities of successful prefixes at fixed $g$ |
|---|---|
| 1, 1, 1 | $r,r^2,r^3$ |
| 2, 1 | $s,rs$ |
| 3 | $t$ |

Construct two quantities linear in these six probabilities.

$$
D=2t+81r^3-81r^2+24r-2+3s-27rs,\qquad
Q=1+3r-9r^2+5r^3=(1-r)^2(1+5r).
$$

Then $D=Q$ for two colours and $D=0$ for three. In particular the mean score $\mathbb E[Q-2D]$ is exactly $-\mathbb E Q$ or $+\mathbb E Q$, respectively. The normalized ratio has magnitude one whenever $\mathbb E Q>0$. Near zero it is poorly conditioned.

**Proof.** An overall phase does not affect these probabilities, so choose determinant one. Two phases give $s=(2r-1)^2$ and $t=r(4r-3)^2$, yielding $D=Q$. In three colours the unit eigenvalues have elementary symmetric functions $3a,3\bar a,1$. Thus the normalized second and third traces are $3a^2-2\bar a$ and $9a^3-9r+1$. With $h=\mathrm{Re}(a^3)$,

$$
s=9r^2+4r-12h,\qquad t=81r^3+(1-9r)^2+18(1-9r)h.
$$

Elimination gives $D=0$. The [code](../../collection/Inside-Matter/plaquette.py) also checks the identity coefficient by coefficient using rational Laurent polynomials. The matched example of section 2 proves that two windings cannot guarantee discrimination for this narrower class of tests that stop at the first failed singlet projection, even with unlimited repetitions. The step from two to three is necessary in that class.

**Failure retained.** For two-colour Haar input the exact mean of $Q-2D$ is $-65/64$. Redraw the field independently after every completed block, still holding it fixed inside each block. The mean becomes **$+167/64$**, giving the wrong family. A second failure occurs if a source carries both colour and a nontrivial weak doublet and only the whole-pair singlet is accessible. Then the measured probabilities acquire the factors $|\mathrm{tr}(V^k)/2|^2$ for weak transport $V$. With $V=\mathrm{diag}(i,-i)$ both odd returns vanish. Take either three cube roots of unity or the pair $e^{\pm i\pi/4}$ in the colour factor. Both choices have zero second trace as well. The first three whole-pair return probabilities all vanish in both cases. A colour-only projector tensored with identity on the weak indices is gauge invariant for the product representation. Physical access to that projector, or weak transport trivial up to phase, is a necessary extra qualification for these protocols on mixed matter.

## 5. Turning electric delay into a second measurement

Even in the pure electric vacuum the third winding can spoil the frozen-loop score. It also opens a different measurement. Write $`F=\mathrm{tr}\,g`$ and $\chi_\pm=(F^2\pm\mathrm{tr}(g^2))/2$. These are traces on the symmetric and antisymmetric squares by the swap projectors. The two sectors acquire different electric phases. For the simple factor in the normalization $\mathrm{tr}(T^aT^b)=\delta_{ab}/2$, the completeness relation

$$
\sum_a T^a\otimes T^a=(\mathrm{Swap}-I/n)/2
$$

follows by adjoining the normalized identity to the traceless Hermitian matrix basis. Squaring the generator $T^a\otimes I+I\otimes T^a$ and summing gives $(n-2/n)I+\mathrm{Swap}$. Thus the energy gap is $2\alpha$ when $\alpha$ multiplies the simple-factor Laplacian. A common central electric contribution drops out. Set $\varphi$ equal to the phase gap accumulated during the wait just before the final winding.

In the 1,1,1 schedule the field after two successes is $(\chi_++\chi_-)/n^2$ up to global phase. In the 2,1 schedule the first success leaves $(\chi_+-\chi_-)/n$. Waiting and multiplying by $F/n$ on final success gives the two unconditional frequencies

$$
p_{111}(\varphi)=p_{111}(0)-\frac{2(1-\cos\varphi)}{n^6},\qquad
p_{21}(\varphi)=p_{21}(0)+\frac{2(1-\cos\varphi)}{n^4}.
$$

Indeed the cross integral $`\int |F|^2\chi_+\bar\chi_-\,dg=1`$ for both sizes. Inversion makes it real, and four times its value equals $`\int(|F|^6-|F|^2|\mathrm{tr}\,g^2|^2)\,dg`$. The exact Haar moments below give $5-1$ and $6-2$.

For two colours at $\varphi=\pi$ the frozen-loop score would be $+22.296875$. That incorrect result detects the cost of treating the field as a passive device. Instead compare two matched waits. The ratio of changes is

```math
\boxed{-\frac{\Delta p_{21}}{\Delta p_{111}}=n^2\in\{4,9\}.}
```

No absolute time or gap calibration enters. The same argument works for a common delay distribution in each setting. The mean cosine must change, and the two schedules must accrue the same relative phase law. With no variation the ratio is undefined. For a noisy experiment fit the linear constraint $\Delta p_{21}+n^2\Delta p_{111}=0$ with uncertainties. The two slopes concern pure electric evolution of the indicated vacuum and sudden winding blocks. They do not follow for arbitrary magnetic dynamics. The Haar mean already distinguishes the sizes if that input law is trusted. The delay ratio tests an additional two-sector dynamical prediction.

## 6. Reproduction

Run **python -B plaquette.py** with NumPy. The [output](../../collection/Inside-Matter/plaquette.txt) uses two independent calculations. By [Weyl integration](https://faculty.tcu.edu/richardson/Seminars/LieGroups.pdf#page=29), average on the torus with $z_n=(z_1\cdots z_{n-1})^{-1}$, independent uniform angles for the first $n-1$ entries and weight $`\prod_{i<j}|z_i-z_j|^2/n!`$. Numerical runs compare 96 and 192 points per angle. The independent exact calculation takes the constant Laurent coefficient with this same weight.

| Haar input | $\mathbb E r$ | $\mathbb E r^2$ | $\mathbb E r^3$ | $\mathbb E s$ | $\mathbb E rs$ | $\mathbb E t$ |
|---|---:|---:|---:|---:|---:|---:|
| Two | $1/4$ | $1/8$ | $5/64$ | $1/2$ | $1/16$ | $1/2$ |
| Three | $1/9$ | $2/81$ | $2/243$ | $2/9$ | $2/81$ | $1/3$ |

For the three-colour crossing, expand $`\int(r-1/4)e^{\beta\mathrm{Re}\,a}dg`$ through degree 36. The code uses exact rational coefficients and rational endpoints. Since $`|\mathrm{Re}\,a|\le1`$ and $|r-1/4|\le1$, the absolute remainder is at most $2\beta^{37}/37!$ at these endpoints by a geometric tail bound. The two truncated values have opposite signs, each with magnitude above $4\times10^{-8}$, and each remainder is below $4.2\times10^{-15}$. This certifies a crossing. No uniqueness claim is needed.

These are conditional deductions and simulated measurements. Lean verifies the [static singlet projection algebra, including the failed branch](../../collection/Inside-Matter/Sign.lean), and the [two-turn sign and equality cases for unitary matrices](../../collection/Inside-Matter/Spectrum.lean). The [combined theorem](../../collection/Inside-Matter/Matter.lean#L68) connects that score to the same integer recovered from the exchange law. The Wilson calculation, success-only rule and electric delay derivation are paper arguments with executable checks. The [finite-speed extension](Dynamic.md) treats simultaneous electric and magnetic evolution, gives explicit conditions for the sign to survive and exhibits a late readout that reverses it.
