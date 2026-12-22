[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Returns/Device.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# One collision gate, two return experiments

[Six-bit supply](../Inside-Branches/Supply.md) · [Calibration proof](../../collection/Inside-Returns/QuietLift.lean) · [Return proof](../../collection/Inside-Returns/ReadBack.lean) · [Site pulses](Modes.md) · [Countermodels](Challenge.md) · [Calculation](../../collection/Inside-Returns/device.py) · [Transcript](../../collection/Inside-Returns/device.txt)

**A two-attempt classical return probability predicts a signed coherent amplitude without fitting a mode or preparing equilibrium.** On the three-arm example, start with the centre opposite its leaves. Two fresh collisions return that configuration with probability $0.01494381$. Reuse the very same gate twice, now reflecting the supply coherently between calls. The amplitude to recover both the starting configuration and the supply is $-0.97011237$, giving probability about $0.941118$. Different treatment of the supply is the experimental intervention.

The general mathematics is established [Szegedy walk theory](https://arxiv.org/abs/quant-ph/0401053), [qubitization](https://arxiv.org/abs/1610.06546) and the [projected Chebyshev identity](https://arxiv.org/pdf/1804.02321). Here we exhibit the joint permutation, the preparation and the price of reflecting an unknown comparator output. No table of transition probabilities is needed in the gate.

## 1. The actual permutation

Use a graph of $k$ binary signs of maximum degree three with equal ferromagnetic bonds and zero field. Let $w(x)$ count unlike edges. Take $`0<v<1`$, $a=(1+v)/2$, $b=(1-v)/2$, $C=(a^2+b^2)(a^3+b^3)$ and

$$
\pi_x\propto(b/a)^{w(x)},\quad p_x=\sqrt{\pi_x},\quad D=\mathrm{diag}(p).
$$

Append an address of probabilities $q_i$, a fair tie bit and six bath bits,

$$
|g\rangle=\sum_i\sqrt{q_i}|i\rangle\ \otimes\ \frac{|0\rangle+|1\rangle}{\sqrt2}
\ \otimes\ (\sqrt a|0\rangle+\sqrt b|1\rangle)^{\otimes6},
\qquad J|x\rangle=|x\rangle|g\rangle .
$$

Write $z$ for all supply labels and $g_z$ for their amplitudes. The [earlier direct6 permutation](../../collection/Inside-Branches/supply.py) is applied at the addressed site. Accept when the first pair is equal and the following triple unanimous. Otherwise do nothing. Let $\Delta$ be the increase in walls if the site flips. For $|\Delta|=1,2,3$ select respectively the last bit, pair or triple. Flip the site and complement this group exactly when its bits all equal $\mathbf1_{\Delta>0}$. For $\Delta=0$ flip only on tie bit one. Retain the address and tie bit.

The acceptance predicate survives every move. On a nontie flip the sign of $\Delta$ reverses and the donor group complements, so the same move undoes it. The result $U$ is a Hermitian permutation with $U^2=I$. It preserves $w(x)$ plus bath Hamming weight, hence preserves the entire amplitude $p_x g_z$ pointwise along each orbit. In particular

$$
U Jp=Jp .
$$

This includes the phase and the supply. More generally the argument applies to any involutive permutation preserving these joint amplitudes.

## 2. The recorded experiment

Let $K_{yx}$ be the probability of target $y$ given input $x$. With fresh supplies this is the usual conditional redraw at a random address with activation $C$. Put $V=UJ$ and $E_y=|y\rangle\langle y|\otimes I$. Distinct input configurations have disjoint support after $V$ in the joint basis, since $U$ is a permutation. Keeping only the rows selected by $E_y$ preserves disjointness. Thus

$$
V^\dagger E_yV=\mathrm{diag}(K_{y\cdot}),\qquad
\Pr(y\mid \sigma)=\sum_x K_{yx}\sigma_{xx}
$$

for every target density matrix $\sigma$. The reduced target can still have off-diagonal entries. Its populations obey $K$ even if those entries are present. Repeating with independent fresh supplies gives $K^t$ on populations. Used supplies can be retained out of contact.

For $A=J^\dagger UJ$, sum over transitions $(x,z)\to(y,z')$. Each contributes $\bar g_{z'}g_z$ to $A_{yx}$. Since $p_y g_{z'}=p_x g_z$, summation gives

$$
D A=K D,\qquad A=A^\dagger,\qquad K D^2=D^2 K^\top .
$$

Thus $A$ is the symmetric discriminant of the column-stochastic $K$. It need not itself be stochastic. [QuietLift](../../collection/Inside-Returns/QuietLift.lean) derives the block from more general calibrated conditions.

## 3. The coherent experiment

Keep the supply, without a record of the branch, and use $W=(2JJ^\dagger-I)U$. From $WJ=2JA-UJ$ and $WUJ=J$ one gets $W^2J=2WJA-J$. The initial compressed blocks are $I,A$. The [recurrence](../../collection/Inside-Returns/ReadBack.lean) therefore gives

$$
J^\dagger W^t J=T_t(A)=D^{-1}T_t(K)D,\qquad T_t(\cos\theta)=\cos(t\theta).
$$

Let $`m_l=(K^l)_{xx}`$ from independent recorded runs. The diagonal similarity cancels for the same input and output. The signed return amplitudes at steps two and three are exactly $2m_2-1$ and $4m_3-3m_1$. Measuring both registers back in their starting state gives the square of each amplitude. An interferometer against an idle reference reads its sign.

**A failure with identical populations.** Insert a minus sign only on rejection. Rejection is invariant under the collision, so the modified gate is still a Hermitian involution. Every population experiment above still passes, even with coherent input. The compressed block becomes $A-2(1-C)I$ and the probability of recovering the supply from the coherent equilibrium input after one call falls from one to $(2C-1)^2$. For $n=3,m=4$ this is $0.65385000$. The full equilibrium fixed-vector condition is testable. [Challenge](Challenge.md) examines a different failure when only basis inputs are calibrated.

## 4. How to reflect a supply that the observer cannot calculate

Suppose $P$ is a **reversible** preparation taking a known reference label to $g$. In that basis the walk step is

$$
(I\otimes R_0)(I\otimes P^\dagger)U(I\otimes P),
\qquad R_0=2|{\rm ref}\rangle\langle{\rm ref}|-I.
$$

This costs two preparation passes, one controlled-by-address collision and a phase test of **all** reference labels per step. The phase test is a joint condition. Six separate reflections do not implement it. For a signed overlap one can control just the collision and the reference phase test with an extra interferometer bit. On the idle branch the unconditional preparation and inverse cancel. This avoids controlled access to the unknown source evolution.

When $a,b$ are known, single-bit rotations, a Hadamard and an address preparation suffice. A [ready comparator](../Inside-Comparison/Control.md) with ordered sizes $`n<m`$ also gives the desired coherent bit after sum/difference rotation, provided readiness is tested without revealing either port. This heralded copy alone does **not** implement $P^\dagger$. In fact no fixed finite circuit depending continuously on the neutral responses $x=1/n,y=1/m$ at the origin, with no other size information, can deterministically prepare the ideal normalized bit for all such pairs. Taking $m=2n$ and $m=3n$ gives different limiting bits at the same origin. The same obstruction holds for their ideal reflections.

### Keep the blank amplitude

Use [oriented blanks](../Inside-Comparison/Carrier.md) and balanced, reversible exposures. With $\rho=\sqrt{x^2+y^2}$ and $v=2xy/\rho^2$, a fixed dimensionless exposure $\tau$ followed by recombination prepares

$$
|g_1\rangle=\cos(\tau\rho)|{\rm blank}\rangle
-i\sin(\tau\rho)(\sqrt a|0\rangle+\sqrt b|1\rangle).
$$

Run six such qutrits. Extend the very same collision by identity if any is blank. Within the all-ready sector the common phase cancels, and the joint equilibrium amplitudes are still preserved. Use the full qutrit preparation and inverse for reflection. Conjugating the blank-to-arm generator by a sign on the blank reverses it, so the inverse needs the same exposure with known phase operations and the inverse read rotation. Neither a measured port nor a discarded failure may intervene.

Let $r=\sin^2(\tau\rho)$. Optionally give each of the six positions a bank of $L$ comparators. Reversibly select the first occupied port in each bank, acting by identity if any bank is empty. The collision leaves every occupancy mask unchanged, so the selectors can be uncomputed. Conditional on any successful mask the selected bits have the same product amplitudes. Consequently

$$
\eta=[1-(1-r)^L]^6,\qquad
\widetilde K=(1-\eta)I+\eta K,\qquad
\widetilde A=(1-\eta)I+\eta A.
$$

The coherent law is $T_t(\widetilde A)$. Applying the extra idle probability **after** taking $T_t$ would give a different prediction. At $(n,m,\tau)=(3,4,2)$, $r=0.54786177$. One comparator per position gives $\eta=0.02704120$, eight give $0.98956662$. The latter number is a formula evaluation. The full numerical run uses one per position. The two-step basis return identities apply with the actual recorded kernel in both cases.

The reusable logical workspace has dimension $`2^k\,2k\,3^{6L}`$ before temporary controls, with $6L$ three-level comparators. The four-pair apparatus needs $24L$ successfully initialized apparatus pairs in total, besides the two neutral sources. Preparing oriented blanks can require retries. The same sources can serve the cells on their scalar neutral sectors if connectivity permits. A global phase test, address routing, coherent controls, a reproducible time and a phase reference remain required. Conservation of joint wall count by $U$ does not establish it for the preparation or the reflection. For a finite program of $h$ unitary gates, the [sequential clock](../Inside-Collisions/Clock.md) can put those gates on $h$ forward links, adjoints on the reverse links, and use $h+1$ clock states. This trades switching for engineered matrix-valued interactions and endpoint readout. Bare source exchanges alone do not implement that clock.

## 5. Reading the sign pulses and comparing with the earlier waves

The [site pulses](Modes.md) use $p$ itself. On a connected zero-field graph, prepare one fair root and one coherent ready bit per edge. Test even XOR on every fundamental cycle without resolving individual edge bits. On success the edge word is exactly a consistent wall assignment. Compute the vertex spins along a spanning tree and erase each edge bit by XOR of its endpoints. Each configuration now has amplitude proportional to $(b/a)^{w(x)/2}$, as required.

For cycle rank $g_{\rm cyc}=|E|-k+1$, the probability of acceptance is
$2^{-g_{\rm cyc}}\sum_{F\ {\rm even}}v^{|F|}$, where even means every vertex has even degree in $F$. Indeed, expanding the parity projectors averages the sign characters of all cycle-space elements. A tree succeeds certainly and a four-cycle at $v=0.96$ succeeds with probability $0.92467328$. Heralded comparator copies suffice for this initial state because a controlled overlap of the two pulses can use the same initial $p$ on both branches. Failed preparations and parity labels must be counted. The reflection still uses the separate reversible supply above.

For the [earlier line modes](../Inside-Collisions/Waves.md), take $k$ interior signs with fixed ends and uniform addressing. Put $s=(1+v^2)/2$ and $\lambda_j=s-v\cos(j\pi/(k+1))$. The conditional redraw mean at a site is $v/(1+v^2)$ times the sum of its neighbours. Subtract stationary means and diagonalize by a sine transform. The walk angles therefore obey

$$
\cos\theta_j=1-\frac{\eta C}{ks}\lambda_j,\qquad
\frac{\lambda_j}{\lambda_l}
=\frac{\sin^2(\theta_j/2)}{\sin^2(\theta_l/2)} .
$$

Here $\eta=1$ for the ideal six-bit preparation. At $k=3$, $v=0.96$, the first two modes give ratio $0.29348198$ while $\theta_1^2/\theta_2^2=0.28245916$. The earlier continuous-time wave frequencies and these discrete angles agree through the half-angle relation. Their absolute clocks are separate inputs.

[Run the verification](../../collection/Inside-Returns/device.py) with Python and NumPy alongside the earlier supply script. The [transcript](../../collection/Inside-Returns/device.txt) uses paths, a star, triangle, nonuniform square and pinned line. It checks every target effect, coherent equilibrium, compression and full projected returns through step eight, plus explicit tensor preparations and inverses through step three. The 93,312-dimensional qutrit star uses a permutation vector. Its two-step edge pulse shift shrinks from $-0.0004555213$ to $-0.0000003331$ because that shift scales as $\eta^2$. A mathematically visible signal can be difficult to resolve. These are numerical checks of a specified device, with no experimental data or claim that nature selects its reflection.

