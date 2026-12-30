# Can a closed clock certify that its answer is ready?

**Daniel John Murray · Bounded Observer R417 · 30 December 2026 · Written argument for review**

[Guide](README.md) · [R415 machine](../Draft-R415/Apparatus.md) · [Readiness bound](../Draft-R415/Visit.md) · [Checks](invariant.py) · [Output](invariant.txt)

The eight-position machine has a particularly revealing test. With a correctly timed inspection its records are certainly ready. Averaging the readiness effect over the entire interacting dynamics yields exactly $I/2$. A coin now gives the right readiness frequencies. An invariant joint test can still give the right conditional record frequencies, provided it reaches into the hidden part of the machine. Access to the clock and both visible records alone cannot do that.

## 1. Which effects are being averaged?

Use one fixed bare work energy, as in R415, and keep all operations within this space. Subtract that scalar energy. The **full** generator on the space is
$$
 H=W(T\otimes I)W^\dagger,\qquad
 W=\sum_{j=0}^{n-1}|j\rangle\langle j|\otimes V_j,\qquad
 V_0=I,\quad V_j=O_j V_{j-1}.
$$
The real symmetric tridiagonal clock $T$ has every nearest-neighbour hopping nonzero. The gates $O_j$ are orthogonal. All conclusions about a fixed full energy refer to this chosen bare sector. Extra degenerate sectors to which a detector can transfer the state would require a new analysis.

Let $R_C$ project onto the last $r$ positions, with $`1\le r<n`$, and set $R=R_C\otimes I$. Suppose $V_j=V$ on those positions. The physical test at an instant has outcomes $Q_b=R_C\otimes E_b$ and $I-R$ for unready, where the positive work effects $E_b$ sum to identity. The restriction tested here is that each **effective** outcome operator must commute with $H$.

The eigenvectors $u_a$ of $T$ have nonzero endpoints and the eigenvalues are simple. The first coordinate determines all others by the three-term recurrence. With normalized real eigenvectors put
$$
 J_a x=W(u_a\otimes x),\quad P_a=J_aJ_a^\dagger,\quad
 r_a=\langle u_a,R_C u_a\rangle,\quad w_a=|u_a(0)|^2.
$$
Each $P_a$ is a full energy projection and $`0<r_a<1`$. Time averaging an operator $B$ in the Heisenberg picture over $[0,L]$ as $L\to\infty$ gives $\Delta B=\sum_a P_a B P_a$. The off-energy terms average to zero. Every invariant effect has the unique form $\sum_a J_a M_a J_a^\dagger$, with arbitrary work effects $0\le M_a\le I$. It can implement different measurements in different energy spaces.

Define $F_b=V^\dagger E_b V$. Direct compression gives
$$
 J_a^\dagger R J_a=r_a I,\qquad J_a^\dagger Q_b J_a=r_a F_b.
$$
Consequently

```math
 \boxed{\Delta R=\sum_a r_a P_a,\qquad
 \Delta Q_b=(\Delta R)\,W(I\otimes F_b)W^\dagger.} \tag{1}
```

This is a normalized invariant measurement including $I-\Delta R$. Real $E_b$ give real effects. Taking the positive square roots as measurement operators preserves each full energy space. A degenerate extra pointer can store the result via the isometry obtained by attaching a different pointer value to each square root. Complete this isometry to a unitary separately within each energy space. This grants a collective interaction and a fresh pointer. It does not construct a self-triggering interaction.

For a launch $|0\rangle\langle0|\otimes\rho$, the probability of an accepted record $b$ is

```math
 \bar r\,\mathrm{Tr}(\rho F_b),\qquad
 \bar r=\sum_a w_a r_a\le r/(r+1).
```

The inequality is the [R415 long-visit bound](../Draft-R415/Visit.md) on the scalar clock. Preparing the full-energy state $J_a\rho J_a^\dagger$ instead replaces $\bar r$ by $r_a$. A mixture with the same $\rho$ on every energy space gives the corresponding weighted average. If the encoded input varies with energy, acceptance reweights it by $r_a$ and can select a biased sample.

## 2. The computation inside the detector

Any invariant effect, restricted back to the launch, measures $\sum_a w_a M_a$ directly on the initial work. Conversely for **any** work measurement $M_b$ one can install
$$
 L_b=W(I\otimes M_b)W^\dagger
     =\sum_j |j\rangle\langle j|\otimes V_j M_b V_j^\dagger .
$$
It commutes with $H$. Setting $M_b=F_b$ reproduces the final answer distribution with probability one of returning an answer, even at launch. In this construction the operator on the launch position is the entire terminal measurement transported back through the program. This preinstalls the rule for computing the answer. The value of an unknown input need not be known. The averaged test (1) retains the same transported rule and adds an energy-dependent acceptance weight.

There is no nonzero invariant effect that clicks **only** on a genuinely ready state in the sense $0\le B\le R$. Its range would have to contain an energy eigenvector supported entirely on the ready positions. Every nonzero vector $J_a x$ has a launch component. In particular $R$ itself cannot be measured sharply by such an effect.

For the reflection-symmetric eight-position clock with four ready positions, every $u_a$ has definite reflection parity by simplicity, hence $r_a=1/2$ for every $a$. This proves $\Delta R=I/2$. Repeating this averaged readiness test with the same effects on the same state space gives probability $1/2$ of a second yes even conditional on a first yes, whatever the state update. A sharp position test immediately repeated after a Lüders yes gives probability one. In equations, $\Delta(R^2)=I/2$ while $(\Delta R)^2=I/4$. Averaging individual effects is insufficient to infer a sequence of inspections. Replaying a stored answer is a different protocol.

## 3. What remains with access to the clock and the records alone?

Call a measurement visible if it acts as identity on the hidden sign, path, references and source environment. It may couple the clock to **both** record registers and mix arbitrary clock positions. As a first observation, any invariant visible measurement gives identical statistics at all times for two launches with identical visible marginals. Evaluate its probabilities at launch. Any common postselection with nonzero probability retains that blindness.

The following stronger statement holds for the actual four instructions of R415, even for inputs prepared at a specified full energy. The first gate acts on the hidden part alone. On the second link, from position 1 to 2, the two label blocks apply $I$ or $Z$ on the hidden path. The third gate writes one of three distinct nonzero digits by a cyclic shift on the first record controlled by the three nonzero hidden projections. The fourth adds the first record into the second, with identities thereafter. Take $n\ge5$.

**Visible invariant effects.** Every such effect is exactly
$$
 \boxed{W[I_{\rm clock}\otimes I_{\rm hidden}\otimes M]W^\dagger,\qquad
 0\le M\le I,\quad [M,S_1]=0,} \tag{2}
$$
where $S_1$ is the one-step cyclic shift of the first digit. For effects on the clock alone only scalar multiples of identity remain. If $M$ is diagonal in the digit basis, it tests a function of the second initial digit. At the final positions it tests that function of the difference of the two digits modulo four. Such a detector can check agreement of the copies while remaining blind to their common value.

**Proof.** Write $B$ for the effect, suppressing identity factors. Visibility means the same $B$ commutes with both label generators. Subtract them. Their difference is a nonzero multiple of
$$
 (|1\rangle\langle 2|+|2\rangle\langle 1|)\otimes(I-Z)\otimes I_{\rm records}.
$$
As $B$ ignores the hidden part, it commutes with the clock exchange shown, hence with its square, the projection on sites 1 and 2. It preserves this pair and its complement.

The part of $H$ from the pair to the complement maps sites 1 and 2 onto sites 0 and 3 respectively by nonzero multiples of unitaries. Commutation implies that $B$ preserves this image and, by self-adjointness, its orthogonal complement. From sites 0 and 3 to the remaining sites $4,\ldots,n-1$, the coupling has kernel exactly site 0. Commutation preserves that kernel too. Thus $B$ preserves sites 0 and 3 separately. Pulling back through the pair coupling gives sites 1 and 2 separately. Applying the same nearest-neighbour argument along the rest of the path shows $B$ is position diagonal. More explicitly, once the first $j+1$ sites are preserved, the image of their coupling into the remaining sites is precisely site $j+1$.

Write its diagonal work blocks as $B_j$. The nonzero hops impose $B_j=O_j B_{j-1}O_j^\dagger$. At zero, visibility gives $B_0=I_{\rm hidden}\otimes M$. The first two gates preserve this operator. The write gate produces three hidden blocks $S_1^d M S_1^{-d}$ for $d=1,2,3$. They must coincide for visibility, equivalent to $[M,S_1]=0$. Copying acts entirely on visible registers. The converse follows by the same formulas. This proof uses both label blocks and the specified coupling pattern. The result need not hold when the observer has the switch or a hidden system.

In particular, $J_a^\dagger B J_a=I_{\rm hidden}\otimes M$ at *every* energy. On a specified energy space the blindness holds for launches with identical initial record marginals even though their stationary history states may already contain different record correlations.

**Sharp operational gap.** In R415, conditional on ready, the plus and minus digit probabilities are $1/6\pm s\sqrt2/9$ and the zero-score probability is $2/3$, for $s=\pm1$. Include the unready outcome. At common acceptance probability $p$ the two target laws have total variation distance $2p\sqrt2/9$. Every visible invariant simulation has one law for both labels. Its smallest worst-label total variation error is exactly
$$
 p\sqrt2/9 .
$$
Half the pair distance is necessary by the triangle inequality. The midpoint law is attainable by constant effects. This holds for either a fixed specified energy with $p=r_a$ or a common launch with $p=\bar r$. For eight positions the error floor is **0.0785674**. An invariant collective measurement reaches zero error by (1).

There is a finite tolerance check even without the gate pattern. Suppose a visible event $B$ obeys $`\|[H,B]\|\le\kappa`$ in operator norm. Its expectation can change by at most $|t|\kappa$ from launch, by integrating its derivative. For two initially identical visible marginals the event probability gap at $t$ is at most $2|t|\kappa$. A larger measured gap challenges the joint promises of visibility, preparation, evolution and approximate invariance.

## 4. The price of actually being at the record

Suppose the initial state is on one full energy $a$. For any normalized post-measurement state $\tau$ in the chosen bare sector, let $q=\mathrm{Tr}(R\tau)$ be its actual readiness, and $\ell=1-\mathrm{Tr}(P_a\tau)$ its probability of leaving that full energy. Then
$$
 \boxed{\ell\ \ge 1-
 \left(\sqrt{q r_a}+\sqrt{(1-q)(1-r_a)}\right)^2 .} \tag{3}
$$
The bound is exact for every $0\le q\le1$. Indeed $P_a R P_a=r_aP_a$ gives $`\|P_aR\|=\sqrt{r_a}`$ and $`\|P_a(I-R)\|=\sqrt{1-r_a}`$. Apply the triangle inequality to the projected ready and busy parts of a purification of $\tau$. Equality is obtained for any unit $x$ by the state

```math
 \sqrt{q/r_a}\,R J_a x+
 \sqrt{(1-q)/(1-r_a)}\,(I-R)J_a x .
```

This is attainability among states. Preparing it generally costs coherence between full energies.

An instrument with every measurement operator preserving the original energy space leaves $q=r_a$ in each nonzero branch. Commutation of an **effect** alone says less about the output state. A sharp Lüders yes to physical readiness has $\ell=1-r_a$. Forgetting the outcome of the sharp two-way inspection loses $2r_a(1-r_a)$ of the incident energy-space probability. At half readiness, making $q\ge0.99$ requires leakage of at least **0.400501**. This is a probability of a changed energy reading, with no lower bound inferred for mean energy expenditure.

## Scope and replay

The history transformation is standard. See [Bausch and Crosson, Lemma 2](https://arxiv.org/pdf/1609.08571#page=5). For the broader relation between conditioning and invariant observables see [Höhn, Smith and Lock](https://arxiv.org/abs/1912.00033) and [Chataignier and coauthors on periodic clocks](https://arxiv.org/abs/2409.06479). For measurement restrictions from conservation laws see [Ozawa](https://arxiv.org/abs/quant-ph/0112154). The test here concerns finite path Hamiltonians and a specified accessible subsystem. No constraint equation for the universe is assumed.

[The calculation](invariant.py) constructs sixteen smaller binary machines and diagonalizes the full generator including its degenerate work spaces. It checks (1), (3), tight states and a visible copy check, and solves the visible operator equations directly for five positions with two different hopping schedules. It uses the scalar R415 clock and the supplied digit probabilities for the four-digit estimates. [Transcript](invariant.txt). These are synthetic checks and written proofs. Selecting a readout interaction, preparing a blank record and accounting for an eventual reset remain physical requirements.
