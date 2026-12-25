[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R132/Record/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# What would recording the same distinction twice cost?

**Daniel John Murray · Bounded Observer R132 · Conditional theorem**

[Lean proof](../../../../papers/signal-2026-12-25/Inside-R132/Record/Record.lean) · [Dependencies](../../../../papers/signal-2026-12-25/Inside-R132/Record/Record-log.txt) · [Finite witness](Finite.md) · [From records to a local law](Local.md) · [Tests](../../../../papers/signal-2026-12-25/Inside-R132/Record/check.py) · [Transcript](../../../../papers/signal-2026-12-25/Inside-R132/Record/check.txt)

Suppose a physical mark can be repeated in either direction, the clock charge has a floor and the second fresh record never adds more mean charge than the first. Then the second adds **exactly** as much as the first. Every coherent repetition follows a quadratic law. If the entire reversible orbit also has a finite upper bound, the response vanishes.

This is a proposed restriction on what a recording operation does to the system. It is an extra physical hypothesis. Bounded observers alone do not imply it.

## A record one can specify before choosing a kinetic law

Take a normalized launch $\psi$ and a reversible mark $U$ on a common test space closed under both $U$ and $U^{-1}$. Use a fresh two-state memory. The isometry is

$$
\psi\ \longmapsto\ (U\psi\otimes |0\rangle + U^{-1}\psi\otimes |1\rangle)/\sqrt{2}.
$$

For $U=e^{i f(x)}$, the memory states at two positions have overlap $\cos(f(x)-f(y))$. Two independent copies square this overlap. The observation cannot distinguish phases modulo $\pi$. Choose the range of $f$ shorter than $\pi$ to avoid that extra alias, and require different phases for any pair claimed distinguishable. A constant phase yields no such information. These memories can be noisy. No perfect copying of an unknown quantum state is involved.

Ignoring the memory averages the two conjugations. Let $F(j)$ be the mean of the same observable $K$ on $U^j\psi$. Subtract a common lower bound so that $F\ge0$. No metric, space dimension, dispersion relation or differentiability is needed for the sequence argument. Write

```math
(PF)_j=(F_{j+1}+F_{j-1})/2,\qquad G=(P-I)F,\qquad R=(P-I)^2F.
```

The first copy changes the mean by $G_j$. The next copy changes it by $`(PG)_j`$. Their difference is $R_j$. Comparing zero, one and two fresh unread memories on independent launches estimates that difference. The hypothesis is $R_j\le0$ for **every translated launch**, even when $G_j$ is initially unknown in sign.

## Proof

The hypothesis makes $G$ discretely concave. In particular $G_{j+k}+G_{j-k}\le2G_j$ by summing its nonincreasing slopes. Sum the second differences of $F$ with weights $N-|k|$ for $`|k|<N`$. All interior terms cancel except the centre. Hence

```math
(F_{j+N}+F_{j-N})/2-F_j
=\sum_{|k|<N}(N-|k|)G_{j+k}\le N^2G_j .
```

The left side is bounded below by $-F_j$ for all $N$. Thus $G_j\ge0$ everywhere. A nonnegative concave sequence on the entire integer line is constant. A single negative slope would take it below zero to the right, and a positive one would do the same to the left. Write the constant as $g$. Subtract $gj^2$ from $F_j$. The resulting second difference is zero and so

$$
F_j=F_0+j(F_1-F_0-g)+gj^2,\qquad g\ge0 .
$$

Conversely any such quadratic has $R=0$. Averaging $n$ independent unread copies adds $ng$ to the mean. Coherently applying $U^n$ has the quadratic and linear terms above. These are different experiments. If $F$ is bounded above too, both coefficients vanish. Applied to every state of a finite system with Hermitian $K$, polarization then gives $`U^* K U=K`$. Records of a conserved distinction can still carry information.

Lean proves the sequence result through **quadratic** and **finiteSpan**, including the lower-bound argument. The physical interpretation, mixed directions and finite quantitative extension are written separately. The quadratic orbit is related to the existing operator theory of [3-isometries](https://arxiv.org/abs/1508.01273). If the energy plus norm defines a Hilbert norm and the invertible mark extends boundedly in that norm, its squared norm along successive powers is quadratic. The proof here works directly with a bilateral sequence and needs no bounded extension in the form norm. No priority claim is made.

## What would count as a physical reading?

In the additive constraint $q+H=0$ let $K=-H$. With a calibrated flat spectral weight across the entire occupied spectrum, the mean of measured $q$ equals the launch expectation of $K$. More generally this requires independently justified reconstruction of the first moment. A clock that clips its tails or renormalizes each accepted run can spoil the result. A small discarded probability alone gives no bound on the discarded mean. Nonlinear readout can create curvature. The common affine zero cancels and a common positive scale preserves the sign.

This thought experiment compares preparations. It neither implements an energy-changing kick inside a sealed cell for free nor measures the work of erasing the memory. A [finite construction](Supply.md) compensates the charge inside a model. Access to the correct subsystem and control over missing spectral weight remain physical requirements. The [radiation clock](../Radiation/README.md) and [energy bands](../Dispersion/README.md) have their own assumptions. Measuring one bit of spectral location does not generally give this mean.

### A sharper test than timing alone, under different assumptions

In a scalar quadratic kinetic model a fixed, possibly uneven phase mark repeated coherently obeys $A_2=4A_1$, where $A_n=(F(n)+F(-n))/2-F(0)$. Unknown phase gain and a fixed potential cancel from this ratio when $A_1$ is nonzero. For a competing one-way exponential dispersion, inversion gives a logarithmic phase law. In a sector where the same mark translates momentum by a fixed step, the mean charge has the form $`F(n)=c+\int e^{nu}\,dw`$ with $w$ a finite positive weight. Require moments through both signs at two steps. Then

```math
A_1=\int(\cosh u-1)\,dw,\qquad
R_0=(A_2-4A_1)/2=\int(\cosh u-1)^2\,dw
\ \ge\ A_1^2/\int dw
```

for positive total weight, by Cauchy–Schwarz. Thus even a distribution of gains cannot hide a nonzero response **in this translation model**. For instance $e^u=2$, unit weight, gives $A_1=1/4$, $R_0=1/16$. If each of the five means has error at most $\eta$, the error in $R_0$ is at most $4\eta$. Two prediction intervals around zero and $1/16$ are disjoint when $\eta<1/128$. A nonlinear phase in an exponential operator need not translate momentum. This argument does not exclude every medium with logarithmic travel times, including the [mixtures](../Mixture/README.md).

### Where the assumption fails

* $F(j)=j^4$ is nonnegative and has $R_j=6$. It violates the proposed law. Without the floor, $-j^4$ satisfies the inequality while failing the conclusion.
* Sampling only one initial launch can conceal the failure for **every copy count**. On a ring take $F(j)=(1-\cos(2\pi j/M))/2$ with $M\ge 4$. After $n$ independent copies from zero, the mean is $(1-\cos(2\pi/M)^n)/2$, whose increments never increase. From the opposite site of an even ring the sign reverses. The all-launch condition does real work.
* A bounded spectral window and arbitrarily many exact, closed translations with a nonzero shift cannot coexist under the proposed law. [How far must a test look?](Finite.md) gives a finite answer. An unbounded substrate observed through a bounded reader is a different situation.
