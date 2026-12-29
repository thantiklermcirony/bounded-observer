# Can the observer measure a bound on the missing motion?

**Daniel John Murray · R409 · 30 December 2026 · Working note, separate from the R408 archive**

[R408 counterexample and bandwidth test](../Draft-R408/Interval.md) · [Numerical checks](random_wait.py) · [Transcript](random_wait.txt)

A finite schedule by itself cannot certify what happened between readings. One way out assumes a maximum energy range. Here is another. It needs access to a **joint** return test and a source of genuinely distributed delays. This makes the price of the extra inference explicit. It does not solve the problem of building either resource inside the same world.

## 1. A sharp inequality with no energy cutoff

Let $U(t)=e^{-itH}$ for a time-independent self-adjoint Hamiltonian, with a normalized launch vector $\psi$ and $\hbar=1$. Neither bounded spectrum nor a finite mean energy is required. Write

```math
 q(t)=1-|\langle\psi,U(t)\psi\rangle|^2,\qquad
 \bar q_h=\frac1h\int_0^h q(s)\,ds .
```

For every $h>0$,
$$
 \boxed{\sup_{0\le t\le h}q(t)\le3\bar q_h .}
$$
The factor three is optimal. A measurement of the projector onto the launch vector after a uniform random wait estimates $\bar q_h$ as a single failure probability.

**Proof.** Draw energies $X,Y$ independently from the spectral probability distribution of the launch. Then $q(t)=\mathbb E[1-\cos((X-Y)t)]$. Set $y=|X-Y|h$ and $a=t/h$. The integrated kernel is $1-\sin(y)/y$ with value zero at $y=0$. It suffices to show
$$
 1-\cos(ay)\le3(1-\sin(y)/y),\qquad 0\le a\le1 .
$$
For $`0<y\le\pi`$ the left side is at most $1-\cos y$. Concavity of sine on the half interval gives $\sin(uy/2)\ge u\sin(y/2)$ for $0\le u\le1$. Integrating $2\sin^2(uy/2)$ gives at least $(1-\cos y)/3$. For $y\ge\pi$ the right side is at least $3(1-1/\pi)>2$. Average the bounded kernels. For an equal superposition on two energies separated by a small positive gap, the ratio at $t=h$ tends to three by Taylor expansion. This shows sharpness.

More generally if the actual delay distribution dominates a fraction $\gamma>0$ of the uniform law as measures, the same proof gives $3q_{\rm measured}/\gamma$ using the actual average. Merely having a delay display with many digital values does not establish this premise.

## 2. Translate one return test into motion of every qubit input

Take an initial Bell pair between the input and an untouched reference. The rest of the apparatus has the same independent launch state as in ordinary experiments. Include its purification in the return projector if necessary. Let $q$ above refer to this **entire pure launch**, including the apparatus, clock and reference. A return of the visible Bell pair alone is generally a weaker measurement.

For any pure input $x$ and orthogonal complement $x^\perp$, the Bell launch amplitude is the average of the two individual joint return amplitudes, since the reference vectors are orthogonal. The squared modulus of their average is at most the average of the squared moduli. Thus every pure input's individual joint failure is at most $2q(t)$. At any absolute time $s$ the pure joint states at times $s$ and $s+t$ have the same overlap magnitude as at times zero and $t$. Their trace distance is the square root of the individual failure probability. Discarding the apparatus and measuring a signed Pauli observable gives
$$
 |\langle P\rangle_{s+t,x}-\langle P\rangle_{s,x}|
 \le 2\sqrt{6\bar q_h}\quad(0\le t\le h).
$$
Mixed inputs follow by convexity. All six Pauli input states and all times are covered by the same return bound. The unknown device need not have the 20-level construction or any stated spectral width. It must have the same dynamics and preparation in return and ordinary trials.

## 3. One explicit sufficient plan

For the interval of [R408](../Draft-R408/Reserve.md) of length $T=\pi/20$, divide it into 4096 cells of length $2h$, $h=T/8192$. Suppose the true signed Pauli means differ from the R408 ideal by at most 0.004 at each cell midpoint. Suppose $\bar q_h\le3\cdot10^{-7}$. The ideal slope is at most 91 by its known construction. At an arbitrary intervening time, comparison to the nearest midpoint gives
$$
 d(A_t,C_t)\le0.004+2\sqrt{6(3\cdot10^{-7})}+91h <0.009.
$$
Consequently every triple in the interval is classically simulable, while the designated four channels violate the common-tree inequality. The proof does not deduce an upper bound on the apparatus's maximum energy. It bounds the motion that the actual launch can explore.

For the ideal target the Bell launch energy is the sum of a uniform choice among $0,30,60,90$ and an independent fair choice of $\pm1/2$. Indeed the conjugating unitary fixes the launch. Its energy variance is $1125.25$. From $1-\cos z\le z^2/2$ we have $\bar q_h\le1125.25 h^2/3<1.4\cdot10^{-7}$. Thus the premise is consistent and the two thresholds have room for statistical errors.

### A conservative statistical construction

Assume independent fresh launches, private choice of settings, a true uniform random delay, a faithful joint projection and no selective losses. Allow an absolute systematic bias of at most 0.0001 on each signed Pauli mean and $10^{-8}$ on the aggregate return failure probability. These are stringent external assumptions. Without them this numerical design does not apply.

* At each of $4096\cdot18$ settings obtain 12 million signed samples. Require each observed discrepancy from the target to be at most 0.002. The chance that any mean differs from its expectation by more than 0.0019 is at most $2(4096)(18)\exp[-12000000(0.0019)^2/2]$. This proves the 0.004 bound on acceptance. It also supplies the corresponding power statement at the target.
* Independently perform one billion joint return tests with fresh random delays. Require at most 210 failures. For a false return certificate the expected count is above 290. At the target it is below 150. For a binomial count with mean $\mu$, the upper tail above its mean or lower tail below it at threshold $k$ is at most $\exp[k-\mu-k\log(k/\mu)]$. This follows from the generating function bounded by $\exp[\mu(e^s-1)]$ and optimization over the appropriate sign of $s$. Use $k=210,\mu=290$ for false acceptance and $k=211,\mu=150$ for a miss.

The [calculation](random_wait.py) combines the bounds. This construction is vastly more expensive than the R408 bandwidth-based design. It illustrates which **extra observations** can replace a physical prior. The shot count is sufficient and very likely far from minimal. No hardware trial is claimed.

## 4. Why a finite list of exact return checks is insufficient

Take any finite list of allowed positive delays $t_i$ and any error tolerance. An equal superposition of two levels with gap $\omega$ can have $q(t_i)$ simultaneously arbitrarily small while $q(\pi/\omega)=1$ at an arbitrarily short time. To see this, use integers $j$ to form the vectors with components $j L t_i$ modulo $2\pi$ for an arbitrarily large frequency unit $L$. Partition the phase torus into sufficiently fine boxes. Two vectors fall in one box. Their positive index difference times $L$ is a gap with the required properties. This argument applies to nonzero tolerances, as in a noisy certificate. An exact common period provides exact zeros on a commensurate grid.

This is a counterexample to inferring uniform joint survival from approximate finite-delay survival data alone. The [R408 interpolation theorem](../Draft-R408/Interval.md) separately treats exact channel snapshots. A random choice from a finite digital schedule cannot simply be substituted for the continuous random wait used here. Also, an invisible spectator can make a joint return poor while all visible channels stay fixed. The test gives a sufficient bound and may be unnecessarily costly. Reducing that access requirement is open.
