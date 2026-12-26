# A gravity comparison with 768 two-level tags

**Daniel John Murray · The Bounded Observer · R228 · Mathematical experiment for independent review**

[Guide](README.md) · [Interval calculation](certify.py) · [Results](certify.txt) · [Gravity equations](Gravity.md) · [Limits of the readout](Recoil.md)

Can a fixed amount of recording matter discriminate two laws governing its own expansion? In a specified classical gravity and quantum mean-source model, yes. The strongest detector here has no separate clock. A dependence of its energy levels on the local density ends the write. It needs no spatial register, time derivatives of the records, inspection during the run or infinite ensemble.

This is a **binary model comparison**. It does not identify an arbitrary law. The bit budget counts the sampled two-level tags. A continuum fluid, a known interaction function, prescribed initial conditions and a final reader are still supplied. The laws, apparatus and nuisance range were selected in this analysis. There is no observational data set.

## 1 · Two families rather than two known trajectories

Use the homogeneous three-torus, canonical waves, number current, metric signature and sign conventions of [Gravity §1](Gravity.md). In units with $c=\hbar=1$, choose dimensionless $\kappa=m=\lambda=\mu^2=1$, $b=3/10$ and $n_0=1/2$ for the computation. Use either

$$
 E:\ f(R)=R,\qquad F:\ f(R)=R-R^2/10 .
$$

For the second law set $q=f_R=1$ and $\dot q=0$ initially. Both obey the same initial energy constraint with $h=I$ and $K=H I$ on the expanding branch. The four amplitude classes are the two homogeneous components $a,b_1$ and the triplets of paired modes $x,z$ at the three coordinate covectors and their three pairwise sums. Initial amplitudes are $(1,3/5,2/5,2/5)$. Initial velocities are

```math
 \dot a=1/4,\qquad\dot x=0,\qquad
 \begin{pmatrix}\dot b_1\\\sqrt3\,\dot z\end{pmatrix}
 =
 \begin{pmatrix}\cos\gamma&-\sin\gamma\\\sin\gamma&\cos\gamma\end{pmatrix}
 \begin{pmatrix}-0.18\\0.2\sqrt3\end{pmatrix}.
```

Allow $\gamma$ anywhere in $[-1/5,1/5]$ radians, **independently in each family**. This preserves total kinetic energy, spatial stress and initial momentum density. The waves subsequently evolve differently. Other initial conditions and parameters are held fixed. Allowing a different initial scalar, unknown density law or arbitrary gravitating matter defines a different discrimination problem.

## 2 · Stop writing when the material expands

The material carries one qubit per particle. Let $P$ project onto its second level. Put $u=(n_0/n)^{1/3}$ and define $W_j(u)$ to be one until $u=j/16$, then $1-3s^2+2s^3$ with $s=16u-j$ up to $s=1$, then zero. Choose the energy per particle

$$
 e=m+b n^{1/3}+\lambda |\Phi|^2
 \left[\tfrac12 I+ W_{23}(u)(P-\tfrac12 I)\right].
$$

The angular factors of each pair sum out in $|\Phi|^2=a^2+b_1^2+3(x^2+z^2)$. A single common projector couples to this sum. The gap is positive or zero, and both levels have nonnegative interaction energy. The constant $n_0$ in this device is a **material calibration** set to the initial density. It does not follow from boundedness.

Prepare each tag in the equal coherent superposition with a common phase convention. All the Hamiltonians commute with $P$. The mean excited occupation stays $1/2$. The interaction in the expectation of $e$ is exactly $\lambda|\Phi|^2/2$. Its field derivative sources each wave by $\lambda n\Phi_i$. The extra pressure from $n^2\partial_n W_{23}$ vanishes since it multiplies the mean of $P-I/2$. The density and pressure, energy exchange and spatial stress are therefore precisely those of [Gravity §1](Gravity.md). Both the wave source and gravity include the material. Removing the old canonical counter leaves those mean equations unchanged.

While the expansion $\Theta$ is positive, $du/dT=u\Theta/3$. The stored relative phase has magnitude

```math
 \theta=\int_1^{3/2} W_{23}(u)\lambda|\Phi|^2 \frac{3\,du}{u\Theta}.
```

The two levels are degenerate after $u=3/2$ for the remainder of the verified run. A measurement then has no level-dependent energy in this Hamiltonian. A future recontraction, decoherence or additional coupling would need separate treatment. The phase is a proper-time integral taken by the material. No prescribed event at a particular proper time switches it off.

## 3 · Decision and error

The interval calculation encloses **every** allowed preparation in each row. The final rate uses the same units as the initial data.

| Law | Phase for zero rotation | Enclosure of all phases | $dT/du$ at $13/8$ |
| --- | ---: | ---: | ---: |
| $E$ | 0.969537679 | (0.96, 0.98) | (0.85, 0.88) |
| $F$ | 1.184789744 | (1.17, 1.20) | (1.33, 1.36) |

Allow an additional absolute phase error of at most 0.01 radian per tag, including analyzer offset. This is an error **on the final phase**. A perturbation of the coupled evolution must first be shown to meet it. Measure in the basis containing the prepared state advanced by 0.97 radians. Call the orthogonal outcome a click. The overlap of the normalized equatorial states is $(1+e^{i\Delta})/2$, so a click has probability $\sin^2(\Delta/2)$.

* Under $E$ the probability is at most $\sin^2(0.01)<10^{-4}$.
* Under $F$ it is at least $\sin^2(0.095)>0.00899$. All relative phases stay on the increasing branch in magnitude.

**Read 768 tags. Choose $F$ on the second click, otherwise choose $E$ at the end.** The tally only needs states zero, one and two or more. The final reader needs access to all sampled tags and a common analyzer convention. Assume independent binary readouts conditional on the history and phase offsets. The probabilities can differ between tags.

Under $E$ the false alarm probability is at most $\binom{768}2 10^{-8}<0.003$ by counting pairs. Under $F$, increasing any click probability can only reduce the probability of at most one click. At $p=0.00899$ this gives

$$
 (1-p)^{767}(1+767p)<0.0078 .
$$

Thus the larger conditional error is below **0.78%** across the specified parameter range. No prior over laws or rotations enters. This does not assign a probability of truth to either theory. The count is sufficient for this design. Optimality has not been proved.

[Lean](Record.lean) proves the bounds from independent-trial recurrences, including different probabilities per read. The phase enclosures and trigonometric comparisons rely on [interval arithmetic](certify.py). The many-body state, gravitational equations and numerical integration are outside the Lean proof.

## 4 · Does the system contain that many particles?

The answer depends on its size. Enlarging an ensemble at fixed calibration, volume and geometry would quietly change the source. Instead consider a family indexed by $s>0$ in gravitational length units with $\kappa=1$ fixed. Retain the same dimensionless coordinates, amplitudes and mode labels. Make the replacements

$$
 T\mapsto sT,\quad h\mapsto s^2h,\quad K\mapsto K/s,\quad
 n\mapsto n/s,\quad n_0\mapsto n_0/s,\quad
 \lambda\mapsto\lambda/s,\quad m\mapsto m/s,\quad
 \mu^2\mapsto\mu^2/s^2,\quad b\mapsto b/s^{2/3}.
$$

The coefficient of $-R^2$ scales as $s^2$ in $F$. The trace, density and each pressure scale as $s^{-2}$, $q$ stays unchanged and each frequency squared scales as $s^{-2}$. The constraints and evolution therefore hold in the rescaled family. The switch and final phases are invariant. This changes dimensionful material parameters in fixed gravitational units. It is a construction of compatible models, **not** permission to dial the size of a given laboratory while retaining its constants.

Take a torus of coordinate periods $2\pi$ and a comoving cube of side $d=2\pi/128$. Its count is $s^2d^3/2$. For 768 particles choose $s=\sqrt{1536/d^3}\simeq3603.63$. The whole torus then has $768\cdot128^3$ particles in this continuum accounting. Correlating the count with a squared length follows from this family of solutions. It establishes no universal area bound on information. [The general count identity](Count.md) explains which combinations of quantities a recorder could independently infer.

The remaining coordinate reach from $u=3/2$ to $13/8$ is bounded below in every direction by

```math
 \int_{3/2}^{13/8}
 \frac{3\,du}{u\Theta\sqrt{\lambda_{\max}(h)}}>0.06 .
```

Here the eigenvalue uses the chosen initial coordinate basis solely to bound the size of a causal region. The furthest corner of the cube is $`\sqrt3\,d/2<0.043`$ from its centre in the same coordinates. A light-speed path can follow the straight coordinate line at the allowed instantaneous speed. This checks causal access. It does not supply a channel of finite bandwidth, error correction, energy for reading, an assembly history or a theory of discrete matter on top of the continuum. The gravitational calculation includes the fluid carrying the record, not the full logistics of its later collection.

## 5 · The earlier design failed, and why it matters

For comparison keep the original material counter $dt/dT=\lambda a^2$ and put the other thirteen components on one projector with weight $G(t)$ in place of $W_{23}$. Use $\sum_{i>0}\Phi_i^2$ in this interaction and retain the reference energy of [Gravity §1](Gravity.md). A negative weight swaps the level order. For $|G|\le1$ both interaction energies remain nonnegative. Equal occupations cancel the mean force on the counter. The phase is now $\int G(t)\sum_{i>0}(\Phi_i/a)^2dt$.

The apparent solution $G=W_{10}$ has a decisive defect. For $E$ at zero rotation the phase is 0.753697282 to nine places. For $F$ the two rotations $-0.121468392$ and $-0.121468391$ bracket that same phase with opposite errors. The interval calculation verifies the inequalities and regularity across the intervening angles. Continuity then gives an **exact** match. No number of copies of that one final tag distinguishes this pair.

Using $G=(6W_{10}-13W_6)/7$ gives early and late readings opposite signs. Its range lies in $[-1,1]$. The two phase ranges are now $(-0.27635,-0.27400)$ and $(-0.28170,-0.27935)$ respectively. This uses a single tag. The two integrals in the code are an arithmetic decomposition. Measuring the equatorial quadrature whose mean is the sine of the offset from $-0.27785$ gives opposite signs and magnitude above 0.00129 even after errors of 0.0002 radian. The mean of $2^{22}+1$ independent signs has wrong sign with probability below 0.031 by the exponential bound $`\exp(-N\,0.00129^2/2)`$. This bound follows by bounding the second derivative of each centred log moment generating function by one, then optimizing the exponential moment. This comparison uses a different instrument, phase tolerance and statistic. The count difference does not establish a universal efficiency ratio.

## 6 · How to check the enclosures

[The code](certify.py) uses real balls and truncated power series. See the [python-flint arithmetic documentation](https://python-flint.readthedocs.io/en/latest/arb.html). The enclosure proof uses the following reduction.

By permutation symmetry, the two eigenvalues of $h^{-1}$ are $i_+$ along $(1,1,1)$ and $i_-$ on its orthogonal plane in the initial basis. Let $d_K=K_+-K_-$, $c=n^{1/3}$ and $p=\dot q$. Set $S_+=i_+(x^2+4z^2)$, $S_-=i_-(x^2+z^2)$. Then

```math
 \begin{aligned}
 \dot i_+&=-2i_+(\Theta+2d_K)/3,&
 \dot i_-&=-2i_-(\Theta-d_K)/3,\\
 \dot\Theta&=-[R+(4\Theta^2+2d_K^2)/3]/2,&
 \dot d_K&=(S_+-S_--p d_K)/q-\Theta d_K,\\
 \dot c&=-c\Theta/3,&\dot q&=p.
 \end{aligned}
```

In $E$, $R=-\tau$ and $p=0$. In $F$, $R=5(1-q)$ and $\dot p=(\tau+R)/3-\Theta p$. The trace $\tau$ is given in [Gravity §1](Gravity.md). Each wave satisfies its second-order equation there with spatial frequency squared $0,0,(i_++2i_-)/3,(4i_++2i_-)/3$ respectively. All right sides are multiplied by $dT/du$ or $dT/dt$. The second dilution integral is an unused diagnostic. Only the integral closing at $u=3/2$ enters the 768-tag decision.

For each step $h_s$ from initial enclosure $Y$ at argument $t_0$, the code finds a box $B$ satisfying

```math
 Y+[0,h_s]\,F([t_0,t_0+h_s],B)\subset\mathrm{int}\, B.
```

A first exit is impossible by integration. The positive divisors are checked on the box. Smoothness on each gate segment and boundedness then give continuation through the step. All gate joins are step boundaries. For the degree $k-1$ Taylor polynomial, coefficient $j+1$ of the solution is coefficient $j$ of the right side divided by $j+1$. The same recursion with any time and state in the whole step box encloses the coefficient of degree $k$ for the Lagrange remainder. Horner evaluation with this final interval advances $Y$. The subsequent step takes the previous endpoint enclosure as its starting set.

The dilution calculation covers the full rotation interval with 48 boxes per law, order 12 and step $1/32$. The counter comparison uses 128 boxes per law at order 11 and the same step. Separate narrow evaluations use order 16 at step $1/64$. The conclusions use interval comparisons, not the displayed rounded midpoints. They depend on correct implementation of the reduced equations and the underlying arithmetic library.

## 7 · What would break it?

A common phase drift, changed density thresholds, loss of coherence, unmodelled gravitating sources or correlated errors can close the separation. If the tag is exactly mixed, its final density matrix is unchanged and these phases cannot be read at all. The calculation treats gravity, waves and the fluid as responding to expectation values. Sector-dependent pressure or field feedback remains a separate problem. [Recoil](Recoil.md) demonstrates why replacing a quiet mean with a quiet operator is consequential.

Even with this instrument, two laws arbitrarily close in the family of [Gravity §6](Gravity.md) need not be distinguishable. There, the proper-time histories of $h,A,n$ differ by $O(\alpha)$ on a fixed regular interval. The density switch is Lipschitz on that range, and both histories finish writing before a common endpoint chosen slightly later than the Einstein closure. Their integrated phases thus differ by $O(\alpha)$. The absolute overlap of two one-tag states is $|\cos(\Delta\theta/2)|$. For $N$ product tags it is its $`N`$th power. On the span of two pure states the difference of the projectors has eigenvalues $\pm\sqrt{1-|\langle a,b\rangle|^2}$. Any effect between zero and the identity can separate the outcome probabilities by at most this positive eigenvalue. Here that is at most $`\sqrt N\,|\Delta\theta|/2`$. Keeping a fixed nonzero separation for this instrument as $\alpha$ decreases therefore needs at least order $\alpha^{-2}$ product tags. An exactly known functional law and an operationally distinguishable law are different demands.
