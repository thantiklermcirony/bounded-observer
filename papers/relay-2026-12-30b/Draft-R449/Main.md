# Can more hidden memory replace speed?

**Daniel John Murray · Bounded Observer R449 · 30 December 2026 · Written theorem for review**

[Guide](README.md) · [One generator for every partition](Grid.md) · [Pulse inequality](Speed.lean) · [Computer checks](speed.txt)

How closely can one closed device imitate an independently dephasing qubit if the observer can keep subdividing the experiment? Two statements turn out to be compatible.

* For every fixed finite total control budget and every positive tolerance, a single finite device with one bounded Hamiltonian can cover **all** time partitions of a unit duration.
* If the same device must handle arbitrarily large control budgets, no bounded Hamiltonian can beat the worst-case error of leaving the port alone.

The order of the requirements matters. We also bound the speed needed as the examiner's budget grows.

## 1 · The experiment

Let $\lambda>0$. On each interval of duration $t$ the reference independently applies a phase flip $Z$ with probability $p(t)=(1-e^{-2\lambda t})/2$ and identity otherwise. This is the no-warning law from [R446](../Draft-R446/Time.md). Equivalently use the parity of a Poisson count of mean $\lambda t$. Use any finite partition of $[0,1]$. Laboratory controls $V_i$ on port and workspace precede intervals and satisfy $`\sum_i\|V_i-I\|\le A`$ in operator norm. The initial laboratory state and binary measurement at any terminal visit are arbitrary. All systems used by the examiner begin in the working laboratory. No experimenter can access the private memory.

The simulator has a fixed time-independent Hermitian generator $H$ acting on port and private registers, and an independent private state. It applies $\exp(-itH)$ in each interval. The same $H$ and state must work over all partitions and tests for the chosen budget and accuracy. We use $\hbar=1$ and measure time in the unit duration. Define its speed parameter by

```math
 K=\inf_{a\in\mathbb R}\|H-aI\| .
```

It is half the spectral width in finite dimension. Subtracting a scalar affects only global phase. No locality, interaction range or synthesis assumption enters this cost. The lower bounds also hold for a mixed launch and arbitrary private dimension with a bounded generator. The upper constructions use finite pure launches.

Let $\Delta_A$ be the supremum absolute probability error over this testing class. Write $\Delta_\infty=\sup_A\Delta_A$. The allowed interventions are ideal unitary kicks. The model counts their total norm changes, with no bound on the power required to deliver a short kick. Broader physical questions about finite pulses remain separate.

## 2 · A rapid repeated pulse gives a dimension-free test

Take $B$ blocks of $n$ equal intervals each. In each block start the port in $|+\rangle$, apply $X$ before **every** interval, then keep the output. Use a swap with an unused plus probe to start the next block. All probes were present at launch. Combine a swap and the first $X$ of a new block into one control. Each unitary differs from identity by at most two. A sufficient budget is $2Bn$.

Write $J=X\otimes I$ on the port and everything else. After subtracting the scalar from the generator put

```math
 F=e^{-iH/(Bn)}J,\qquad \|F-J\|\le K/(Bn)=\delta .
```

For a normalized starting vector $\psi$ with $J\psi=\psi$, including any joint state of the other systems by purification, we have

```math
 \|(J-I)F^n\psi\|
 \le \|(J-F)F^n\psi\|+\|F^n(F-J)\psi\|
 \le 2\delta .
```

Only the fact that the repeated step commutes with its own powers is needed for the first inequality. Since the minus projection is $(I-J)/2$, the minus probability is at most $\delta^2$. [Speed.lean](Speed.lean) checks the distance argument for an isometry, the squared bound and the final scalar rearrangement. Applying the quantum interpretation to a Hermitian generator is a written step.

The old outputs can be correlated with the private state. Each new plus probe is initially independent and untouched, so the bound applies afresh to its **marginal**, without refreshing the private state. Measure the commuting minus projectors on the saved probes at the end and count the event that any one is minus. By the union bound its simulator probability is at most $B\delta^2=K^2/(Bn^2)$.

In the reference, the $X$ controls preserve each of the two possible signs up to phase. A block has an odd number of fresh flips with probability $(1-e^{-2\lambda/B})/2$. The blocks are independent, so
$$
 P_B=1-\left(\frac{1+e^{-2\lambda/B}}{2}\right)^B,\qquad
 \boxed{\displaystyle \Delta_{2Bn}\ge P_B-\frac{K^2}{Bn^2}.}
$$
For $\lambda=1$, one block and 100 pulses, a simulator matching every event to within 0.01 needs $K\ge100\sqrt{(1-e^{-2})/2-0.01}\approx64.9871$. This statement places a lower bound on joint spectral width in the stated units. It imposes no minimum number of particles.

## 3 · Exact best error at unlimited control

For fixed $B$ let $n\to\infty$. Every fixed bounded generator has $\Delta_\infty\ge P_B$. Now let $B\to\infty$. The all-plus probability tends to $e^{-\lambda}$ by expanding its logarithm at zero. Conversely the identity simulator agrees on the contribution in which no event occurs anywhere in the unit interval. That contribution has weight $e^{-\lambda}$ for every test, and both other contributions have weight $1-e^{-\lambda}$. This proves
$$
 \boxed{\displaystyle \inf_{\text{bounded }H,\ \text{launch}}\Delta_\infty=1-e^{-\lambda}.}
$$
The zero generator attains the infimum. At $\lambda=1$ this is about 63.21 percentage points of worst-case error. It is not the error of every experiment. The result uses the supremum over tests with no common finite budget and the same simulator throughout. The single-block experiment uses no pulse selector. The many-block lower bound allows scheduled swaps and enough probes.

## 4 · How fast must a simulator be?

For each $A$ and fixed $0<\epsilon<1-e^{-\lambda}$ let $`K_*(A,\epsilon)`$ be the infimum speed among simulators satisfying $\Delta_A\le\epsilon$. Choose a fixed $B$ with $P_B>\epsilon$. With $n=\lfloor A/(2B)\rfloor$ the test gives, for $A\ge2B$,

```math
 K_*(A,\epsilon)\ge n\sqrt{B(P_B-\epsilon)} .
```

On the other hand, [Grid.md](Grid.md) constructs an autonomous generator, independent of the partition, with $K\le C_{\lambda,\epsilon,\nu}(1+A)^{1+\nu}$ for every fixed $\nu>0$. Therefore

```math
 \boxed{\displaystyle \lim_{A\to\infty}\frac{\log K_*(A,\epsilon)}{\log A}=1 .}
```

This exponent covers every informative fixed tolerance in the indicated range, even a critical Poisson tail. For the **dimension** exponent we retain the strict-gap condition from [R448](../Draft-R448/Main.md). For $\epsilon\ge1-e^{-\lambda}$ a single private dimension and $K=0$ suffice.

## 5 · What could be falsified

The inequality in Section 2 is a finite exclusion test. Independently bound the total generator norm modulo scalar shifts for the closed simulator and check the actual pulses and probe preparation. An observed event probability above the bound after allowing for calibration and sampling could exclude that class. The inequality assumes no fresh memory, a time-independent generator and no coupling to the saved probes. Unaccounted degrees of freedom, a changed Hamiltonian during a pulse, finite pulse widths and loss of isolation can all invalidate the interpretation. An observed excess would not establish the independent model uniquely.

The relation between rapid pulses and suppression of transitions is established physics. See [Facchi, Lidar and Pascazio on dynamical decoupling and quantum Zeno dynamics](https://arxiv.org/abs/quant-ph/0303132) and [Uhrig and Lidar on bounds for bounded models](https://arxiv.org/abs/1002.1484). The calculation here uses a repeated-step commutator, retained probes, a supremum over all partitions and the [finite clock construction](../Draft-R448/Clock.md). No novelty or experimental validation is asserted.

The framework gives us a way to ask which resources must coexist for a claimed law to be observable. It leaves open why the phase law should hold, how the clock and controls are physically built, and which microscopic dynamics are realized.
