# Can the observer use a tick of unknown size?

**Daniel John Murray · Bounded Observer · R344 · Exact identification, a failure and a conditional finite-sample design**

[Pointer interaction](Probe.md) · [Interval calculation](orientation.py) · [Lean](Moments.lean) · [Numerical tests](flag.txt)

Suppose the observer can repeat a physical interaction but cannot say how much angle one pass through a bank adds. The usual discrete Fourier method appears to require a calibrated step. There is another route. One feature of the old scan can identify which part of each new record to read.

## 1. What must be shared

Use the [single-pointer model](Probe.md). Set $N=60$, $L=2N+1=121$, $z=e^{2i\theta}$. Each pass has the same unknown coupling angle $\theta$ for every spin, the same in both modes and repeated launches. We require access to the two relative pointer readouts with a fixed sign convention and the ordinary branch readout. All quantities are probabilities or their signed differences.

First consider exact readings. Assume

$$
z^k\ne1\qquad (1\le k\le120).
$$

This excludes a repetition too short to resolve distinct orders within any one record. It allows aperiodic steps and longer periods. There is a sufficient observational check. For every $k$ in the indicated range find at least one pair of available scan readings $k$ ticks apart which differ. Then a period of length $k$ is impossible. Failure of this check alone can be inconclusive when some modes are absent.

**Claim.** Counts of elapsed passes $j=0,\dots,120$ suffice to identify the [localization score](../Inside-R343/Locate.md) exactly from ideal probability records, with no need to know the value of $\theta$. These are 121 settings, each with several output questions. They are not 121 individual trials.

## 2. How the old data orient the new record

Take $p(\phi)=\sum_{k=-60}^{60} c_k e^{ik\phi}$ with the sign convention of [Probe.md](Probe.md). On an exact 122-point grid these Fourier coefficients equal the discrete ones, since all differences of orders are strictly smaller than 122. For a printed angle $x_i$ and grid point $u_i=2\pi i/122$ the probability changes by at most $120|x_i-u_i|$. This follows by bounding the norm of the change of the signal unitary and applying it on both sides of the state. Thus at the grid points the discrepancy from the printed means is at most three printed bars plus that shift allowance.

The [interval calculation](orientation.py) uses integer trigonometric enclosures inherited from [R341](../Inside-R341/cert.py) and the [R343 interval for pi](../Inside-R343/relative.py). For every order it bounds real and imaginary parts separately, summing each row's allowance with the absolute value of its cosine or sine weight. No independent-noise assumption is used. [The result](orientation.txt) is

$$
|c_k|<0.018\quad(1\le k<60),\qquad
0.06425870\le\Re c_{60}\le0.08154564,\qquad
-0.02306828\le\Im c_{60}\le-0.00515445.
$$

Negative orders are conjugates. Among the nonconstant lines of $p(2j\theta)$ the **unique** coefficient with real part above 0.060 and imaginary part below $-0.005$ is therefore at $w=z^{60}$. The sign distinguishes it from its conjugate. No sorting by apparent speed is needed. The historical data supply the orientation. An even curve, an untrusted quadrature convention, a change of starting phase or a different preparation can remove it. This is not a determination of an absolute direction of time.

## 3. Recover the relevant lines from inside

The four records are the scan $p(2j\theta)$, the all-outcome pointer readings $g_T(j\theta),g_D(j\theta)$ and the joint yes difference $f_D(j\theta)$. Each is a finite sum $\sum_\lambda a_\lambda\lambda^j$ on at most 121 unit complex nodes including 1, listed with weight zero where necessary. The scan has both signs from the two directly measured branches. For each other record the negative samples are the complex conjugates of positive samples. This follows by taking adjoints in the trace. We therefore know each record for $-120\le j\le120$.

Two candidate lists together have at most 241 distinct nodes since they both include 1. Subtract the lists and multiply each coefficient by its node to the power $-120$. Vanishing at the 241 consecutive samples gives a Vandermonde system starting at exponent zero. Its columns on distinct nodes are independent. The coefficient of each node in the original records must agree after reversing the shift. Absent nodes carry zero.

Thus the scan identifies $w$ uniquely, even if two candidate values of $z$ remain possible. Denote the total coefficient of a node in a sequence $s$ by $`[s]_\lambda`$. Extract

| Record | Relevant nodes | Meaning |
|---|---|---|
| $g_T$ | $1,w^2$ | $r_O,r_F$ |
| $g_D$ | $w,w^{-1}$ | $r_A,r_B$ |
| $f_D$ | $w,w^{-1}$ | $d_A,d_B$ |

The desired answer is

```math
P=\frac{[g_T]_1[g_T]_{w^2}[f_D]_w[f_D]_{w^{-1}}}
{[g_D]_w[g_D]_{w^{-1}}}.
```

The denominator is at least $4|c_{60}|^2>0$. This proof identifies a score without requiring identification of every angle or every element of the state. [Moments344.locate and score_value](Moments.lean) formalize the exact moment comparison, orientation transfer and score under their reduced hypotheses. The physical expansion, shift convention, absence of short periods and inequality for the printed data enter separately.

A constructive noiseless recovery can fit a recurrence. Search for the shortest monic polynomial whose coefficients annihilate all the consecutive windows of the sequence. For $r$ active nodes, the first $r$ equations at degree $r$ factor through a Vandermonde matrix, a nonsingular diagonal of shifted weights and its transpose. Thus with $2r$ samples the roots recover the active nodes. At the full 121-node limit the known factor for node 1 can be removed first by taking consecutive differences, leaving at most 120 active nodes over 240 values. Recover the other coefficients by dividing by their node minus one and restore the constant from the central reading. A zero sequence has no active nodes. This algorithm has no uniform noise guarantee.

## 4. The failure is physical within the model

Make a variant of [the two wiring devices](Rewire.md). Keep the same two opposed assignments on the $j=60$ block. On each lower block use the separable operators $S_0,S_{\delta_j}$ in both devices, with probability $8r_j$ where here $r_j$ is the amplitude of the harmonic in that paper. Their conditional probability is $1/4+\cos(j\phi-\delta_j)/8$. Let $R$ be the sum of all four amplitudes and $R_{\rm low}$ the sum of the three lower ones. Choose the two constant weights $d-R-R_{\rm low}$ and $1-d-3(R+R_{\rm low})$. [Both are positive](cycle.txt). The whole original curve is unchanged.

For $\theta=\pi/60$, $z^{60}=1$. On the upper block the low and high strings of each bank have counts 0 and 60. Each accumulated conditional phase is a real sign, identical on both pointer paths. The two devices have identical lower blocks and identical ordinary readings. Consequently every pointer statistic of this protocol and every ordinary branch reading agrees for **all integer ticks**, despite opposite locations of nonseparability. This is a nontrivial 60-step cycle with changing lower harmonics. A still longer observation of that cycle cannot fix the problem.

At any fixed maximum number of passes, the two finite tables of outcome probabilities approach equality continuously as the tick approaches this value. Hence even if an exact test excludes a short period, arbitrarily near it no common positive error tolerance can guarantee the conclusion from a fixed-length table. For calibration or noise control one needs more quantitative information.

## 5. A cycle with unknown stride and a noise budget

Suppose the step is on a 121-point cycle, $z=\exp(2\pi i s/121)$, and the stride $s$ is unknown. If it is coprime to 121, the Fourier bins are permuted. The oriented line sits at bin $h=60s\bmod121$, so $s=-2h\bmod121$. In this special case even the stride is recoverable. If the stride is not coprime, all occupied bins are nonunits and the rule below can abstain.

For a finite prospective decision add an independent orientation stage to [the calibrated design](Robust.md). Choose $j$ uniformly from 0 through 120. Resolve the branch $\sigma=\pm1$ in difference mode. For every nonzero bin $k$ form the complex score

```math
{\bf1}_{\rm yes}\exp(-2\pi i k\sigma j/121).
```

Its mean is the discrete coefficient at $k$, because the two branches supply the opposite scan directions with equal probabilities. Keep the zero contributions. Suppose the net systematic and numerical error is at most 0.0009 per real or imaginary mean and the yes marginal averaged over settings is at most 0.21. These budgets are compatible with the [calibrated design](Robust.md) if its full-pass error bounds hold at every signed setting, with the same unknown stride. They must be verified independently. The assumptions concern cumulative angle errors after all passes.

A component lies in $[-1,1]$, so the centered magnitude is at most 2 and its variance at most 0.21. With 450,000 independent launches the two-sided Bernstein exponent for statistical error 0.004 exceeds 16. A union bound on all 240 real coordinates is below 0.000055. On simultaneous coverage, total error is at most 0.0049. Select a unique nonzero bin with real part above 0.04 and negative imaginary part, requiring it to be a unit modulo 121. Otherwise abstain. On the full cycle only the correct bin passes. On shorter cycles there is no passing unit on coverage.

Now relabel the remaining trials by the recovered stride and use the six estimates and decision in [Robust.md](Robust.md). Equivalently, read the two extreme difference bins at $h,-h$ and the full bin at $2h$. The rotation control must implement the same stride throughout. For a full cycle under the combined assumptions **3,250,000 independent launches suffice for a wrong declaration probability below 0.004081** by [exact arithmetic](cycle.py). This is a sufficient design, with no optimization claim. It excludes establishing the original scan, testing the model and verifying calibration. It is not a report of a performed experiment.

[The numerical replay](flag.py) propagates both pointer branches on the occupied state spaces. It checks all 110 invertible strides for each wiring and hybrid device, four unknown-angle recurrence examples per device, the resonance and two near-resonant controls. It also tests 18 dense small systems, including coherences across total counts. The checks are illustrations of the proofs and use floating-point arithmetic.
