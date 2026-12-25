# One preparation can test a law on everything it can reach

**Daniel John Murray · The Bounded Observer · R161 · Research draft**

[Interactive experiment](index.html) · [Sharp example](Tip.md) · [Unknown clock](Clock.md) · [Random walks](Mixing.md) · [Exchanged loops](Loops.md) · [Lean](Reach.lean) · [Verification](Checks.md)

Suppose you can start a system in only one state. You have no inventory of its other states, no way to give them all equal weight and no calibrated energy zero. You can change the setting, let the system evolve and test whether it returns to a state you prepared. How far can that take you?

**In three setting dimensions, prepare once at rest and once along each of the three axes, in that order.** Choose the four durations once from a continuous distribution. Repeat that same preparation for every measurement. In the finite affine model below, a test of the resulting return probabilities is equivalent, with probability one over that choice, to a common quadratic law on the entire sector reachable from the starting state.

A preparation is a sequence of control intervals. The test needs many repetitions. Its exact version uses limits. In this measurement class three intervals can miss an extra state even if the experimenter is free to choose all three settings. [The counterexample](Tip.md) explains the difference from the moment measurements in R156.

A single vector rarely spans a complicated system. The key is that the identities required to pass force a particular collection of preparable states to close under its own dynamics. A generic single preparation detects every failure of those identities that the collection can detect.

## Which result to use

| Available operation | What can be inferred | What it costs |
|---|---|---|
| [Leading return signal](Tip.md) | An exact limiting criterion on the reachable sector | $d+1$ preparation intervals, large settings and repeatable timing |
| [Short-time curvature](Short.md) | The same law from derivatives at bounded labels | $d$ intervals and derivatives through order six. The two-dimensional case uses a generic reference basis. |
| [A comparison with the actual device](Echo.md) | Whether a reference pencil correctly describes the other controls up to a scalar | Forward cycles and a comparison of two identically prepared systems. A finite list tests only its own settings. |
| [Two moving copies](Frame.md) | A law up to an autonomous motion shared by both paths, including a check of the labels | Equal durations, a swap measurement, derivatives for each pulse and exact Gram ranks |
| [Twenty-trial example](Tip.md) | A decision between two specified models in a calibrated simulator | Total error of at most two percentage points per return probability and independent trials |

The first two tests use different information. In the example, one extra state is invisible in the leading observation after three intervals, yet it contributes $9/2$ to a coefficient extracted from those same intervals. At one prescribed finite time the actual return probabilities differ by more than 42 percentage points. [Exact replay](finite.txt).

The logic builds on the [R156 result with energy moments](https://github.com/thantiklermcirony/bounded-observer/blob/ffd108ac45eb369673b9b77d527885f00a60d45e/papers/relay-2026-12-25/Inside-R156/README.md). The observer here needs only a projection back onto the state prepared. The [finite-setting version](Short.md) uses moments of energy **differences**, obtained from a return probability. No direct measurement of energy or assumed central offset is used.

## 1. Statement

Take one or several fixed finite-dimensional systems. In each, use a normalized seed $\psi$ and an affine Hermitian generator

$$
H(p)=B+A(p),\qquad A(p)=\sum_{i=1}^d p_i A_i,\qquad d\ge2.
$$

The $p_i$ are additive setting labels. No metric on them is given. Switching preserves the identification of the internal space. Let $\mathcal U$ be the smallest subspace containing $\psi$ invariant under $B,A_1,\ldots,A_d$. Its dimension need not be known.

Use the same ordered settings $0,e_1,\ldots,e_d$ to prepare

$$
\phi=e^{-is_d H(e_d)}\cdots e^{-is_1 H(e_1)}e^{-is_0B}\psi .
$$

Draw the durations jointly with a density on an open box of positive durations. Keep them fixed from then on. On each tested ray $n$, read

$$
S_n(r,t)=|\langle\phi,e^{-itH(rn)}\phi\rangle|^2.
$$

This is a reproducible binary projection onto the prepared state, for instance by undoing its preparation and testing the seed. The experiment requires the projector or an equivalent operation. Unitary reversal can be costly. The same setting change, state and delay must mean the same thing on repeat runs.

Test the $d^2$ directions $e_i,e_i+e_j,e_i-e_j$ for $`i<j`$, including every individual axis. Use the same test below throughout, or calibrate the relative scales of the two tests before combining them. Each passing direction returns a positive squared half-gap $g_n$ in common units, possibly with one overall unknown factor. Construct

$$
G_{ii}=g_{e_i},\qquad G_{ij}=(g_{e_i+e_j}-g_{e_i-e_j})/4.
$$

Require positive definiteness, $g_{e_i+e_j}+g_{e_i-e_j}=2(g_{e_i}+g_{e_j})$, and the same table for all systems.

**Theorem.** For every fixed family, for almost every preparation draw and the generic clock choices specified below, passing the tests is equivalent to the following law on each $\mathcal U$,

$$
H(p)=(\mu+\ell(p))I+C(p+z)+M,\quad
C(p)^2=G(p,p)I,\quad C(p)M+MC(p)=0.
$$

Use physical units for $G$ in this equation. If time is uncalibrated, its absolute scale is unidentifiable. Here $\ell$ is real-linear, $C$ real-linear and Hermitian, and $\mu,z,M$ may depend on the system. The traces of $C(p)$ and $M$ vanish on $\mathcal U$. The centered square is $G(p+z,p+z)I+M^2$. The mass operator, interactions and actual microscopic carriers remain undetermined.

The null set of bad draws may depend on the system. The result does not promise a single published list of pulse times that will expose every subsequently constructed system. It also gives no dimension-independent sample size.

## 2. Two ways to test a ray

### A. One fixed delay, with no calibrated speed bound

Pick a positive common duration $T$ once from a distribution with a density, independent of the model, and use that same duration throughout. It need not be measured. At each positive integer setting $r$, let $S_r=S_n(r,T)$. Use the limiting first and second empirical moments over settings,

$$
b=\lim_{L\to\infty}\frac1L\sum_{r=1}^L S_r,\qquad
K=\lim_{L\to\infty}\frac1L\sum_{r=1}^L S_r^2 .
$$

Two independently prepared repetitions at the same setting estimate the square by multiplying the two bits. This works because the probability is reproducible at that setting and delay. Squaring one bit would give the first moment again.

Require $b<1$ and

$$
K=b^2+(1-b)^2/2 .
$$

When the ray passes, take the same average $U(h)$ of $S_n(r,T)S_n(r+h,T)$, using a small known additive offset $h$. Then

$$
g_n^{\rm read}=\lim_{h\to0}\frac{K-U(h)}{(1-b)^2 h^2}=T^2g_n.
$$

The setting average comes first. This version needs subdivisions of a setting, or the two-clock alternative in Section 4. For a new common delay drawn separately for each pair of readings, use the extra check in [Clock.md](Clock.md).

### B. Three early readings and a random delay

If the apparatus can scale the duration inversely with $r$, use a fixed positive $\kappa$ with $\kappa$ times the spectral diameter of $A(n)$ below $\pi$. Put $s_j=\lim_{r\to\infty} S_n(r,j\kappa/r)$ for $j=1,2,3$, and form

$$
m_1=1-s_1,\quad m_2=(3-4s_1+s_2)/2,\quad
m_3=(10-15s_1+6s_2-s_3)/4 .
$$

Require $m_1>0$ and $m_1m_3=m_2^2$. The squared half-gap is

$$
g_n=\frac{\arccos^2(1-m_2/m_1)}{4\kappa^2}.
$$

Finally use a random positive delay with a fixed continuous density of bounded support. Require

$$
\lim_{r\to\infty}\mathbb E_t S_n(r,t)=1-m_1^2/m_2 .
$$

These tests make no assumption that the two groups, if present, have the same probability.

## 3. What the bit reveals

Fix $n$. Let $P_j$ be the spectral projections of $A(n)$ for distinct slopes $\alpha_j$. Within each slope space diagonalize $P_j B P_j$ there, with projections $P_{jl}$ and distinct intercepts $\beta_{jl}$. Set

```math
p_{jl}=\|P_{jl}\phi\|^2,\qquad w_j=\sum_l p_{jl},\qquad
a_j(t)=\sum_l p_{jl} e^{-it\beta_{jl}}.
```

At bounded duration the return amplitude is

$$
\sum_j a_j(t)e^{-irt\alpha_j}+O(1/r).
$$

To check the approximation put $B_0=\sum_j P_j B P_j$ and define an anti-Hermitian matrix $X$ with off-diagonal blocks $X_{jk}=-P_j B P_k/(\alpha_j-\alpha_k)$ and zero diagonal blocks. Then $[A(n),X]=-(B-B_0)$. Conjugating $H(rn)$ by $e^{-X/r}$ on the left and $e^{X/r}$ on the right gives $rA(n)+B_0+O(1/r)$ in norm. Duhamel's formula gives the stated error, including the two near-identity end rotations. All constants may depend on the fixed model.

Call a slope or intercept visible if it has positive weight. **Either test passes precisely when there are two visible slopes with one visible intercept in each.**

### Fixed delay proof

Write $a_j=a_j(T)$. Group positive frequencies by distinct positive slope gap $u$ and put

$$
z_u=\sum_{\alpha_j-\alpha_k=u} a_j\overline{a_k}.
$$

For almost every $T$ the distinct signed gap frequencies, including zero, remain distinct modulo $2\pi$ after multiplication by $T$. Also the distinct intercept phases within each group do not coincide. Only countably many choices are excluded. Orthogonality of distinct phase progressions in the setting average gives

$$
b=\sum_j|a_j|^2,\qquad K-b^2=2\sum_{u>0}|z_u|^2.
$$

The remainder vanishes in the averages. Since $\sum_j |a_j|\le1$,

$$
\sqrt{2(K-b^2)}=2\sqrt{\sum_u|z_u|^2}
\le 2\sum_u|z_u|
\le \left(\sum_j|a_j|\right)^2-b\le1-b .
$$

Equality with $b<1$ forces $\sum_j|a_j|=1$. Every positive group therefore has $|a_j|=w_j$, hence one visible intercept by strict triangle equality. Equality in the middle triangle bound leaves no cancellation in any gap. Equality on the left leaves just one positive gap. Three distinct real slopes have at least two positive gaps, so exactly two slopes occur. The converse follows by substitution.

Write their difference as $\gamma>0$. Then $1-b=2w_+w_-$ and $S_r$ is asymptotic to $b+(1-b)\cos(rT\gamma+\theta)$ for a fixed phase $\theta$. Consequently

$$
U(h)=b^2+\tfrac12(1-b)^2\cos(h T\gamma).
$$

This proves the readout formula with $g_n=\gamma^2/4$. Even the mean and second moment alone impose a quantitative restriction on failed alignment. For instance $1-(\sum_j|a_j|)^2\le1-b-\sqrt{2(K-b^2)}$. It cannot exclude a weakly occupied level.

### Early and late proof

Draw two slopes independently with probabilities $w_j$ and let $Y=1-\cos(\kappa(\alpha_j-\alpha_l))$. At early times the intercepts disappear. The multiple-angle formulas give $m_j=\mathbb E Y^j$ for $j=1,2,3$. For $m_1>0$,

$$
\mathbb E[Y(m_1Y-m_2)^2]=m_1(m_1m_3-m_2^2).
$$

Thus equality permits only one positive value of $Y$. On the specified phase range this gives one positive gap, hence two visible slopes, with cross probability $q=m_1^2/m_2$. At the random delay the cross terms vanish in the limit by oscillatory averaging. The remaining mean is $\mathbb E_t\sum_j|a_j(t)|^2\le\sum_j w_j^2=1-q$. Equality forces one visible intercept per slope. Indeed a pair of distinct intercepts has aligned phases only on a discrete set. The converse is immediate.

## 4. If the apparatus can only choose integers

At one delay $T$, integer settings see $\cos(\gamma T)$ through the unit lag. This has aliases. For example at $T=1$ the two slopes $\pm1$ and the two slopes $\pm(1+\pi)$ give the same probabilities for a balanced input at every integer setting when $B=0$.

There is an exact but unstable alternative to arbitrarily small offsets. Use two common delays independently drawn once with densities, and compare all systems at each. For each direction and delay recover

$$
x_n(T)=\frac{2(U(1)-b^2)}{(1-b)^2}=\cos(\gamma_nT).
$$

Choose a reference direction with positive gap $\gamma_0$. For each delay form the countable set of positive ratios $v/u$ with $\cos v=x_n(T)$ and $\cos u=x_0(T)$, $v,u>0$. The two lists have exactly one common element almost surely, $\gamma_n/\gamma_0$. Indeed conditional on the first list, any wrong ratio $c$ on it requires

$$
\pm\gamma_nT'+2\pi j=c(\pm\gamma_0T'+2\pi k)
$$

at the second delay, for some integers and signs. Each choice has at most one solution since $c>0$ is wrong. A countable union has zero probability. Square the ratios to obtain all $g_n$ in the same units. No ratio between the two delays is needed.

Finite error changes this conclusion completely. Even for a single delay the ratio list is dense on the positive line by taking large integers in numerator and denominator. For any proposed positive ratio one may match both observed cosines to arbitrary precision with a nearby ratio on each list. This argument is an identifiability statement about exact observations. It is not a stable numerical algorithm. The small-offset method avoids this particular search, at the cost of estimating a second-order change.

## 5. Why one prepared vector is enough

Let $S_0$ be the span of all powers of $B$ on $\psi$. Define $S_i$ by adjoining all powers of $H(e_i)$ on $S_{i-1}$, including power zero, and set $S=S_d$. These are nested subspaces of $\mathcal U$. The prepared vectors as the durations vary span $S$. The inclusion in $S$ follows by the exponential series. Conversely, orthogonality to all preparations on the open box extends by analyticity to all times. Differentiating at zero gives orthogonality to every ordered product of powers defining $S$.

For each of the finitely many projections $P_{jl}$ from all tested directions, $`\|P_{jl}\phi\|^2`$ is real analytic in the preparation durations. It either vanishes on every preparation or is positive almost surely. One proof of the measure statement uses induction on the dimension of the box. In one variable the zeros of a nonzero analytic function are isolated. Choose a fixed value of the last coordinate giving a nonzero analytic slice in the other coordinates. Outside that slice's zero set the last-coordinate function is nonzero somewhere, so its zeros have measure zero. Apply Fubini.

Thus with probability one the visible projections are exactly those nonzero on $S$. If a ray passes, all of $S$ lies in its two visible slope spaces taken together. In each of those spaces the projection of $S$ lies in a single eigenspace of the intercept compression. These are identities of vectors, including their components outside $S$.

### Recover the spatial products

Let $\ell_i$ be the midpoint of the two visible slopes on axis $i$ and write $C_i=A_i-\ell_i I$. The midpoints need not be observed. On $S$,

$$
C_i^2=g_{e_i} I.
$$

Both eigenspaces have positive weight. The compression of $C_i$ to $S$ cannot be scalar. Otherwise $\psi$ would be its eigenvector in the full space since $C_i\psi\in S_i\subseteq S$. The scalar would then be one of the two extreme eigenvalues on the visible pair. A common expectation at that extreme forces every vector in $S$ into the same eigenspace, a contradiction.

For $`i<j`$, let $u_\pm$ be the offsets of the two visible midpoints of $A_i\pm A_j$ from $\ell_i\pm\ell_j$. Write $g_\pm=g_{e_i\pm e_j}$. On $S$,

$$
(C_i\pm C_j-u_\pm I)^2=g_\pm I .
$$

The restrictions of $C_i,C_j$ are linearly independent modulo the identity on $S$. To prove it, suppose $C_jv=aC_iv+cv$ on $S$ with real $a,c$. Here $a\ne0$. Comparing squared norms on unit vectors forces $c=0$, since the expectation of $C_i$ varies. It also gives $g_{e_j}=a^2g_{e_i}$. Neither $1+a$ nor $1-a$ can vanish since both pair directions have two slopes. Comparing squared norms for those directions forces $u_\pm=0$ and $g_\pm=(1\pm a)^2g_{e_i}$. This contradicts positivity of the two-axis minor of $G$.

Add the two displayed square identities. Modulo scalar multiples of the identity the result is

$$
(u_++u_-)C_i+(u_+-u_-)C_j=0 .
$$

Independence forces $u_+=u_-=0$. Subtract the identities to obtain $`\{C_i,C_j\}=2G_{ij}I`$ on $S$. The minus direction is important. Three commuting sign pairs $(+,+),(+,-),(-,+)$ give two slopes on each axis and the sum with nondegenerate inferred lengths. Their difference has three slopes.

### Close each step of the preparation

Induct on $i$. Assume $S_{i-1}$ is invariant under $B$ and all $C_j$ for $`j<i`$. This holds initially. The space $S_i$ contains $C_iS_{i-1}$ because $H(e_i)=B+\ell_i I+C_i$. For $v\in S_{i-1}$ the anticommutator also lands in $S_i$, since

```math
\{B,C_i\}v=(H(e_i)-\ell_i I)^2v-B^2v-C_i^2v .
```

Each term belongs to $S_i$, including the last by the axis identity. This is the reason a single pulse per axis suffices. Varying the duration in the span argument supplies a square at that step.

Put $c=\sqrt{g_{e_i}}$. On the two visible slope spaces $C_i$ equals $\pm c$. Denote the two visible intercepts by $\beta_\pm$. Project $`\{B,C_i\}v`$ onto either slope. The cross terms cancel, and the result is $\pm 2c\beta_\pm P_\pm v$. There is no remaining component since we already know $`\{B,C_i\}v\in S_i\subseteq S`$. Therefore

```math
\{B,C_i\}v=(\beta_++\beta_-)C_i v+c(\beta_+-\beta_-)v .
```

The subspace $V=S_{i-1}+C_i S_{i-1}$ is invariant under $C_i$ by the square identity. It is invariant under $B$ by the last equation and the induction hypothesis. The spatial anticommutators show invariance under all earlier $C_j$ by moving $C_j$ to the right. Hence it is invariant under $H(e_i)$, so $S_i=V$. This completes the induction.

Now $S=\mathcal U$. The starting state did not come with a guarantee of full coverage. **The observed equalities imply the coverage needed for the conclusion.** The converse point is just as important. If coverage of the reachable space fails, at least one of the required observations must fail for almost every choice of the durations.

### Finish the law and prove necessity

Set $C(p)=\sum_i p_i C_i$ and $\ell(p)=\sum_i p_i\ell_i$. Polarization gives $C(p)^2=G(p,p)I$ on $\mathcal U$. For each nonzero $p$, a nonzero perpendicular vector in the recovered form gives an invertible anticommuting partner. It exchanges the two eigenspaces of $C(p)$, so their ranks agree.

Write $\tau$ for normalized trace on $\mathcal U$ and $\mu=\tau B$. On each axis the two diagonal compressions of $B$ are now scalar on the whole corresponding slope spaces. Their average is $\mu$ by equal rank. Hence on all directions by linearity,

```math
\{C(p),B-\mu I\}=2\tau(C(p)B)I .
```

Solve $G(p,z)=\tau(C(p)B)$ and take $M=B-\mu I-C(z)$. This proves the form in Section 1 and the trace claims.

Conversely the stated form already gives the scalar squares, spatial anticommutators and $`\{B,C_i\}=2\mu C_i+2G(e_i,z)I`$. Starting from $S_0$, the same invariance argument gives $S_i=S_{i-1}+C_i S_{i-1}$ and $S=\mathcal U$ without using observations. On each tested ray the two slopes both occur by the partner argument. The intercept compression is scalar on each slope by the mixed anticommutator. Analyticity gives their simultaneous visibility for a generic draw. Both tests therefore pass and recover the specified form.

## 6. What the experiment still owes

| Resource | What the proof uses | What could break the inference |
|---|---|---|
| One seed and repeatable control | Fixed pulses at additive settings in one internal space | The switch rotates or resets the state, or the work source keeps a record of the path |
| One projector | Test return to the prepared state | The detector measures only part of the state or the reversal changes with setting |
| A clock | A generic reproducible delay, or one of the stated alternatives | Unknown changes of time units between rays, sample aliases or uncontrolled jitter |
| Large labels | A finite affine generator for all sampled labels | A lattice, additional levels or curvature at large momentum |
| Precision | Exact limits of returned probabilities | Near coincidences, very small populations or slow averaging |

The [sharp example](Tip.md) gives the $d+1$ lower bound for leading large-setting observations. The [clock supplement](Clock.md) treats delay variation, including an example where independently repeated readings cannot see a difference. The faithful-state formula there also applies to the visible terms of our fixed pure input. Use the span proof above to pass from visibility to the reachable law. The [random walk](Mixing.md) gives another route to visibility. The [exchange construction](Loops.md) addresses a separate question, the price of preparing a normalized trace when the task actually requires one.

The [numerical replay](read.txt) checks 3,472 synthetic spectra, 91 early moment tables and the convergence of an offset comparison. The [separate control test](Echo.md) explains how to check affinity itself up to scalar terms. The proof removes balanced state preparation from the previous return criterion. It retains strong assumptions on dynamics and access. On a web of fixed spacing the setting labels are periodic. A large-label measurement there needs a controlled continuum limit, such as the estimates in [R159](https://github.com/thantiklermcirony/bounded-observer/blob/ffd108ac45eb369673b9b77d527885f00a60d45e/papers/relay-2026-12-25/Inside-R159/Scale.md). The exact criterion is conditional, with synthetic examples. No physical observation of the proposed law is claimed.
