# When one retained result reveals the interaction

[R99](../README.md) · [Return law and physical assumptions](../../R98/Foundation/README.md) · [Original law](../../R96/Origin/InsideKernel/Law.lean) · [Calculation](check.py) · [Output](results.txt)

**Model theorem and proposed experiment.** Two microscopic dynamics give exactly the same answer to every uninterrupted experiment on a probe qubit. The agreement survives arbitrary local rotations, running the dynamics backwards, changing the clock schedule and making projective measurements whose results are discarded. Keep just one intermediate result and the interaction sign can be read with certainty in an ideal example. Both recorded bits individually look like fair coins.

The argument also gives an exact bound on what one local reset can reveal. A hidden register of dimension two can attain perfect discrimination. A uniformly mixed hidden register of dimension three can reach at most two thirds in total variation with one deterministic intervention under the stated symmetry. The bound returns to one at dimension four. These are model-dependent limits on how a probe can be used.

This is a synthetic test. Neither the hidden register nor this Hamiltonian has been identified in the [published qubit data analysed in R98](../../R98/Hardware/README.md). The existence of ambiguous signs in uninterrupted two-qubit inference has a close precedent in [Jordan, Shaji and Sudarshan, sections IV–VII](https://arxiv.org/pdf/quant-ph/0611141#page=3). For a broader treatment of multi-time inference under restricted control, see [Milz, Pollock and Modi](https://doi.org/10.1103/PhysRevA.98.012108). Here we derive the intervention bounds, attaining protocols and comparison to return weights. We make no claim of priority.

## 1 · A test linking an entire device to a local observer

The [original return law](../../R96/Origin/README.md) gives a matrix representation and $`W(U)=\mathrm{tr}\,U`$ for a represented loop. The converse permits both dynamics below. We **add** the local tensor split, a four-dimensional joint space, the Hamiltonian, the initial state, external controls and the [conversion from weights to probabilities](../../R98/Foundation/README.md). A maximally mixed hidden qubit can be supplied by an unobserved half of an entangled reference. The return law does not demand that every hidden subsystem has this state.

Take a visible qubit $S$ and a hidden qubit $B$. The Pauli matrices are $X,Y,Z$ with $Z|0\rangle=|0\rangle$. Juxtaposition denotes a tensor product here, and $\hbar=1$. Set

$$
H=\frac g2(XX+YY)+hZZ,\qquad g>0,\qquad
\tau=\frac{\pi}{2g},\qquad U=\exp(-i\tau H).
$$

This Hamiltonian conserves the sum of the two excitation numbers. The control pulses and reset can supply resources separately. Up to a scalar phase, $U$ keeps $00,11$ fixed and swaps $01,10$ with a common phase $q=-i e^{2ih\tau}$. The block on the one-excitation sector exponentiates as $e^{ih\tau}\exp(-ig\tau X)$, proving this description.

1. Start with $S=|0\rangle$ and $B=I/2$. Wait one tick. The state is now $I/2\otimes |0\rangle\langle0|$.
2. Measure $X$ on $S$ projectively. Keep the result $m=\pm1$. The intervention leaves the corresponding eigenstate.
3. Wait $2n$ more ticks. Measure $X$ or $Y$ on $S$ in separate runs. Call those outcomes $x,y$.

For every integer $n\ge1$ the two local correlations determine a complex ratio of whole-device returns,

```math
\boxed{\ \mathbb E[m x]+i\,\mathbb E[m y]
=\frac{2^{2n-1}W(U^{2n})}{W(U)^{2n}}-1
=q^{2n}.\ }
```

**Proof.** Conditional on $m$ the final visible ket is $(|0\rangle+m q^{2n}|1\rangle)/\sqrt2$ up to a global phase. The trace of the phase-stripped one-tick matrix is two. The trace at $2n$ ticks is $2+2q^{2n}$. The scalar phase, including an arbitrary shift of the energy origin, cancels. This proves both equalities. The ratio is invariant under adding a scalar to $H$. It still depends on the chosen physical duration and the relative phase of the interaction.

At $h=\sigma g/4$ for $\sigma=\pm1$, take $n=1$ and read $f=-y$. Then $q^2=-i\sigma$ and

```math
P_\sigma(m,f)=\frac{1+\sigma mf}{4},
\qquad mf=\sigma,\qquad
\sigma=-2\mathrm{Im}\,\frac{W(U^2)}{W(U)^2}.
```

Each of $m,f$ is individually uniform. Dropping $m$ destroys all discriminating power. A local deterministic alternative is to replace the probe at the interruption by $(I+vX)/2$, $0\le v\le1$. It gives $P_\sigma(f=+1)=(1+\sigma v)/2$. These are predictions from *different* protocols. No intermediate outcome needs to be retained in the second protocol.

**A physical cross-check.** An independent phase-sensitive comparison of the whole-device unitaries with a common reference could measure the complex returns. The local protocol then has no adjustable phase. At fixed tick the normalized ratios minus one must have unit modulus and be powers of the first. Alternatively the first local pair of correlations predicts all later ones. A pass would constrain the dynamics at those times. The relation allows aliases in $h$ since it only determines $e^{4ih\tau}$. Separate timing or spectroscopy is needed to unwrap this phase. The theorem does not give a local observer arbitrary access to whole-device amplitudes.

## 2 · What ordinary time traces determine

Here is the exact inverse in a larger family. Consider all autonomous two-qubit Hamiltonians conserving total excitation in these bases. The zero- and two-excitation spaces are one-dimensional. The single-excitation block is arbitrary Hermitian. Subtract a scalar and rephase the inaccessible qubit to make its off-diagonal coupling $g\ge0$ real. This gives

$$
H=\frac{\omega+\delta}{2}ZI+\frac{\omega-\delta}{2}IZ+
\frac{g}{2}(XX+YY)+hZZ.
$$

Assume calibrated local axes, time, ability to prepare and measure arbitrary visible states, and a fresh product input per trial with hidden state $(I+zZ)/2$. Let $\Omega^2=g^2+\delta^2$ and define

$$
K(t)=\frac{g^2}{\Omega^2}\sin^2(\Omega t),\qquad
A(t)=e^{-i\omega t}\left(\cos\Omega t-i\frac{\delta}{\Omega}\sin\Omega t\right).
$$

Use continuous limits at $\Omega=0$. Exponentiating $-hI+\delta Z+gX$ on the single-excitation block gives the diagonal factors $e^{iht}(\cos\Omega t\mp i\delta\sin(\Omega t)/\Omega)$ and exchange probability $K(t)$. The outer factors are $e^{-i(\pm\omega+h)t}$. Tracing the hidden index gives

```math
\langle Z\rangle'=(1-K)\langle Z\rangle+Kz,\qquad
\rho'_{01}=M_z(t)\rho_{01},\qquad
M_z=A(t)(\cos(2ht)-iz\sin(2ht)).
```

At $z=0$, write $L=\log M_0$ locally with $L(0)=0$. Differentiation at zero gives

$$
g^2=K''/2,\qquad \Omega^2=-K^{(4)}/(8g^2),\qquad
\delta=L'''/(-2ig^2),\qquad
\omega=iL'-\delta,\qquad h^2=-(L''+g^2)/4 .
$$

For instance the cubic log derivative of the parenthesis in $A$ is $i\delta\Omega^2-3i\delta\Omega^2+2i\delta^3=-2i\delta g^2$. The cosine term is even. Thus when $g>0$ the only remaining ambiguity in this parameterization is $h\leftrightarrow-h$. This is an ideal result about exact time functions, with no claim of stable derivative estimation from finite noisy samples. At $h=0$ there is no sign. At $g=0$ the hidden local frequency drops out and the hidden $Z$ value is conserved. For a uniform hidden qubit one can then exchange its two labels without changing any visible experiment.

**A direct test at nonzero detuning.** Start from visible $|0\rangle$ and uniform hidden input. After time $s$ the hidden marginal is diagonal with polarization $K(s)$. Discard the visible state and prepare $(I+vX)/2$ without changing the hidden marginal. At time $t$ later, write $A(t)=|A(t)|e^{i\phi}$. The observable $`\sin\phi\,X+\cos\phi\,Y`$ has expectation

```math
v\,K(s)\,|A(t)|\sin(2ht).
```

For $gh\ne0$ choose $K(s)>0$ and any sufficiently small positive $t$. The candidates separate. Resetting **both** registers to the new probe and a uniform hidden state erases the signal. A pre-existing nonzero hidden polarization can already reveal the sign through $M_z$. This supplies a useful negative control on the initialization assumption.

## 3 · Why arbitrary rotations and even reversed time can fail

Generalize $B$ to dimension $d\ge1$. The joint initial state is $\rho\otimes I_d/d$, with visible Bloch length $r$. Define an antilinear transformation on matrices by

$$
\Theta(M)=(Y\otimes J)\overline M(Y\otimes J)^\dagger,
$$

where $J$ is a fixed unitary on $B$ and the bar is entrywise complex conjugation. We compare two models whose allowed free evolutions at each common setting are $U$ and $\Theta(U)$, up to scalar phase. In particular for $U=e^{-itH}$ the paired Hamiltonian is $-\Theta(H)$. For section 2 take $J=X$. Direct Pauli conjugation reverses $h$ while keeping $\omega,\delta,g$ fixed.

The probe part acts on Hermitian matrices by $`\theta(a)=Y\overline aY=(\mathrm{tr}\,a)I-a`$. It inverts every Bloch vector. A deterministic local channel is unital when it maps $I/2$ to $I/2$. Such a channel commutes with $\theta$ on Hermitian inputs since its action on Bloch vectors is linear with zero offset. The same relation on the joint space follows by expanding Hermitian matrices in a Hermitian product basis. These symmetries are proof devices. No physical antiunitary gate is needed.

**Blindness theorem.** Suppose the observer may intersperse arbitrary local unital channels on the probe, without retaining a correlated ancilla or intermediate outcome. Any final probe measurement gives the same probabilities in both models. This holds regardless of duration, including signed time if the dynamics can be reversed in both models. Classical random choices independent of the state do not help.

**Proof.** Put $R=I_{2d}/(2d)$ and $\Delta=\rho\otimes I_d/d-R$. The two initial states are equal and $\Theta(\Delta)=-\Delta$. Each allowed step preserves $R$ and transforms deviations in the two models by the same relation. Thus the premeasurement pair is $R+D$ and $R-\Theta(D)$ with $D$ traceless. Partial trace takes $\Theta(D)$ to $`\theta(\mathrm{tr}_B D)=-\mathrm{tr}_B D`$. The final probe states coincide. This also proves equality for an unread projective measurement, which dephases the probe without shifting its uniform state. Resetting the *clock label* changes only the schedule. Coherently superposing durations, applying an operation to $B$, or keeping the clock as a correlated extra probe changes the experiment.

## 4 · Exact bound for one deterministic interruption

Now insert one local trace-preserving quantum channel $E$ into the preceding protocol, with no intermediate result kept. Define $V=E(I)-I=\mathbf v\cdot\boldsymbol\sigma$ and $v=|\mathbf v|\le1$. Let $D_{\rm out}$ denote the maximal total variation distance between the two final probe outcome distributions over final measurements. This equals half the trace norm of their state difference, by measuring its positive eigenspace.

**Theorem.** With the assumptions of section 3,

```math
\boxed{\ D_{\rm out}\le r v\,\frac{2\lfloor d/2\rfloor}{d}.\ }
```

The right side is the exact supremum when common controls can densely realize arbitrary joint unitaries in the first model and their paired actions in the second, independently before and after the intervention. Known $E$ need not be a reset. The response of $E$ on traceless inputs does not affect the difference.

**Proof.** The pre-intervention pair can be written $R+D$ and $R-\Theta(D)$ with
$D=r(P-I_{2d}/2)/d$. Initially $P$ is the rank-$`d`$ projector onto one pure probe input times the whole hidden space. At the interruption $0\le P\le I_{2d}$ and $`\mathrm{tr}\,P=d`$, by unitality and trace preservation. Define $`T=\mathrm{tr}_S P`$ and let $\Phi$ be the first model's channel after the interruption up to and including reduction to the probe.

The channel reflected by the probe spin flip, $E^\theta=\theta E\theta$ on Hermitian matrices, is physical since each Kraus operator $L$ is replaced by $Y\overline L Y$. Its Bloch offset is $-\mathbf v$ and its linear part is unchanged. Thus $E_0=(E+E^\theta)/2$ is unital, and
$`(E-E_0)(a)=(\mathrm{tr}\,a)V/2`$. The $E_0$ contribution cancels by section 3. In the first model the remaining term comes from applying $\Phi$ to

$$
\frac V2\otimes\left(\frac{I_d}{d}+\frac{r(T-I_d)}d\right).
$$

In the second, the hidden deviation is negated and conjugated by $J$ with complex conjugation. Pull the paired evolution back through $\Theta$. The input factor $V$ picks up a minus sign and the traceless output picks up another. Thus the second contribution is the same expression with the sign of $r$ reversed. The exact output difference is

```math
\rho_+^{\rm out}-\rho_-^{\rm out}=
\frac r d\,\Phi\!\left(V\otimes(T-I_d)\right).
```

Trace norm cannot increase under a channel on Hermitian inputs, by applying positivity to their positive and negative parts. Also $`\|V\|_1=2v`$. The eigenvalues of $T-I_d$ are in $[-1,1]$ and sum to zero. Their positive sum equals the magnitude of their negative sum, so it cannot exceed the smaller number of positive and negative eigenvalues. This gives $`\|T-I_d\|_1\le 2\lfloor d/2\rfloor`$ and proves the bound.

**Attainment.** Let $k=\lfloor d/2\rfloor$. Choose the input unitary so that $P$ fills both probe levels for $k$ hidden basis states, neither for another $k$, and one level for the left-over state when $d$ is odd. The rank is exactly $d$. Then $T-I_d$ has $k$ eigenvalues of each sign with modulus one. For $v>0$ the tensor product in the output formula has $2k\le d$ positive and equally many negative eigenvectors. Route all positive eigenvectors to probe zero and all negative ones to probe one with a joint unitary. Fill any remaining slots with the null vectors. Partial trace now loses no distinguishability. Approximate control gives the same supremum by continuity. A hidden dimension one gives zero even for a pure reset. Near-perfect discrimination by this protocol cannot bound the dimension from above since the odd-dimensional penalty tends to zero.

**Control in the concrete pair.** With arbitrary calibrated probe rotations and unrestricted waiting, the Hamiltonian in section 2 with $gh\ne0$ generates a dense joint control group up to phase. Here are the steps. The closure contains negative free times since a finite list of energy phases returns arbitrarily close to identity along unbounded positive times, by placing equal-spaced samples on a finite torus grid and taking differences in the same cell. Exact recurrence also suffices. Infinitesimal generators can therefore be added by the first-order product formula and commuted using the second-order four-factor group commutator, with repetition and shrinking steps. Conjugate $H$ by the four probe Pauli actions and take signed averages isolating the terms proportional to each of $X,Y,Z$ on the first factor. Subtract available local terms. This yields $XX,YY,ZZ$ as Hamiltonian generators up to nonzero scales. Probe rotations give all nine two-body Pauli products. Commutators with the same first Pauli and different second Pauli matrices give all three hidden local terms. Together with the three probe generators these span all fifteen traceless Hermitian directions. Exponentials of such generators give every special unitary by diagonalization with a traceless logarithm. Every pulse sequence devised for the first sign automatically implements the paired action for the second. This existence argument supplies no short synthesis bound. Section 1 gives short exact pulses at the specified tuning.

**Entropy form.** With equal priors, the best single-run error is $(1-D_{\rm out})/2$. Write $c_d=2\lfloor d/2\rfloor/d$. For target error $0\le\epsilon<1/2$ one needs $v\ge u=(1-2\epsilon)/(r c_d)$. A zero denominator or $u>1$ rules out the target. Otherwise, for binary entropy $h_2(p)=-p\ln p-(1-p)\ln(1-p)$ in nats, monotonicity on $[1/2,1]$ gives

$$
\ln 2-S(E(I/2))\ \ge\ \ln 2-h_2((1+u)/2).
$$

For $r=1,d=2$ this is $\ln 2-h_2(\epsilon)$. The mixed reset of section 1 attains equality at every error target. This quantifies the purity the operation supplies **on a maximally mixed probe**. It gives no universal cost in joules, no lower bound on the actual entropy change for an arbitrary input and no claim about subjective experience.

For several deterministic interventions a weaker bound follows by replacing each one by its unital midpoint. The change to either model at step $j$ has trace distance $v_j/2$, because the difference factors as $V_j/2$ times the unit-trace hidden marginal. Summing by contractivity in the two models gives $D_{\rm out}\le\min(1,\sum_j v_j)$. The one-intervention parity bound must not be extrapolated to repeated resets.

### How many deterministic interventions does perfect discrimination take?

With arbitrary paired joint unitaries, and no outcome or ancilla retained between steps, the minimum number of non-unital local channels in a single run is exactly as follows. The initial probe is given and there is no side information about its preparation. A mixed state tagged with an accessible classical label would be a different input. Pure replacements suffice. Under merely dense control the table instead gives the minimum to approach certainty arbitrarily closely.

| Hidden dimension | Initial pure probe | Initial mixed probe $r<1$ |
|---|---:|---:|
| $d=1$ | Impossible | Impossible |
| Even $d\ge2$ | 1 | 2 |
| Odd $d\ge3$ | 2 | 3 |

**Lower bounds.** Section 3 excludes zero interventions and the one-channel bound excludes one at odd $d$. At $d=1$ each paired qubit unitary differs only by a scalar phase, as is seen by writing it as a phase times a special unitary. No sequence can help. A mixed probe contains a uniform component of weight $1-r>0$. In that component the joint state stays uniform until the first non-unital channel, which can only prepare a new probe tensor the unchanged uniform hidden state. This component still needs at least the pure-input count *after* that channel. In particular at odd $d\ge3$ two interventions give total variation at most $r+(1-r)c_d<1$, by convexity. A preliminary pure replacement suffices for the mixed case once the pure case is solved.

**Odd dimensions, two replacements.** Work in the first model's frame, applying $\Theta^{-1}$ to represent the second. Between replacements both now evolve under the same unitaries. Initially their probe kets in this frame are orthogonal. A common physical replacement by $|0\rangle$ prepares $|0\rangle$ in the first frame description and $|1\rangle$ in the pulled-back second one. Physical final outputs will be orthogonal if *both* frame descriptions end with the same pure probe state.

Write $d=2k+1$ with $k\ge1$. First route the two complementary initial supports as in the single-channel construction. The first fills both probe slots in $k$ hidden levels and one slot in the next. The other fills all remaining slots. Replace the probe. Each joint support now has dimension $k+1$ and they are orthogonal because the probe states are orthogonal. Put $b=\lceil(k+1)/2\rceil$. Since $2b\le d$, choose two disjoint sets of $b$ hidden levels each. Route each joint support into the two probe slots above its own hidden set. There is enough room because $2b\ge k+1$. These routings extend to a single unitary by completing bases. Replace the probe again. The hidden supports are now disjoint, of ranks at most $b$ each. Route their joint supports into the same probe-zero sector, which has room for both. Undoing the frame transformation gives opposite physical outputs. The [replay](results.txt) explicitly builds both unitarily paired circuits through $d=15$.

**Robustness.** If the actual initial joint states are each within trace distance $\eta$ of their specified product input, any fixed protocol's final total variation can increase by at most $2\eta$ by contractivity and the triangle inequality. For example a measured one-intervention distance above $2/3+2\eta$, allowing for sampling uncertainty, excludes $d=3$ for paired devices of this type. It does not exclude larger odd dimensions or identify which experimental assumption failed.

## 5 · The observer keeps a measurement result

A deterministic channel describes discarding the outcome. Keeping it changes the problem. Let a single instrument with finitely many recorded outcomes $m$ act by completely positive maps $E_m$ whose sum preserves trace. Allow subsequent local unital operations and waiting times to depend on $m$. For input $(tI+\mathbf x\cdot\boldsymbol\sigma)/2$ write each output's trace and unnormalized Bloch vector as

```math
\begin{pmatrix}a_m&\mathbf b_m^{\mathsf T}\\
\mathbf v_m&T_m\end{pmatrix}
\binom{t}{\mathbf x}.
```

The vector $\mathbf b_m$ measures dependence of the outcome rate on the input. The vector $\mathbf v_m$ measures polarization produced on uniform input *multiplied by the outcome probability*. Positivity gives $|\mathbf b_m|,|\mathbf v_m|\le a_m$, and $\sum_m a_m=1$.

**Selective bound.** For the joint record of $m$ and the eventual measurement,

$$
D_{\rm joint}\le r\sum_m\max(|\mathbf b_m|,|\mathbf v_m|)\le r.
$$

**Proof.** Put $C_m=(E_m+E_m^\theta)/2$ and $F_m=E_m-C_m$. The first keeps just the diagonal blocks $a_m,T_m$. When $a_m>0$, $C_m/a_m$ is a unital channel, and if $a_m=0$ the branch vanishes. Hence the contribution from $C_m$ cancels. For $B_m=\mathbf b_m\cdot\boldsymbol\sigma$ and $V_m=\mathbf v_m\cdot\boldsymbol\sigma$ the odd part on a joint input $A$ is

```math
(F_m\otimes{\rm id})(A)=
\frac12\left[I\otimes\mathrm{tr}_S((B_m\otimes I_d)A)
+V_m\otimes\mathrm{tr}_S A\right].
```

For positive $A$ write $`L=\mathrm{tr}_S A`$ and $`N=\mathrm{tr}_S((B_m\otimes I_d)A)`$. Resolve $B_m$ into its two eigenspaces to get $-|\mathbf b_m|L\le N\le|\mathbf b_m|L$. In the eigenbasis of $V_m$ the trace norm is $`(\|N+xL\|_1+\|N-xL\|_1)/2`$ at $x=|\mathbf v_m|$. This is an even convex function, bounded there by its value at $c=\max(|\mathbf b_m|,|\mathbf v_m|)$. At $c$ the two matrices have opposite semidefinite signs, so that value is $`c\mathrm{tr}\,A`$. Decomposition into positive and negative parts gives the bound $`c\|A\|_1`$ for every Hermitian $A$.

On the uniform joint input $R$, the odd contribution is a product of a traceless probe operator with the uniform hidden state. It yields identical probe outputs by the same spin-flip argument as in section 3. Each remaining pre-intervention deviation has trace norm at most $r$ by contractivity. The triangle inequality therefore bounds half the norm of the branch difference by $rc$. Summing the distinguishabilities of the unnormalized branches proves the formula. Conditioning on a rare outcome without its probability would invalidate this proof.

**Complete blindness criterion for the tuned qubit pair.** With pure input available, the instrument is useless under all allowed surrounding unital controls if and only if every $\mathbf b_m$ and $\mathbf v_m$ is zero. Sufficiency follows from the bound. Necessity uses two protocols.

* **Output polarization.** After the one-tick transfer of section 1 the probe is uniform and independent of the hidden pure state. Rotate the output vector of each branch to the positive $X$ direction. After two more ticks the joint distinguishability from reading $-Y$ is $\sum_m|\mathbf v_m|$. This includes a projective $X$ measurement if the final sign is combined with the retained outcome.
* **Input sensitivity.** Start from probe $|+X\rangle$ and the uniform hidden state. Apply a phased swap $q=-i$, common to both candidates. The state is an equal mixture of probe $Z$ eigenstates $\ell=\pm1$ with hidden $Y=-\ell$. Rotate the probe basis so these two states have Bloch directions $\pm\mathbf n$. Apply the instrument, retain $m$ and fully depolarize the probe, an allowed unital operation. The unnormalized hidden state is $(a_m I-(\mathbf b_m\cdot\mathbf n)Y)/2$. A second phased swap with $q=\sigma$ transfers the hidden state to the probe and multiplies its $Y$ component by $\sigma$. Reading $Y$ gives joint distinguishability $\sum_m|\mathbf b_m\cdot\mathbf n|$. Choose $\mathbf n$ along any nonzero $\mathbf b_m$.

Both phased swaps in the second protocol are implementable with forward time. For total duration $T$ in ticks, wait $(T+1)/2$, apply $Z$ on the probe, wait $(T-1)/2$, and apply $Z$ again. The pulses reverse the exchange term and leave $ZZ$ fixed. These two Hamiltonian parts commute, so the exchange runs for one net tick and the phase is $q=-i e^{i\sigma\pi T/4}$. Choose $T=8$ and $T=2$ respectively. With dense control the same distinguishability criterion extends by approximation to the nonzero $g,h$ family of section 2, since the same pairing transformation applies.

## 6 · Distinguishing the mechanism in a laboratory

**Timing tolerance.** At the tuned pair, replace the one- and two-tick waits of the deterministic pure reset by $1+e$ and $2+u$ ticks. Directly substituting in the section 2 response gives

```math
\sigma\,\mathbb E[f]=\cos^2(\pi e/2)\,\cos(\pi u/2)\,\cos(\pi u/4).
```

When each timing error is at most $0.05$ tick in magnitude, the signed mean exceeds $0.990016$ in the ideal model. This bound covers timing alone. Unknown interaction strength, instrument disturbance, pulse widths, nonuniform initialization and losses require independent controls.

**Proposed comparison.** Calibrate $g,|h|$, resonance and signs of the local axes independently. Verify that reinitialization gives product inputs. Randomize trials with a recorded $X$ measurement, the same measurement with outcome hidden from the analysis, a calibrated variable-purity replacement, and a replacement that also restores the hidden uniform state. Check the marginal bits and paired results separately, include every trial, and compare to the normalized returns if independently accessible. Repeating with the opposite initial probe polarization reverses the desired signal. Freeze the protocol and uncertainties before using new counts.

**What would fail.** A reproducible signal with the observer restricted to unital interventions and final probe readings alone would refute at least one assumption of the paired description if both alternatives were physically available to compare. Failure of the predicted pair correlations could indicate another interaction, an unresolved local axis, or disturbance of the hidden register. Reversing an entire paired Hamiltonian remains inside the blindness theorem. Independently changing only one term or supplying an external phase reference for coherent comparison may go beyond it. These restrictions concern what can be inferred through a specified physical interface. They establish no preference for a universal dynamics.

## Offline replay

Run **python -B check.py** with NumPy. The [output](results.txt) checks Hamiltonian derivatives against commutators, conservation of total excitation in free evolution, direct matrix propagations, randomized instruments, dimension-dependent attaining examples, integer-tick measurement and reset protocols, and the comparison with whole-device returns. Enumeration of coordinate projectors is included through $d=7$. The all-dimension argument and all-time indistinguishability are written proofs. Sampled calculations alone could not prove them.
