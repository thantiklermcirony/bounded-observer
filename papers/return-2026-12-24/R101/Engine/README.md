# A reader that pays for its own clock

[R101](../README.md) · [Gravitational constraint](../Choice/README.md) · [Original game](../../R100/Delay/README.md) · [Lean](Engine.lean) · [Simulation](check.py) · [Results](results.txt)

**Question.** Can the matter that runs a clock also carry the signal, store the clue, choose a measurement and leave a scored result, while its full energy operator enters one gravitational constraint?

**Conditional answer.** Yes in a homogeneous stiff matter model. A finite device uses seven transitions. All costs in the stipulated matter operator are retained. Its spectrum also controls the relational volume. There is no replacement of the device by its mean energy, and no outside sequence of pulses. The label of a completed run and the joint chance of completing and winning can be different by nearly three orders of magnitude across the three candidate curves at a common density.

This idealization specifies the gravitational clock, apparatus, homogeneous scaling, prepared state and a final reading at a specified density fraction. It is a mathematical existence proof within that sector. A device physically triggered by density, a protected permanent output, spatially localized stress and an explanation of the initial preparation would be further requirements.

## 1. Selecting a matter generator from a deadline

Use the constraint $D-\gamma P_x^2=0$ in [Choice](../Choice/README.md) with $\gamma=6\pi G$. The Hamiltonian in the clock coordinate is $\sqrt{D/\gamma}$. Give a cursor positions $0,\ldots,N$. Put a unitary $T_j$ on each forward step $j-1\to j$ acting on the registers. Adjoints act on the reverse steps. Let $J$ be a real symmetric tridiagonal matrix with strictly positive off-diagonal entries. Define $L_0=I$, $L_j=T_j L_{j-1}$ and $L=\sum_j |j\rangle\langle j|\otimes L_j$. The complete matter coefficient is

```math
D=\gamma L(J\otimes I)L^\dagger,\qquad
\psi(x)=\sum_j\langle j|e^{-ix\sqrt J}|0\rangle\,|j\rangle L_j|\mathrm{blank}\rangle .
```

Thus $D$ is a fixed operator with precisely the specified nearest cursor transitions. The second formula follows by spectral calculus. Conditional on each position the data carry exactly the corresponding prefix of operations. No position measurement during the motion is assumed.

**A sharp constraint.** Suppose arrival at $N$ must be certain at $\tau$ and $\sqrt{\lambda_0}\ge r>0$ for the lowest eigenvalue of $J$. The least possible largest eigenvalue is

$$
\lambda_N=(r+N\pi/\tau)^2.
$$

At equality the whole scalar Jacobi matrix is unique for the chosen positive sign convention. This selects the clock couplings given the path, deadline and floor. It leaves every choice of gates $T_j$ open.

**Proof.** The endpoint is cyclic by the nonzero successive hoppings, so eigenvalues are simple and endpoint amplitudes nonzero. For increasing eigenvalues $\lambda_i$ the corner resolvent has numerator the product of hoppings and denominator $\prod_j(z-\lambda_j)$. Its residues show that the products of the two endpoint eigenvector components alternate signs. Perfect arrival requires equal endpoint magnitudes mode by mode and matching phases after evolution. Consecutive square roots therefore differ by positive odd multiples of $\pi/\tau$. At equality every gap is minimal. The normalized weights of the first site must be

$$
w_i\ \propto\ \frac{1}{\prod_{j\ne i}|\lambda_i-\lambda_j|}.
$$

Conversely orthonormalizing $1,\lambda,\ldots,\lambda^N$ in this positive weighted measure gives a unique tridiagonal matrix for multiplication by $\lambda$ with positive hoppings. The last normalized polynomial takes alternating values $\pm1$ at the nodes. Its orthogonality follows because $\sum_i p(\lambda_i)/\prod_{j\ne i}(\lambda_i-\lambda_j)=0$ for all polynomials of degree below $N$, by interpolation. Hence the two endpoint magnitudes agree and the gap rule produces perfect transfer. This adapts the established [inverse construction of Vinet and Zhedanov](https://arxiv.org/abs/1110.6474) to a square-root clock. Related square spectra appear in [mass-spring chains](https://arxiv.org/abs/1910.01379).

**Important limitation.** The reduced generator generally has long-range entries. Two successive nonzero couplings of a tridiagonal generator yield a nonzero second-neighbour term in its square. Thus a connected path with at least three sites cannot be tridiagonal both before and after that square. The ordered prefixes are encoded in a coherent history. They do not prove that the cursor follows a classical step-by-step trajectory.

## 2. The complete register

Use $N=7$, $r=2$, $\tau=\pi$. The dimensionless eigenvalues of $J$ are $4,9,16,25,36,49,64,81$. The [exact recurrence](check.py) gives diagonal entries $(43,67,83,91,91,83,67,43)/2$ and squared hoppings $(595/4,315,1755/4,484,1755/4,315,595/4)$. On the launch state $\langle D\rangle/\gamma=43/2$ and $\langle D^2\rangle/\gamma^2=611$. The variance is positive and both moments are conserved throughout. In each matter energy mode the volume at fixed density depends on that mode's energy. For this ensemble $\langle V^2\rangle=(43/2)\gamma/(\rho_c y)$.

An additive charge counts excitations, distinct from the generator $D$. A takes values 0,1 and the phase reference R takes 0,1,2. A reservoir F takes 0 through 3. Restrict to $A+R+F=3$, with six basis states. Five neutral bits store the source, B, the prediction, C and a win flag. The cursor and matter registers have dimension $8\times6\times32=1536$. Every gate acts inside the charge sector. They can be extended by identity on its complement. The three-charge preparation is supplied. This accounting does not equate the charge with the gravitational energy or charge a cost for designing the apparatus.

| Step | Operation |
|---|---|
| 1 | Form a balanced source superposition on the first neutral bit. Keep its orthogonal labels inaccessible to the predictor. |
| 2 | Conditional on the source, prepare the charged register from $|0,0,3\rangle$ using a reflection. Its six amplitudes are the signal amplitudes $(2,1)/\sqrt5$ or $(1,2)/\sqrt5$ tensored with three equal reference amplitudes, with F fixed by the total. |
| 3 | Write the clue B from the same source by a controlled rotation, correct with probability $4/5$. |
| 4 | Use B to choose the two-charge-sector rotations of [R100](../../R100/Cost/README.md). In each interior A+R sector use rows $(3,s),(-s,3)$ divided by $\sqrt{10}$ for clue $s=\pm1$. Endpoints stay put. |
| 5 | Copy the resulting A charge into the neutral prediction register. |
| 6 | Write the independent target C conditional on the source with the same probability $4/5$. |
| 7 | Toggle the win flag exactly when the prediction equals C. |

The accessible A,R state at the end of preparation, after tracing F, equals a common charge twirl of the original qubit and a fixed uniform reference. The twirl is an input-independent channel. Every early measurement on A,R therefore pulls back to an early measurement on the original qubit. No predictor can see F, the source or the target, or change the clue. The controlled B operation and reading C are equivalent to fixed sign measurements for these final diagonal probabilities. Measuring B or C more generally changes the game.

At completion the interior sectors of total weight $2/3$ yield $913/1250$ success and the endpoints $17/25$, for a total $446/625$. This exceeds the original early bound $89/125$. All resource costs for the late reader are those of the specified model. The early benchmark is an ideal upper bound without a matching timing cost.

## 3. One comparison at a fixed density

Start at maximum density on the expanding branch and ask for the joint record at $y=\mathrm{sech}^2\pi=0.0074419501\ldots$. In each case $z=\pi$. Use the same dimensionless matrix and the same weak-density and peak-density calibrations.

| Tail $q$ | Clock $x$ | Completion | Completion and win |
|---:|---:|---:|---:|
| 0 | 3.141593 | 1.000000 | 0.713600 |
| $-1/3$ | 2.012134 | 0.105367 | 0.075190 |
| $+1/3$ | 4.952588 | 0.002107 | 0.001503 |

These are predictions for hypothetical preparations. Measuring wins only among completions erases the entire distinction. At $q=0$, for clock error at most $0.01$, rotate out the middle frequency. The real part of each contributing phase is at least $1-(7/200)^2/2$, so completion is at least $1-(7/200)^2$. Even charging every unfinished run as a loss gives at least **0.71272584** for a joint win. [Lean](Lean-log.txt) checks the gap sum, equality case, energy floor calculation, score and final margin, and the three-site obstruction. [A linked proof](../Link/Link.lean) combines the stated reduction with R100's upper bound. The conversion from dynamics to this window and the spectral construction are written mathematics.

**Two failed shortcuts.** Replacing the square root by its tangent at the mean energy gives 65.14% completion at $\pi$. A chain designed with equally spaced $D$ at the same endpoints gives 64.32%. The exact design gives 100%. The simulation tests the complete 1,536-state action, using the unitary block structure for efficiency. All these numbers concern the chosen device. The construction does not show that nature imposes the deadline or this choice of reference, or that ordinary local quantum field theory has this homogeneous matter Hamiltonian.
