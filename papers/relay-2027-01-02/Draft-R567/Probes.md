# Which probes recover the signal and its sampling error?

**R567 · Response to the third reader's operational probe proposal**  
[Exact checks](probes.py) · [Output](probes.txt) · [Original covariance](../Draft-R566/Fluctuations.md) · [Closed route experiment](Pulse.md) · [Joint records](Records.md)

The reader's useful idea is to match just the moments needed for a given question. Here are three different guarantees. We count preparation separately from access to the signal.

| Requirement | Sufficient probe ensemble | Scope |
| --- | --- | --- |
| Covariance on every fixed tuple | Weighted projective 2-design | Exact expectation in any dimension |
| Covariance and its sampling variance on every fixed tuple | The finite 4-design in §3 | Exact first two moments of the covariance estimator |
| Covariance on a typical tuple in the invariant ensemble | One fixed orthonormal basis independent of the tuple | Mean-square concentration over orientations |

None of these preparation statements grants exact access to a matrix expectation from a single quantum shot. Here $X_M(u)=u^\dagger M u$, where $M$ is any traceless Hermitian matrix. We study the design component of the error, treating the returned expectation as exact.

## 1. The two-moment construction

Choose an odd prime $p\ge q$ and index $q$ coordinates by distinct residues $a$. For independent uniform $s,\gamma$ modulo $p$, take the flat vector

$$
 u_a=q^{-1/2}\exp(2\pi i(sa+\gamma a^2)/p).
$$

Phase averaging retains exactly terms with matching unordered pairs of indices on each side. Indeed the first two power sums determine the elementary symmetric polynomials of two residues in odd characteristic. Counting the all-equal terms once gives

$$
 \mathbb E_{\rm flat} X_M X_N
 =\frac{\mathrm{tr}(MN)-\sum_a M_{aa}N_{aa}}{q^2}.
$$

With probability $1/(q+1)$ instead use a uniformly random basis vector. This adds back the missing diagonal and gives $\mathrm{tr}(MN)/(q(q+1))$. For matrices with trace, the numerator includes $\mathrm{tr}(M)\mathrm{tr}(N)$ as well. This is a weighted complex projective 2-design. It works even when $q$ is composite. When $p=q$ the states form a complete set of mutually unbiased bases, as proposed by the reader. The displayed polynomial formula fails in characteristic two. No extension-field version is needed for the weighted recipe. The underlying ideas have precedents in [Roy and Scott](https://arxiv.org/abs/quant-ph/0703025) and [projective toric designs](https://arxiv.org/abs/2311.13479).

A Fourier transform maps a **basis** state to flat amplitudes in that basis. It can send a flat superposition back to a basis state as well. Its effectiveness for a commuting Hessian requires specifying the frame and the input. Also, a programmed linear phase is not generally a power of one of the unknown doors. The construction does not establish a minimum gate count. Preparing a vector chosen with the Haar distribution need not involve generating an entire Haar unitary.

## 2. Equal means, very different errors

Take odd $q$ and a diagonal $M$ with $(q-1)/2$ copies each of $+1,-1$ and a single zero. For $Z=X_M^2$ every flat probe returns zero. A basis probe returns either zero or one. Thus $Z$ for §1 is Bernoulli with mean $\mu=(q-1)/(q(q+1))$. The variance divided by $\mu^2$ is $1/\mu-1$, growing linearly in $q$.

For Haar vectors the second moment of $Z$ is

$$
 \mathbb E Z^2=\frac{3(\mathrm{tr}M^2)^2+6\mathrm{tr}M^4}{q(q+1)(q+2)(q+3)}
 =\frac{3(q-1)}{q(q+2)(q+3)}.
$$

This comes from the three double transpositions and six four-cycles in the fourth tensor moment. Relative variance tends to two. At $q=31$ the two relative variances are **32.067** and **1.829**, respectively. Both root-mean-square errors decrease as $K^{-1/2}$ for independent draws. The prefactors can be very different. The example concerns general readout matrices and makes no claim about typical draws from the five-door ensemble.

## 3. A finite preparation matching the Haar variance exactly

For each coordinate draw a nonnegative integer $a$ according to this table and multiply its square root by an independent uniform fifth root of unity. Call the resulting complex vector $x$. Use independent coordinates, or eight-wise independent joint coordinate labels.

| $a$ | 0 | 1 | 2 | 5 |
| --- | ---: | ---: | ---: | ---: |
| Number of tickets out of 30 | 9 | 15 | 5 | 1 |

The first five radial moments, counting degree zero, are $1,1,2,6,24$. These are $k!$ through degree four. The next is 110 instead of 120. The phases kill every mismatched coordinate multiplicity between four factors and four conjugates. For equal multiplicities $k_j$ the moment is $\prod_j k_j!$, precisely the number of matching permutations. It follows that

```math
 \mathbb E (xx^\dagger)^{\otimes4}=\sum_{\pi\in S_4}U_\pi,\qquad
 \mathbb E\|x\|^8=q(q+1)(q+2)(q+3),
```

where $U_\pi$ permutes the four slots. The trace formula also follows by summing over multiplicities. Accept this draw with probability $`(\|x\|^2/(5q))^4`$. On acceptance use $`u=x/\|x\|`$. Zero vectors are always rejected. The success weighting cancels the normalization exactly. Therefore

$$
 \mathbb E_{\rm accepted}(uu^\dagger)^{\otimes4}=
 \frac{\sum_\pi U_\pi}{q(q+1)(q+2)(q+3)} .
$$

This is the Haar fourth tensor moment, also obtained by normalizing an isotropic complex Gaussian and separating its independent radius. Partial traces give all lower moments. In particular both $\mathbb E X_M X_N$ and $\mathbb E X_M^2 X_N^2$ match Haar for **every** matrix pair. No guarantee for the full distribution or arbitrary high moments follows. The method belongs to the family of finite moment constructions discussed by [Ambainis and Emerson](https://arxiv.org/abs/quant-ph/0701126). No claim of first priority is made.

**An implementation without calculating the norm.** Prepare a uniform superposition over the $q$ indices. Compute the chosen label reversibly, rotate a flag with success amplitude $x_j/\sqrt5$ at index $j$, and uncompute the label. On success the index is in state $u$. Using the same label list on four fresh registers and keeping only four successes implements exactly the desired acceptance. The unconditional probability is $q(q+1)(q+2)(q+3)/(5q)^4\ge1/625$. Independent attempts thus take at most 625 batches on average. This counts preparation batches, not door operations. Preparing more copies for the same accepted label requires care to avoid additional selection bias.

**Classical description length.** Eight-wise independence is sufficient because at most eight distinct coordinates occur. A coordinate can use independent uniform digits of sizes $2,3,5,5$, the first three for the ticket and the last for the phase. For each digit of size $b$ choose the field of size $b^{\lceil\log_b q\rceil}$ for $q\ge2$, with a public list of distinct index labels and a fixed nonzero linear projection to its prime field. Evaluate a random degree-at-most-seven polynomial at the labels and project. At any eight or fewer distinct labels the evaluation map is onto by interpolation, so the projected digits are independent uniform. Use separate polynomials for each digit. This takes $O(\log q)$ random bits in expectation per batch with exact rejection for nonbinary draws. Field representation, reversible computation, index preparation and ideal rotations are explicit resources. No machine-independent depth of $O(\log q)$ is deduced.

## 4. What the actual equilibrium already provides

An exact identity holds for a fixed traceless Hermitian $M$ in a Haar-random orthonormal basis $u_j$. Put $Z_j=X_M(u_j)^2$, $\bar Z=\sum Z_j/q$, $s=\mathrm{tr}M^2$, $\mu=s/(q(q+1))$. For $q\ge2$ the next basis vector is uniform on the orthogonal complement, so

$$
 \mathbb E[Z_2\mid u_1]=\frac{s-2u_1^\dagger M^2u_1+2Z_1}{q(q-1)}.
$$

This follows by compressing $M$ to that complement and applying the second moment formula. Summing diagonal and off-diagonal terms gives

$$
 \mathrm{Var}(\bar Z)=\frac{q+2}{q^2}\mathbb E Z_1^2
 -\frac{2}{q^2}\mathbb E[Z_1 u_1^\dagger M^2u_1]+\frac{\mu^2}{q}
 \le\frac{19}{q}\mu^2.
$$

Indeed $\mathbb E Z_1^2\le9\mu^2$ by the fourth tensor moment. For the actual equilibrium the joint law of the matrices is invariant under simultaneous conjugation. Inserting an independent common Haar conjugation changes no probabilities. Thus the same relative mean-square bound applies to a **fixed** external basis, conditional on the conjugation orbit. In the zero case the estimate is exact. Polarizing with $M\pm N$ gives absolute covariance convergence in probability whenever the two diagonal variances are tight, as in [R566](../Draft-R566/Fluctuations.md). For a typical large tuple even a single fixed basis therefore suffices when averaged over all its vectors. An adversarially aligned eigenbasis is excluded. This is a statistical observation about the ensemble and does not grant the observer a free basis or a way to measure exact expectations.

## 5. Replay of the reader's four checks

The original private script had SHA-256 61a4a7e6ddf200aa453c078894225b7fa9d46731c17462019adc45748d5b98d9. It stopped locally at a centered finite difference with error $1.47\times10^{-9}$ against a tolerance of $10^{-9}$. In a scratch copy we replaced this diagnostic with an independently differentiated product and a five-point difference at step $10^{-4}$. Errors were $6.66\times10^{-16}$ and $5.16\times10^{-13}$. All four subsequent tests passed unchanged. The three rotated examples matched the design covariance to within $1.1\times10^{-19}$ absolute error. The sampled noise ratios from the chosen example were 0.965, 0.979 and 1.005. The finite-grid correction is covered in [Audit](Audit.md). The [independent script](probes.py) checks the general moment identities and the counterexample with rational arithmetic.
