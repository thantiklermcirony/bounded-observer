# Can finitely many observations certify a whole interval?

**Daniel John Murray · R408 · 30 December 2026 · Mathematical draft**

[Four-time region](Reserve.md) · [Four-time sampling](Sampling.md) · [Interval and risk checks](statistics_check.py) · [Report](statistics_check.txt) · [Aliasing check](alias.py)

Yes with a justified speed constraint and sufficiently accurate data. Without a constraint on unobserved motion, even exactly known channels at any finite set of times leave a counterexample. We give both results for autonomous Hamiltonians. The finite-data design is intentionally conservative.

## 1. Arbitrary finite data can hide a nonclassical pair

Let $s_1,\ldots,s_N$ be any distinct positive sample times. Prescribe any qubit channels at them. Add two further distinct positive times $`u<v`$ off that list, prescribing a pure reset at $u$ and identity at $v$. Include time zero with identity. All assignments can be realized **exactly by one finite-dimensional time-independent Hamiltonian**, with a common pure environment independent of the input.

Write the enlarged list as $t_0,\ldots,t_{M-1}$. For every positive difference $h=|t_i-t_j|$ use a two-state clock with energies $0,\pi/h$, initially in the equal superposition. Duplicated positive differences need only one clock. At any two listed times the product clock states are orthogonal because at least one factor has relative phase $\pi$. Control a Stinespring unitary for the prescribed channel on each of the orthogonal positions, using a common four-level blank in addition to the clock. Use identity at zero and on the unused subspace. With $V$ this controlled unitary and $G$ the sum of free clock generators, the Hamiltonian $VGV^\dagger$ realizes the assignments since $V^\dagger$ fixes the launch. This proof uses no commensurability assumption. Its spectral width is at most the sum of $\pi/h$ over the distinct positive differences.

The extra pair cannot be classically explained. All Kraus outputs at the pure reset must lie on its single line. Only a classical measurement result retains input dependence. No subsequent preparation from that result can return an unknown qubit perfectly. For example the output with a retained Bell reference is separable and has overlap at most one half with the initial Bell vector. Equivalently apply the [pair bound](../Draft-R407/Clock.md). Choose $u,v$ arbitrarily close in a gap. Even data with a valid shorter explanation for every sampled triple cannot exclude this completion somewhere between the readings. This is a claim about the absence of any prior bound on resources, not about arbitrarily changing a fixed known device.

**Concrete counterexample.** The [calculation](alias.py) needs just three more clock positions and a blank qubit in the narrower example. Tensor the target with a clock of energies $0,120,240$ initially uniform. It returns at all four knots and is in two mutually orthogonal other positions at $u=(57+1/3)\tau$, $v=(57+2/3)\tau$. On the first extra position swap the output with the blank. On the second apply the fixed inverse of the target's joint evolution at $v$. On the initial position do nothing. Conjugate the sum of the target Hamiltonian and the extra clock generator by this controlled unitary. The launch is fixed by the inverse. The resulting Hamiltonian has spectral width 331 instead of 91. [Direct diagonalization](alias.txt) checks every matrix unit of the four identical snapshots and the two incompatible hidden channels.

## 2. A sufficient speed constraint

Use the target $C_t$ and actual channels $A_t$ in [Reserve](Reserve.md) on $`I_*=[57\pi/60,\pi]`$ of length $T=\pi/20$. Assume both arise from autonomous closed Hamiltonians of spectral width at most $B=91$ in these units, with time-independent preparation and readout. The actual Hamiltonian, its eigenvectors, degeneracies and environment dimension can be unknown. An independently justified derivative bound of the following form is equally sufficient.

For each of the 18 signed Pauli means let $f(t)$ be its actual value minus its target value. Then
$$
 |f^{(m)}(t)|\le2 B^m .
$$
Indeed center each Hamiltonian by a scalar so that its norm is at most $B/2$. A commutator with it multiplies the operator norm by at most $B$. Apply the nested commutator formula to the measured observable, of norm one, then take the difference of the two means. This premise cannot be inferred from the sampled means alone by section 1.

Choose $M=16$ nodes at times $t(x)$ obtained by linearly mapping $x_i=\cos\theta_i$, $\theta_i=(i+1/2)\pi/M$, $`0\le i<M`$, from $[-1,1]$ onto $`I_*`$. Interpolate the true $f$ by a polynomial $P$ of degree below $M$ in $x$. The monic polynomial vanishing at the nodes is $2^{1-M}\cos(M\arccos x)$ by the cosine recurrence. The interpolation remainder therefore obeys
$$
 |f(t(x))-P(x)|\le E=4(BT/4)^M/M!<0.000136.
$$
This follows by applying Rolle's theorem $M$ times to the interpolation error after subtracting a multiple of the node polynomial that makes it vanish also at the chosen point.

At $x=\cos\theta$ the weights on the nodal observations are
$$
 l_i(\theta)=\frac{1+2\sum_{k=1}^{M-1}\cos(k\theta_i)\cos(k\theta)}M .
$$
The discrete cosine columns are mutually orthogonal with squared lengths $M$ for the constant and $M/2$ otherwise, by the product-to-sum rule and geometric series. This proves interpolation and $\sum_i l_i^2\le2$, $\sum_i|l_i|\le\sqrt{2M}$. The latter controls unknown systematic errors.

## 3. A finite check of a continuum of residuals

Let $u$ be any of the six three-coordinate residual vectors of [Sampling](Sampling.md) and let $P_u$ interpolate its **true** node values. By its linear coefficients,

```math
 \sup_\theta\|u(t(\cos\theta))-P_u(\cos\theta)\|\le C E,
 \qquad C=11\sqrt3/3 .
```

It suffices to check the polynomial part on the grid $\theta=j\pi/N$, $0\le j\le N=256$. In fact

```math
 \sup_\theta\|P_u(\cos\theta)\|\le
 \frac{\max_j\|P_u(\cos(j\pi/N))\|}{1-\beta},
 \qquad \beta=\Big(\frac{\pi}{2N}\Big)^2\sum_{k=1}^{M-1} k^2 < 0.047.
```

Take a scalar projection in the direction at a maximum, unless the maximum is zero. The projected cosine polynomial has derivative zero there, including at the endpoints. Each nonconstant cosine coefficient has magnitude at most twice the supremum by orthogonality on $[0,\pi]$. Bound the second derivative by twice the supremum times the sum of squares. Taylor expansion to the nearest grid point gives the estimate. Thus this grid bounds the entire interval.

## 4. An explicit prospective test

Take $m=1000000$ independent signed trials at each of 18 settings at each of the 16 nodes. The cost is **288 million launches**. The 257 grid evaluations above are computations, requiring no further launches. Adopt the sampling assumptions of [Sampling](Sampling.md) and the independent bandwidth guarantee of section 2. Allow systematic signed-mean errors $`b_*\le0.0001`$ per setting at each node.

Compute $\hat P_u$ by interpolating the six estimated residual vectors. Define

```math
 R=\sqrt{34\cdot2(14/3)/m}+C\sqrt{2M}\,b_* .
```

Compute $\hat V$ by adding the interpolated scalar discrepancies at the four knots to the **known target** means there, then forming the violation statistic in Sampling. No extrapolation beyond $`I_*`$ is involved. Put

```math
 r=\sqrt{2\cdot2(7/18)\log(100)/m}+
 (1+2/\sqrt3)(E+\sqrt{2M}\,b_*).
```

Certify the four-time violation and the exact simulability of every triple on the full stated interval only if

```math
 \frac{\max_{u,j}\|\hat P_u(\cos(j\pi/N))\|+R}{1-\beta}+CE
 \le0.049,\qquad \hat V>r.
```

**Risk proof.** At each grid point interpolation adds a factor at most two to the vector variance proxy in Sampling. There are $6(N+1)$ vectors. Their simultaneous statistical failure probability is at most
$$
 6(N+1)\exp[-(34-3-3\log(34/3))/2]<0.012 .
$$
For the scalar witness the sum of squared statistical coefficients is at most $2(7/18)$ per set of independent node samples. Indeed the first-time six-input mean uses equal weights on each opposite pair and later signed contrasts use opposite weights. They are orthogonal as vectors of coefficients even when interpolated from the same nodes. The three later contrasts use distinct input axes. Hence the one-sided witness failure probability is at most 0.01. Systematic errors have already been covered using the absolute interpolation weights. Add the probabilities. A false certificate has probability below 0.022. At the exact target the same argument with the downward witness tail gives power above 0.978, since substituting twice the radii still passes. The [script](statistics_check.py) checks these conservative constants.

This establishes finite certifiability **under the bandwidth and sampling premises**. It is an existence and cost calculation. No real apparatus is asserted to meet the precision, stability or trial budget. Testing only the four knots is much cheaper. Neither route certifies all times beyond this interval.
