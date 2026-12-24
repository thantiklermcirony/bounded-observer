[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R103/Delay/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# What writes the time into a clock with fixed total energy?

[R103](../README.md) · [Calculation](../../../../papers/observation-2026-12-24/Inside-R103/Delay/check.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R103/Delay/results.txt) · [Earlier homogeneous clock](https://github.com/thantiklermcirony/bounded-observer/blob/971555ab80befa53dc4dec4a5db85d62d68847a5/papers/return-2026-12-24/R101/Engine/README.md)

**A storage test and a writing test answer different questions.** A clock made of eight positive-energy carriers can store an angle without changing their total free energy. If that free energy is the entire generator, waiting will never write the angle. What can do it is a difference between the rates at which the parts advance.

Here we put one such interaction into the homogeneous constraint used in R101. At a specified density a reader can tell which of nine relative delays occurred. The source raises the mean matter coefficient in this construction. We can calculate how much. The homogeneous constraint by itself does not prescribe a difference in clock rates.

## 1. The frozen clock

Take eight registers with momenta alternating $+k,-k$ in a fixed direction. Use masses $m_j=2+j$ in units where $c=\hbar=1$, for $j=0,\ldots,7$. Basis state $|j\rangle$ of the code assigns these masses to the registers in cyclic order, starting with $m_j$ in the first. We assume that coherent exchange among the assignments is allowed. For every basis state

$$
E_j=\sqrt{m_j^2+k^2},\qquad
\Omega=\sum_{j=0}^7 E_j,\qquad P_{\rm tot}=0.
$$

Here $E_j$ is the positive energy of the first register and $\Omega$ is the total free energy. Sector degeneracy means that any operation within the code commutes with the total free energy and momentum. It says nothing about how easily one could implement that operation.

If the only generator is $\Omega I$, then every initial density matrix remains unchanged. No measurement distinguishes different waiting times. More generally, suppose the code stays in an exact eigenspace of the **full** reduced generator throughout. The very same conclusion follows from its scalar action. In a joint stationary state, conditioning one subsystem on a reading of another can still reveal correlations. The no-change statement concerns the unconditional orbit under that generator.

## 2. A source that writes an angle

Start the code in $\sum_j\sqrt{w_j}|j\rangle$ with the R101 endpoint weights

$$
w=(884,3094,4760,4250,2380,833,168,15)/16384.
$$

The code is initially independent of a neutral nine-state source. Use a uniform mixture of its labels $\ell=0,\ldots,8$. No timing angle appears in the input amplitudes. The source controls an extra rate $a_\ell=2\ell/9$ on the first register. Concretely add the time-independent coupling $a_\ell E$ where $E=\mathrm{diag}(E_j)$ in the code. It preserves the free charges. If all eight registers felt the same extra rate, the shift would instead be $a_\ell\Omega I$. Every such common shift gives the same code predictions as no shift.

Use the R101 positive-frequency branch $i\partial_x\psi=\sqrt{D/\gamma}\psi$, with $\gamma=6\pi G$. Its eight-position cursor has $K=\sqrt J$, eigenvalues $2,\ldots,9$ and $e^{-i\pi K}|0\rangle=-|7\rangle$. Let $T$ be a fixed unitary measurement basis change, independent of the source. Set $L$ equal to the identity on cursor positions 0 to 6 and to $T$ on position 7. The Hamiltonian and matter coefficient on source block $\ell$ are

$$
H_\ell=L[(K+\Omega I)\otimes I + a_\ell I\otimes E]L^\dagger,\qquad D_\ell=\gamma H_\ell^2 .
$$

Use the direct sum over source labels for one static system. The source label itself is conserved and assumed to have no further energy splitting. The full generator remains positive. This is an additional dimensionless matter model. The use of mass-shell frequencies as couplings to the homogeneous clock is stipulated. We have not derived a stiff homogeneous equation of state for a gas of eight particles.

On the expanding branch at $q=0$, launch at $x=0$ and compare at $x=\pi$, a density fraction $\mathrm{sech}^2\pi$. Commutativity in the undressed frame gives the exact final state

```math
-e^{-i\pi\Omega}|7\rangle\, T|\psi_\ell\rangle,\qquad
|\psi_\ell\rangle=\sum_j\sqrt{w_j}\,e^{-iE_j\phi_\ell}|j\rangle,\qquad
\phi_\ell=\pi a_\ell=2\pi\ell/9.
```

This expression comes from exponentiating the static generator. It measures integrated excess rate in $x$ units. At rest the masses differ by one unit and this gives precisely the nine angles of R102 up to a common phase. In motion the gaps become unequal. Here the source parameter remains the same even when the output phases no longer form a uniform ladder.

The source distribution is a calibration choice. Neither a physical derivation of the rates nor nine equally spaced gravitational redshifts is being claimed. The reference case below sets $a_\ell=0$. A nonzero common shift would also give zero angle score but would change the matter budget.

## 3. Where the extra energy appears

Compute the launch expectation in the common initial cursor and code state. The R101 first-site spectral weights of $K$ are the same $w$ used in the code. For fixed $\ell$,

$$
\frac{\langle D_\ell-D_0\rangle}{\gamma}
=2a_\ell(\Omega+\langle K\rangle)\langle E\rangle
+a_\ell^2\langle E^2\rangle.
$$

The change is positive for every nonzero source setting here. Both expectations are conserved within their respective evolutions. This compares two prepared sectors. There is no increase of energy during a run.

| $k^2$ | Total free energy | Mean $D/\gamma$ with no shift | Mean $D/\gamma$ over the nine source settings |
|---:|---:|---:|---:|
| 0 | 44 | 2349.214 | 2756.695 |
| $65/3$ | 58.961 | 4022.790 | 4804.875 |

In R101's relational volume prescription $\langle V^2\rangle=\langle D\rangle/(\rho_c y)$ at density fraction $y$. Thus the source can also change the volume distribution. A reader with direct access to the source, matter spectrum or volume could have side information. We restrict the readout to the code in the next calculation. The difference above is the cost in this specific operator, with its chosen zero and sign. It gives no universal energy lower bound.

## 4. Optimal readout for the actual moving spectrum

Score the estimate $\hat\phi$ by $\cos(\hat\phi-\phi_\ell)$ and average over the nine labels. Form the matrix

$$
M=\frac19\sum_\ell e^{i\phi_\ell}|\psi_\ell\rangle\langle\psi_\ell|.
$$

The optimal score is $`S=\|M\|_1`$, the sum of singular values. Indeed, the first moment $B$ of any angle measurement is a contraction. Cauchy–Schwarz on the positive effects bounds the modulus of its matrix element between any two unit vectors by one. The score is $`\mathrm{Re}\,\mathrm{tr}(B^\dagger M)`$, bounded by the trace norm. For $M=U|M|$ extend its polar isometry to a unitary $U$. A spectral measurement of $U$, reporting its eigenvalue phases, attains the bound. Use the corresponding basis change for $T$ above. This reasoning also applies to a subnormalized ensemble.

At rest $M$ has just one nonzero subdiagonal since the nine input phases are uniform and the ladder has eight levels. For $k\ne0$ the same cancellation need not hold. A discrete Fourier readout with zero phase offset, optimal at rest, then scores only **0.469941** for $k^2=65/3$. Recalibrating the reader raises this to **0.860575**. This is a change in the reader for the same moving source.

## 5. Can a classical record imitate it?

On separate trials ask whether a supplied basis state was level zero, hiding which question will be asked until after storage. As in R102, a classical-only memory permits a joint measurement with preset answers to both possible questions. It may use any quantum measurement before storage. The same operation must be used on every input, without side information. The input mixtures for the two questions can differ in motion. The bound below allows the classical device to exploit that difference.

Let $P=|0\rangle\langle0|$, $Q=I-P$. If the binary answer is perfect on all basis states, its yes and no effects must be $P,Q$. Positivity confines the joint effects for each answer to its own block. The highest classical score is therefore

```math
C(0)=|\langle0|M|0\rangle|+\|QMQ\|_1.
```

It is attained by performing the level-zero filter followed by the optimal phase readout on each block and storing both results. The scalar term vanishes for our uniform source.

For a maximum allowed error $\epsilon\le1/2$ on **each** basis state, put $u=QM|0\rangle$ and $v=QM^\dagger|0\rangle$. For either vector $r$ set

```math
b_r=\min\left(1-\epsilon,\epsilon\frac{(\sum_i|r_i|)^2}{\|r\|_2^2}\right),\qquad
A(r)=\|r\|_2\left[\sqrt{(1-\epsilon)b_r}+\sqrt{\epsilon(1-b_r)}\right],
```

with $A(0)=0$. Then

$$
C(\epsilon)\le C(0)+A(u)+A(v).
$$

To prove this bound, split the joint measurement by its binary outcomes. The first-moment contraction bounds the two diagonal block contributions by $C(0)$. The yes effect $F$ obeys $p=\langle0|F|0\rangle\ge1-\epsilon$ and $F_{ii}\le\epsilon$ for $i>0$. Thus $`q=\langle r|F|r\rangle/\|r\|_2^2`$ is at most $`\epsilon(\sum_i|r_i|)^2/\|r\|_2^2`$, by positivity of every two-by-two minor. Cauchy–Schwarz within each binary outcome bounds the relevant cross term by

```math
\|r\|_2(\sqrt{p q}+\sqrt{(1-p)(1-q)}).
```

This overlap is maximized by bringing $p$ and $q$ as close as allowed. This follows by writing the square roots as cosines and sines in the first quadrant. Substitution gives $A(r)$.

An achievable strategy first uses the positive square-root filter of $F=\mathrm{diag}(1-\epsilon,\epsilon,\ldots,\epsilon)$ and its complement. Then perform the optimal phase readout for each of the two filtered ensembles. At rest the upper bound is attained. In motion a gap remains between this particular strategy and the noisy upper bound.

| Clock | Best quantum score | Perfect binary classical score | 1% classical, achieved | 1% classical, upper bound |
|---|---:|---:|---:|---:|
| Rest | 0.915646 | 0.814706 | 0.834793 | 0.834793 |
| Moving, $k^2=65/3$ | 0.860575 | 0.786466 | 0.802668 | 0.833438 |

**Detector variant.** If an extra port instrument with one operator per recorded branch has diagonal effects $F_r$, preserving the remaining state, the score becomes $`\sum_r\|\sqrt{F_r}M\sqrt{F_r}\|_1`$ by polar decomposition. In the R102 positive-energy model take diagonal entries $(1\pm m_j\cos\delta/E_j)/2$. The moving score is 0.858108 for real ports and 0.860575 at quadrature. This calculation assumes the effective port instrument. Implementing it in spacetime is a separate problem.

## 6. Put the experiment inside one exact total energy

The frozen-clock argument leaves a different possibility. Can a closed stationary system contain the whole set of correlations just calculated? Yes, with an additional finite reference carrying a complementary spectrum. This changes the total matter coefficient.

Let $|n\rangle_K$ denote cursor eigenvectors with eigenvalues $n=2,\ldots,9$. Use a zero-momentum reference with orthogonal modes $|\ell,n,j\rangle_R$. Assign positive frequencies

$
\lambda_{\ell n j}=n+\Omega+a_\ell E_j,\qquad
\bar\lambda_{\ell n j}=100-\lambda_{\ell n j}.
$

All 576 complementary frequencies are positive in the two examples. The reference retains distinct modes even at accidental degeneracies. In source block $\ell$ prepare

$
|\Xi_\ell\rangle=
\sum_{n,j} {}_K\langle n|0\rangle\sqrt{w_j}\,
 L(|n\rangle_K\otimes |j\rangle)\otimes|\ell,n,j\rangle_R .
$

Use the sum of the reduced matter and reference generators. Every term has total frequency 100 and total momentum zero. The new total coefficient $D_{\rm joint}$ is $\gamma$ times the square of this sum, hence $10^4\gamma$ on the prepared states. The earlier table describes only the matter part before adding this reference. The total relational volume of the completed model at fixed density no longer reveals $\ell$.

**An exact reference basis.** Put $t_s=s\pi/4$ and $\alpha_r=r\pi/4$ for $s,r=0,\ldots,7$. In each reference sector use the 64 vectors

$
|s,r;\ell\rangle_R=\frac18\sum_{n,j}
e^{-i\bar\lambda_{\ell n j}t_s+i j\alpha_r}|\ell,n,j\rangle_R.
$

For different $s$, summing over the eight consecutive $n$ gives zero separately for every $j$. For equal $s$ the sum over $j$ gives the other Fourier orthogonality. Report only $(s,r)$, summing the projectors over the unreported sector $\ell$. All 64 outcomes have probability $1/64$ independently of the source. Conditional on one outcome the matter vector, up to a common phase, is

$
L(I\otimes\mathrm{diag}(e^{-ij\alpha_r}))L^\dagger
e^{-it_s H_\ell}|\mathrm{launch}\rangle .
$

The inverse twist commutes with $H_\ell$ and is independent of the hidden source. Thus every $r$ is usable. At $s=4$, corresponding to $t_s=\pi$, the corrected matter readout gives precisely the scores in section 4. This time event has probability $1/8$ for every input. The scores are conditional on that time, not scores per launch with all other times counted as failures.

**Whose clock was read?** The reference projection by itself can mix different energies. A joint observable for the paired outcomes can be made invariant. Form the reference effects together with the corresponding corrected matter effects, then replace each joint effect $B$ by $\sum_\lambda \Pi_\lambda B\Pi_\lambda$ using the total generator's spectral projectors. This preserves positivity, normalization and every probability on the prepared eigenspace. It commutes with the total generator. The construction establishes the joint statistics, without promising a separate local instrument or a classical sequence of updates in a stationary state.

The reference has explicit costs. Its spectrum and initial correlations match the source and generator. The time basis itself uses that calibration. The reference time $t_s$ is internal to this entangled pair. It does not track the external value of the homogeneous coordinate $x$ once the completed state is stationary. In particular the fixed-energy embedding does not explain how a clock autonomously marks a specific density crossing. A reader allowed to inspect the entire reference or choose a source-dependent observable is outside the storage benchmark. For earlier work on stationary clock correlations see [Page and Wootters](https://doi.org/10.1103/PhysRevD.27.2885).

## 7. Physical limits of the construction

- The free energy and total momentum of the code are fixed. The **full** generator includes the cursor and relative coupling and has a spread of energies. Imposing one full energy eigenvalue would defeat this unconditional writing mechanism.
- The source acts at a different rate on one register. A common homogeneous lapse cannot supply that distinction by itself. The carrier momentum is a fixed internal calibration parameter here. The model does not evolve free wave packets through an expanding spacetime.
- Conjugating by $L$ supplies a static readout interaction. Its matrix elements may be nonlocal, and squaring $H$ introduces cross terms involving $\sqrt J$. This construction drops the original nearest-neighbour restriction on $D$. The output is a conditional density-event prediction. No permanent latch, density detector or causal isolation of the classical benchmark has been built.
- A classical test would need an actual boundary separating the source and storage from the later choice. An experimenter reading the apparatus interaction itself could bypass the code restriction. The moving comparison is a distinct nine-delay experiment. The R102 exact recovery theorem for equally spaced frequencies cannot simply be imported.

For context on dynamical clock interactions and relativistic clock readings see [Castro-Ruiz, Giacomini and Brukner](https://arxiv.org/abs/1507.01955) and [Smith and Ahmadi](https://arxiv.org/abs/1904.12390). The source and receiver studied here are finite model choices. Run the [checker](../../../../papers/observation-2026-12-24/Inside-R103/Delay/check.py) with Python and NumPy, assertions on. It diagonalizes the entire 64-dimensional matter matrix in each of 18 sectors and checks both scores and energy expectations. It also verifies the full complementary basis and all 1,152 conditional states in the two examples. These are analytic and numerical results with no new laboratory data or Lean statements.
