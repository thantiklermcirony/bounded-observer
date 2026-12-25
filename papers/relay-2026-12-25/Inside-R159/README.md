# Can a finite patch read a law of motion?

**Daniel John Murray · Bounded Observer · R159 · 25 December 2026**

[Interactive experiment](index.html) · [30-site trial](Trial.md) · [Gap theorem](Width.md) · [Published figure](Evidence.md) · [Reproduce](Checks.md) · [Lean](Patch.lean)

How can an observer inside a system check what happens at a chosen momentum? The obvious experiment prepares a wave extending throughout the system. There is another way. Prepare two short waves. Reverse the sign on the second half of one. Combine their readings with weights $3/2$ and $-1/2$. For an entire class of measurements this gives **exactly** what a wave spanning the system would have given. The price is a factor of two in worst-case error. On this patch no linear unbiased method using the same information can do better.

There is a second question. Suppose clocks reveal gaps between levels but lose their absolute energy origin. Can observers still infer a common geometry of motion? The [gap theorem](Width.md) gives conditions under which they can, plus a precise ambiguity about drift. The two arguments address different parts of an experiment. The first concerns what is locally readable. The second concerns what follows from a sufficiently complete set of readings.

| Question | Result | Where |
|---|---|---|
| How hard is it to change a wave around a ring? | Even one known wave costs at least one circumference asymptotically in the specified contact model. | [Control and work](Local.md) |
| Can an observer instead reconstruct a reading locally? | Two phase patterns attain a sharp error multiplier for each whole number of blocks. | Sections 1–3 below |
| Can a finite example actually fail a proposed law? | Six synthetic readings exclude a shared quadratic step under explicit clock and phase assumptions. | [Trial](Trial.md) |
| Could a short-range lattice imitate three exact continuous branches? | An obstruction on an arc and an exact finite test with 26 synthetic settings for a restricted model. | [Witness](Witness.md) |
| Can a shared quadratic law follow from comparisons among systems? | A low-band limit, improved by particle and hole comparisons, with counterexamples at both boundaries. | [Scale](Scale.md) · [Dual](Dual.md) |
| What survives loss of the energy origin? | Opposite directions recover a shared form. Internal widths give a hierarchy of sharper tests. | [Width](Width.md) |
| What does a published momentum scan decide? | Its 24 plotted intervals admit rising, fixed and falling gap ratios. | [Evidence](Evidence.md) |

## 1. The measurement

Let $S|x\rangle=|x+1\rangle$ on a ring with $N$ sites. The wave with amplitudes $e^{iqx}$ has shift value $e^{-iq}$ at allowed phases $q=2\pi l/N$. Fix the internal preparation and readout. Suppose the expectation on such a wave is a real trigonometric polynomial

$$
f(q)=\sum_{j=-R}^R a_j e^{-ijq}.
$$

An arbitrary position packet $\psi$ with the same internal preparation returns the average of $f$ over its momentum probabilities if the experiment is translation invariant and the final reading sums over position. This follows by block diagonalization. Equivalently replace $e^{-ijq}$ by the lag

$$
\langle\psi,S^j\psi\rangle=\sum_x\psi_x\overline{\psi_{x+j}}.
$$

We use $m\ge2$ blocks of $R\ge1$ sites, with $N\ge(m+1)R$ to avoid a wrap contribution. Choose the desired phase $k$. Within the patch, for $`0\le l<m`$ and $`0\le j<R`$, prepare one of two packets

$$
\psi^\pm_{x_0+lR+j} =
 e^{ik(lR+j)}(\pm1)^l\sqrt{\frac{2}{(m+1)R}}
 \sin\frac{\pi(l+1)}{m+1}.
$$

All other amplitudes vanish. Write $c=\cos(\pi/(m+1))$. The squared sines sum to $(m+1)/2$. The normalized sine vector on the $m$ blocks is an eigenvector of the open chain with adjacent entries $1/2$, eigenvalue $c$. This follows by the sine addition law and zero endpoints. Its adjacent product sum is therefore $c$, changing sign in the alternating packet.

At lag $0\le u\le R$, there are $R-u$ within-block pairs per block and $u$ across each successive boundary. The two lags are

$$
e^{-iku}(1-u/R\ \pm\ c u/R).
$$

The weights $w_\pm=(1\pm1/c)/2$ sum to one and recover $e^{-iku}$ exactly. Conjugation gives the negative lags. Thus $w_+p_++w_-p_-=f(k)$ for the two expectations $p_\pm$. At an off-grid $k$ this is evaluation of the interpolating polynomial. Only grid points are ring eigenmodes. The procedure reconstructs a number and leaves no delocalized state for future use.

## 2. Why the error cost is sharp

The cost is the sum of the absolute weights, $1/c$. Give an adversary the freedom to perturb each mean by at most $\varepsilon$. This cost multiplies the largest possible error. For the lower bound, use the witness $\cos(R(q-k))$. Its value at $k$ is one. Restricted to the patch, its operator splits into $R$ disjoint chains on $m$ sites. After a phase change each has off-diagonal entries $1/2$ and eigenvalues $\cos(j\pi/(m+1))$ for $1\le j\le m$, by the same sine calculation. Thus any normalized packet on any such patch, including a mixture, reads at most $c$ in absolute value. Exact linear recovery for every $f$ forces absolute weights summing to at least $1/c$. For probability readouts apply the argument to $(1\pm f)/2$ and subtract. A constant offset in the estimator cannot help.

This excludes positive averaging at finite $m$. A patch with at most $R$ sites misses the witness entirely under the same no-wrap condition. We do not assert an optimum for arbitrary intermediate lengths, nonlinear prior-dependent estimates or other physical measurements.

In a rectangular box use the product of the packets per axis. For Fourier support $|j_i|\le R_i$ the optimal cost is $\prod_i\sec(\pi/(m_i+1))$. The product witness gives the matching operator norm bound even for nonseparable packet states, since the compression is a tensor product. Randomly choosing the components within each sign of the weights implements two mixtures.

For Bernoulli readings choose a packet with probability proportional to the absolute weight. If $X$ is its bit and $C$ the cost, average $1/2+C\mathrm{sign}(w)(X-1/2)$. The mean is correct and the range length is $C$. With $M$ independent repetitions the two-sided tail at error $e$ is at most $2\exp(-2Me^2/C^2)$ by Hoeffding's inequality. This gives a conservative sampling cost. Individual signed estimates can lie outside the probability interval.

The witness is a finite shift case of the [nilpotent numerical radius bound of Haagerup and de la Harpe](https://www.isibang.ac.in/~soumyashant/misc/collected-works-of-haagerup/1990s/1992_The_numerical_radius_of_a_nilpotent_bounded_operator_on_a_Hilbert_space.pdf#page=2). Signed sampling also occurs in [Temme, Bravyi and Gambetta](https://arxiv.org/abs/1612.02058). The argument here supplies matching packets for every lag and carries the cost into a local measurement with a reference body. No priority claim is made.

## 3. Finite time with a body nearby

Now drop the exact polynomial premise. Use finite-dimensional unitary evolution in units with $\hbar=1$. The free Hamiltonian is a sum of independent target and spectator terms. Separate site-preserving terms from a hopping operator $K$ of norm at most $J$. The free target hopping symbol has norm at most $J_A$ uniformly and range at most $b$ sites per step. Add an arbitrary fixed Hermitian interaction $V$ supported **entirely within** contact configurations, including both endpoints of any contact mixing. There are no contact tails. The bound on $J$ excludes $V$ and site-preserving terms.

Use a product with the independent spectator. The internal target may have a static tag. The final effect $0\le E\le I$ acts on the target's internal degrees and tag, with identity on positions and spectator. From every initially occupied configuration let contact require at least $g$ hopping steps in the undirected hopping graph. A common random translation of both preparations is harmless in a jointly invariant experiment. The finite patch can then be defined relative to the spectator. This still requires the specified coherent preparation on the patch.

Multiply $K$ by a real parameter $\lambda$. Expand the final expectation from $\lambda=0$ to $\lambda=1$ through order $n<2g$. Its remainder is at most $(2J|t|)^{n+1}/(n+1)!$. Indeed the derivative of order $l$ at any real $\lambda$ is an ordered integral with $l$ commutator insertions and factor $l!$. Unitary conjugations have norm one, the commutator norm is bounded by $2J$, and the simplex has volume $|t|^l/l!$.

In every coefficient a ket path and a bra path must end at the same position configuration. If one visits contact it uses at least $g$ steps to get there. Follow the rest of that path and the other path backwards to initial support. Leaving the last contact on this combined route also requires at least $g$ steps. Motion confined inside the contact set cannot shorten either outside segment. Thus all coefficients through order $n$ are identical with and without $V$. This uses position-diagonal final readout. A detector comparing distinct positions would need a different distance argument.

Without contact the spectator cancels exactly for every $\lambda$. At fixed phase each hopping insertion contributes Fourier degree at most $b$, so the free target coefficient through order $n$ has degree at most $R=nb$. Use the packets in Section 1 at this width. Their combined reading of the interacting system differs from the **free plane-wave** expectation by at most

$$
\frac{c^{-1}(2J|t|)^{n+1}+(2J_A|t|)^{n+1}}{(n+1)!}.
$$

The first term pays for both packet remainders. The second restores the free target beyond its polynomial. Take $n\ge1$ and a ring fitting the required patch and buffer. The [30-site example](Trial.md) has a moving spectator and a strong, branch-dependent contact term.

## 4. What links the results

The starting resource is a repeatable relative phase and a local interference measurement. It need not include a way to replace the entire wave on a ring. The [control bound](Local.md) explains why the difference matters. The [scale estimate](Scale.md) connects finite hopping to a low-energy matrix pencil. The [two-gap argument](Width.md) removes independent energy origins from the comparison of those pencils.

There is a remaining experimental gap. The local theorem reconstructs specific internal expectations. To obtain **all** the required central energy gaps one must resolve the levels, their multiplicities and the cut, control frequency aliases, and compare clock rates. A dark sector or an unobserved line can change the conclusion. A single Bell return does not give this access in general. The trial shows a case where the needed reading is available. The [published scan](Evidence.md) shows why even apparently complete figures may leave a sign undecided.

The scientific target is an internal apparatus that establishes the needed spectral access and error budget under its own dynamics. The present results establish conditional kinematics. They leave open the actual microscopic carrier, its interactions, the values of masses and couplings and empirical selection of the proposed laws.
