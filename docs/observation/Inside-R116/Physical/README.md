[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R116/Physical/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# A swap record in two positive-energy copies

**R116 · Conditional realization for a frozen quadratic field**

[Precision and ambiguity](Precision.md) · [Timing proof](../../../../papers/observation-2026-12-24/Inside-R116/Physical/Time.lean) · [Matrix check](../../../../papers/observation-2026-12-24/Inside-R116/Physical/check.py) · [Numerical results](../../../../papers/observation-2026-12-24/Inside-R116/Physical/check.txt)

Can we detect unequal speeds without identifying the modes in advance? In this model two copies let us ask one sharp question before and after the trial. The question concerns the sign under exchange of the copies. It works even when initially neither copy has a definite phase or a known mode label.

**Main result.** On a finite one-excitation band, a single binary record tests whether a recorded interference port has the same effect on every mode. A literal second exchange measurement gives a stronger, directly computable test. Both the preparation and this readout can commute with the free energy of the two copies, even for different mode energies. A calibrated change in the rate of one copy is an extra physical control. The existence of observers does not guarantee it or guarantee that the record survives.

## 1. Which frequencies can be used?

Take a single spatial direction in a homogeneous frozen model. Use a periodic coordinate $z$ and a nonzero Fourier pair $\pm p$, $p>0$. For $n$ real scalar fields the longitudinal variables are $y=(\partial_z\delta\phi,\delta q)$. With the canonical bracket for $\delta\phi,\delta q$, the Poisson operator of $y$ is $J\partial_z$. Assume

```math
 K=\begin{pmatrix}C&B^\top\\ B&A\end{pmatrix}>0,\qquad
 J=\begin{pmatrix}0&I\\ I&0\end{pmatrix},\qquad
 M=JK,\qquad \dot y=M\partial_z y .
```

The density is $y^\top K y/2$. This is the **principal quadratic model** on that band. The zero mode, transverse gradient constraints, potentials, interactions of the perturbations and background evolution are outside this calculation. In particular this step does not quantize a nonlinear gravitating system.

Use real columns $w_j$ satisfying $Mw_j=\lambda_j w_j$ and $w_i^\top K w_j=\delta_{ij}$. They exist since $K^{1/2}JK^{1/2}$ is real symmetric and has $n$ eigenvalues of either sign. With orthonormal Fourier functions and convention $e^{isz}$, write $u_j(s)=w_j^\top K y(s)$ for $s=\pm p$. Then

$$
 u_j(s)^\dagger=u_j(-s),\qquad
 \dot u_j(s)=is\lambda_j u_j(s),\qquad
 [u_j(s),u_k(s')]=-\hbar s\lambda_j\delta_{jk}\delta_{s,-s'} .
$$

The commutator follows by multiplying the Fourier Poisson bracket by $i\hbar$ and using $w_j^\top KJKw_k=\lambda_k\delta_{jk}$. Thus $`a_j=u_j(-p\,\mathrm{sign}\,\lambda_j)/\sqrt{\hbar p|\lambda_j|}`$ annihilates an oscillator. Substituting in the symmetrically ordered quadratic energy gives $\sum_j\hbar p|\lambda_j|(a_j^\dagger a_j+1/2)$. Each real mode contributes one oscillator per column for this Fourier pair.

On the one-excitation space of dimension $d=2n$, subtract the vacuum energy and use $\hbar p$ as energy unit. The Hamiltonian is

$$
 H=|M|,\qquad H|j\rangle=v_j|j\rangle,\qquad v_j=|\lambda_j|.
$$

Here absolute value is spectral in the $K$ inner product. The identification uses the energy-orthonormal columns. A reference species can be included as a direct summand with the same preparation and controls.

**A failed experiment.** Two uncoupled reciprocal massless fields can have speeds $1$ and $1/2$, with $A=I$, $B=0$, $C=\mathrm{diag}(1,1/4)$. For each polarization the two opposite physical momenta have the **same positive energy**. Equal-time opposite-momentum paths then have identical internal evolutions, regardless of the unequal speeds. A balanced recombiner always returns the bright port. Interpreting the two signs of the classical generator as opposite quantum energies would give a spurious constraint.

## 2. A forward-time comparison and one fixed bit

Use distinguishable copies $A,B$ of the same band, one excitation in each. $S$ swaps their complete states. This is a swap of two registers. The particles themselves need no antisymmetric statistics. Set $P_\sigma=(I+\sigma S)/2$ for $\sigma=\pm1$.

Prepare the copies independently in the same stationary full-rank density $\tau$. Write $p_j$ for its eigenvalues in a common eigenbasis with $H$. For a thermal band conditioned on exactly one excitation in each, the single-copy weights are $p_j=\exp(-\beta\hbar p v_j)/\sum_l\exp(-\beta\hbar p v_l)$, with positive finite inverse temperature $\beta$. The joint ordered distribution before the first measurement is $p_jp_k$. Measure $S$ without resolving individual modes. The natural priors and joint weighted states are

$$
 \pi_\sigma=\frac{1+\sigma\sum_jp_j^2}{2},\qquad
 \pi_\sigma\rho_\sigma=P_\sigma(\tau\otimes\tau)P_\sigma .
$$

Each unordered pair $`j<k`$ contributes weight $p_jp_k$ to **each** sign through $(|jk\rangle+\sigma |kj\rangle)/\sqrt2$. Each diagonal $jj$ contributes $p_j^2$ only to plus. At infinite temperature within the selected finite band the priors are $(d\pm1)/(2d)$. Assume $d\ge2$. Equal-prior tests can instead use conditioned ensembles with known sign at the writer. Withhold that sign from the receiver. The error formulas below use the natural priors. Perfect discrimination is independent of positive priors.

During the comparison, copy B accumulates duration $a$ in units of $1/p$. A balanced path qubit coherently selects durations $a+\kappa$ and $a-\kappa$ for A with $a>|\kappa|$. Equivalently the dimensionless generator for a unit interval is

$$
 a(H_A+H_B)+\kappa Z_{\rm path}H_A .
$$

Both branches have positive rates. The interaction commutes with the free energy. Recombine and irreversibly record the sum or difference port. The output operators, after factoring out the common $V\otimes V$ with $V=e^{-iaH}$, are

$$
 L_0=\cos(\kappa H)\otimes I,\qquad
 L_1=-i\sin(\kappa H)\otimes I .
$$

The omitted common evolution commutes with the swap. A path-dependent vacuum or control phase needs cancellation for these exact port formulas. All operations above can commute with $H_A+H_B$ given degenerate pointer states, a controlled swap and the specified rate interaction. For example a balanced qubit, controlled swap and measurement in its original balanced basis implement $P_\sigma$. This is a finite Hamiltonian construction. It presupposes access to a matched copy, one-excitation filtering, coherent timing, and a control that multiplies the entire band Hamiltonian uniformly. It provides no local field hardware for that control. Fluctuations of a real clock, energy costs of switching and erasure, and localization of the modes require separate analysis.

## 3. Perfect recovery from the port and both copies

For a known setting define $E=\cos^2(\kappa H)$. The two inputs have supports exactly $P_+$ and $P_-$ by full rank. Perfect recovery requires orthogonal output supports at each port, equivalently $P_-(E\otimes I)P_+=0$ and the same condition for $I-E$. Hermiticity and the swap identity now give

```math
 [E\otimes I,S]=0
 \quad\Longleftrightarrow\quad E\otimes I=I\otimes E
 \quad\Longleftrightarrow\quad E=\frac{\mathrm{tr}\,E}{d}I .
```

The last implication takes the partial trace. The argument works for any two resolved single-Kraus ports acting on A, with full retention of both copies. Lost environments can invalidate sufficiency. A single fixed two-copy question has tested the **whole** effect without rotating the mark into each eigenmode. A rank-deficient preparation may miss an unoccupied speed entirely.

For the natural priors the optimal error at known duration is

$$
 P_{\rm opt}=\frac12\left[1-
  \left(\sum_jp_j|\cos \kappa v_j|\right)^2-
  \left(\sum_jp_j|\sin \kappa v_j|\right)^2\right].
$$

Indeed the difference of the two weighted input states is $S(\tau\otimes\tau)$. In a port with diagonal amplitudes $f_j$, its image maps $|jk\rangle$ to $p_jp_k f_k\overline f_j |kj\rangle$. The sum of the singular values is $(\sum_j p_j|f_j|)^2$. Maximizing the correct probability means choosing the positive spectral subspace of the difference in each port. This gives half of one plus the total trace norm as success. The required projectors commute with the total free energy since $jk$ and $kj$ have equal sums. They can depend on the unknown spectrum.

## 4. A readout without a fitted decoder

Measure $S$ a second time, ignoring the port. The probability that the signs disagree is exactly

```math
 \boxed{P_{\rm flip}=\frac{1-|\mathrm{tr}(\tau e^{i\kappa H})|^2}{2}
 =2\sum_{j<k} p_jp_k\sin^2\left(\frac{\kappa(v_j-v_k)}2\right).}
```

For each pair and each input sign the probability of flipping is $\sin^2(\kappa(v_j-v_k)/2)$, by resolving the relative phase in the exchange basis and averaging the two arms. The diagonal pairs never flip. A common path phase cancels since the port is ignored. This formula also holds for an incoherent fair choice of rates without interference. Such a choice alone does not implement the resolved-port recovery problem.

Here $P_{\rm opt}\le P_{\rm flip}$. Equality holds when $0\le\kappa v_j\le\pi/2$ for all occupied modes. At other settings, signs in a port may be correctable. For speeds $1,3$ at $\kappa=\pi/2$ with equal total weights, optimal discrimination is perfect but the literal reader flips half the time. A recorded flip therefore need not refute optimal recoverability. Perfect literal agreement at two positive durations of irrational ratio forces all occupied speeds equal, since every difference times both durations must be a multiple of $2\pi$.

For an unreported random duration the literal error is the average of this formula, with the same preparation and matched common evolution on both copies. The optimal error with the duration erased is at least the average known-duration optimum, since a receiver with extra information can always ignore it. If all durations obey the quadrant restriction, the same literal decoder is optimal throughout and this lower bound is attained.

**Illustration.** The launch comparison in R111 gives $v=\sqrt{1-\eta/48}$ for the transverse field. In the frozen two-species example, give a unit-speed reference total weight $f$ and the transverse field weight $1-f$. Then $P_{\rm flip}=f(1-f)[1-\cos(\kappa(1-v))]$. With $f=1/2$, $\eta=12$ and $\kappa=\pi/2$ the error is about 0.00552. This is a proposed test in a different apparatus from the travelling pulse of R111. A finite-band speed inferred in matter need not be the principal speed of a field in the high-frequency limit.

## 5. An equilibrium shortcut, including the whole finite spectrum

There is a separate test that needs **only the first swap**, if a restricted Gibbs preparation can be trusted. Use $x=\beta\hbar p>0$, $Z(x)=\sum_j e^{-xv_j}$ and let $Q(x)$ be the mean initial swap sign. Then

$$
 Q(x)=\mathrm{tr}(\tau_x^2)=\frac{Z(2x)}{Z(x)^2},\qquad
 Q(x)-\frac1d=\sum_j(p_j-1/d)^2 .
$$

At known dimension a single exact sign expectation $Q(x)=1/d$ forces all $v_j$ equal. When the dimension is unknown, compare two different positive temperatures on the same band. Writing $\langle v\rangle_x$ for the Gibbs mean, direct differentiation gives

```math
 \frac{d}{dx}\log Q(x)=2(\langle v\rangle_x-\langle v\rangle_{2x})
 =2\int_x^{2x}\mathrm{Var}_t(v)\,dt .
```

Thus the two expectations are equal exactly when all speeds coincide. Even the temperature scale may be unknown if the two preparations have distinct positive $x$. These are ensemble expectations. One sign from one trial cannot establish the equality.

**Finite inversion.** At known dimension $d\ge2$, exact values of $Q$ at just $d-1$ settings

$$
 x,\ 2x,\ \ldots,\ 2^{d-2}x
$$

determine all $d$ speeds with multiplicities up to a common additive shift, for known $x$. Indeed write $a_j=e^{-xv_j}/Z(x)$, $s_k=\sum_j a_j^k$. From $s_1=1$ and $s_{2k}=Q(kx)s_k^2$ the settings give the power sums for $k=1,2,4,\ldots,2^{d-1}$.

To prove uniqueness suppose a second list $b_j$ gives these same sums. The integer step function

```math
 F(t)=\#\{j:a_j\le t\}-\#\{j:b_j\le t\}
```

vanishes near zero and above both lists. Unless identically zero it has $m\le d-1$ sign changes ignoring zero intervals. Its total variation is at most $2d$, while leaving zero, changing sign $m$ times and returning to zero costs at least $2+2m$. Integration gives $`\int_0^\infty t^{k-1}F(t)\,dt=0`$ at every listed exponent.

Choose one positive point separating each successive pair of opposite signs, using a jump location for a direct crossing. There is a nonzero linear combination of the first $m+1$ monomials $t^{k-1}$ vanishing at these $m$ points by linear algebra. Such a combination has at most $m$ positive zeros with multiplicities. Divide by its lowest power and differentiate, then apply Rolle's theorem inductively to the remaining at most $m$ terms. Hence the specified roots are simple with no others. Choose its overall sign to agree with $F$ wherever $F$ is nonzero, apart from endpoints. The integral of their product is then positive, contradicting the zero integrals. The lists therefore agree. Finally $v_j-v_l=x^{-1}\log(a_l/a_j)$.

For example the four-mode check starts with probabilities $0.1,0.2,0.3,0.4$. Three measured purities give $s_2=0.3$, $s_4=0.0354$, $s_8=0.00072354$. The script reconstructs all four entries by solving for the elementary symmetric coefficients and retaining positive real roots. A known reference fixes the shift if its place in the list is identified, for instance as a known fastest mode. The sorted spectrum alone cannot attach arbitrary species labels.

**Price of the shortcut.** A projected Gibbs state needs an equilibrating reservoir and verified selection of one excitation in the same complete band for each copy. A mixture with arbitrary mode-dependent sampling weights could present a uniform state for any spectrum. Identical, independent preparations and the correct mode count also require checks. The inverse uses an exponentially wide temperature range as $d$ grows. Rare thermal modes, close speeds and finite samples can make it impractical. This test diagnoses a model from equilibrium statistics. It gives no reason the swap must survive a later comparison.

## 6. Scope and replay

Two unequal speeds are fully consistent with reliable records of a different kind. For instance each individual species label survives every diagonal delay and recorded port in the failed example. The power of this test comes from protecting **exchange coherence** between different assignments of equal total energy. A reason nature should protect that particular record in every tested direction remains an independent premise.

Run `python -B check.py` with NumPy and assertions enabled. The script compares full two-copy density matrices with both error formulas, checks the longitudinal mode normalization and exercises the opposite-momentum failure and the correctable alias. The calculated numbers describe the stated finite model.
