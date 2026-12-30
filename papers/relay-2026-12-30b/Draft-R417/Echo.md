# Two clocks that agree forever, until we intervene

**Daniel John Murray · The Bounded Observer · R417 · 30 December 2026 · Written argument and proposed experiment**

[Guide](README.md) · [When a physical wait forces this law](Shell.md) · [Exact checks](echo.py) · [Results](echo.txt)

The hardest error for an observer to find is one that survives **every** repetition of the same kind of measurement, even with unlimited precision. Here is such an error, a way to expose it and a proof of exactly which ambiguity survives.

## 1. A six-level example

Prepare the same state with equal amplitude on six distinct energy levels. Test return to that state after a chosen wait, with $\hbar=1$. Consider the two spectra in the same frequency units
$$
 A=(0,1,4,10,12,17),\qquad B=(0,1,8,11,13,17).
$$
This is the classical distance ambiguity associated with [Bloom's counterexample](https://www.sciencedirect.com/science/article/pii/0097316577900139). In each case the positive differences are exactly $1$ through $13$, then $16,17$, once each. Neither shifting nor reversing turns one list into the other.

Let $P=|\psi\rangle\langle\psi|$ be the initial state projector, $U_t=\exp(-itH)$, and $\phi(t)=\langle\psi,U_t\psi\rangle$. Ordinary return is $C(t)=|\phi(t)|^2$. It depends only on the weighted gaps. **No choice of ordinary waiting times separates A from B.** Even adaptive choices fail if each trial starts afresh and reports only that bit. The two conditional laws are identical after every history.

Now wait $t$, apply the same sign reversal $I-2P$ in either device, wait $t$ again and make the same final test. No measurement occurs halfway. The echo probability is
$$
 D(t)=|\phi(2t)-2\phi(t)^2|^2. \tag{1}
$$
This follows by inserting $P$ between the two propagators. Only the prepared direction is reversed. Reversing the whole state would be a global phase with no effect.

| Protocol at $t=3\pi/5$ | A | B |
|---|---:|---:|
| Ordinary return after $2t$ | 0.12827872 | 0.12827872 |
| With the one reversal | **0.03232141** | **0.56832644** |

The last line is exactly $(3+\sqrt5)/162$ and $(63+13\sqrt5)/162$. The [calculation](echo.py) obtains the values by collecting integer cosine coefficients, then independently multiplies the six-dimensional matrices. The preparation and reflection can be the same in the energy-label basis. Both use the uniform vector. Implementing the reflection is a real physical requirement. It generally fails to commute with the bare system energy and needs a reference or the joint space of [Shell](Shell.md).

## 2. Exactly what these two experiments identify

**Claim.** For a finite spectral probability measure, the two curves on any time interval of nonzero length determine the measure up to translating or reflecting the energy axis. The weights can be unequal. Only levels of positive weight enter, and one weight combines any degeneracy. Eigenvectors, invisible levels, absolute energy and the choice of sign of energy remain undetermined.

Write $\phi(t)=\sum_j p_j e^{-iE_j t}$ with positive masses summing to one. Define the diagonal bispectrum $B(t)=\phi(t)^2\overline{\phi(2t)}$. Then

```math
 4\mathrm{Re}\,B(t)=C(2t)+4C(t)^2-D(t),\qquad |B(t)|^2=C(t)^2 C(2t).
```

All these functions are real analytic, so equality on the interval implies equality for all real $t$. For two competing measures the imaginary parts $u,v$ of their bispectra satisfy $(u-v)(u+v)=0$ identically. If the first factor is nonzero anywhere, the second vanishes on an open interval and hence everywhere. Thus one global choice of conjugation suffices, even across zeros. Reflect the second measure if necessary.

In a neighbourhood of zero the two characteristic functions are nonzero. Their ratio $g$ has unit modulus, $g(0)=1$ and $g(2t)=g(t)^2$. Choose the local analytic logarithm vanishing at zero. Its Taylor coefficients obey $(2^k-2)c_k=0$. Only a purely imaginary linear term survives. Thus the two amplitudes differ locally by a linear phase, hence globally by analyticity. Removing the associated shift leaves identical measures since exponentials of distinct frequencies are independent. For instance, differentiate at zero through one less than their count and invert the Vandermonde system. Conversely either allowed symmetry preserves both curves.

Recovery from triple correlations and bispectral slices has substantial prior literature, including [Yellott and Iverson](https://escholarship.org/content/qt55h0930b/qt55h0930b.pdf) and [phase reconstruction from slices](https://doi.org/10.1109/78.655441). The point here is the exact inference for a real diagonal comparison obtained through one specified physical operation. We claim no priority for the underlying phase recovery idea.

[Lean](Echo.lean) checks the midpoint identity, the real diagonal formula and the pointwise conjugation alternative. [Report](Echo-log.txt). The global analytic argument is on paper.

## 3. Finitely many settings suffice

Assume $m\ge2$ distinct levels with equal weights and a known upper bound $W$ on the width of every admissible spectrum. Put $n=\binom m2$. Choose $`0<h<\pi/W`$. Measure $C(kh)$ for $1\le k\le n$. These are **exact probabilities**. Each may require many repetitions to estimate.

1. Subtract the $m$ diagonal terms from $m^2 C(kh)$ and divide by two. This gives the sum of $`\cos(kh\,g)`$ over the $n$ positive gaps $g$, including multiplicities.
2. Since $\cos(kx)$ is a degree-$`k`$ polynomial in $\cos x$ with nonzero leading coefficient, successively recover the first $n$ power sums of the gap cosines. Newton identities give their monic polynomial. Its roots with multiplicity determine all gaps because cosine is injective on $[0,\pi]$.
3. Put the least energy at zero. Each other energy must be in the recovered finite gap list. Enumerate the subsets giving the required multiset, identifying reversals. This step makes no efficiency claim.
4. Distinct remaining candidates have different echo curves by §2. For each pair their difference has isolated zeros. A **single additional echo duration** outside their combined zero set separates every candidate in the finite list. One can maximize the least pairwise probability gap on a compact interval of positive length.

Thus $n$ ordinary settings plus at most one further intervention suffice. Without a width bound, two grids with incommensurate spacings produce two finite lists of cosines. Each possible pairing of cosines and signs permits at most one positive gap, since two solutions would have a difference equal to an integer number of periods on both grids. This leaves a finite candidate set in the exact mathematical sense. Ordinary and echo comparisons at a generic additional duration separate it. Near coincidences make this unbounded version particularly ill-conditioned.

**Fixed settings and unknown weights.** For at most $m$ positive-weight levels with width at most $W$, take $`0<h<\pi/(2W)`$, $n=\binom m2$ and $L=3\binom m3$. The first $2n$ ordinary samples plus the known value at zero fix the entire ordinary curve. Indeed the difference between two curves has at most $2n$ positive frequencies and a constant. A cosine sum with $k$ distinct frequencies including zero vanishing at $0,h,\ldots,(k-1)h$ has zero coefficients by the triangular polynomial basis and Vandermonde argument. All cosines of the relevant single-step frequencies are distinct.

After this step both weighted gap lists agree, combining equal gaps. The real diagonal bispectrum uses absolute frequencies $|E_i+E_j-2E_k|$. Repeated indices give only zero, shared gaps and their doubles. Three distinct indices give at most three frequencies per triple. The difference of two candidates therefore has at most $2n+2L$ positive frequencies of size at most $2W$. From the ordinary curve and the first $2n+2L$ echo samples recover this real bispectrum at the same indices and use its known value at zero. The same argument forces equality everywhere. Section 2 applies. This bound is sufficient. We have not minimized the number of settings.

For the integer interval $0$ through $17$ the [enumeration](echo.txt) checks every six-level set up to translation and reversal. There are **3,164 distinct shapes and 3,160 ordinary curves**. Four ambiguous classes remain. Exact echo coefficients separate all four. The calculation also checks 72 polynomial recoveries. In those algebra checks $\cos h=3/5$ tests the polynomial step alone. Unwrapping an unknown gap in the one-grid protocol still requires the width condition.

## 4. A small experiment with a stopping rule

For the two specified hypotheses in §1 use independent fresh preparations, the same calibrated operation and binary final return. Register one row before collecting data. Call B if at least the stated number of returns occur and A otherwise. The tolerance bounds the *total absolute error of each trial's return probability* relative to the hypothesis, including control and readout biases.

| Tolerance | Trials | Threshold | Error under A at most | Error under B at most |
|---:|---:|---:|---:|---:|
| 0 | 12 | 3 | 0.597% | 0.550% |
| .01 | 14 | 4 | 0.229% | 0.967% |
| .02 | 15 | 4 | 0.643% | 0.657% |
| .05 | 21 | 6 | 0.572% | 0.856% |
| .10 | 38 | 11 | 0.843% | 0.787% |

The worst binomial tails occur at $D_A+\epsilon,D_B-\epsilon$ by monotonicity. The [script](echo.py) uses rational brackets on $\sqrt5$ and rational binomial sums. One independent uniform variate per trial couples each trial to the corresponding worst endpoint. This also works under a guaranteed probability bound conditional on **every** past history. A bound on marginal means alone does not suffice. Shared faults can make every trial fail together. The table excludes calibration runs, testing other hypotheses and fitting unknown levels. No laboratory trial has been run.

For a fixed reflection and preparation, a common error $\tau$ in each half-wait changes the probability by at most $W|\tau|$. Subtract the middle of the spectral range as a scalar. Each propagator changes by at most $W|\tau|/2$ in operator norm. Sum the two changes and bound the probability difference by pure-state trace distance, which is at most vector distance. Likewise a matched-level energy error at most $\delta$ in a fixed basis costs at most $2|t|\delta$. If all else is ideal in §1, the five-point timing budget permits $|\tau|\le0.05/17$. No uniform stable inverse follows. For example $`\{0,1+x,2\}`$ changes by order $|x|$ while both curves at fixed times are even analytic functions of $x$ by reflection symmetry, changing by order at most $x^2$.

### A calibration idea from computing

Suppose a meter's mean reading at run index $s$ is $G(s)p+B(s)$ for an ideal probability $p$, with shared polynomials of degree at most $r$ and nonzero gain. At $r+1$ distinct indices for each of two known, distinct pilot probabilities, fit the two response curves by interpolation. At the echo index, subtract the first predicted pilot and divide by the difference between the two. The result is $(p-p_0)/(p_1-p_0)$. The unknown gain and offset cancel. This costs $2(r+1)$ additional mean readings for all comparisons in the same calibration regime.

The script checks the algebra for two pilot values and both signs of the gain. If either pilot is unreliable, the response is not shared, or the two fitted values nearly coincide, this cancellation can fail or amplify noise. Pilot interpolation by itself does not certify the probability error budget in the trial table.

## 5. What the observer learned

Collecting ordinary returns for longer could never decide which of the two spectra was present. Giving the observer control of one phase inside the waiting period changes that fact. Even then the observer cannot place the energy origin or distinguish the entire spectrum from its reversal. A law for the measured system and a specification of what the observer can do are both needed to say what is knowable.
