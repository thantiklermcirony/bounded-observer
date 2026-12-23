# What must travel back after reading a shared clock?

**R70 · Daniel John Murray · Bounded Observer programme**  
[Previous contact](../../R69/Contact/README.md) · [Frozen-energy obstruction](../../R69/Spectrum/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Residue.lean) · [Compiler](Lean-log.txt)

A single excitation can sit at either of two separated clocks. A receiver can learn their relative phase by bringing the excitation alternatives together. What becomes of the clocks and the message after that reading?

**One noiseless flight suffices to transfer the entire logical qubit to a local memory and leave the carrier empty.** This consumes the shared clock. If the apparatus must also put the shared clock back into its coherent starting state, the best possible worst-case joint fidelity for a passive one-way relay with a blank pointer is
$$
 \boxed{\frac{3+2\sqrt2}{8}=0.7285533905\ldots}.
$$
Demand perfect phase contrast and that upper bound falls to **one half**. A flight in each direction can implement the full logical swap exactly. These statements hold for the finite excitation model below. They do not include unrestricted external energy supplies. They distinguish a readable memory, a reusable clock and a carrier that has forgotten the input.

## 1. Separate the physical factors

Let A be the sender, B the receiver, M the carrier and P a local pointer at B. These are separate systems. In order A, B, define the code
$$
 |0_L\rangle=|01\rangle,\qquad |1_L\rangle=|10\rangle,\qquad
 |\psi_\phi\rangle=(|0_L\rangle+e^{i\phi}|1_L\rangle)/\sqrt2.
$$
The logical qubit is distributed across two sites. The pointer states $0,1$ are degenerate. Use the *same* logical basis convention for the pointer. In particular a fresh clock $`|+_L\rangle`$ corresponds to pointer $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$. Measurement of the pointer in the minus state after perfect transfer gives $\sin^2(\phi/2)$. Neither site on its own initially sees $\phi$.

Assume a nonnegative excitation count, initially one, with all ancillary charge modes in vacuum. A, B and an occupied carrier mode each carry one unit. Neutral work registers are allowed. Local operations and propagation conserve the count. All charge-carrying degrees of freedom, including missed modes, must be included. There is no hidden source of a second excitation. The initial phase is unknown to the controls. A flight carries the specified modes causally from one site to another. It can carry additional neutral information if declared. The one-way bound excludes any later charge path back to A.

The clock phase here is evaluated at the local transfer events. If an occupied clock evolves with gap $\omega$ on proper time, the relative phase includes the difference of its integrated gaps. An additional phase acquired by the carrier relative to the waiting B excitation enters that difference too. For example in the convention above it adds the waiting B action minus the occupied carrier action. A known path phase can be undone at the receiving site by a number-diagonal rotation. An unknown path phase is a confounder of a clock measurement.

## 2. A precise test for information left behind

First consider a one-way arrival model with a pure, unmarked direct branch. A general pure state on accessible modes and inaccessible systems in this class can be written

```math
 |0_L\rangle\mapsto |B\rangle |e_0\rangle,\qquad
 |1_L\rangle\mapsto
 \sqrt\eta\sum_j |j\rangle |e_j\rangle
 +\sqrt{1-\eta}\,|\emptyset\rangle |F\rangle .
```

The direct mode B and received modes $j$ form orthogonal one-excitation alternatives at the receiver. The accessible vacuum is $\emptyset$. The inaccessible system includes A, uncollected field modes, recoils and tags. The normalized vectors $e_0,F$ have respectively zero and one inaccessible excitation. Each $e_j$ is neutral and $`\sum_j\|e_j\|^2=1`$. They need not be orthogonal. The number $\eta$ is the fraction of the sender branch delivered into the accessible charge sector. When $\eta=0$ the received vectors can be chosen arbitrarily.

For an outcome at B let the contrast be its maximum minus minimum probability as the input phase varies. Put
$$
 v=\sqrt\eta\sum_j\langle e_0|e_j\rangle |j\rangle,\qquad
 f=\sum_j|\langle e_0|e_j\rangle|^2 .
$$
The optimum over binary measurements on the received system is

```math
 \boxed{C=\|v\|=\sqrt{\eta f}},\qquad 1-C^2=(1-\eta)+\eta(1-f).
```

Indeed only $|v\rangle\langle B|$ and its adjoint carry phase after the inaccessible system is traced out. For an effect $E$, the contrast is $2|\langle B|E v\rangle|$. Since $2E-I$ is a contraction and $v\perp B$, this is at most $`\|v\|`$. Projection onto $`(|B\rangle+v/\|v\|)/\sqrt2`$ attains the bound when $v\ne0$. It compares two alternatives of equal excitation count. A further energy restriction can reduce the achievable contrast. Every trial is counted, even on a lost flight.

There are three different questions about the discarded systems.

* **Do they know the phase on the equator?** Their state is independent of $\phi$ for every $\eta,f$ in this arrival model. The receiver's branch basis is orthogonal. Even a relay that destroys the entire fringe passes this weak test.
* **Can they tell which clock had the excitation?** Let $\sigma=\sum_j|e_j\rangle\langle e_j|$. The inaccessible branch states are $\rho_0=|e_0\rangle\langle e_0|$ and $\rho_1=\eta\sigma+(1-\eta)|F\rangle\langle F|$. Their trace distance $`D=\|\rho_0-\rho_1\|_1/2`$ obeys the tight interval
$$
 1-C^2\ \le\ D\ \le\
 \frac{1-\eta+\sqrt{(1+\eta)^2-4C^2}}{2}.
$$
* **Are they independent of every logical input?** The complementary channel in this model depends only on the two branch populations. It is constant, including on an input entangled with a reference, exactly when $\rho_0=\rho_1$. This requires and suffices for $\eta=f=1$. In that case the accessible code has a coherent inverse. Returning a single named carrier to vacuum is weaker if an inaccessible field or source register still bears a mark.

For the lower endpoint in the distance bound, test the projection onto $e_0$. Equality is possible for $\sigma=f|e_0\rangle\langle e_0|+(1-f)|e_\perp\rangle\langle e_\perp|$ using two received modes. For the upper endpoint, first take a pure neutral tag at squared overlap $f$. Subtract the two rank-one neutral operators on their two-dimensional span. Their trace is $1-\eta$, their determinant $-\eta(1-f)$, and the missed sector adds $1-\eta$ to the trace norm. For a mixed tag, convexity of the norm followed by concavity of the displayed square root in $f$ gives the same upper bound. A single received mode with a pure tag attains it.

A useful control has $\eta=1$ and $e_1\perp e_0$. Every excitation arrives. A local unitary can deposit it at B, empty M and copy the branch value into P. The pointer nevertheless has zero phase contrast. All the which-clock information remains in the tag. In a different control where a unitary maps the same two alternatives onto orthogonal **accessible** arrival modes without any tag, mode mixing can recover full contrast.

## 3. A sharp one-way obstruction

The [previous logical swap](../../R69/Contact/README.md) on a fresh pointer would ideally leave

```math
 |+_L\rangle_{AB}\,|\psi_\phi\rangle_P .
```

Consider any passive one-way protocol in Section 1. At the end trace out all but A, B and P. Let $F_\phi$ be the probability of passing a joint projection onto this target. The following bound does **not** require the pure direct tag assumed in Section 2.

Take a receiver cut after all forward transmissions and before any final processing at B. Charge that has already reached the receiver may be held in local work modes. Define $\eta$ as the probability, conditional on input $|1_L\rangle$, that the single excitation entered the receiver sector. For a multi-step protocol include all its retained local ancillary modes. A charge lost from that sector can only weaken the stated bound. No charged input comes from elsewhere. Write $u=\sqrt\eta$, $v=\sqrt{1-\eta}$.

Purify all operations. With input $|0_L\rangle$, the sender starts with no excitation and can never have one. The component in the target clock sector must have the excitation at B. Write its two pointer amplitudes as environment vectors $x_0,x_1$. For input $|1_L\rangle$, let $y_0,y_1$ be the amplitudes with the charge at B, $z_0,z_1$ those with it at A. Components with neither clock excited are orthogonal to the target. Charge accounting gives

```math
 \sum_i\|x_i\|^2\le1,\quad
 \sum_i\|y_i\|^2\le u^2,\quad
 \sum_i\|z_i\|^2\le v^2.
```

For $\zeta=e^{i\phi}$, projecting the output onto the desired clocks and pointer yields the exact expression

```math
 F_\phi=\frac18\left\|
 x_0+y_1+z_1+\zeta(y_0+z_0)+\bar\zeta x_1
 \right\|^2 .
```

Averaging just the four phases $0,\pi/2,\pi,3\pi/2$ removes all cross terms between distinct harmonics. The result equals the uniform circular mean. It is one eighth of the squared norm of
$$
 (x_0,0,x_1)+(y_1,y_0,0)+(z_1,z_0,0).
$$
The triangle inequality proves
$$
 \min_\phi F_\phi\le\overline F\le
 \frac{(1+u+v)^2}{8}
 \le\frac{(1+\sqrt2)^2}{8}.
$$

All inequalities are sharp. Split the sender excitation coherently into a transmitted amplitude $u$ and a retained amplitude $v$, both real and positive or zero. At B perform the single-excitation decoder of Section 4 with initial pointer zero. In the local vacuum sector flip the pointer. Fixed input preparation can rotate a blank $|+\rangle_P$ into zero beforehand. The map on the two input branches is
$$
 |0_L\rangle\mapsto |0_L\rangle|0\rangle_P,\qquad
 |1_L\rangle\mapsto (u|0_L\rangle+v|1_L\rangle)|1\rangle_P .
$$
M is empty in both cases. This gives $(1+u+v)^2/8$ for **every** phase, and pointer contrast $u$. The best choice for the joint objective is $u=v=1/\sqrt2$. The bound is on the equatorial clock family. Requiring the same fidelity for arbitrary logical inputs, including $|0_L\rangle$, would cap the worst case at one half.

For a required phase contrast of at least $c$ in the arrival model, $\eta\ge c^2$. The best possible worst-case joint fidelity is

```math
 \begin{cases}
 (3+2\sqrt2)/8 & 0\le c\le1/\sqrt2,\\
 (1+c+\sqrt{1-c^2})^2/8 & 1/\sqrt2\le c\le1.
 \end{cases}
```

The second line follows from monotonic decrease of $u+\sqrt{1-u^2}$ above $1/\sqrt2$. At $c=1$ all the original charge must travel forward. The clock at A cannot be refilled by a local operation at B. This is the physical reason for the one-half ceiling.

## 4. A causal implementation with no final residue

Use one moving two-level carrier initially in its neutral state. The word *empty* refers to its excitation mode. A physical body transporting that mode could still have mass, kinetic energy and additional degrees of freedom. It visits A, then B, then A again if the full swap is required. No gate acts on the separated clocks simultaneously.

1. At A exchange A and M. The sender is now empty. Fly M to B.
2. At B the pair $(B,M)$ is in the one-excitation sector. The basis state $(1-q,q)$ carries the logical input $q$. Act locally on that sector and P by
$$
 (1-q,q,p)\longmapsto(1-p,p,q).
$$
Extend this permutation by identity on the other local charge sectors. For a pointer initialized at zero, M is already empty and B holds the excitation. This is the one-flight, consumptive read. P contains the entire logical input, including its entanglement with other systems.
3. For the full swap, keep the actual input pointer state instead of insisting on zero. Return M to A and exchange M with A. The output on every basis pair is
$$
 |q_L\rangle |p\rangle_P |0\rangle_M
 \longmapsto |p_L\rangle |q\rangle_P |0\rangle_M .
$$
By linearity this works on arbitrary superpositions and with untouched external references. For $p=+$ in the logical convention, the original shared clock is restored. The only other register in this ideal protocol, the carrier’s excitation mode, has a fixed final state. During the flight M carries information. Its final vacuum does not mean information was never present.

The two-way construction is sufficient. The bound in Section 3 excludes a strictly forward passive implementation of the same target. It is not a universal lower bound of two flight times for arbitrary networks with multiple simultaneous messages. A prearranged supply of charged ancillas at A, a different conservation rule or additional return paths change the task.

**Energy and causality.** On contact assume equal gaps $\omega$ for the local clock and M. The bare excitation Hamiltonian is $\omega Q$ with $Q=N_A+N_B+N_M$. The displayed permutations commute with $Q$. For a Hermitian involution $J$, a local pulse $g(t)(I-J)/2$ with integral $\pi$ implements $J$ up to free propagation. Thus the exchange and read operations can conserve the equal-gap excitation energy exactly. For a fixed duration $T$ the constant pulse has norm $\pi/T$. The finite travel time and the time required for each operation remain. The carrier must physically get between the events. The protocol does not grant instantaneous communication across a gap.

If two input alternatives instead have distinct total energies and the final pointer effect commutes with the full frozen free energy, its off-diagonal matrix element must vanish. The [R69 spectral calculation](../../R69/Spectrum/README.md) gives an example where the missing motional energy matters. Matching the excitation gaps alone cannot pay for recoil, a changing rest frame, or a phase reference with the wrong frequency. The carrier's path, control schedule, pulse generator, and any radiation must be supplied by a physical model. They are inputs to this finite protocol.

## 5. Return noise can reset badly without revealing the input

Suppose the outbound read is perfect. The pointer now holds the entire input. Prepare the *known* fresh clock by coherently splitting the excitation at B between keeping it with amplitude $a$ and returning it with amplitude $b$, with $a^2+b^2=1$. Let the passive return link have real coherent transmission amplitude $r\in[0,1]$ after phase correction, with orthogonal loss elsewhere. Take the delivered and retained components to have identical other environmental states. The fidelity with the desired shared clock is
$$
 F_{\rm reset}=(a+rb)^2/2\le(1+r^2)/2 .
$$
Equality occurs at $b=ra$. The optimal fraction launched on the return leg is $r^2/(1+r^2)$. This bound is for the specified single return, with no additional reservoir. The lost component now belongs to the preparation of a known reset state. It is independent of the original clock phase. The carrier can leave a real physical residue with **zero information about the input**. A clean reset and an input-independent environment are separate tests.

## 6. How to try to falsify the protocol

At matched arrival, record the pointer fringe and independently test the probability that the shared clock is back in $`|+_L\rangle`$. For the joint objective the two tests must pass on the same trial, using independently prepared copies for the four input phases. With a strictly one-way passive apparatus, an average joint pass probability above 0.728554 would violate at least one of the assumptions. A transfer contrast of 0.99 or higher tightens that bound to $(1+0.99+\sqrt{1-0.99^2})^2/8$. Inspect uncounted charged reservoirs, return paths and phase leakage before inferring a failure of quantum mechanics. A laboratory test would need a separate verification apparatus capable of projecting the distributed output clocks onto $`|+_L\rangle`$.

[The numerical checks](check.py) use the actual four physical factors, untouched reference inputs, random environmental tags, four-phase averages, and saturating transmission and return settings. [The Lean file](Residue.lean) proves the finite complex norm inequality, the four-phase identity, the scalar ceilings, return optimum, and the exact site and pointer permutations on the one-charge basis. It assumes the sector bounds derived above. The operator, trace norm and spacetime interpretations are written arguments. No physical measurements were used.
