[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R123/Control/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# A clock that prepares, compares and stores its own result

**Daniel John Murray · Bounded Observer R123 · Research draft · 25 December 2026**

[Sharp time cost](Cost.md) · [Calculation](../../../../papers/records-2026-12-25/Inside-R123/Control/check.py) · [Transcript](../../../../papers/records-2026-12-25/Inside-R123/Control/check.txt) · [Lean](../../../../papers/records-2026-12-25/Inside-R123/Control/Control.lean) · [Dependencies](../../../../papers/records-2026-12-25/Inside-R123/Control/Control-log.txt)

If a timing signal can be detected only by a perfectly timed intervention, where did the observer get that second clock? Here the expanding material changes its own internal energy levels. The same density law prepares the signal, generates a relative phase, checks it and writes a permanent binary register. An observer can read the register at any one later volume.

**The nonlinear part of the gravitational constraint can entangle two initially independent spins even though their material energy is additive during the comparison.** This statement is conditional on a specified quantization, a physical choice of subsystems and the material law below. The test has six qubits in one homogeneous cell. The two spins are internal subsystems. They are not spacelike separated laboratories.

| Test in this model | Result |
|---|---:|
| Nominal probability of the stored pass bit | $(2+\sqrt2)/4=0.853553\ldots$ |
| Additive phase benchmark with the same calibrated controls | $0.676776\ldots$ |
| Upper bound for any local answer table with fresh independent unbiased settings | $0.75$ |
| Sufficient interval including all operations | $1\le V\le1.9^4=13.0321$ |
| Initial cell energy in the selected units | $125{,}000{,}000{,}000$ |

The cost is substantial. There is a prior physical hypothesis about what solid or fluid could realize this internal equation of state. No laboratory implementation or measurement is reported.

## 1. Put the switches in the matter

In R122 an exactly energy-matched pair of clock branches lost its observable phase. In a common square root equal energies mean equal evolution. A three-component escape worked with stipulated instantaneous preparation and readout. We ask a different version of that question. Can a smooth, covariant interaction law accomplish every operation over a finite density range without an externally supplied pulse sequence?

Use signature $(-,+,+,+)$, $\hbar=c=1$, a spatially flat unit-coordinate three-torus, Einstein gravity with coupling $\kappa$, and a timelike particle current. Let $J^\mu$ be a vector density, $n=\sqrt{-g_{\mu\nu}J^\mu J^\nu}/\sqrt{-g}$ its rest density, and $z$ a complex internal column of norm one, with its common phase redundant. Take matter action

```math
 S_{\rm m}=\int d^4x\left\{J^\mu\left[\partial_\mu T+\frac i2
 (z^\dagger\partial_\mu z-\partial_\mu z^\dagger z)\right]
 -\sqrt{-g}\,z^\dagger R(n)z\right\}.
```

Use constrained variations of $z$ or a multiplier for its norm. $T$ imposes current conservation. With $`v^\mu=J^\mu/(\sqrt{-g}\,n)`$ the internal equation is $i v^\mu\partial_\mu z=R(n)z/n$ up to a scalar phase. Thus the internal coordinate does real work as a record, independent of its phase convention. Metric variation gives a perfect-fluid stress with
$$
 \rho=z^\dagger Rz,\qquad P=z^\dagger(nR_n-R)z .
$$
The current and velocity potential are a simple irrotational-sector fluid description with internal coordinates. Compare [Brown's fluid actions](https://arxiv.org/abs/gr-qc/9304026). No claim is made that this particular finite-level medium is found in nature.

Choose homogeneous comoving initial data and one conserved unit of current, so $nV=1$ with $V=a^3$. The homogeneous internal first-order term then has unit coefficient. One explicit quantization represents the 64 internal directions by oscillators restricted to total occupation one, normal ordered, so $z^\dagger Rz$ becomes $R$ on this sector. We assign it the physical tensor factorization of six spins by the allowed controls. This is a finite homogeneous degree of freedom. An inhomogeneous many-particle quantum field is not being quantized here.

Set $u=\log V$ in reference units. The lapse equation times $2V$ and our reduced quantum evolution are

```math
 -p_u^2/C^2+2V^2 R(n)=0,\qquad
 i\frac{d\psi}{du}=C\sqrt{2V^2 R(e^{-u})}\,\psi,\qquad C=\sqrt{2/(3\kappa)}.
```

Take the negative $p_u$ branch. We quantize the matter in the rescaled constraint and use the positive matrix root as generator with fixed slice norm. A second-order quantization, a classical square root of an expectation, or a different relational clock need separate checks. The volume increases on every branch. Density is local to the matter and the Hamiltonian constraint includes every control term. The internal Schrödinger equation in $u$ is explicitly dependent on $u$, as is usual for a reduced clock. The underlying action has no prescribed coordinate-time drive.

Two checks are useful. Because the root commutes instantaneously with $R$, the material energy satisfies
$$
 \frac{d}{du}\langle V R\rangle=-\langle V (nR_n-R)\rangle .
$$
The work done during a switch is included. Also the quantum spreads of $R$ and $P$ have to be counted. We give operator bounds below. Replacing a coherent state by a single classical metric sourced by its average is unnecessary for the specified relational evolution.

## 2. A smooth density law with a pressure budget

Take $N=500000$ and design the controls for $`C_*=1`$ in the chosen units. Define
$$
 x=n^{-1/4}=e^{u/4},\qquad
 R=\frac{N^2}{2}n^{3/2}(I+f(x)K),\qquad
 B(y)=64y^3(1-y)^3\quad(0\le y\le1),
$$
with $B=0$ outside. The ten disjoint windows below specify the *one* function $R(n)$. In a window beginning at $x_i$ of width $w$ put $y=(x-x_i)/w$ and use its fixed Hermitian $K$ of norm one. Elsewhere $f=0$. $B$ and its first two derivatives vanish at the edges. Define

```math
 I_1=\int_0^1 B\,dy=16/35,\qquad I_2=\int_0^1 B^2\,dy=1024/3003.
```

The common scalar in the integrated generator is simple since $`C\sqrt{2V^2R}\,du=4CN\sqrt{I+f(x)K}\,dx`$. All angle formulas below concern the nominal $C=1$ unless otherwise indicated.

**Physical scale.** The unit-volume example has a very high density. The dimensionless angle schedule need not require large curvature if we allow a *different medium*. Restore an initial volume $V_i$, use $x=(nV_i)^{-1/4}$ and replace the baseline by
$$
 R_0=\frac{N^2}{2V_i^2}(nV_i)^{3/2}.
$$
This leaves the phases and all pressure ratios unchanged. At the initial slice $E_i=N^2/(2V_i)$ and the classical flat Friedmann rate satisfies $H_i^2=\kappa N^2/(6V_i^2)$. Both $H_i$ and $H_i V_i^{1/3}$ can be made small at fixed $N,\kappa$ by taking a large enough initial cell. With $\kappa=2/3$ and $V_i=10^{12}$ in these units one gets $E_i=0.125$ and $H_i V_i^{1/3}=1/600$. The initial expansion timescale then grows linearly with $V_i$. This trade changes the characteristic density and energy of the material, presupposes coherence for the entire longer interval and supplies no microscopic model of that medium. The energy lower bound in the [cost theorem](Cost.md) holds at **fixed** $V_i$.

**One-block rotation.** For a Hermitian involution $U$ choose $K=(I-U)/2$, $h=\pi B/(4Nw I_1)$, $f=2h+h^2$. Then $\sqrt{I+fK}=I+hK$. Up to a common phase the propagator is $\exp(-i\pi K)=U$. For calibration use half this $h$, hence a half-angle.

**Comparison pair.** Let $Z_A,Z_B$ be Pauli operators and $K_0=(Z_A+Z_B)/2$. In two successive windows of equal width $w=1/4$ take $K=K_0,-K_0$ respectively. In both use

```math
 h=\sqrt{\frac{\pi}{16 N w I_2}}\,B,\qquad
 f=2(1-h^2)h\sqrt{2-h^2}.
```

The spectrum of $K_0$ is $1,0,-1$ with zero twice. Since $\sqrt{1\pm f}=1-h^2\pm h\sqrt{2-h^2}$ for these small $h$, the sum of the two roots at matching points is $2I-2h^2 K_0^2$. The odd phase cancels exactly. Because $K_0^2=(I+Z_AZ_B)/2$, the two windows together give

```math
 U_{\rm pair}\simeq\exp(i\,4Nw I_2 h_{\rm peak}^2 Z_AZ_B)
                  =\exp(i\pi Z_AZ_B/4),
```

where $\simeq$ drops a common phase. During these windows $R$ contains no $Z_AZ_B$ term. It is the root of their shared constraint that supplies the joint phase. Any Hamiltonian affine in $K_0$ instead produces only separate rotations.

### Check the sound and pressure terms

For a fixed internal vector write $F=f\langle K\rangle$ and use dots for $u$ derivatives in this paragraph. In units of the common density scale $N^2 n^{3/2}/2$ we obtain
$$
 \rho=1+F,\quad P=\tfrac12(1+F)-\dot F,\quad
 n\rho_n=\tfrac32(1+F)-\dot F,\quad
 n^2\rho_{nn}=\tfrac34(1+F)-2\dot F+\ddot F.
$$
Thus $\rho>0$, $`0<P<\rho`$ and $`0<n^2\rho_{nn}<n\rho_n`$ follow if the perturbations have the following bounds. The scalar estimates hold also in operator norm about the scalar background, so for example the energy-density standard deviation is at most $0.007 N^2 n^{3/2}/2$.

* $|B'|\le4$, $|B''|\le24$ follow by writing $B=(1-(2y-1)^2)^3$. With $s=x/w$ and $h=H B$, $|\dot h|\le Hs$ and $|\ddot h|\le H(3s^2/2+s/4)$.
* For a local window $H<0.00007$, $s\le38$ and the first two derivatives of $f$ with respect to $h$ are bounded by $2.01,2$. For the pair $H<0.0022$, $s\le6.4$ and the respective bounds are $3,1$ by differentiation.
* The [fraction checks](../../../../papers/records-2026-12-25/Inside-R123/Control/check.py) now give $|F|<0.007$, $|\dot F|<0.043$, $|\ddot F|<0.42$. In particular $2|\dot F|+|\ddot F|<3(1-|F|)/4$.

The frozen-state sound speed squared is $n\rho_{nn}/\rho_n$. In the material rest frame the internal coordinates are advected with a derivative-free local source. In the principal linearization the density couples to longitudinal velocity through continuity and the velocity couples to the gradient of pressure. The internal perturbations have zero transport speed there. The longitudinal sound pair therefore has the stated squared speed between zero and one. The zero-speed modes can compensate internal pressure changes by a density change since $P_n>0$. This is a principal-symbol check in the classical medium. It does not prove stability of the full quantum model, long-time fluid regularity or microscopic realizability.

## 3. From a blank cell to a stored comparison

The physical tensor factors are $A,B$, two settings $a,b$, a pass register $P_{\rm bit}$ and a calibration register $L$. They all start in the computational zero state before the first window. In this part $X,Y,Z$ denote Pauli matrices, $H=(X+Z)/\sqrt2$, and $XY=iZ$. Every one-block operation below is a Hermitian involution. All windows except the comparison pair have width $1/20$.

| Range of $x$ | Operation |
|---|---|
| 1 to 1.10 | In separate windows apply $H$ to $A$, then $B$. |
| 1.10 to 1.60 | Comparison pair in section 2. |
| 1.60 to 1.70 | In separate windows apply $H$ to setting $a$, then setting $b$. |
| 1.70 to 1.80 | In separate windows rotate $A$ conditioned on $a$, then $B$ conditioned on $b$. |
| 1.80 to 1.85 | Flip the pass bit on the accepted computational labels. |
| 1.85 to 1.90 | Apply the half-angle calibration with $U=X$ on $L$. |

In particular the settings are generated *after* the comparison by two local operations on fresh blanks. For a target Pauli direction $M=\mathbf m\cdot\boldsymbol\sigma$, take the corresponding Hermitian rotation
$$
 U_M=(Z+M)/\sqrt{2+2m_z}.
$$
It satisfies $U_M Z U_M=M$. Use the block diagonal combination of these rotations for the four directions
$$
 M_{A,0}=X,\quad M_{A,1}=Z,\qquad
 M_{B,0}=(X-Y)/\sqrt2,\quad M_{B,1}=(X+Y)/\sqrt2 .
$$
Let $A',B'$ denote the rotated computational bits. The pass operation is a reversible controlled flip on $A'\oplus B'=ab$. The comparer is the only operation after the setting rotations that uses both answer labels. It commutes with every computational population of $A',B',a,b$. Thus it transfers the test result to an initially blank record without changing the underlying answer counts. For $x\ge1.90$ every label has the same generator, so all these populations persist indefinitely at any selected late read. There is no erasure or repeated-use mechanism.

On the compared state $\exp(i\pi Z_AZ_B/4)|++\rangle$, $\langle X_AX_B\rangle=1$ and $\langle Z_A Y_B\rangle=-1$. Consequently the signed sum $S_{\rm test}=E_{00}+E_{01}+E_{10}-E_{11}$ of the four conditional product expectations equals $2\sqrt2$, and
$$
 \Pr(P_{\rm bit}=1)=\tfrac12+S_{\rm test}/8=(2+\sqrt2)/4 .
$$
This is the familiar [CHSH combination](https://doi.org/10.1103/PhysRevLett.23.880) used here as a trusted test of joint phase. No remote measurement choices or instantaneous collapse are needed to compute this population.

**Null model and controls.** Keep the preparations, settings, rotation definitions and population comparer fixed. Replacing the paired root by its affine tangent $I+fK/2$ gives cancellation on the second pulse and probability $1/2+\sqrt2/8\approx0.676777$. More generally, any separable answer state with independent fresh settings and setting-local rotations gives at most $3/4$. For fixed local answers the four truth-table conditions cannot simultaneously hold, as their parity sum is inconsistent. Convex mixtures preserve the bound. This covers arbitrary local phases, common retimings that respect the fresh settings and mixtures of local models. A common extra interaction, setting correlations with the inputs, or a biased postprocessor can defeat the interpretation. A one-cell experiment does not independently certify Bell locality. A direct joint material interaction could produce the same statistics.

### A scale check and a finite error budget

The calibration register has probability $\sin^2(\pi C/4)$ of showing one in units $`C_*=1`$. This is monotone for $`0<C<2`$. Prior knowledge of that branch and of the material scale $N$ is required. The calibration depends on the assumed dynamics. It is not an absolute measurement of gravity free of matter standards.

If $|C-1|\le0.005$, strip the common phases and telescope the six one-block rotations preceding the comparer. Each costs at most $\pi|C-1|/2$ in operator norm. The paired rotation costs $\pi|C-1|/4$. The comparer succeeds on an accepted answer with probability $\sin^2(\pi C/2)$ and never writes a false positive. Therefore the pass probability exceeds
$$
 \frac{2+\sqrt2}{4}-\frac{13\pi}{4}(0.005)-\frac{\pi^2}{4}(0.005)^2>0.801.
$$
A local model with independent settings, each probability within $\pi(0.005)/2$ of one half, misses at least the least likely setting pair. Even with a perfect comparer its pass probability is at most $1-(1/2-\pi(0.005)/2)^2<0.758$. The difference leaves room for small integrated perturbations. For either model an extra Hamiltonian perturbation after subtracting any scalar drift changes a final single-event probability by at most its integrated operator norm in $u$. This is the Duhamel bound and may demand stringent physical calibration.

### Can a single expanding cell produce enough evidence?

One bit cannot estimate a probability. Parallel copies in the same constraint would introduce unwanted interactions through the root. There is a finite, expensive way around this. For $k$ trials start with $6k$ blank spins and schedule one trial at a time. Compress every width by $1/k$ within the same $x$ range and take $N_k=Nk^5$. Each window acts trivially on all other registers, so the matrix root does too, up to a common scalar. The state after the sequence is exactly a tensor product of the single-trial states. There is no reset and there are no independently prescribed universes.

The one-block amplitudes $H$ shrink by $k^{-4}$, and the pair amplitudes by $k^{-2}$. The derivative factor $s$ is at most $38k$ in one-block windows and $7.6k$ in comparison windows. For the latter the worst second derivative bound is now $3(0.0022)(1.5\cdot7.6^2+7.6/4)+(0.0022\cdot7.6)^2<0.59$. The first derivative bound is $3(0.0022)7.6<0.051$. These still obey the pressure and acoustic inequalities. The initial energy of this construction grows as $k^{10}$ and the register dimension as $2^{6k}$. This is a sufficient construction, with no optimality claim for replication.

The late observable can be the diagonal projector onto a pass fraction of at least $0.7795$. At $k=8192$, the probability of either type of decision error under the respective hypotheses above is at most $\exp(-2k\cdot0.0215^2)<0.00052$. Indeed for a binary variable the second derivative of its log moment generating function is a tilted variance, at most $1/4$. Center it and integrate twice to get a bound $t^2/8$. Sum over independent trials and apply the exponential Markov bound at $|t|=4(0.0215)$. The same estimate holds for a local null with memory if the conditional pass bound holds after every history, by iterating conditional expectations. The test requires fresh settings, reliable late access to the records and trusted preparation. A physical system for reading thousands of bits has not been supplied.

## 4. What this closes and the price

Preparation, phase generation, choice of tests, rotation, comparison and permanent storage are realized by the same covariant material law in one reduced quantum model. No ideal timed endpoint rotation remains. There is a real price for density dependence. In the broader class of additive compact pulses the leading supremum of entangling phase per unit initial root energy scales as the **fifth power** of the allowed log-volume interval. The [cost proof](Cost.md) derives the sharp coefficient and its attainability, including subleading local control intervals. This reappearance of the fifth power has a different cause from the R122 three-component example. Here a causal bound on the curvature of the material equation of state replaces the fixed list of power laws.

The assumed schedule is stored in the density dependence of the material. Its preparation, the origin of its fine tuning, and possible extra conserved charges are outside the model. The effect relies on coherent branch superpositions, the ordinary quantum probability rule, the postulated calibration and a particular choice of relational quantization. A classical model with a deliberately joint response can mimic the result. The calculation establishes a conditional mechanism. It makes no general claim that gravity in nature entangles fixed material clocks, or that such clocks arise inevitably.

The positive-energy obstruction to an exact permanent switch in a time-independent, lower-bounded external-time Hamiltonian does not apply directly. Here evolution is in an internal volume variable with a nonstationary generator. No assertion about a time-independent positive generator for an enlarged system follows. Spatial separation, a quantum treatment of the material support and a direct link to observed interference data remain open.

[The numerical replay](../../../../papers/records-2026-12-25/Inside-R123/Control/check.txt) evolves the 64-dimensional register by diagonalizing the material operators, integrating the root eigenvalues on two distinct grids, and comparing final populations. [The Lean source](../../../../papers/records-2026-12-25/Inside-R123/Control/Control.lean) treats scalar identities, pressure implications and the continuous clamped pulse bound. The field action, quantization, entanglement witness and asymptotic optimization are written arguments. Run **python -B check.py** with Python 3.12 and NumPy 2.3.5, and **lean -j4 -DwarningAsError=true Control.lean** using the project's Lean 4.37.0-rc2 mathlib environment.
