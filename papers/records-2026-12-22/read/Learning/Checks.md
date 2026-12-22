[All studies](../../ORDER.md) · [Original source](../../collection/Learning/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproducing the result and checking the comparison

[Overview](README.md) · [Proof](Threshold.md) · [Apparatus](Instrument.md) · [Verifier](../../collection/Learning/verify.py) · [Manifest](../../collection/Learning/SHA256SUMS.txt)

## Which calculation supports which claim?

* [birth.py](../../collection/Learning/birth.py) integrates one trajectory through four events for each mass, transport and spin cutoff. [Initial values and interpolation checks](../../collection/Learning/birth.txt) · [Samples](../../collection/Learning/release-data.txt)
* [sum_all.py](../../collection/Learning/sum_all.py) computes the main probabilities and equal-budget upper bounds deterministically. [Primary table](../../collection/Learning/sum_all.txt)
* [test.py](../../collection/Learning/test.py) implements the same finite update with random samples, deliberately corrupts the stored error and runs the second experiment. [Results](../../collection/Learning/test.txt) Its three auxiliary ceilings use only $2m$ probes at the second time. Use the primary table above for $6m$.
* [self_read.py](../../collection/Learning/self_read.py) gives a calibrated reader a separate measurement of its own initial load. [All 17 settings, both transports, two cutoffs](../../collection/Learning/self_read.txt)
* [change.py](../../collection/Learning/change.py) computes the surviving mode, costs and separate direct evolutions of the two mass interventions. [Results](../../collection/Learning/change.txt)
* [world.py](../../collection/Learning/world.py) solves the later experiment and checks the constraint, purity, speed derivative and interpolation. [Residuals](../../collection/Learning/world.txt) · [Tracks](../../collection/Learning/tracks.txt) · [Finite contacts](../../collection/Learning/contact.py) · [Outputs](../../collection/Learning/contact.txt)

The four equations determining geometry and the quantum stress calculation import the [earlier field model](../../collection/Clock-Test/coupled.py). The present extension adds flux and dust. The primary test uses one transport at a time. No parameters are inferred from observations of the universe.

## Two times, with a generous budget

Fix one of the three pairs $a,b$ of earlier times. Let $s$ run through the equally weighted grid. Write $\delta_j(s)=2k\chi(jd;s)$. Give the reader the exact first angle $\beta=\phi+\delta_a$, uniform and independent of $s$. Supply all $N=6m$ equatorial product probes at $b$ and allow arbitrary joint readout. This simulates any split between the two times since the first-time state is known. The reader is even allowed to choose a second scheduled time using the known first angle.

Undo the known angle from the second bank. Its pure state $u_s$ in the symmetric subspace has entries

```math
 (u_s)_j=\sqrt{2^{-N}\binom Nj}\,e^{ij(\delta_b-\delta_a)},\qquad
 M=\mathbb E_s[e^{i(\delta_4-\delta_a)}u_su_s^\dagger].
```

For any binary answer represented by a Hermitian contraction $O$, the success at fixed $\beta$ is

```math
 \tfrac12+\tfrac12\mathrm{Re}\,\mathrm{Tr}(O e^{i\beta}M)
 \le \tfrac12+\tfrac12\|M\|_1 .
```

The inequality follows by singular value decomposition. Each singular vector pair contributes a matrix element of absolute value at most one. This is an upper bound, not a fitted classifier's score. The right side is uniform in $\beta$, so taking the largest of the three ceilings covers adaptive choice among allowed pairs. See [Watrous, chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.double.3.pdf#page=3) for binary quantum discrimination.

At $m=63$, cutoff 8 and left transport, the calculated ceilings are 51.15808%, 51.07223% and 51.97327%. The reader is restricted to clock probes at the specified instants. Side knowledge about the load changes this problem.

## One time and a calibrated mass measurement

Let $g$ be the mean of $e^{i(\delta_4-\delta_3)}$ in a supplied mass bin. If the angle at time three is exact, the optimal sign has success $1/2+|g|/\pi$ after angle averaging. For $N$ qubits, average the density matrix times the target mean over the unknown angle. Only neighboring excitation numbers survive. A diagonal unitary removes the phase of $g$, leaving a symmetric tridiagonal matrix with zero diagonal and entries $|g|a_j a_{j+1}/2$, where $a_j=\sqrt{2^{-N}\binom Nj}$. Choosing the sign of this matrix as the answer operator attains $1/2$ plus half its trace norm. Average over bins.

The 65,536 equally spaced mass midpoints are $s=0.001+(i+1/2)/65536$. Bins retain the high bits of $i$. No noise model or cost is specified for this new mass information. A fixed finite partition of a continuous load range into intervals would leave the asymptotic no-information result intact because the integration-by-parts argument applies separately on each interval. The exact finite grid is a different experiment.

## Three times, summed over outcomes

Let $q$ be a 256-bin estimate from the two binomial counts at one time and let $L_r(\theta)=\mathbb E[e^{2\pi i rq/256}\mid\theta]$. The two success probabilities are $(1+\cos\theta)/2$ and $(1+\sin\theta)/2$. The binomial products are trigonometric polynomials of degree at most $2m$. Thus a 512-point transform recovers all coefficients $L_{r,j}$ at $m\le63$. A second 1,024-point transform checks the kernel. Write $S_r$ for the discrete Fourier coefficients of the circular sign rule.

For weights $(u,v,w)$ on the three records and integers $a,b,c$ with $a+b+c=-1$, form
$$
 T_{ab}=\sum_r S_r L_{ru,a} L_{rv,b} L_{rw,c}.
$$
Take coefficients outside the allowed range as zero. Averaging the launch angle kills every other combination. The correct-sign probability is

```math
 \frac12+\frac12\mathrm{Re}\,\sum_{a,b}T_{ab}
 \mathbb E_s e^{i[a(\delta_1-\delta_3)+b(\delta_2-\delta_3)+\delta_4-\delta_3]} .
```

The corrected weights are $(1,-3,3)$, steady weights $(0,-1,2)$ and reverse-error weights $(-1,1,1)$. In the continuous limit of the [proof](Threshold.md) the only surviving entry is $a=-1,b=3,c=-3$. At $m=1$ the necessary third harmonic is absent. At $m=63$ the limiting probability evaluates to 0.7841153283. Direct enumeration of all 64 ordered training strings on small cases checks the transform. These sums remove Monte Carlo uncertainty. Floating-point and integration errors remain.

## Stability and scope

For the short release, trajectories at 17 Chebyshev nodes interpolate the four angles over initial mass. Ten other nodes at tighter tolerance test each fit. The maximum phase discrepancy at those checks is below $4\times10^{-8}$ rad. This is a sampled check, not an interval certificate. Changing grid size from 65,536 to 131,072 in the left cutoff-8 example moves the corrected probability from 0.7841006 to 0.7841053 and the largest two-time ceiling from 0.5197327 to 0.5180559. The second grid defines a different discrete prior. The limiting proof makes a separate continuous-density assertion.

The noise is ideal conditional quantum projection noise. The model has no additional detector drift, decoherence, measurement of the support or accessible proper-time signal. The mass range, clock, sampling times, parameter interventions and negative controls were chosen during development. The supplied examples are internally generated. For background on phase sensing see [Degen, Reinhard and Cappellaro](https://arxiv.org/abs/1611.02427).

## Replay

Extract the whole archive, enter Learning and use the [same environment as Clock-Test](../Clock-Test/Checks.md). The tested versions are Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Numba 0.63.1, llvmlite 0.46.0, python-flint 0.9.0, mpmath 1.3.0, Lean 4.37.0-rc2 and Mathlib commit 6ab08a033f29692d52a38863426c26b85ddbd89e. Put compiled Mathlib dependencies on LEAN_PATH. Set OPENBLAS_NUM_THREADS and OMP_NUM_THREADS to 2.

    python -B verify.py
    python -B verify.py --lean --full --previous

The first checks the manifest, links, chart data, saved formal logs, a direct enumeration, consistency of sampled and summed predictions, and mass information. The second adds Lean recompilation, regeneration of the new numerical records and the default verifier of the previous chapter. The two trajectory generators write into temporary directories during verification. Numeric replay compares text exactly in the tested environment. Processors and library builds may differ in last digits. Earlier chapters retain their own tests.

[Order.lean](../../collection/Learning/Order.lean) verifies six statements about the moment cancellation, third difference, update and error. [Forecast.lean](../../collection/Learning/Forecast.lean) verifies six related unit-circle and two-alternative bounds. [Order log](../../collection/Learning/Order-log.txt) · [Forecast log](../../collection/Learning/Forecast-log.txt). The integration argument, trace norm calculation, physical hypotheses and numerical evolution are outside the Lean proofs.
