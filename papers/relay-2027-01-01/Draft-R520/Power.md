# How many six-use blocks are necessary?

**R520 · Optimal discrimination of the two matched channel ensembles**

For the two explicit ensembles in [Blind](Blind.md), the exact minimum for 5% equal-prior error is **148,904 blocks**, allowing up to **893,424 calls**. The same minimum holds for 5% error under each hypothesis when randomized decisions are permitted. Each block keeps a single hidden channel for six independent uses. Blocks redraw independently under the same hypothesis. One noiseless reference qubit bypassing the link and a Bell measurement per call suffice. Even a collective adaptive experiment cannot do better with this access.

These are ideal statistical limits. The large count for the sign-product estimator in [Blind](Blind.md) concerned a different measurement and a sufficient concentration bound. This appendix uses calibrated qubit axes and additional measurements. Its conclusion does not apply to arbitrary drift or to an unknown family of links.

[Certificate in Python](power.py) · [Deterministic output](power.txt)

## 1. Why the quantum optimum is a classical likelihood

The unused factor of each input is discarded and replaced by the maximally mixed state. The retained qubit has diagonal Bloch gains $g=(x,y,z)$. Under the singular hypothesis the magnitudes are a uniform permutation of $(\sqrt3,\sqrt3,0)/4$. Under the full hypothesis they are a uniform permutation of $(2,1,1)/4$. Each gain receives an independent fair sign, drawn once per block.

Conditional on $g$, the retained channel is equivalent to drawing a Pauli operator $I,X,Y,Z$ with probabilities

$$
\frac14(1+x+y+z,\ 1+x-y-z,\ 1-x+y-z,\ 1-x-y+z).
$$

All entries are nonnegative. Direct conjugation gives the specified gains. Draw a fresh letter on every call, conditionally on the same gains. Given the entire sequence of letters, one can simulate any ordinary channel experiment, including intermediate measurements, adaptive decisions, arbitrary retained ancillas and a final joint measurement. The conditional simulation is independent of the hypothesis. This bounds the available information by the classical letter experiment. It relies on access through the channels alone, with no access to a particular coherent implementation, environment or choice of dilation.

Conversely, send half of a fresh Bell pair through the retained input. The four Pauli operations give mutually orthogonal Bell states. Measuring the returned qubit together with the bypass qubit gives exactly the letter distribution. This realizes the upper bound even if the device internally uses a different implementation. The reference may be reused after each measurement. It must be accessible at readout, which requires an extra path if the laboratories are separated.

## 2. Exact block table

The probabilities are invariant under renaming the Pauli letters and reordering the six positions. This follows directly by enumerating the 48 signed permutation choices. For each word sort its four letter counts in decreasing order, including zeros. Write $p_j,q_j$ for the singular and full probabilities of the resulting **class**. Multiply the following per-word numerators by the multiplicity and divide by $524288$ to obtain them.

| Counts | Words | Singular numerator | Full numerator |
|---|---:|---:|---:|
| 6000 | 4 | 1415 | 1421 |
| 5100 | 72 | 579 | 577 |
| 4200 | 180 | 357 | 355 |
| 4110 | 360 | 212 | 214 |
| 3300 | 120 | 299 | 303 |
| 3210 | 1440 | 144 | 143 |
| 3111 | 480 | 44 | 44 |
| 2220 | 360 | 116 | 118 |
| 2211 | 1080 | 28 | 28 |

The script averages products of the four conditional probabilities in exact arithmetic, retaining the coefficient of $\sqrt3$ until cancellation. The resulting total variation is $243/65536$. One block gives minimum equal-prior error $65293/131072$.

For $n$ blocks and class counts $c_j$, choose full when $\prod_j(q_j/p_j)^{c_j}>1$ under equal priors. Ties can be decided either way. Nine integer counters and the four current letter counts suffice for the data. Compare integer products of the two numerator columns at the end if exact arithmetic is required.

## 3. Two levels of sample certification

The affinity $\rho=\sum_j\sqrt{p_j q_j}$ is approximately $0.999990915179945$. Writing $R_n$ for equal-prior error gives

$$
\frac{1-\sqrt{1-\rho^{2n}}}{2}\le R_n\le\frac{\rho^n}{2}.
$$

The lower bound follows by factoring probability differences into sums and differences of square roots and applying Cauchy–Schwarz. The upper bound uses the geometric mean to bound the smaller probability. Either individual error of the unit-threshold likelihood rule is at most $\rho^n$. Directed integer powering gives a necessary 91,402 blocks, a sufficient 253,453 for average error and a sufficient 329,750 for each error. The last count gives a simple conservative rule without computing a minimax threshold.

The tighter calculation uses $R_n(a)$, the minimum average error with prior $a$ assigned to singular. This is the sum over words of the smaller of the two prior-weighted probabilities. Section 5 gives an integration certificate for the following values. Each printed center has absolute error less than $10^{-8}$.

| Blocks | Singular prior | Bayes error center |
|---:|---:|---:|
| 148,903 | 0.5000 | 0.05000043373 |
| 148,904 | 0.5000 | 0.04999986409 |
| 148,904 | 0.4991 | 0.04999983065 |
| 148,904 | 0.4997 | 0.04999987552 |
| 148,904 | 0.5003 | 0.04999983009 |

More blocks cannot increase the optimum since they may be ignored. The first two rows therefore certify the exact equal-prior minimum.

**Controlling both errors.** The optimal worst-case error equals $\max_a R_n(a)$. To see this, order the outcomes by likelihood ratio. Declare full on the upper half of the equal mixture of the two laws, randomizing at the boundary to obtain exactly half its mass. The two errors are equal. This rule is Bayes for the prior whose odds equal the boundary ratio, so no competing rule can lower the worse error. Computing the exact mixture median for this many blocks could be expensive. The proof of the count does not require tabulating it.

The function $R_n(a)$ is concave as an infimum of affine risks. At 148,904 blocks its center value at 0.4997 exceeds those at both neighboring equally spaced priors, even with the error intervals. Its maximum is therefore inside their interval. Extrapolating the secant from the opposite half gives an upper bound twice the middle value minus the smaller endpoint value. Using interval endpoints gives at most $0.04999995095$. At 148,903 even average error exceeds 5%. This certifies the same minimum for the randomized worst-case rule, without asserting that the equal-prior rule itself equalizes the errors.

### Counting actual calls

The exact minimum concerns a fixed budget of blocks with six slots each. The minimum number of **active** calls with adaptive stopping is a separate optimization. For example after five letters with counts 2111, every final letter gives 3111 or 2211. Both rows have likelihood ratio one. One can stop that block early, assigning it ratio one. The probability of this prefix is $240(44+3\cdot28)/524288=15/256$ under either hypothesis. Thus the expected savings at the threshold are 8,724.84375 calls.

If early termination and moving to the next independent block are allowed, even a cap of **885,424 active calls** suffices. Use the same optimal block rule with the above skips. Stop and output an arbitrary decision if this cap would be exceeded. The number of skips in the uncapped schedule is binomial with mean $\mu=148904\cdot15/256$. The probability of fewer than 8,000 skips is at most $\exp[-(\mu-8000)^2/(2\mu)]<10^{-12}$ by the lower-tail Chernoff inequality. This is smaller than the slack in both risk bounds above. This cap is sufficient, with no claim of optimality in active calls.

## 4. Is a bypass qubit necessary?

If an unused physical qubit can be retained locally while the actual discarded input is supplied separately, that qubit can serve as the reference. If both input factors must enter the channel, its discarded input loses all correlations with the retained output. The returned replacement supplies no Bell reference.

There is a strict single-block obstruction to attaining the optimum with only a single signal qubit and classical memory on the last call. Even give the experimenter the first five Pauli letters. When those five are identical, repeating that letter on the last call gives a full-minus-singular probability difference of $6/524288$. Each of the three different last letters gives $-2/524288$. After undoing the common Pauli the discrimination required on this branch is identity versus the uniform mixture of the other three. For a signal state $A$ the two outputs are $A$ and $(2I_2-A)/3$. Their trace distance is at most $2/3$, so the whole classical letter advantage on that branch is impossible. Across the four identical prefixes this loses at least $1/65536$ in total variation. This argument concerns classical memory at the final input and leaves other quantum memory arrangements open.

**A simpler test with no reference.** Send two positive eigenstates on each of the three axes, measuring on the same axis each time. The product of the six binary results has mean $x^2 y^2 z^2$, zero versus $1/1024$. A midpoint threshold has error at most $\exp[-n/(8\cdot1024^2)]$ per side by the bounded-variable inequality. Thus 25,165,824 blocks suffice. This uses calibrated projective measurements. It is a feasible measurement specification with a large theoretical sample requirement, without an optimality claim for that resource class.

## 5. Reproducible numerical certificate

Put $w_j=\sqrt{p_jq_j}$, $\ell_j=\log(q_j/p_j)$, $\phi(t)=\sum_j w_j e^{it\ell_j}$ and $b=\log((1-a)/a)$. Factoring the minimum into a geometric mean times $\exp(-|\log\mathrm{ratio}|/2)$ gives

```math
R_n(a)=\frac{\sqrt{a(1-a)}}{\pi}\int_0^\infty
\frac{\mathrm{Re}[e^{itb}\phi(t)^n]}{t^2+1/4}\,dt .
```

Indeed the Fourier transform of $\exp(-|x|/2)$ is $1/(t^2+1/4)$ by direct integration. Only a finite sum is interchanged with the absolutely convergent inversion integral. This identity applies to discrete likelihoods including ties.

The certificate uses integer arithmetic with scale $B=10^{24}$ and rational inequalities. The common absolute error budget covers the following contributions.

1. **Quadrature on $[0,10]$.** Composite Simpson integration uses spacing $1/1000$. Normalize weights by $\rho$. The script bounds the absolute value of the signed mean of the log increment by $10^{-6}$, its second moment by $8\cdot10^{-5}$ and its absolute value by $0.02$. For the sum of $n\le150000$ independent increments plus $b$, the fourth moment is at most $8[150000(0.021)^4+3(12)^2+0.2^4]<8^4$. This follows by expanding the centered fourth moment and bounding the total mean shift by 0.2. Derivatives through order four of the complex numerator are therefore bounded by $8^k$ at order $k$. Partial fractions bound denominator-factor derivatives by $4\cdot2^k k!$. The product rule and the Simpson error bound $10h^4\max|f^{(4)}|/180$ give risk error below $10^{-9}$ including the prefactor.
2. **Medium frequencies.** On each interval of width 20 from 10 to 10,000,010, use the distance of $t|\ell_j-\ell_k|/(2\pi)$ to the nearest integer, with anchor $k$ the class 3210. Subtract half the interval width times the frequency and the certified rounding allowance from the midpoint distance, truncating at zero. The script checks that the sum of squared lower distances weighted by $w_j w_k$ is at least $1/20000$ throughout each of 500,000 intervals. Expanding $|\phi|^2$ and using $`1-\cos(2\pi x)\ge8\,\mathrm{dist}(x,\mathbb Z)^2`$ gives $|\phi|^n\le\exp(-8n/20000)$. This contributes less than $10^{-24}$.
3. **Remaining tail.** The affinity bound gives $\rho^n<1/2$ for both tested block counts. Integrating $1/t^2$ beyond $10^7$ gives less than $8\cdot10^{-9}$ after the prefactor.
4. **Fixed-point arithmetic.** Integer square roots give weight errors below $1/B$. The first eight terms of twice the inverse hyperbolic tangent series at $(q-p)/(q+p)$ give log errors below $2/B$ including flooring, since the argument has magnitude below $1/100$. The same estimate covers the prior shift. The alternating series for $16\arctan(1/5)-4\arctan(1/239)$ with 24 terms gives $\pi$ within $2/B$. The medium-frequency slopes are consequently accurate within $4/B$. A grid phase increment is evaluated through seventh order at magnitude below $1/50000$, giving complex error below $3/B$. Each complex multiply floors both coordinates, costing less than $2/B$. Iterating 10,000 times costs at most $10^5/B$ per phase by summing a geometric series with ratio $1+3/B$. The weighted characteristic function consequently costs below $2\cdot10^5/B$ and remains inside the unit disk by the affinity gap. Powering costs at most $n(2\cdot10^5+2)/B$ by expanding the multiplication tree, whose intermediate rounded powers also remain inside the disk. Including the shift, division, prefactor and printed centers, rounding contributes below $10^{-10}$.

These allowances sum to less than $10^{-8}$. The certificate is a written error analysis with executable integer checks. It has no hardware or finite-sample input data.
