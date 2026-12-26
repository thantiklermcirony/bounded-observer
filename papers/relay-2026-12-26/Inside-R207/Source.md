# Can the same stationary dynamics prepare the comparison and leave a pointer?

**Daniel John Murray · The Bounded Observer · R207 · 26 December 2026**

[Guide](README.md)

## 1 · The distinction that matters

A source must do more than provide the right energy. It must prepare two alternatives without leaving a record of which one was supplied. A detector must then record a function of the outgoing momenta, including the possibility that no particle pattern was accepted.

Here is a positive, time-independent model in relativistic channel quantum mechanics. Its incoming state is a single scalar source packet, an orthogonal setting label and a blank three-state memory. Its outgoing memory probabilities implement all four comparisons of the reconstruction argument. A **single fixed transformation works for both candidate laws** if they admit the same isometric identification of the incident free channels. This includes different interactions on an ordinary common free channel space. For a family of interactions confined to known radial modes, §5.1 strengthens this to a single additive invariant mass coupling, independent of the unknown interaction strengths. For trace-class internal mass perturbations, §5.2 gives one sequence of additive couplings independent of the unknown interaction, without a known radial span. A second construction requires only the wave isometries but then the transformation of the physical Hilbert space can depend on the candidate.

The model uses nonlocal operators on a continuum of masses. It does not construct a common local apparatus in arbitrary field theories. In particular, a time-independent generator is a weaker requirement than a laboratory assembled from the unknown interactions.

## 2 · A single input envelope for every setting

Let $F,G$ be unit packets in the test and comparison free sectors, with $G$ in the chosen $r$-particle sector. Use the scalar internal states from the reconstruction argument. Let

```math
 J= \mathrm{sgn}\,\cos(L H_r),\qquad
 H_r=\sum_i\frac{(P\cdot p_i)^2}{m^2P^2},\qquad
 \chi_\lambda=F+\lambda JG,\qquad
 \lambda\in\{1,-1,-i,i\}.
```

Resolve the scalar free space in total spatial momentum $\mathbf P$, total invariant mass $W$ and internal variables, absorbing the positive densities into the wave functions. Work in a compact mass window inside a finite open band $(a,b)$ away from thresholds. Choose common normalized external envelopes $g(\mathbf P,W)$ at each $W$. Write $F=g f_W$, $G=g h_W$, with $`\int\|f_W\|^2dW=\int\|h_W\|^2dW=1`$. This restriction is sufficient for the scalar reconstruction experiments. Internal controls may depend on $W$, never on the chosen orientation or boost.

Add two orthogonal scalar channels $A$ and $D$ with one copy each at all masses in this band. They have the same conserved charges as the prepared alternatives. An example is a distinguishable source pair in a scalar partial wave with threshold below $a$, with an additional internal label for $D$. These are extra resources. $D$ is an unused channel, counted as neutral. Define

```math
 u(W)^2=\tfrac12(\|f_W\|^2+\|h_W\|^2),\qquad
 y_\lambda(W)=\frac{f_W+\lambda J h_W}{2u(W)}.
```

Take $y_\lambda=0$ at zeros of $u$. The vector has norm at most one by the triangle inequality and $2xy\le x^2+y^2$. Put

```math
 B_\lambda=y_\lambda+\sqrt{1-\|y_\lambda\|^2}\,D,\qquad
 v_\lambda=(A-B_\lambda)/\sqrt2,\qquad
 R_{\rm in}=I-2|v_\lambda\rangle\langle v_\lambda|.
```

The reflection maps $A$ to the unit vector $B_\lambda$ and conversely. Implement the four reflections as blocks of **one** operator on four orthogonal program labels. The input label is fixed throughout a trial and the same for both interfering alternatives. Apply the reflection only in the blank pointer sector. It commutes with the asymptotic Poincaré action because it mixes scalar copies at equal mass, with identical coefficients for each total velocity.

The common normalized source envelope $g u$ produces amplitude $\chi_\lambda/2$ in the query channel. The rest stays in $D$. The division by two is essential when $`\|F+\lambda JG\|^2`$ depends on the setting or when the two packets have different radial profiles. This prescription works even if the incident sum vanishes on a whole mass interval. It requires no conditional discarding of trials and no transfer between unequal total masses in the asymptotic source operation.

Alternatively, for a prescribed normalized $`\chi_\lambda/\|\chi_\lambda\|`$ alone, choose the incoming radial profile proportional to the fiber norm of $f_W+\lambda J h_W$ and use its unit direction for $B_\lambda$. That version can require different source spectra across settings.

## 3 · From a sign to a pointer

Let $\Pi_+,\Pi_-$ be the two orthogonal projections onto the positive and negative portions of the comparison momentum sector. They vanish on the other sectors. The memory has orthogonal states $0,+,-$ with zero splitting and trivial spacetime action. The outgoing involution

$$
 R_{\rm out}=\Pi_+\otimes X_{0+}+\Pi_-\otimes X_{0-}
             +(I-\Pi_+-\Pi_-)\otimes I
$$

swaps the blank with the indicated sign and leaves all other results blank. We restrict to total spin zero on the tested band throughout. The signs are symmetric scalar functions, so restricting the sign projections to this sector is consistent. No internal angular axis or explicit particle label is recorded.

For the moment consider the sequence $R_{\rm out} S R_{\rm in}$, where $S$ is the candidate scattering extended by identity on the extra channels, program and memory. Write $B$ for the block taking the test input to the comparison sector and $C$ for the block from that sector to itself. Assign values $+1,-1,0$ to the three pointer states. The unconditional mean is

$$
 m_\lambda=\tfrac14\langle BF+\lambda C JG,\ J(BF+\lambda C JG)\rangle .
$$

The unused channel, other particle numbers and probability outside the measured scattering space contribute zero. One can give a fair random bit on a blank. With the inner product linear in the second argument,

$$
 \boxed{m_1-m_{-1}+i(m_{-i}-m_i)=\langle BF,J C JG\rangle .}
$$

Thus the same complex comparison is available with a fixed source envelope. There is a bounded statistical cost. If each measured mean has error at most $\epsilon$, the error in the complex result is at most $`2\sqrt2\,\epsilon`$. Recovering the target two-body or many-body block then uses the separate reference and spectator limits. Those limits are not part of the controller construction.

## 4 · Distinguishing the two time directions without a switching pulse

The following lemma supplies the generator. Choose a fixed identification of the internal scalar multiplicity spaces with one Hilbert space on the band. This is possible for the continuous three-particle scalar space and added channels. One can restrict the band away from channel openings, split into smaller intervals, or pad with unused copies. Keep $\mathbf P$ and the band coordinate separate. Use a smooth increasing coordinate $\theta$ from that band to $(0,2\pi)$, with nonzero derivative on the interior and the square-root Jacobian included. The free energy is

$$
 h_0=\sqrt{W^2+|\mathbf P|^2}.
$$

Let $P_{\rm e}$ project onto mass-coordinate Fourier modes $e^{in\theta}$ with $n\ge0$, and $P_{\rm l}=I-P_{\rm e}$ on the band. They are operators in the free comparison space, distinct from the pointer projections. For every free packet $z$ in this space,

```math
 \|P_{\rm l}e^{-ith_0}z\|\to0\quad(t\to-\infty),\qquad
 \|P_{\rm e}e^{-ith_0}z\|\to0\quad(t\to+\infty).
```

For fixed momentum and smooth compactly supported coefficients, the derivative of the Fourier phase $-th_0(\theta)-n\theta$ in each unwanted mode has magnitude at least $\epsilon |t|+|n|$ on the support. One integration by parts gives $O((|t|+|n|)^{-1})$ for the coefficient. The sum of squares tends to zero. Approximate by finite sums of smooth coefficient functions times fixed multiplicity vectors and use dominated convergence in momentum. This proves the norm statement. It requires no smoothness of the eventual sign function.

Write $K_s=(I-R_s)/2$ for $s={\rm in,out}$. These are bounded projections that commute with $h_0$. On the band define

$$
 D_{\rm e}=\exp(i\pi P_{\rm e} K_{\rm in} P_{\rm e}),\qquad
 D_{\rm l}=\exp(i\pi P_{\rm l} K_{\rm out} P_{\rm l}),\qquad
 D=D_{\rm e}D_{\rm l}.
$$

Extend by identity on all other sectors. The factors have orthogonal active subspaces. At early times $D_{\rm e}$ acts asymptotically as $R_{\rm in}$ and $D_{\rm l}$ as identity. At late times the roles reverse and the surviving operation is $R_{\rm out}$. These statements hold also for the adjoints because the limiting operations are involutions. Explicitly,

```math
 \|(D^{\pm1}-R_{\rm in})e^{-ith_0}z\|\to0\quad(t\to-\infty),
 \qquad
 \|(D^{\pm1}-R_{\rm out})e^{-ith_0}z\|\to0\quad(t\to+\infty).
```

For example $(P_{\rm e}K_{\rm in}P_{\rm e}-K_{\rm in})e^{-ith_0}z$ has norm bounded by the two late-mode tails of $z$ and $K_{\rm in}z$ at early times. The bound tends to zero since $K_{\rm in}$ commutes with the energy. Telescoping each power gives the same limit for polynomials, hence exponentials by uniform convergence on the unit ball. The unwanted factor minus identity is bounded in norm on the packet by twice its unwanted mode tail. This proof also applies to discontinuous but measurable projections varying with $W$. The quantitative time needed can depend strongly on their variation.

## 5 · A single stationary experiment for two laws in a common channel model

Here is the additional hypothesis for making the *same* change to both candidates. Let $H$ be either stationary physical generator including the free extra channels, with a **common isometry** $I_c$ embedding the free comparison space in the physical space. Assume $I_c$ preserves spatial momentum, rotations and the memory labels. Assume the strong limits

$$
 W_\pm=\lim_{t\to\pm\infty} e^{itH} I_c e^{-ith_0}
$$

exist on the free channels, intertwine the Poincaré representations and act trivially on the memory. The symbol $W_\pm$ denotes an operator here, while $W$ without a subscript denotes invariant mass. The physical dynamics preserves the unperturbed pointer. These assumptions include the case $I_c=I$ for a pair of candidate mass interactions on one channel space. They are not implied by knowing only the scattering amplitudes of arbitrary local field theories.

Define

$$
 \Gamma=I-I_c I_c^\dagger+I_c D I_c^\dagger,\qquad
 H'=\Gamma H\Gamma^\dagger .
$$

Conjugate the full physical representation by the same $\Gamma$. It is unitary, with unchanged spatial translations and rotations because $D$ acts only on mass and internal scalar variables. Boosts can change. Energy remains positive and time evolution is a single group. The transformation $\Gamma$ is fixed by the chosen experiment and the common embedding. It contains no matrix element of the unknown collision.

Retain the original free channel comparison $I_c$. Since $\Gamma^\dagger I_c=I_c D^\dagger$, §4 gives the exact wave isometries

```math
 W'_-=\Gamma W_- R_{\rm in},\qquad
 W'_+=\Gamma W_+ R_{\rm out}.
```

Consequently $`W_+^{\prime\dagger}W'_-=R_{\rm out} S R_{\rm in}`$ with $S=W_+^\dagger W_-$. Both source and pointer are implemented in a single time-independent evolution in this fixed calibration. The complete scattering commutes with the free total four-momentum. The operators mixing the Fourier modes of mass do not individually commute with free energy. During the process the conserved energy is that generated by $H'$. This is not a claim that the apparatus operates by transformations commuting with the bare energy at every intermediate instant.

**An actual late memory reading.** For input $z$ with blank memory, put $q=W_-R_{\rm in}z$. It has blank memory. Evolve the corresponding exact incoming scattering state under $H'$. At time $t$ this gives $\Gamma e^{-itH}q$. The part of this vector that changes the blank is

$$
 I_c(D-I)I_c^\dagger e^{-itH}q .
$$

At late times this is easy to evaluate if the wave operators are complete. Without completeness, require the additional escape condition

```math
 \|I_c^\dagger e^{-itH}(I-W_+W_+^\dagger)q\|\to0 .
```

Indeed the component in the range of $W_+$ equals $e^{-itH}W_+ S R_{\rm in}z$, which approaches $I_c e^{-ith_0} S R_{\rm in}z$ in norm by the wave limit. The other component is discarded in the expression above by the escape condition. Apply §4 to the remaining free vector. Projection onto either nonblank pointer now gives exactly the limiting squared norm from §3. Convergence means that the record probabilities persist at arbitrarily late times. No claim of resilience to subsequent noise follows.

Without that escape condition the computed scattering-channel probabilities still hold, but a separate argument is needed for a bare pointer outside the wave range. The model in §6 gives such an argument at a price.

### 5.1 · A common additive interaction for a family of unknown forces

The same conjugation of two generators need not add the same term to them. There is a useful case where we can enforce this stronger condition. Take $I_c=I$ and candidate invariant masses

$$
 M_V=M_0+V,\qquad M_0=W,\qquad H_V=\sqrt{M_V^2+|\mathbf P|^2}.
$$

On the scalar band suppose $V$ is a bounded self-adjoint interaction supported on a known finite list of radial modes tensored with the internal space. Assume the same positive-energy representation and existence of the wave limits as in §5. The interaction acts only on the query and leaves the program and pointer untouched. Its strengths and internal matrix elements may be unknown. The list needs to contain the interaction range, with no requirement to know which vectors are used. A finite-dimensional range of arbitrary wave functions can also be treated by removing their individual projected spans below.

Let $E$ denote the finite-dimensional radial span, and $Q_s$ the radial projection onto $P_s E$, for $s={\rm e,l}$. Tensor these radial operators with the identity on internal variables. Replace $P_s$ by

$$
 \widetilde P_s=P_s-Q_s .
$$

These are still mutually orthogonal projections. Both annihilate $E$. Furthermore $`\|Q_s e^{-ith_0}z\|\to0`$ in either time direction. For each radial basis vector and a simple tensor, the relevant coefficient is an oscillatory integral of an integrable function in the strictly increasing free energy at fixed momentum. Change variables in the interior and use the Riemann–Lebesgue lemma. Finite sums, norm density and dominated convergence handle all packets. Thus the desired asymptotic action in §4 is unchanged. For factors approaching the identity use the vanishing of $\widetilde P_s e^{-ith_0}z$ on the unwanted side. For the surviving factor use the vanishing of $(I-\widetilde P_s)e^{-ith_0}z$ there. Completeness of the two projected frequency spaces is unnecessary.

Use the resulting $\Gamma$ in §5. It fixes the entire interaction range pointwise. Self-adjointness gives $\Gamma V\Gamma^\dagger=V$. Consequently the **same additive invariant mass coupling** works for every such candidate,

```math
 M'_V=\Gamma M_V\Gamma^\dagger=M_0+V+K,\qquad
 K=\Gamma M_0\Gamma^\dagger-M_0,\qquad \|K\|\le b-a.
```

The norm estimate follows by subtracting the midpoint of the band on which the change acts. The controller $K$ depends on the chosen probes and the protected radial span, with no dependence on the unknown entries of $V$. At zero total spatial momentum it is also the common additive Hamiltonian term. In a moving frame one takes the square root of $`(M'_V)^2+|\mathbf P|^2`$. Conjugating the candidate representation gives the claimed covariance. The preparation, unknown interaction and readout now occur in the scattering of **one stationary mass operator**. No intermediate instruction, input-dependent pulse or query-specific change of coupling is used.

For each fixed $V$, the generator with coupling $K$ and the original one are unitarily equivalent. Holding the input ports and memory fixed is therefore critical. The protected modes can encode substantial prior information and $K$ is generally nonlocal in the original variables. The finite radial assumption applies to the channel example. No such property of an unknown local quantum field follows from this construction.

### 5.2 · An interaction-independent sequence without a known list of modes

There is a less restrictive result in the invariant mass model. It is important to distinguish exact implementation with a specified protected range from convergence for every fixed member of a class.

Take a scalar band with a constant multiplicity space, including the extra channels and finite memory. Assume that $V$ on the **internal mass space** $L^2((a,b),dW;\mathcal K)$ is trace class, self-adjoint, and that $M_0+V$ is bounded below by a strictly positive mass. Use a direct integral of the same mass operator over total spatial momentum. There is no trace-class assumption on the identity factor for the overall motion. Work with an isolated band model throughout this subsection. A generic many-body field interaction need not meet this hypothesis.

At each integer $N\ge1$ keep only Fourier modes $n\ge N$ for the early projection and $n\le-N$ for the late projection. Use §4 to form $\Gamma_N$ with these projections. The finite missing modes times the internal identity vanish asymptotically as in §5.1 for each fixed $N$. Set

```math
 K_N=\Gamma_N M_0\Gamma_N^\dagger-M_0,\qquad
 M^{\rm device}_N=M_0+V+K_N .
```

The sequence $K_N$ depends on the chosen probes and on the free channels alone. It is independent of $V$, bounded by $b-a$ in operator norm, and converges strongly to zero. Indeed $\Gamma_N$ and its adjoint differ from identity only on the Fourier tails. The device mass is unitarily equivalent to $M_0+V_N$, with

```math
 V_N=\Gamma_N^\dagger V\Gamma_N,\qquad
 \|V_N-V\|_1\to0 .
```

The last limit follows first for rank-one terms by strong convergence and then for trace class by finite-rank approximation. Positivity of the device mass follows for sufficiently large $N$.

Write $S(V)$ for the scattering of $M_0+V$ relative to $M_0$. The wave operators exist and are complete on the absolutely continuous parts by the [Kato–Rosenblum theorem](https://projecteuclid.org/journals/proceedings-of-the-japan-academy/volume-33/issue-5/Perturbation-of-continuous-spectra-by-Trace-class-operators/10.3792/pja/1195525063.pdf). At fixed total spatial momentum the increasing function taking positive mass to energy gives the same wave operators by the [trace-class invariance principle](https://msp.org/pjm/1975/59-1/pjm-v59-n1-p27-p.pdf#page=2). The positive spectral interval avoids zero, so the energy function can be extended smoothly and strictly increasingly outside this interval. The same facts apply to $V_N$. The wave-operator calculation of §5 gives the device scattering **exactly** as

```math
 S^{\rm device}_N=R_{\rm out}\,S(V_N)\,R_{\rm in}.
```

In this formula the intermediate operator with perturbation $V_N$ can mix memory states. The exact memory interpretation is obtained in the limit, where $V_N$ is replaced by $V$. Completeness ensures that all scattered packets used here approach free channel vectors in norm at late times.

For clarity, the required stability of scattering follows from the following estimate. For $X,Y$ two trace-class mass perturbations and free unit packets $f,g$ with essentially bounded internal norms as functions of $W$,

```math
 |\langle g,(S(X)-S(Y))f\rangle|
 \le 2\pi\|X-Y\|_1\|f\|_\infty\|g\|_\infty .
```

Compare $e^{-it(M_0+Y)}\Omega_+(Y)g$ and $e^{-it(M_0+X)}\Omega_-(X)f$ by differentiating their inner product. Its limits at positive and negative infinity are $\langle g,S(X)f\rangle$ and $\langle g,S(Y)f\rangle$. Its derivative inserts $i(Y-X)$ on the second vector. For a unit vector $u$ the component of the second vector along $u$ has time $L^2$ norm bounded by $`\sqrt{2\pi}\|f\|_\infty`$, by intertwining and Plancherel applied to $\langle(\Omega_-(X)^\dagger u)(W),f(W)\rangle$. The first vector has the corresponding bound with $g$. Expand $Y-X$ into rank-one terms and apply Cauchy–Schwarz in time. This proves the estimate.

By unitarity and conservation of the free mass, take $g=S(Y)f$ to obtain

```math
 \|(S(X)-S(Y))f\|^2
 \le 4\pi\|X-Y\|_1\|f\|_\infty^2 .
```

Here the norm bound extends by homogeneity to nonunit packets. Norm convergence for all packets follows by density. Thus $`S^{\rm device}_N`$ converges strongly to the desired composite scattering. The bound is uniform on trace-norm compact families for a fixed bounded incident packet. It provides no universal choice of $N$ for an unbounded class.

The order of limits is essential. For fixed settings and fixed $N$, take scattering times large. Then increase $N$. At any fixed time the bounded strongly vanishing control has vanishing effect as $N$ grows, by the integral formula for evolution differences in mass time or strong continuity of the bounded functional calculus for the moving Hamiltonian. The controls shift into the far past and future of a packet. This limit does not remove the time resource.

## 6 · What the wave isometries alone permit

For a possibly incomplete field-theory scattering space, suppose only that there are incoming and outgoing Poincaré intertwining isometries $W_-,W_+$ from the free space to the physical space. Extend these by free extra channels and the blank memory as before. There is a mathematical construction for each candidate separately,

$$
 \Gamma_{\rm e}=I+W_-(D_{\rm e}-I)W_-^\dagger,\quad
 \Gamma_{\rm l}=I+W_+(D_{\rm l}-I)W_+^\dagger,\quad
 \Gamma=\Gamma_{\rm l}\Gamma_{\rm e}.
$$

Both factors are unitary by isometry of $W_\pm$. There is no assumption that they commute. Each acts as identity on the complement of its defining wave range. They preserve total spatial momentum and rotations. Use the single physical generator $H'=\Gamma H\Gamma^\dagger$ again. The input is an extra free source, so at early times its undressed motion is known.

For any physical vector $q$, the identity
$W_\pm^\dagger e^{-itH}q=e^{-ith_0}W_\pm^\dagger q$
and §4 give

```math
\begin{aligned}
 \Gamma e^{-itH}q &\simeq
 e^{-itH}\big[I+W_-(R_{\rm in}-I)W_-^\dagger\big]q
 &&(t\to-\infty),\\
 \Gamma e^{-itH}q &\simeq
 e^{-itH}\big[I+W_+(R_{\rm out}-I)W_+^\dagger\big]q
 &&(t\to+\infty).
\end{aligned}
```

Here $\simeq$ means norm error tending to zero. At early times apply the late factor to the already approximated vector, which is the undressed evolution of another fixed vector. This avoids assuming equality of the two wave ranges. For $q=W_-R_{\rm in}z$ the early expression reduces to $e^{-itH}W_-z$. For the late expression the part orthogonal to the outgoing range remains blank. The nonblank pointer probabilities therefore approach §3 without an escape assumption. Equivalently a packet started far enough in the past in the free source approaches this result by norm preservation. Components of the late-time approximation with different pointer values evolve independently under $H$.

There is a control cost hidden here. The operators $W_\pm$ can depend on the entire interaction being probed. Thus the prescription in §6 establishes compatibility of these dynamics and probabilities for each law. It supplies no **common physical implementation** in the absence of further structure such as §5. An abstract identity written in scattering variables can otherwise hide the answer inside the apparatus.

There is also a useful bound within this construction. Since $W_\pm$ intertwine total momentum and energy, $\Gamma$ acts only on the physical mass band and preserves spatial momentum. For each fixed $\mathbf P$, the spectra of $H$ and $H'$ on this band lie in the same interval of length at most $b-a$. Their difference in operator norm is at most $b-a$, by subtracting the common midpoint, and it vanishes off the band. A narrow band can therefore make the instantaneous perturbation small. That bound says nothing about locality, the cost of prescribing the wave isometries or the duration required for the limit.

## 7 · Limits on interpretation and finite checks

Unitary conjugation alone is not evidence for a new law. In both constructions the comparison with the original free channels and memory is held fixed. Conjugating the entire identification and all measured operators as well would merely change the description. The unequal early and late asymptotic actions are essential. For the converse situation in which identification is preserved asymptotically see [Ekstein, Equivalent Hamiltonians in Scattering Theory](https://journals.aps.org/pr/abstract/10.1103/PhysRev.117.1590) and [Polyzou, Eqs. 4.9–4.12](https://homepage.physics.uiowa.edu/~wpolyzou/papers/3bf_paper_3.pdf#page=7).

The model uses the following resources.

* Unpriced scalar internal source channels, exact program labels and a degenerate persistent memory.
* An interaction specified in mass and channel coordinates. The sign masks and the incoming test shapes are built into the device.
* Arbitrarily long propagation at fixed finite settings, followed by the separate limits in the reconstruction argument.

It does not establish spatial locality or cluster separability of the controller, production of the required interaction by the same local field, a finite-cost memory reset, or a uniform convergence rate as the sign oscillations become finer. The new Poincaré representation is obtained by conjugation. Spatially local operations in the original theory need not be spatially local in the fixed detector calibration. These distinctions prevent a channel model from being mistaken for an autonomous field-theoretic observer.

The files `source.py` and `source.txt` give three complementary tests.

1. In 160 finite examples the input weights vary independently across invariant masses. A contraction allows probability to leave the observed channel. The common input, neutral unused branch and two signed counts reproduce the complex comparison without division by the accepted fraction.
2. Four scalar momentum bins are chosen in a band about $W=4.5m$ with half-width $d=0.01m$. A first choice $L=18$ failed because the sign changed within the band. At $L=14$ both signs occur and the four bin centers have strictly positive margins throughout the window. A finite quadrature compares free dynamics with an active-line mass interaction of the type derived in the angular experiment, using increasing mass $W=4.5-0.01\cos\theta$ in $m=1$ units. The latter exchanges the cosine and sine half-integer bases by conjugation, here giving a negative rank-one perturbation of a positive band and the same scattering sign. All bins carry the same total scalar representation. The protected mode in §5.1 is the lowest half-integer sine function over the mass coordinate, tensored with every internal label. The controller is verified to fix it pointwise for all four program settings. Both candidates therefore use the same additive mass coupling. The test propagates under the dressed generator and compares the late pointer probabilities with the predicted signed experiment. At fixed momentum magnitudes 0 and 3, the largest absolute error among the pointer probabilities drops below $10^{-7}$ at scaled half-duration $dt=140$ on the 512-point grid. The finite parameters test the controller formula, not the large-$`L`$ reference limit. The finite grid has recurrences, so its long-time behavior is not a substitute for the continuum proof.
3. With the protection of §5.1 switched off, the trace error for one synthetic rank-one term fell from about 0.00882 to 0.000292 as the Fourier cutoff moved from 1 to 512 on a 16,384-point grid. This tests the approximation of the perturbation in §5.2, with no universal rate implied.
