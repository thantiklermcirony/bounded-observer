[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Local/Interaction.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What can two local records force at their meeting point?

[Two-lab experiment](../Inside-Reuse/Travel.md) · [Energy convention](../Inside-Reuse/Principle.md) · [Calculation](../../collection/Inside-Local/interaction.py) · [Transcript](../../collection/Inside-Local/interaction.txt)

Give two local quantum memories one opportunity per pulse to interact. Insist that the isolated labs retain their calibrated response when their neighbour is empty. **Those readings reduce every unitary on the two memories to one unknown phase.** They still allow a continuum of motions. The phase sets both a message strength and a return discrepancy. A local phase-sensitive measurement distinguishes choices that give identical ordinary probabilities.

With a hidden memory at the meeting point the phase becomes a complex number in a disk. A point strictly inside the disk rules out this noiseless two-memory implementation, conditional on calibration. It does not by itself identify the cause. An unrecorded random phase can give the same readings.

These are finite-dimensional paper proofs supported by explicit matrix checks. The cost result below is for a specified ordering of local interactions. No claim of universal dynamics is needed.

## 1. Two isolated readings suffice after first calibration

Each side has a data qubit and a tag qubit. Place the four sites in the order data A, tag A, tag B, data B. On each side write the local basis as $00,10,01,11$, data first. A real rotation $R_a$ fixes $00,11$ and acts on the one-excitation pair $10,01$ by

```math
R_a=\begin{pmatrix}a&s\\-s&a\end{pmatrix},\qquad
s=\sqrt{1-a^2}.
```

Use $R_b$ with $t=\sqrt{1-b^2}$ on the right. Assume $0\le a,b<1$. Write $u=s^2$, $v=t^2$, $h=uv$. A pulse is $W=V R$, where $R=R_a\otimes R_b$ and $V$ acts only on the tags. The two layers use nearest-neighbour gates. In the single-excitation sectors this absorbs the independent tag signs of the [earlier circuit](../Inside-Reuse/Travel.md) into the local rotations. A longer line needs extra routing time.

Let $J$ adjoin blank tags to the two data bits. For now $V$ can be *any* two-qubit unitary. Use the same pulse twice with no intermediate reset and put $F_k=J^\dagger W^kJ$. Require

```math
F_1=\mathrm{diag}(1,b,a,ab),\qquad
(F_2)_{10,10}=2a^2-1,\qquad (F_2)_{01,01}=2b^2-1.
```

These are signed amplitude calibrations. The single-lab equalities refer to this same coupled apparatus with the other input empty. Measuring a detached lab would leave open what the connector does to a single occupied tag.

The first entry fixes $V|00\rangle=|00\rangle$ by unit overlap. This alone guarantees the rest of the first matrix because the blank-tag bra is also fixed. For input $10$ only the paths with no departure and with a return through tag A can reach the same data and blank tags in two steps. The amplitude is $a^2-u V_{10,10}$. For $01$ it is $b^2-v V_{01,01}$. Hence both diagonal entries of $V$ equal one. Unitarity fixes these vectors and leaves a single orthogonal direction,

$$
\boxed{V=\mathrm{diag}(1,1,1,z),\qquad z=e^{i\phi}.}
$$

Every such choice passes all three calibrations. A central swap passes first calibration but fails both second amplitudes. If a local mode never leaks, division by its leakage fails and the phase is inaccessible to this test. Real orthogonal dynamics would leave only $z=\pm1$, an extra restriction on the dynamics.

## 2. The return and the message have the same coefficient

Write $m=2a^2-1$ and $n=2b^2-1$. Directly summing the paths gives
$$
F_2=\mathrm{diag}(1,n,m,mn-\Delta),\qquad \Delta=h(1-z).
$$
In fact only the double departure changes the independent return. Its amplitude on leaving is $st$, and on returning it is $st$ again. A joint saturated return requires the last diagonal entry to be $2a^2 b^2-1=mn-2h$. This selects $z=-1$. Independent operation has $z=1$.

Let $`\delta_0=\|(W+W^\dagger)J-2JF_1\|_F^2/4`$ be the normalized four-column [return discrepancy](../Inside-Returns/TwoTimes.md). Expansion gives $\delta_0=\Re\mathrm{tr}(F_2-2F_1^2+I)/2$. In this circuit
$$
\delta_0=h-\tfrac12\Re\Delta.
$$

**A receiver using only the last data qubit can measure both parts of $\Delta$.** Alice chooses $i=0,1$. Bob prepares a fair sign, $(|0\rangle\pm|1\rangle)/\sqrt{2}$, independent of Alice. On separate runs he measures either $X$ or $Y$, the usual Pauli matrices with $Y_{01}=-i$. In each Alice row subtract the probability of the positive outcome given the minus preparation from that given the plus preparation. Subtract row 0 from row 1. Denote these observed differences by $D_X,D_Y$.

For the proof let $c_i=\langle i0|J^\dagger(W^2)^\dagger X_B W^2J|i1\rangle$. The last $V$ cancels since it acts away from the meter. The left-side column in this overlap always has Bob's data and tag empty. With independent rotations $c_0=c_1=n$. The perturbation on the right-side input $11$ is $(z-1)st$ times the double-tag vector before the second rotation. The left lab overlap is $\langle R_a^2 10|R_a 01\rangle=-s$ and the right lab contribution is $t$. Thus $c_0=n$, $c_1=n+\Delta$. Replacing $X_B$ by $Y_B$ multiplies both by $-i$. Taking the two preparation differences extracts the real parts of these amplitudes. After one pulse both contrasts vanish.

At pulse two we have
$$
\boxed{D_X+iD_Y=\Delta,\qquad (D_X-h)^2+D_Y^2=h^2,\qquad
D_X/2+\delta_0=h.}
$$

For a fair bit, guess 1 if the measured sign matches the prepared sign. At meter angle $\theta$ use $`\cos\theta\,X+\sin\theta\,Y`$. Its success is $1/2+\Re(e^{-i\theta}\Delta)/4$. For the fixed $X$ decoder and for the best axis among these balanced sign experiments we obtain
$$
S_X=\frac12+\frac h2\sin^2(\phi/2),\qquad
S_{\rm axis}=\frac12+\frac h2|\sin(\phi/2)|.
$$
The second choice is linear in small $|\phi|$ to leading order. Its axis must be set from a known phase or independent calibration. Other preparations or measurements can give different scores. For example the change in Bob's excitation probability on input 1 between the two Alice settings is $2b^2 D_X$ by squaring the same two paths. No capacity optimum is asserted.

## 3. A hidden record fills the disk

Allow $V$ to act on the tags and an arbitrary finite memory initially in a pure state $e$, reused without reset. Include the memory in the clean amplitude calibration. The same argument fixes the three vectors $|00,e\rangle, |10,e\rangle, |01,e\rangle$. Now

```math
V|11,e\rangle=z|11,e\rangle+w,\qquad
w\in\mathcal H_{\rm tags}\otimes e^\perp,\qquad |z|^2+\|w\|^2=1.
```

The last $V$ still cancels in a local readout. For the clean amplitude it cancels against the blank-tag, ready-memory bra. The second rotation leaves the memory alone. Thus $w$ has zero overlap with the reference in both calculations. All the two-pulse formulas for $F_2,\delta_0,D_X,D_Y$ above survive with $|z|\le1$. The pure-phase circle becomes a disk, with exact balance

```math
\boxed{2hD_X-D_X^2-D_Y^2=h^2\|w\|^2.}
```

Every point is attainable. With one extra memory qubit apply the unitary

```math
\begin{pmatrix}z&-\sqrt{1-|z|^2}\\ \sqrt{1-|z|^2}&\bar z\end{pmatrix}
```

to that qubit only when both tags are occupied. This construction preserves tag occupancy. The formula for the disk did not assume that conservation. If the measured contrast falls outside the disk beyond uncertainty, at least one of the assumed circuit, calibration or measurement conditions must fail. Inside, the estimate of $`\|w\|^2`$ depends on the fixed-unitary model. Two-pulse contrasts alone cannot exclude classical phase fluctuations. Small $h$ makes inversion ill-conditioned.

At $a=b=0.09569504$ the phases $+\pi/2$ and $-\pi/2$ both give 74.5442% on $X$. On $Y$ they give 25.4558% and 74.5442%. A hidden record with $z=0$ gives the same $X$ result but 50% on $Y$. The sign and basis conventions must be physically calibrated.

### Can waiting longer expose the hidden record?

There is an exact obstruction for the controlled-memory construction above. Let the memory operation on double occupancy have spectral decomposition $U=\sum_j e^{i\phi_j}P_j$ with orthogonal projectors $P_j$. The whole pulse decomposes as $W=\sum_j W_{\phi_j}\otimes P_j$, where $W_{\phi_j}$ is the two-tag pulse with a fixed scalar phase. For any sequence of operations on the data and tags alone, every specified branch of the experiment preserves those memory sectors. Tracing out the memory removes all cross terms. With an initially independent memory $e$ the complete observed probability law equals that of drawing phase $\phi_j$ once with probability $`\|P_j e\|^2`$ and keeping it for the entire run. This works for arbitrary duration, including later controls conditional on earlier visible readings.

Thus an interior point can challenge the fixed two-tag unitary, yet even an unlimited series of visible measurements cannot in general certify a quantum record over a static random choice. Breaking that equivalence would require extra access or assumptions, for example a second known interaction acting across the memory sectors. This particular equivalence uses the controlled form. The disk constraint also covers couplings outside that form.

## 4. The price of the phase

Return to the two tags **without** the hidden memory. Fix the following control class for the four-site line. First rotate the two local data and tag pairs, using only their respective one-excitation $Y$ generators, finishing at $R$. Next implement the central gate by any tag-only unitary path ending at $V$. The stages do not overlap. There are no extra wires. The choice of generator axes, gate order, calibrated first amplitudes and charge convention are all physical inputs.

If the central interaction specifically uses $H=-g(t)|11\rangle\langle11|$ with $|g|\le G$ in units $\hbar=1$, a phase of principal magnitude $|\phi|\le\pi$ costs at least $|\phi|/G$ in central duration. Constant strength attains this. At available central time $T$, the largest $X$ score is therefore $1/2+(h/2)\sin^2(\min(GT,\pi)/2)$.

### Charge both uses by energy uncertainty

The [earlier spread budget](../Inside-Reuse/Principle.md) puts $P=JJ^\dagger$ and starts the pulse on the uniformly weighted ensemble $\rho=(P+WPW^\dagger)/8$. It averages clean inputs and their first images. The charge integrates energy standard deviation in the evolving mixture. The mean is taken after mixing. Set $\alpha=\arccos a$, $\beta=\arccos b$ and define
$$
A=\frac{\alpha^2+\beta^2}{2},\qquad
B=\frac{\alpha\beta abst}{2},\qquad
M=\frac{\alpha a s t^2+\beta b t s^2}{4}.
$$

For the stated controls the minimum spread length of one reusable pulse with specified phase is
$$
\boxed{
L(\phi)=\sqrt{A+B(1-\cos\phi)-M^2\sin^2\phi}
+|\phi|\sqrt{p(1-p)},\qquad
p=\frac{h}{8}\left[1+a^2b^2(10+6\cos\phi)\right].
}
$$
With a cap $E>0$ on instantaneous spread and no other rate restrictions, the minimal duration is $L/E$. Reparameterize the two stages at constant spread. The independent choice $\phi=0$ needs no central stage.

**Rotation term.** Write $Y_A,Y_B$ for the local one-excitation Pauli matrices, zero outside those sectors. The generator for unit-time straight rotation is $-\alpha Y_A-\beta Y_B$. The two generators commute. Their covariance stays constant on every allowed rotation path. In $\rho$ the expectations are
$$
\langle Y_A^2\rangle=\langle Y_B^2\rangle=1/2,\qquad
\langle Y_A\rangle=-a s t^2\sin\phi/4,\quad
\langle Y_B\rangle=-b t s^2\sin\phi/4,\quad
\langle Y_A Y_B\rangle=abst(1-\cos\phi)/4.
$$
Only the first image of input $11$ contributes to the last three expressions. Its four amplitudes in the one-excitation sectors are $(ab,-at,-sb,zst)$. Inserting the moments yields the first square root.

The integrated covariance norm is at least the norm of the net angular displacement. The simultaneous straight rotation attains this. Allowing full $2\pi$ turns does not help. Each diagonal covariance entry is between $31/64$ and $1/2$. The cross covariance is between zero and $1/8$, using $\sin^2\phi\le2(1-\cos\phi)$ and $as,bt\le1/2$. Consequently the eigenvalues lie between $23/64$ and $5/8$. With a wrap the squared length is at least $(23/64)(3\pi/2)^2$, greater than the straight upper bound $(5/8)(\pi^2/2)$.

**Central term.** Just before the central stage the tag marginal is diagonal. For each clean input the number of excitations on each side is fixed, so distinct tag patterns have orthogonal data states. This holds on both uses. Only input $11$ contributes to the double-tag probability. Its amplitudes immediately before the two central gates are $st$ and $abst(3+z)$. Their squares weighted by $1/8$ give $p$.

For any tag path remove the scalar mean energy at each time. The resulting length is the integrated norm of the four column speeds weighted by square roots of their initial probabilities. It dominates the weighted root mean square of their endpoint real spherical angles, by the triangle inequality and the unit-sphere distance. The first three columns have a common angle $x$ from the unknown global phase. The last has angle $y$. Shortest distances on the phase circle give $x+y\ge|\phi|$. Therefore
$$
L_{\rm central}^2\ \ge\ (1-p)x^2+p y^2\ \ge\ p(1-p)\phi^2 .
$$
The direct phase generator attains the bound. This proves optimality even if the tag path can mix occupations in its interior.

### Increasing the coupling really increases this cost

Let $r=|\phi|$, $c=a^2 b^2$, and write $L_R,L_C$ for the two summands. For $0\le r\le\pi$,
$$
\frac h8\le p\le\frac{(1-ab)^2(1+16a^2 b^2)}8\le\frac14.
$$
Here $h\le(1-ab)^2$, and $ab(1-ab)\le1/4$. Since $p'\le0$,
$$
L_C'\ \ge\ \sqrt{p(1-p)}\left(1+\frac{r p'}{2p}\right).
$$
The bracket is positive. Its numerator after clearing the positive denominator is $1+c(10+6\cos r-3r\sin r)$. For $r\le3$, $-6\cos r+3r\sin r\le\sqrt{117}<11$. Above 3 use $\sin r\le\pi-3$. For $\pi/2\le r\le\pi$, $L_R'\ge0$ as well.

For $0\le r\le\pi/2$ the bracket is at least $1-3\pi/22$, so $L_C'\ge st\sqrt{3/32}(1-3\pi/22)$. The rotation term may decrease for unequal modes. But $M\le\sqrt A/4$ by $as,bt\le1/2$, and $M\le st/2$ by $\alpha a\le s$, $\beta b\le t$. Thus $L_R\ge\sqrt{15A}/4$ and
$$
L_R'\ge -M^2/L_R\ge-st/(2\sqrt{15}).
$$
The central lower bound is strictly greater than this possible loss. Therefore $L$ increases strictly from $0$ to $\pi$ in phase magnitude whenever both modes leak.

## 5. What the optimizer can decide

* Minimizing cost for the calibrated isolated returns selects independent operation in this architecture.
* Maximizing $X$ success at budget $`L(0)\le K<L(\pi)`$ selects the unique magnitude satisfying $L(r)=K$. Both signs attain it. At larger budgets the joint sign attains the maximum. Below $L(0)$ the task cannot be realized under these controls.
* Requiring synchronous joint saturation selects the costliest end of this particular family. The unrestricted simultaneous Hamiltonian in the earlier optimization has a different set of controls. A routed implementation beyond four sites would need a separate transport budget.

For the 3∶4 setting the independent, half-phase and joint choices cost 1.474955, 1.992248 and 2.512589 in spread length. All three admit a unitary description with finite registers, local gates and a repeatable pulse. The extra requirement to transmit information changes the preferred motion. These operational criteria alone do not select an interaction strength of nature.

The [matrix checks](../../collection/Inside-Local/interaction.py) use 16 dimensions without extra memory and 32 with one additional bit. They simulate both uses, trace the tag state before the central gate, evaluate the generator variances, and compute the final probabilities for each sign and receiver axis. They also test a central swap, arbitrary vacuum-preserving gates, random unitaries on the hidden complement, and the full phase-cost curve at sampled points. See the [transcript](../../collection/Inside-Local/interaction.txt). The calculations check the formulas on examples. The arguments for arbitrary inputs and optimal paths above are analytical and have not been formalized here.
