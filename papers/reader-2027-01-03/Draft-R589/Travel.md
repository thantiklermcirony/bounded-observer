# One reader, two moving spins and a finite path

**Bounded Observer R589 · A closed, time-independent comparison between preparation and readout**  
[Finite certificate](certify.py) · [Integer transcript](certify.txt) · [Propagation](travel.py) · [Numerical sweep](travel.txt) · [Ideal circuits](triple.py) · [Circuit transcript](triple.txt)

**Result.** A qubit carried on a 257-position path can compare two directions of motion with worst-case success strictly between **99.098158% and 99.098162%** in the specified finite Hamiltonian. This includes all four sign choices, arbitrary initial joint spin states and missed arrivals. Every coupling is fixed in advance. The spins continue to evolve under the unknown law. The answer is taken at a calibrated time. One excitation travels, there is no initial entanglement between the reader and the targets, and no gate controller changes the couplings during the run.

This is a prediction of a designed model. It uses a tuned path and available contacts. It establishes neither a hardware accuracy nor a spatial speed in metres per second.

## 1. Compare a direction without remembering the spin

The independent targets have free Hamiltonian

```math
 F=s_A h_A+s_B h_B,\quad h=(\sqrt2 X+Z)/\sqrt3,\quad s_A,s_B\in\{-1,1\}.
```

Each target gets three Z contacts at equal intervals $\tau=\pi/3$. The start times at the two sites can differ by any amount compatible with the itinerary. In the ideal scheduled version, the traveller starts in the positive X state. Its zero branch leaves the targets alone. Its one branch applies Z at each contact. Read X at the end.

For one site let $Z_s(t)=e^{is h t}Ze^{-is h t}$. At the three contact times its Bloch axes are mutually orthogonal by the free two-time means in [R588](../Draft-R588/Experiment.md). The product in chronological operator order is

$$
 Z_s(u+2\tau)Z_s(u+\tau)Z_s(u)=i s I
$$

with the usual $XY=iZ$ convention. For instance the forward Heisenberg rotation has the first three axes $Z,(X+Y)/\sqrt2,(X-Y)/\sqrt2$ for positive sign. A common shift conjugates the identity. The two triples commute across sites, leaving the one branch with the multiplier $-s_A s_B$ relative to the zero branch. Thus **minus the measured X sign is the relative motion**. This compares the generators. There is no stored answer to the separate midpoint parity question of R588.

The result works on a fully mixed pair, on entangled inputs and on inputs correlated with a spectator. A single isolated triple leaves a phase on the pointer that would require a Y convention to read. Two triples give a real relative sign. Erasing the coherence between the two traveller branches before comparison destroys the signal. The [same](same.qasm) and [opposite](opposite.qasm) circuit files are scheduled controls. Local Aer checked 32 complete unitaries at several start and transit times plus 64 controls with one contact missing. These are separate from the physical clock calculation below.

## 2. Put the timing inside the motion

Let positions be $k=0,\ldots,D$. Position 0 and pointer $+X$ are prepared together. The following one-particle Hamiltonian includes both targets throughout,

$$
 H=I\otimes F+
 \sum_{k=1}^{D} g\sqrt{k(D+1-k)}
 (|k\rangle\langle k-1|\otimes V_k + |k-1\rangle\langle k|\otimes V_k^\dagger).
$$

Here $I$ also covers the pointer in the first term. On six marked edges $V_k$ applies the relevant target Z on the one branch only. Elsewhere it is identity. The marks do not depend on $s_A,s_B$. A site can meet three separated positions on the route, as with repeated passes beside it. The motion is nearest neighbour **in path order**. Its physical embedding and availability of this conditional hopping are assumptions.

Choose $G>0$ for the transit interval in units of $\tau$, and

$$
 T=(5+G)\tau,\quad g=\pi/(2T),\quad
 t_j/\tau=(1/2,3/2,5/2,5/2+G,7/2+G,9/2+G).
$$

Mark edges $\lceil D\sin^2(g t_j)\rceil$ when distinct. At $T$ measure X if the reader is at $D$, and otherwise give a fair answer, or count half a point. All formulas include this fallback. For $G=2,D=256$ the marks are 4, 28, 73, 184, 229, 253. The Hilbert dimension is $257\times2\times4=2056$. The physical time is $7\pi/3$. The norm of the hopping is $gD$ by the gauge below. At fixed $T$ a longer path costs more energy bandwidth. Rescaling the **entire** Hamiltonian down by a factor slows the targets and the reader by the same factor.

## 3. Why the path converges to three contacts at each site

On the zero branch the path is the symmetric subspace of $D$ independent flips $g X$. The off-diagonal matrix element between consecutive normalized uniform weight classes is $g\sqrt{k(D+1-k)}$ by counting the edges joining them. Starting at zero, the amplitudes at time $u$ are

$$
 \chi_k(u)=\sqrt{\binom Dk}(-i\sin gu)^k(\cos gu)^{D-k}.
$$

The arrival at $T$ is certain on this branch. On the one branch conjugate by the position-dependent product of the contact gates through that position. It removes the gates from the hopping and turns $F$ into $F_k$ conjugated by that product. The total product at the destination is $Z_A Z_B$. Use the same frame for the ideal scheduled controls, whose conjugated field $`F_*(u)`$ changes at the six contact times.

Compare exact evolution in this frame to the free clock state times the ideal controlled data evolution. The residual in the differential equation is $`(F_k-F_*(u))\chi_k`$ on each position, acting on the ideal data. By the triangle inequality its norm is at most

$$
 2\sqrt{2/3}\sum_j\sqrt{\Pr[\text{clock on the wrong side of edge }j]}.
$$

Indeed each discrepant crossing can only change the transverse term of its target by $2\sqrt{2/3}$. Even if several crossings are wrong the sum is an upper bound. The clock probability here belongs to the comparison solution. It is not obtained by measuring position along the path.

For $K$ binomial with success probability $p=\sin^2(gu)$ the wrong-side event is a tail past proportion $q=\sin^2(g t_j)$. Exponential Markov applied to $\exp(\lambda K)$ and optimized on the appropriate side gives $`\exp[-D\,D_{\rm KL}(q\Vert p)]`$. The integer ceiling ensures the same bound on both sides of the threshold. Jensen's inequality applied to the two-outcome likelihood ratio gives

$$
 D_{\rm KL}(q\Vert p)\ge -2\log(\sqrt{pq}+\sqrt{(1-p)(1-q)})
 =-2\log\cos(g(u-t_j))\ge g^2(u-t_j)^2.
$$

Endpoints follow by limits. Integrating the residual against the exact unitary evolution therefore bounds the one-branch output vector error by $12\sqrt{2/3}\sqrt{2\pi/D}/g$. At time $T$, let $W_0,W_1$ be the two isometries from the spin space into position and spins, and let $\sigma=-s_A s_B$. Since $W_0$ ends at $D$, the endpoint rule scores

```math
 Q(\psi)=\frac{1+\sigma\,\mathrm{Re}\langle W_0\psi,W_1\psi\rangle}{2}
 =1-\tfrac14\|(W_1-\sigma W_0)\psi\|^2.
```

The comparison solution gives $\sigma W_0$ after undoing the gauge. Thus $1-Q\le 48\pi/(g^2D)$. The estimate proves convergence but is loose enough to give no useful number at $D=256$. The finite calculation is necessary.

## 4. Finite bound by integer arithmetic

Only $s_A=s_B=+1$ needs enclosure. Conjugating a target by Y flips its generator and reverses the sign of its three active hopping gates. Multiplying the position states by a sign after each of those three edges removes the hopping changes, introducing one minus sign at the end. This cancels the change of $\sigma$ in the score. Hence all four score operators are unitarily equivalent. The numerical sweep checks them separately.

The [integer verifier](certify.py) fixes the six edge indices given above as the device definition. The result for those indices is independent of the quantile approximation. Let $W$ be the last four rows of $W_1$ and $V=(-i)^{256}e^{-iTF}=e^{-iTF}$ the nonzero block of $W_0$. Then the score matrix is

$$
 A=I/2-(V^\dagger W+W^\dagger V)/4.
$$

Its least eigenvalue is the worst score, also for arbitrary spectator systems since every reduced spin state is a density matrix.

The verifier bounds errors as follows.

1. Enclose $\pi$ by Machin's identity and rational alternating arctangent bounds. Form integer approximations to $TH$ on the active branch and $TF$ on the reference branch, scaled by $10^{16}$. The diagonal and off-diagonal spin coefficients use multiples of $\pi\sqrt{49/27}$ and $\pi\sqrt{98/27}$. The hops have magnitude $\pi\sqrt{k(257-k)}/2$. Integer square roots round down each nonnegative magnitude. Absolute row sums of errors are below $10^{-15}$, allowing six roundings including the doubled diagonal. The symmetric operator errors satisfy the same bound. Duhamel's integral transfers it unchanged to the unit-time propagators.
2. The approximant matrices after removing the scale have row norm at most 427, checked explicitly. For each launch column compute the degree 1240 Taylor sum by repeated multiplication and division, retaining real terms and applying the cycle of powers of $-i$ on accumulation. The exponential remainder on a Hermitian argument has norm at most $427^{1241}/1241!<10^{-17}$ by the integral form along the imaginary axis.
3. Each division in the recurrence floors at scale $10^{230}$, adding norm error at most $33/10^{230}$ since there are at most 1028 real entries in one column. Each perturbation affects the sum by a factor at most $\exp(427)<3^{427}$ because the subsequent denominators grow at least factorially. The total per column is below $10^{-17}$. All three error inequalities are checked by integers. Four columns therefore give block errors below $3\cdot10^{-15}$ each, hence score operator error below $10^{-13}$ by the contraction bounds for the exact blocks.
4. Apply the leading-principal-minor criterion to the integer-scaled Hermitian score minus a scalar. At 0.99098159 all four signs are positive. At 0.99098161 the determinant is negative. The [transcript](certify.txt) records both. Widening each endpoint by $10^{-8}$ more than covers the preceding errors.

The comparison gives **$0.99098158<\lambda_{\min}(A)<0.99098162$**. It is independent of the [floating-point method](travel.py), which uses a Chebyshev expansion with dense diagonalization controls for small paths. The integer verifier is ordinary Python with a written error proof. It has not been formalized in Lean.

## 5. What can go wrong?

| Edges, $G=2$ | Worst score over all spin states and signs, numerical |
|---:|---:|
| 12 | 45.85% |
| 32 | 81.71% |
| 64 | 90.22% |
| 128 | 97.69% |
| 256 | 99.09816% |
| 512 | 99.83% |

At 64 edges removing any one contact takes the mixed-input score averaged over signs to one half. A 5% early read at 128 edges lowers the worst score to 70.56%. Accepting the final three positions raises that particular score to 80.73%. At 10% early the wider window is actually worse. [Full timings and failures](travel.txt). These examples are not a monotonicity theorem.

The Hamiltonian supplies its own schedule of contacts. It still uses a launch, a prepared pointer, an output port and a terminal time. A detector that latches and reports its answer without an externally chosen stopping time remains a separate task. The path uses strong programmed links with no derivation from the free motion of the spins. It does not license instantaneous information at a distance.

Background includes [engineered perfect transfer](https://arxiv.org/abs/quant-ph/0309131), [ancilla measurements of multi-time products](https://arxiv.org/abs/1401.2430) and [finite autonomous clocks](https://arxiv.org/abs/1607.04591). The calculations here address the unknown-sign family while the target fields remain on.
