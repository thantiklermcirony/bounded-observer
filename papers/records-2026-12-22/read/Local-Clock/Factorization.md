[All studies](../../ORDER.md) · [Original source](../../collection/Local-Clock/Factorization.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can two separated laboratories share the expanding clock?

[Guide](README.md) · [Homogeneous law](../Expanding-Clock/Selection.md) · [Earlier clock consistency test](../Record-Law/Clock.md) · [Calculation](../../collection/Local-Clock/factorization.py) · [Results](../../collection/Local-Clock/factorization.txt)

**Finite quantum results under explicit locality assumptions.** Two sealed labs can each have a square-root clock. Treating the square root of their combined energy as the local clock in both labs gives a different answer. In a two-bit example, the remote switch changes the probability of a local mark by at least **0.9998**. Even when we condition on a reading of an internal clock, a remote load generally changes the result. We characterize the finite unitary records that escape this last problem.

The distinction matters for the programme. Chapter 20 compared records at the same **global volume** in a homogeneous model. It did not claim that separated experimenters can call that comparison locally. Here we test the stronger extension. We also derive the exact error of the best nonsignalling approximation for a class of spectra and a sharp bound on the coherence lost by requiring agreement of local and global gravitational momenta.

## 1. What the test assumes

Use $v>0$ on the expanding branch, with $b,\eta>0$ and the calibrated background offset subtracted as in [chapter 20](../Expanding-Clock/Selection.md). The one-clock proposal is

```math
i\eta\,\partial_v\psi=K_{\rm all}(v)\psi,\qquad
K_{\rm all}(v)=\sqrt{\frac{H_A(v)\otimes I+I\otimes H_B(v)}{b v}} .
```

All systems in the equations below are finite dimensional. Energies under a root are nonnegative. Parts of the test need three further assumptions.

1. The labs have independent tensor factors. The initial data, local controls and readouts used in each test are available. There is no superselection restriction on those coherences.
2. Each lab can identify the comparison events locally. During the test the settings and the distant readout are spacelike separated. The same event labels are used for both remote choices.
3. No other dynamical fields or exchanges between the labs correct the proposed evolution in this interval.

Locality then requires that changing an independent preparation in B cannot change an outcome probability in A. A channel is nonsignalling from B to A if its A output depends only on the A input marginal. This is the finite channel criterion used in [Beckman, Gottesman, Nielsen and Preskill](https://arxiv.org/abs/quant-ph/0102043). The criterion uses no Euclidean distance law. The physical identification of spacelike events is additional input.

A common change of parameter leaves the propagators between the same events unchanged. Choosing different events according to the remote setting would abandon premise 2. General relativity can invalidate the premises through constraints on initial data, gravitational dressing or the global nature of the comparison. This paper supplies no two-lab solution of those constraints and predicts no observed faster-than-light communication.

## 2. A switch whose energy returns to baseline

Use two qubits and set $P=|-\rangle\langle-|$ in A with $|-\rangle=(|0\rangle-|1\rangle)/\sqrt2$, and $Q=|1\rangle\langle1|$ in B. Start in $|0\rangle_A|j\rangle_B$ for $j=0,1$. With identities on the other factors suppressed, choose

$$
H_A+H_B=bv\left[I+g(v)\left(3P+\frac{105}{16}Q\right)\right].
$$

Split the background between the labs in any fixed positive proportions. Let $u=(v-v_0)/\eta$. In $u$ the pulse rises from 0 to 1 as $\sin^2(\pi u/(2d))$ on $[0,d]$, stays at 1 for $2\pi$, follows the reversed ramp and then stays off. Take $d=1/100$ and $g=0$ before the pulse. The Hamiltonian includes both switched loads. They start and end degenerate. The model permits pressure work $-\partial_v H$ during the change. The work source and compliance with relativistic energy conditions would need a separate physical model.

All projectors commute. The gap driving A in $u$ is

$$
\Delta_j(g)=\sqrt{1+(3+105j/16)g}-\sqrt{1+(105j/16)g}.
$$

On the plateau the gaps are $1$ and $13/4-11/4=1/2$. On either ramp $0\le\Delta_j(g)\le\sqrt{1+3g}-1\le1$. The two total phases therefore lie in $[2\pi,2\pi+2d]$ and $[\pi,\pi+2d]$. The probability $p_j$ of reading 1 in A is the squared sine of half the respective phase. Hence

$$
p_0\le d^2,\qquad p_1\ge1-d^2,\qquad p_1-p_0\ge 4999/5000.
$$

After the switch the probability stays fixed, even if readout is delayed. Every nonsignalling substitute has one common probability for these two inputs and must miss at least one by $4999/10000$. This example needs independently variable *stress histories*. A rule allowing only a fixed charge sector, or restricting measurements to observables commuting with an unchanging local energy, could remove the test. Degenerate endpoints alone do not.

## 3. Exact error for constant loads

Order the pressureless eigenvalues $x_i$ in A and $y_j$ in B increasingly. The diagonal unitary has entries $e^{i\phi_{ij}}$ with

$$
\phi_{ij}=-\tau\sqrt{x_i+y_j},\qquad
\tau=\frac{2(\sqrt{v_f}-\sqrt{v_i})}{\eta\sqrt b}.
$$

A diagonal unitary is nonsignalling precisely when every mixed phase difference is zero modulo $2\pi$. To see necessity, compare the relative phase of an equal A superposition of two rows when B occupies two different columns. For sufficiency, subtract the first row and first column, adding back the shared corner. Only local phases remain. Thus a differentiable function of the *sum* generating nonsignalling evolutions for all positive loads and arbitrarily short intervals must be affine. Indeed continuity in duration removes the phase wrapping and the resulting identity $f(x+h+y)-f(x+y)$ independent of $y$ makes $f'$ constant. This also applies pointwise to a continuous time-dependent generator by shrinking each interval.

### How much change is necessary?

Measure distance by the largest output trace distance $`\frac12\|\rho-\sigma\|_1`$ for a common input including an arbitrary untouched reference. This is half the diamond norm of the channel difference. Use unwrapped phases. Write

$$
d_{ij}=\phi_{i+1,j+1}-\phi_{i+1,j}-\phi_{i,j+1}+\phi_{ij},\qquad
D=\sum_{ij}d_{ij},\qquad \theta=D/4.
$$

The sum telescopes to the mixed difference at the four corners. Assume all $d_{ij}\ge0$, as for the negative square root by convexity, including a zero corner by continuity. Simultaneous sign reversal is harmless. Let $C=\cos\theta$, $S=\sin\theta$.

**Theorem.** For $0\le D\le\pi$ the distance to the nearest product unitary is $S$. The distance to the nearest nonsignalling channel lies in $[CS,S]$ and is **exactly $CS$ for $0\le\theta\le2/5$**. The same exact value holds for two levels per lab for the entire range, taking the absolute principal mixed phase in that case. The lower bound already holds under one-way nonsignalling. The attaining channel uses local unitaries and shared classical randomness.

For $x=(1,4,9)$, $y=(0,3,105/16)$ and $\tau=1$, the distances are $0.1999105578\ldots$ and $0.1958751933\ldots$, respectively. The [rational calculation](../../collection/Local-Clock/factorization.txt) encloses them. The result for arbitrary dimension outside the stated small-angle range is a pair of bounds.

**Proof.** At $D=0$ the gate factors. Otherwise assign probability $\mu_{ij}=d_{ij}/D$ to the product involution $L_{ij}$ whose diagonal entry at row $k$, column $l$ is $s_i(k)s_j(l)$, with $s_i(k)=1$ for $k>i$ and $-1$ otherwise. Put $R=\sum\mu_{ij}L_{ij}$. The matrix of phases $\theta R$ on the diagonal has precisely the prescribed mixed differences, since each cut contributes 4 only at its own crossing. Remove the remaining row and column phases by local unitaries. This leaves $U=\exp(i\theta R)$, with $-I\le R\le I$.

For any pure input including a reference, $`\mathrm{Re}\,\langle U\rangle\ge C`$, so comparison with the identity costs at most $S$. Convexity extends the bound to mixed inputs. On the four extreme entries $R$ has the checkerboard signs. The equal product superposition of the two endpoints on each side evolves into a state with Schmidt coefficients $C,S$. Its overlap with a product is at most $C$, giving the matching lower bound. With B instead set to either endpoint, A's two possible pure outputs have trace distance $\sin(2\theta)$. The triangle inequality gives the nonsignalling lower bound $CS$.

To attain it use the channel

$$
\Lambda(\rho)=C^2\rho+S^2\sum_{ij}\mu_{ij}L_{ij}\rho L_{ij}.
$$

For $|r|\le1$ and $\theta\le2/5$ we need

$$
\left|(C+S)e^{i\theta r}-C^2-iS^2r\right|\le\sqrt2 CS. \tag{1}
$$

The square of the left side is even. Its derivative divided by $2r$ for $`0<r\le1`$ is

$$
S^4+(C+S)\theta\left[
(\theta C^2-S^2)\frac{\sin(\theta r)}{\theta r}-S^2\cos(\theta r)\right]\ge0.
$$

Indeed $\theta C^2\ge2S^2$ follows from $C\ge1-\theta^2/2\ge23/25$ and $S\le\theta$. Also $\sin t/t\ge\cos t\ge0$ on this range. Equality in (1) holds at $r=\pm1$ for every $\theta$ in the theorem. These are the only eigenvalues needed in the binary case.

Take $\rho=|\psi\rangle\langle\psi|$ with reference allowed and any unit vector $w$. Let $a=\langle w|\psi\rangle$ and $z=\langle w|R|\psi\rangle$. By (1), the spectral theorem and Cauchy–Schwarz,

$$
|\langle w|U|\psi\rangle|^2
\le \left(\frac{C^2|a|+S^2|z|+\sqrt2 CS}{C+S}\right)^2
\le C^2|a|^2+S^2|z|^2+CS
\le\langle w|\Lambda(\rho)|w\rangle+CS .
$$

The middle inequality pairs $(C|a|,S|z|,\sqrt{CS})$ with $(C,S,\sqrt{2CS})$. The last uses convexity of the squared modulus. Since $U\rho U^\dagger-\Lambda(\rho)$ is traceless with at most one positive eigenvalue, the bound on this eigenvalue bounds the trace distance. Use convexity and restore the same local phases on both outputs. This proves the theorem.

## 4. What if the labs keep separate volumes?

Give each lab its own positive-root reduction at $v_i$, with common units and $R_i=\sqrt{H_i(v_i)/(b v_i)}$. On the tensor product require

```math
i\eta\,\partial_{v_A}\psi=R_A(v_A)\psi,\qquad
i\eta\,\partial_{v_B}\psi=R_B(v_B)\psi .
```

The propagator is the tensor product of the two local propagators. Independent paths of advancing the clocks give the same result, even if each local generator fails to commute with itself at different readings. Given the two calibrated local actions on **all** observables, this solution is unique up to phase. The quotient of any two implementing unitaries commutes with both full matrix algebras, hence is scalar. This is a local replacement for separated cells only. It has no spatial gradients or interactions. Path independence here is weaker than spacetime covariance or closure of gravitational constraints with arbitrary lapse.

On a synchronized trajectory $v_A=\alpha v$, $v_B=\beta v$, $\alpha+\beta=1$, with constant positive fractions, the two reductions give

$$
K_{\rm sep}=\alpha R_A+\beta R_B,\qquad
K_{\rm all}=\sqrt{\alpha R_A^2+\beta R_B^2}.
$$

In this comparison take the same local Hamiltonians on that trajectory and the zero of momentum fixed by the two constraints. A direct identity gives

$$
K_{\rm all}^2-K_{\rm sep}^2=\alpha\beta(R_A-R_B)^2 .
$$

The many-cell generalization is $`\sum_{i<j}\alpha_i\alpha_j(R_i-R_j)^2`$. On independent cells of equal mean root and common variance $\sigma^2$, its expectation is $(1-\sum_i\alpha_i^2)\sigma^2$. Subdivision alone need not suppress it.

The two calibrated momenta agree on a state exactly when every occupied joint component has equal local roots. Equal means do not suffice. Tracing out B on this matching subspace removes all A coherence between distinct roots. This is an instantaneous statement. Agreement throughout a history requires the evolving state to stay on the matching subspace. A common scalar phase can be unobservable in the matter channel, so the squared-momentum difference is a test of the calibrated constraints. Section 3 is the separate operational channel test.

### A sharp coherence bound

Suppose $R_A$ has two eigenvalues $`r_0<r_1`$ with projectors $P_0,P_1$, and $g=r_1-r_0$. Define a visibility $`V=2\|P_0\rho_A P_1\|_1`$, equal to ordinary fringe visibility for a two-state interferometer with balanced recombination. For any joint state and any B spectrum,

```math
\boxed{\delta=\mathrm{tr}\,\rho(K_{\rm all}^2-K_{\rm sep}^2)
\ \ge\ \alpha\beta g^2 V^2/4 .}
```

When $K_{\rm all}\le M I$ with $M>0$, commutation and the identity above give $`\mathrm{tr}\,\rho(K_{\rm all}-K_{\rm sep})\ge\delta/(2M)`$.

**Proof.** Condition the A state on a spectral measurement of $R_B$ with result $t$. Write the conditional state as $\rho_t$ and its two weights as $p_0(t),p_1(t)$. The trace-norm triangle inequality and Hilbert–Schmidt Cauchy–Schwarz applied to $P_0\sqrt{\rho_t}\sqrt{\rho_t}P_1$ give $V\le 2\mathbb E\sqrt{p_0p_1}$. The conditional mean squared difference from $t$ is at least the conditional variance $g^2p_0p_1$. Averaging and squaring the first bound proves the claim.

For equality take a half-and-half mixture of two pure A preparations with weights $(1-p,p)$ and $(p,1-p)$, using the same relative phase. Pair each with a B eigenstate whose root is the corresponding conditional mean of $R_A$. Then $V=2\sqrt{p(1-p)}$ covers the full range and all inequalities are equalities. At $p=1/5$, $\alpha=1/3$, $(r_0,r_1)=(1,4)$, the B roots are $8/5,17/5$, $V=4/5$ and $\delta=8/25$. The equality construction varies the B spectrum. A prescribed remote spectrum can cost more.

## 5. Can an observer escape by asking only what a local clock reads?

There is an exact exception for records conditioned on an internal pointer. We can reconstruct its structure. Keep constant loads over one fixed span $\tau>0$. Model A by a finite clock with orthonormal pointer basis $|t\rangle$ and a system with arbitrary input. Write $J=|0\rangle\otimes I$ for initialization at the ready reading and $h=\sum_j\lambda_j E_j\ge0$ for A's Hamiltonian with distinct occupied energies $\lambda_j$. Allow B an independent pressureless energy $y\ge0$. The single operation amplitude at pointer $t$ is

$$
K_t(y)=(\langle t|\otimes I)e^{-i\tau\sqrt{h+yI}}J
=\sum_j e^{-i\tau\sqrt{\lambda_j+y}}M_{tj},
\qquad M_{tj}=(\langle t|\otimes I)E_jJ .
$$

There is no unobserved local environment in this argument. Include a passive reference of zero energy maximally entangled with the input system. For each $t$, demand that the **normalized** joint output on system and reference be independent of $y$ whenever that outcome occurs, across an open interval of loads.

**Reconstruction.** Each family $`\{M_{tj}\}_j`$ must lie on one complex line or vanish. Conversely that condition suffices. If the required normalized records are unitary transformations $W_t$ of the system, define $G=\sum_t|t\rangle\langle t|\otimes W_t$ with $W_0=I$. Then on the subspace reached from $J$ by spectral projections, undoing $G$ turns $h$ into a clock Hamiltonian tensored with the identity on the system. Conversely every such construction gives load-independent conditioned gates. Remote energy can still change the probabilities of the pointer readings.

**Proof.** Applying $K_t(y)$ to half the entangled pair identifies the matrix with a vector up to a fixed normalization. Equal pure output states force these vectors to be collinear, including the zero amplitude. The functions $e^{-i\tau\sqrt{\lambda_j+y}}$ are linearly independent on every open positive interval. A relation continues by real analyticity down to $y>-\min\lambda_j$. On approaching that endpoint the derivative of only the minimum-energy term diverges, forcing its coefficient to vanish. Iterate on the remaining terms. Projection off the prescribed line now makes every coefficient zero. Collinearity gives the converse directly.

In the unitary case $M_{tj}=c_{tj}W_t$. Since $\sum_j E_jJ=J$, the ready gate is scalar up to phase and we choose it to be $I$. Any never-seen outcome may use any unitary. Put $c_j=\sum_t c_{tj}|t\rangle$. Then $G^\dagger E_jJ=c_j\otimes I$ in map notation. Orthogonality of the $E_j$ makes the nonzero $c_j$ mutually orthogonal and $\sum_j c_j=|0\rangle$. On their span choose the clock Hamiltonian with eigenvectors $c_j$ of eigenvalues $\lambda_j$. This proves the asserted restriction of $G^\dagger hG$ and its converse. The result leaves all orthogonal, unprepared sectors undetermined.

**Finite test.** With $m$ occupied energies, $m$ loads $y_k$ suffice whenever $Z_{kj}=e^{-i\tau\sqrt{\lambda_j+y_k}}$ is invertible. Such choices exist by functional independence and are generic by analyticity. If deviations of the unnormalized reference vectors from the specified line have norm at most $\epsilon$ at the sampled loads, the corresponding coefficient deviations are at most $`\|Z^{-1}\|_\infty\epsilon`$ by the maximum absolute row sum. For the three spectra and span in section 3 the [calculation](../../collection/Local-Clock/factorization.py) encloses the imaginary part of $\det Z$ between $0.0189010197$ and $0.0189010198$ and bounds $`\|Z^{-1}\|_\infty`$ by $317.4432$. The latter bound is conservative. Exact identifiability need not imply a robust experiment.

**The unconditional obstruction.** Suppose in addition that every pointer probability on the entangled test state is load independent on the interval. Real analyticity extends that constancy to all $y>0$. For finite $h$,

$$
e^{i\tau\sqrt y}e^{-i\tau\sqrt{h+yI}}\longrightarrow I\qquad (y\to\infty).
$$

Thus every non-ready reading has probability zero, which on a full-rank input marginal means its operation vanishes. A finite clock in this class cannot both tick at that fixed global comparison and have all its reading frequencies independent of arbitrary remote loading. This uses one fixed span and one fixed local Hamiltonian under the load variation. It does not cover relational comparisons that change the span, local data or constraints.

**A finite load bound.** If the local spectrum lies in $[L,U]$ with $`0\le L<U`$, compare the unitary with a scalar whose phase is the midpoint of the extreme unwrapped phases. The operator-norm difference is bounded by half the phase width, using $|e^{is}-1|\le|s|$. The scalar cannot move the ready state. Thus the probability of *any* non-ready reading satisfies

$
p_{\rm tick}(y)\le\min\left\{1,
\frac{\tau^2(U-L)^2}{4(\sqrt{y+U}+\sqrt{y+L})^2}\right\}.
$

For a known tick probability $p>0$ at one load, a second load with $y+L\ge\tau^2(U-L)^2/(8p)$ gives at most $p/2$. The required second load may lie outside a physically accessible range.

### The flying detector as a check

In [the local chain, section 4](Trigger.md), conjugation by the controlled gate $G$ leaves a path Hamiltonian plus a free internal Hamiltonian $H_0$. Suppose we try to insert this **entire** finite chain into the global square root, with a remote additive load. Take the initial position to be the first site and assume that arbitrary internal inputs are available. In a single eigenspace of $H_0$ the remaining free term is a scalar, precisely the case permitting load-independent normalized gates. The position probabilities still obey the finite load bound.

Across two or more internal energies even a single chosen arrival site cannot implement one fixed normalized unitary for all remote loads on an interval. To see this, let $f$ be a normalized top eigenvector of the path Hamiltonian and $\Pi$ the top internal energy projector. The path eigenvalue is simple and $f$ has no zero components. For a chain of $n$ sites numbered from zero its components are proportional to $(-1)^x\sin(\pi(x+1)/(n+1))$. The highest total energy projector in the conjugated frame is $|f\rangle\langle f|\otimes\Pi$. At site $x$ its coefficient in the reconstruction proof is $f_x\overline{f_0}W_x\Pi$, where $W_x$ is the gate accumulated along the chain. This is nonzero and rank deficient, so it cannot be proportional to a unitary on the full internal input. The argument concerns the proposed new global evolution. The local chain uses its own ordinary linear Hamiltonian and does not incur this obstruction.

## 6. Decision for the programme

The single homogeneous clock survives as a global comparison. Its direct use as a common local trigger with freely variable independent loads fails the stated locality test. Independent calibrated clocks repair that failure in separated cells at a calculable cost to the homogeneous momentum law. Conditioning on successful pointer records alone can hide the failure, so an experiment must also count missed and delayed readings.

[The local area model](Geometry.md) changes the dynamics by retaining a propagating gravitational field. For the global-root proposal the next physical check is whether constrained, gravitationally dressed local preparations and detectors allow the same independent histories and event identifications as in section 1. Loss of that independence would remove the inference of signalling. An interacting completion must then supply the changed local observables, allowed initial data and record probabilities. The finite factorization result alone supplies none of those dynamics.

### Reproduction

Run [factorization.py](../../collection/Local-Clock/factorization.py) with Python 3.10 or later and compare [factorization.txt](../../collection/Local-Clock/factorization.txt). No external packages or field data are used. The calculation encloses roots by integer square roots, sines by alternating bounds, and the determinant by Taylor remainders and a telescoping product estimate. It checks the cut decomposition on rational phase approximations and the two exact worked examples. The general proofs above are analytic and have not been checked in Lean.
