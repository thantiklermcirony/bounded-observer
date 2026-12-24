# How small a reference can beat the two-setting count benchmark?

[Overview](../README.md) · [R89 experiment](../../R89/Witness/README.md) · [Joint preparation](../Shared/README.md) · [Lean](Reference.lean) · [Certificate](check.py) · [Results](results.txt)

Take the R89 clock with 17 occupied energies. The detector must make a report in the specified distribution when it accepts, for **both** hidden inputs. It gets a single signal copy and a fixed independent reference. It has no absolute time origin. We ask how much energy structure the reference must supply before this detector can outperform a second device that gets the ideal position count alone.

For the permitted error 0.001, the count-only ceiling is 17.29017%. A reference with just three energies $0,3,6$ can reach 18.52139%. No independently prepared reference with at most two energies can beat the benchmark. Neither can any independent reference with energy span below six clock spacings. The two minima can be attained together.

## 1 · Task and access

Use $h=16$, $b_k=\binom{16}k/2^{16}$ and $z=(63+16i)/65$. The two clock inputs have amplitudes $\sqrt{b_k}$ and $\sqrt{b_k}z^k$. This is a relative phase. Their squared overlap is $r=(64/65)^{16}$. References with known phases and probabilities $p_m$ are prepared independently of the clock before averaging over common time translations. We allow arbitrary effects commuting with the bare total energy. The [physical model](../Orbit/README.md) explains the restriction. We count the reference as fresh on each use.

The target conditional laws are a point mass at zero and $\mathrm{Binomial}(16,1/17)$. Let $P=(16/17)^{16}$ be the second law's chance of zero. The allowed TV error on each is $e$, either zero or $1/1000$. The score is the smaller of the two acceptance probabilities, including failure in the denominator. The maximum overlap of the square roots of the two allowed conditional laws is

$$
G_e=\sqrt{(1-e)(P+e)}+\sqrt{e(1-P-e)} .
$$

This follows by grouping zero versus positive and moving their masses as close as allowed. Both tails can use the same normalized positive part of the second target. For comparison a channel given the ideal position alone achieves at most and can attain

$$
q_{\rm count}=\frac{(1-r)(P+e)}{r(1-P-2e)} .
$$

See [the original proofs](../../R89/Witness/README.md). This is a fixed informational benchmark. It does not imply that an independent finite reference can provide the ideal raw measurement in a second arm. The [contrast study](../Contrast/README.md) treats a calibrated event test with an internal raw arm.

## 2 · Sector formula

Write $a_{Nk}=b_kp_{N-k}$, $m_N=\sum_k a_{Nk}$, $w_N=\sum_k a_{Nk}z^k$, and $f_N=|w_N|/m_N$ for positive masses. The common time average separates total energies $N$. In each sector the two normalized pure states have overlap magnitude $f_N$. The same calculation applies to a pure joint block with other joint weights $a_{Nk}$.

For any measurement the square-root overlap of the entire output laws is at least

$$
F_{\rm in}=\sum_N m_N f_N=\sum_N|w_N|.
$$

Insert the effects into each inner product and use Cauchy–Schwarz. Forgetting $N$ can only increase this lower bound by Cauchy–Schwarz once more. An inaccessible purification of a mixed input can be given to the detector for an upper bound, using an extra zero-energy system. For acceptance probabilities $u,v$ this gives

$$
F_{\rm in}\le\sqrt{uv}G_e+\sqrt{(1-u)(1-v)}
\le1-\min(u,v)(1-G_e).
$$

Hence $\min(u,v)\le(1-F_{\rm in})/(1-G_e)$. Whenever every occupied sector has $f_N\ge G_e$, **equality is possible**. Accept with probability $q_N=(1-f_N)/(1-G_e)$ at either setting in sector $N$. Choose the two closest allowed laws above. Attach failure to their square-root vectors with amplitude $\sqrt{1-q_N}$ and scale the successful components by $\sqrt{q_N}$. Their overlap is $f_N$. Adjust the second overall phase to match the complex inner product. Equal Gram matrices give a common isometry on the two-state span and an implementation with flags within that sector. A sector with $q_N=0$ simply fails. The resulting conditional laws agree between sectors. The sector discovery does not reveal the setting, since the input masses $m_N$ are the same.

## 3 · Certification across all independent references

For a prescribed integer span $d$, allow arbitrary weights at $0,\ldots,d$. The objective $F_{\rm in}$ is convex in $p$. For any complex numbers $u_N$ of modulus at most one,

$$
F_{\rm in}\ge\sum_m p_m\sum_k b_k\mathrm{Re}(\bar u_{m+k}z^k)
\ge\min_m\sum_k b_k\mathrm{Re}(\bar u_{m+k}z^k).
$$

Take $u_N=w_N/|w_N|$ from a trial distribution, rounding the denominator **up** and using zero for a missing sector. [The verifier](check.py) encloses all square roots by scaled integer square roots and checks the minimum over every admissible level. For spans zero through six, the trial and bound differ in $F_{\rm in}$ by less than $10^{-12}$. This bounds global optima without assuming an optimizer is exact. The candidate has $f_N>G_e$ wherever occupied.

| Available span $d$ | Best guaranteed acceptance, exact | Best at TV 0.001 |
|---:|---:|---:|
| 0 | 0 | 0 |
| 1 | 0.018908 | 0.020246 |
| 2 | 0.063706 | 0.068215 |
| 3 | 0.110529 | 0.118351 |
| 4 | 0.140337 | 0.150270 |
| 5 | 0.155910 | 0.166944 |
| 6 | 0.172979 | 0.185222 |

Zero means that no positive guarantee with the required conditional laws is possible. Entries are rounded. For noninteger reference energies, partition them by fractional part. Different classes never occur in the same sector. The overlap is a weighted average of the class overlaps, each class fitting into an integer grid of length at most the floor of the span plus one. Degeneracies only change the normalized vector at a given energy and are already included in the upper bound.

For span five, trial probabilities at $0,2,3,5$ are $t,1/2-t,1/2-t,t$ with $t=0.39260922739974$. For span six use $t,1-2t,t$ at $0,3,6$ with $t=0.33560806105063$. Even equal thirds on these three levels give 0.172971817 at zero error, just above the counted ceiling with tolerance. This narrow difference should not be interpreted as an experimental margin.

For a two-energy reference only integer gaps 1 through 16 can interfere. Convexity and reflection about the midpoint give optimal equal weights for minimizing $F_{\rm in}$. The [finite check](results.txt) covers all gaps. The largest attainable TV score is about 0.155987 at gap five. This proves the separate lower bound of three **occupied** energies.

## 4 · Giving the observer a copy of the same clock

A reference of $m$ independent equal-amplitude unit-gap two-level factors has binomial energy weights. For $m=16$ the overlap sum is $\cos^{32}(\arg(z)/4)$. To see this, the coefficients of $(1+zx)^{16}(1+x)^{16}/4^{16}$ are $w_N$. Rotate the variable by $z^{-1/2}$ to get a polynomial with positive coefficients. Evaluating it at one sums the magnitudes. The twin's TV score is only 0.167233. With equal-amplitude factors the first crossing is at $m=18$ for the 0.001 tolerance and at $m=20$ for exact laws. Extra factors can always be ignored. This is different from recognizing the whole return curve, which [costs much more](../Precision/README.md).

The analytic sector reduction is written mathematics. [Lean](Reference.lean) checks the scalar overlap bound, branch and averaging identities, the support bound and variance inequalities. The rational replay proves numerical enclosures for the specified finite cases. No hardware experiments are reported.
