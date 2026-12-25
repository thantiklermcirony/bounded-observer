# How many parts can an observer discover from inside?

**Daniel John Murray · The Bounded Observer · R166 · Local mathematical draft**

[Interactive example](turns.html) · [Unknown source](Source.md) · [Finite depth](Depth.md) · [Proof in Lean](FromReturns.lean) · [Verification](Checks.md)

An instrument has switches. Nobody labels a switch “particle one”, specifies a direction, or tells us how many levels the instrument has. Which features of its internal structure are forced by what comes back?

**Three binary questions, each with a move that changes its answer while preserving the previous ones, can force eight orthogonal possibilities.** The moves can interfere with questions we have yet to ask. The model need not supply three spins, a spatial grid or even a dimension. The crucial issue is how much of the system the observer's comparisons cover.

| What the observer can do | What follows if the exact tests pass | Three questions |
| --- | --- | --- |
| Read uniform trace returns on the whole space | The dimension is divisible by $2^n$. [Formal result](FromReturns.lean) | 15 settings, dimension $8,16,24,\ldots$ |
| Compare two registers with full support after a first exchange reading | The same divisibility, even with unequal weights. [Proof](Bright.md) | 18 means |
| Start from an arbitrary independent source, use bounded random preparations and two Lüders exchange readings | A reachable span of at least $2^n$ dimensions. [Proof](Depth.md) | 21 means, at most six preparation steps per arm |
| Keep measuring the signed effects of exchanges and allow the rank to stabilize | The exact reachable dimension and its uniform trace comparison. [Proof](Source.md) | Cost depends on the source and controls |

Each row names a different experiment. A setting can require many trials. In the third row an explicit 105-level instrument passes all 21 tests. The next step exposes the extra level. **Proving a minimum and counting the whole are different tasks.** The test cannot certify the absence of a further inaccessible sector.

[R165](Prior.md) studied an unknown interaction on a **given** register with specified field profiles. Here we ask when the register itself can be inferred. A second route with continuous switching recovers visible controls, tests a spin interpretation and bounds the hidden multiplicity. Neither route derives a unique Hamiltonian of nature. All examples here are mathematical or simulated.

## 1. The start and the added assumptions

Use a monoid of composable records, an operation $`x\mapsto x^*`$ reversing products, and a complex reading $W$ satisfying the programme's [One Law](https://github.com/thantiklermcirony/bounded-observer/blob/d6339a17acb6340407608318b5cdc2bb75fcf060/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257). This is a positivity requirement for all the specified mixtures and permutations of alike trips. It is stronger than saying someone has limited resources. The published theorem gives a finite matrix realization $U$ respecting multiplication and adjoints with $`W(x)=\mathrm{Tr}\,U(x)`$. Assume $W(1)\ne0$. Hence $W(1)=D$ is a positive integer.

Select reversible words $x$ with $`x^*x=xx^*=1`$. Their matrices are unitary. Write $\tau=\mathrm{Tr}/D$ and ask for the scalar

$$
p(x)=|W(x)/W(1)|^2=|\tau(U(x))|^2 .
$$

This treats access to the necessary words and returns as an experimental assumption. Squaring removes a phase and normalizing removes a count. Multiplying a realization by an independent identity factor multiplies $W(1)$ and every $W(x)$ by the same integer while leaving $p$ unchanged. The tests below must respect that ambiguity. [Source](Source.md) explains a way to recover a count on the reachable space by recording extra observations.

## 2. A half-step resolves what every whole step can hide

Take two toggles in dimension four. Write $X,Z$ for the usual Pauli matrices. Set

```math
L=X\otimes I,\qquad
R_\theta=\cos\theta\, I\otimes Z+\sin\theta\,Z\otimes X.
```

The terms of $R_\theta$ anticommute, so $R_\theta^2=I$. At zero degrees the toggles commute. At ninety degrees they anticommute. At either endpoint, every word reduces up to a sign to $I,L,R_\theta$ or $LR_\theta$ according to the two letter parities. Only $I$ has nonzero trace. Thus **every whole-toggle word agrees in squared return**, even at equal total dimension. At the first endpoint the two generators label independent binary readings. At the second they provide two axes of one two-level factor, repeated twice.

Now offer $B=(I+iL)/\sqrt2$ and $C=(I+iR_\theta)/\sqrt2$. Their squares are the toggles up to phase. Direct multiplication gives

$$
p(LR_\theta LR_\theta)=\cos^2(2\theta),\qquad
p(BC^2BC^2)=\sin^4\theta,\qquad
p(BC^2B^\dagger C^2)=\cos^4\theta.
$$

The middle test separates the endpoints with predictions zero and one. At $45^\circ$ neither sign relation fits. [Move the slider](turns.html) or [inspect the calculations](turns.py). The half-step is an extra available operation. It cannot be inferred from the whole-toggle words alone.

## 3. Why the half-step is recognizable

Test $p(B)=1/2$ and $p(B^2)=0$ for an unknown reversible control. Adjust the irrelevant scalar phase so $\tau(B)=1/\sqrt2$. Put $A=(B+B^\dagger)/2$. Then

```math
\tau(A^2)=\frac{1+\mathrm{Re}\,\tau(B^2)}2=\frac12,\qquad
\tau\big((A-I/\sqrt2)^2\big)=0.
```

Zero variance under the full trace forces $A=I/\sqrt2$. Unitarity then gives $B=(I+iX_B)/\sqrt2$ for a traceless Hermitian involution $X_B$. [Turns.midpoint](Turns.lean) expresses this without square roots. For a scalar $s$ with $|s|^2=2$, $H=sB-I$ is skew-adjoint, squares to $-I$ and is traceless. Thus $H=iX_B$.

Take another calibrated half-step $C$ with involution $Y$. Write $X=X_B$. Since $\tau(XYXY)$ is real by cyclicity and conjugation, expansion gives

```math
\sqrt{p(BC^2BC^2)}=\frac{1-\tau(XYXY)}{2}
=\frac{\|XY-YX\|_2^2}{4},
```

```math
\sqrt{p(BC^2B^\dagger C^2)}=\frac{1+\tau(XYXY)}{2}
=\frac{\|XY+YX\|_2^2}{4},
\qquad \|A\|_2^2=\tau(A^\dagger A).
```

A dark first word proves commutation. A dark second proves anticommutation. [FromReturns.pattern](FromReturns.lean) derives these implications in one realization from the original Law and the specified readings. Its dark equalities use $W(w)=0$, equivalent here to $p(w)=0$.

## 4. A triangular test of dimension

Use $n$ half-steps $B_j$ and $n$ arbitrary reversible moves $V_j$. Ask for the following readings.

| Which controls | Required value | What it establishes |
| --- | --- | --- |
| Each $j$ | $p(B_j)=1/2$, $p(B_j^2)=0$ | A binary observable $X_j$ |
| Each $j$ | $p(B_j V_j B_j^\dagger V_j^\dagger)=0$ | $V_j$ reverses $X_j$ |
| Each $`i<j`$ | $p(B_i B_j^2 B_i B_j^2)=0$ | $X_i$ and $X_j$ commute |
| Each $`i<j`$ | $p(B_i V_j B_i V_j^\dagger)=0$ | $V_j$ preserves $X_i$ |

For the two tests involving $V$, set $Y=VXV^\dagger$. The amplitudes in absolute value with $B^\dagger$ and $B$ in the third position are $(1+\tau(XY))/2$ and $(1-\tau(XY))/2$. They equal $`\|X+Y\|_2^2/4`$ and $`\|X-Y\|_2^2/4`$. This proves the indicated implications without calibrating a midpoint for $V$.

Every joint eigenspace of earlier questions is preserved by $V_j$ and split into two equally sized spaces by $X_j$, since $V_j$ exchanges the two sides. Repeat. The $2^n$ final eigenspaces all have dimension $D/2^n$. Choosing a basis in each realizes the questions as the standard diagonal binary observables on $n$ factors with a common multiplicity. The moves can scramble later answers. Reusing the same question and flip twice passes all requirements except preservation, demonstrating why that row matters.

The table uses $3n+2\binom n2=n^2+2n$ settings. [FromReturns.triangular](FromReturns.lean) proves $2^n\mid D$ directly from the Law and these word conditions for arbitrary $n$. Lean numbers the cuts in descending order. [Cuts.divide](Cuts.lean) follows one sequence of projections and halves the trace at each step, finishing with the integer trace of an idempotent. The equal-sector description above is a written argument. The theorem assumes neither mutually commuting moves nor a known register. It does assume successful comparisons.

## 5. When actual pairs of axes are forced

Suppose every pair of calibrated controls has one of the two signs of Section 3. Form the binary matrix $b$ with a one for anticommutation and a zero for commutation. The diagonal is zero. If the rank over the two-element field is $2r$, the controls generate at least $r$ two-level factors in the sense below.

Products of the involutions, ordered by label, have commutation sign $(-1)^{x^\mathsf T b y}$ for binary exponent lists $x,y$. Their squares are scalar signs. Rephase each product by $1$ or $i$ to obtain a Hermitian involution. Choose any pair with sign minus. Add one or both chosen exponent vectors to each remaining vector to cancel its pairings with them. The chosen two-dimensional block has rank two and is now orthogonal to the remainder. Iteration gives $r$ pairs with negative sign within pairs and positive sign between pairs, followed by a commuting radical. This proves the even-rank assertion too.

For one pair diagonalize the first involution. The second exchanges its eigenspaces. Choose an orthonormal basis of the positive space and its image as basis of the negative space. In these coordinates the pair is $Z\otimes I,X\otimes I$. Every operator commuting with both has identical diagonal blocks and zero off-diagonal blocks. Continue on the multiplicity space. Thus

$$
\mathcal H\simeq(\mathbb C^2)^{\otimes r}\otimes\mathbb C^m,
\qquad D=2^r m .
$$

The paired algebra acts as the full matrix algebra on the first factor. The radical acts by commuting involutions on the last. Different generating pairs can give different coordinates. An algebraic factor need not be a spatially separated particle. This distinction fits the wider work on [observable-induced tensor structure](https://arxiv.org/abs/quant-ph/0308043). See [Accuracy](Accuracy.md) for bounds when the signs and moments are imperfect. Its four-control design excludes dimensions below four under the stated intervals. Even then, dimension 4,001 can pass while leaving remainder one.

### A weaker table that does not need half-steps

For a finite group $G$, label words $f_g$ with $f_1=1$. Suppose all nonidentity labels have zero squared trace and $f_g f_h$ agrees with $f_{gh}$ under the following test. Put $a(z)=|W(z)|^2$ and test

```math
a(x^*x)-a(x^*y)-a(y^*x)+a(y^*y)=0 .
```

The left side is the unnormalized squared Hilbert–Schmidt distance between $U(x)\otimes\overline{U(x)}$ and $U(y)\otimes\overline{U(y)}$. The paired matrices therefore form a group representation. Its group average is idempotent with trace $D^2/|G|$, an integer. Hence $|G|\mid D^2$. In particular $4^n$ such labels force $2^n\mid D$. [Parts](Parts.lean) and [FromReturns.capacity and binary](FromReturns.lean) formalize this route. Section 2 shows why recovering a factor structure needs more than this count.

## 6. Connecting the experiments to dynamics

For the following route assume the same finite carrier, independent inputs, the exchange instrument of [Source](Source.md), and a finite list of fixed additive Hamiltonian switches with a matched time reference. Permit the continuous histories required below. The route uses exact expectations and analytic functions. A finite table of arbitrary unitaries alone does not supply it.

1. **Count the reachable space.** Apply the rank plateau test, using two incommensurate durations per generator, to get the common invariant sector and recover its uniform comparison. Use this same sector in every subsequent step.
2. **Identify the visible motion.** [Visible](Visible.md) characterizes which models agree on every history. The squared character gives a minimum compatible dimension $D_{\min}$ and a unique finest independent division of the visible algebra. The counted dimension must be a multiple of $D_{\min}$. A hidden interaction or an invariant pure state can still differ between models.
3. **Test for spin structure.** [Calibration](Calibration.md) uses a fourth-moment equality on each minimal nonzero ideal of the static control algebra. When its full criterion passes, each such ideal acts as one spin-half control. If there are $n$ of them, the reachable multiplicity is the measured dimension divided by $2^n$. A separate calibrated tag recovers signed means and covariances for coefficients of nonidentity visible strings.
4. **Check the hidden motion.** [Leakage](Leakage.md) detects coupling to that multiplicity through a curvature and gives a separate bounded-bandwidth test. Its independent extra factor is invisible to the normalized history data alone. Its measurement of active purity is an alternative to the signed chains.
5. **Identify an interaction when justified.** If the multiplicity is one and the specific field profiles can be implemented, the R165 result applies. A calibrated even interaction covering all but at most one site resolves its remaining even-term signs. [Exchange](Exchange.md) instead studies a known register and its apparatus jointly, allowing them to interact and relaxing the preparation requirement. That experiment relies on externally identified sites.

### One alternative to a calibrated interaction

[Does equilibrium select the interaction sign?](Orientation.md) connects R165 to the unknown-source experiment. Compare the original source, the virtually balanced source and a mixed pair. Provided all groups with sign freedom have nonuniform marginals, their signs can then differ only by one simultaneous reversal. One independently known inequality about mean energy fixes that choice. A positive-temperature Gibbs source is sufficient. The direction of that inequality is extra information. The probabilities alone admit a simultaneous reversal with inverted populations.

For two spins prepared at the specified temperature and coupling, a six-hold sequence predicts a mean product of signs of $0.81$ for one interaction and $0.01$ for the other. Uniform sampling yields $0.25$ in both cases. The [test script](passive.py) checks strict assumptions and an example of a misleading preparation.

## 7. What would break the account?

An empirical test should first calibrate the interpretation of the sign measurements and the independence of preparations. Reserve comparison words for validation. The complementarity prediction $\sqrt{p_{\rm direct}}+\sqrt{p_{\rm echo}}=1$ follows from individual half-step calibration for **every** pair, including intermediate angles. A resolved discrepancy outside the calibration and sampling errors challenges the assumed unitary and readout model. A verified dimension of six together with the full three-question table would contradict the combined premises. Neither outcome by itself identifies which premise failed. [Accuracy](Accuracy.md) states the finite-error version for the separate paired-axis experiment.

The step toward the larger programme is that the size, factorization and sampling rule of a proposed quantum register can now be investigated together. **The problem still open is the origin of the apparatus.** An autonomous physical model must explain where the independent inputs, repeatable exchange, controllable switches and trustworthy clock come from. We have characterized what these resources can identify. Selecting why a particular interaction, gravity law or particle spectrum occurs in nature is a further question. [Checks](Checks.md) distinguishes machine proofs, written arguments and simulations.
