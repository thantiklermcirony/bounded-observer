# A finite energy budget sets a limit on localization

**Daniel John Murray · The Bounded Observer · R210 · Research draft**

[Guide](README.md) · [Conserving construction](Device.md) · [Proof with one energy tail](Barrier.md) · [Formal numerical consequence](Locality.lean) · [Checks](Checks.md)

A finite laboratory is often represented by an operation confined exactly to a bounded region. A finite battery is often represented by a hard upper bound on available energy. Can both idealizations describe the same experiment on the vacuum?

**Under the assumptions below, any operation that actually excites the vacuum fails at least one idealization.** There is a quantitative version. For a fixed, nontrivial operation with bounded forward and reverse vacuum energies, even an exponentially small operator-norm error as the region grows is too optimistic. Decay faster than every inverse power is possible. A logarithmic integral separates possible upper envelopes from impossible ones.

The origin of the bound is positive energy, causal commutation and a finite energy range in each direction of a transition. No number of apparatus states, Gaussian field law or individual particle hypothesis enters the necessity argument.

## 1 · What is measured

Select one time translation and one spatial translation. Write their joint representation as $U(t,x)=e^{i(tH-xP)}$, fixing the vacuum $\Omega$. Use units with $\hbar=1$. Assume the following.

1. The joint spectrum satisfies $H\ge0$ and $|P|\le b H$ for some finite $b>0$. This is a bound along one direction. It is automatic with $b=1$ in the usual Lorentz units.
2. There are nested preparation algebras $\mathcal A_R$ for positive radii, closed under adjoints. A translate of one radius $R$ operation commutes with any other such operation when $|x|>2R+v|t|$, for a finite propagation constant $v>0$. Closure at equality is unnecessary.
3. The operation $A$ is a contraction. The energy distributions of $A\Omega$ and $`A^*\Omega`$ are supported in $[0,B]$, with $`0<B<\infty`$. Define $`p=\|1_{[m,B]}(H)A\Omega\|^2>0`$ for some $m>0$.

Here $p$ includes the probability of the selected outcome. The adjoint need not itself be performed. A matrix element $\langle g|S|f\rangle$ of a unitary that conserves additive energy has property 3 if the incoming and outgoing device packets have energy at most $B$ and device energy is nonnegative. Apply conservation to $S$ on $\Omega\otimes f$ and to $`S^*`$ on $\Omega\otimes g$. This argument works even with continuous device spectra. For an incoming packet of energy at most $B$, a field excitation of positive probability has some nonzero component along an outgoing packet supported below $B$.

Let

```math
 \epsilon(R)=\inf\{\|A-D\|: D\in\mathcal A_R,\ \|D\|\le1\}.
```

This is the error of approximating the operation by a contraction entirely in that room, uniformly over possible input vectors. This strong notion matters. The theorem does not bound the error of a fit on a short list of measured states. The spectrum and propagation assumptions use two independent constants. Neither full Lorentz symmetry nor Euclidean distances between different directions have been inserted.

## 2 · The integral bound

Take $\tau=\pi/(2B)$, $y>0$, $a=v\tau$ and $L(R)=\max(0,\log[1/(2\epsilon(R))])$, taking the value $+\infty$ at zero error. Then

```math
 \boxed{\quad
 \frac{4}{\pi}\int_0^\infty
       \frac{y\, L(R)}{(2R+a)^2+y^2}\,dR
 \ \le\ bBy+\log\frac{2}{p\sin(m\tau)} .
 \quad}
```

**Proof.** Define the vacuum commutator

```math
 F(t,x)=\langle\Omega,[A^*,\alpha_{t,x}(A)]\Omega\rangle
       =\int e^{i(tE-xk)}d\mu-\int e^{-i(tE-xk)}d\nu ,
```

where $\alpha$ denotes translation by conjugation and $\mu,\nu$ are the joint spectral measures of $`A\Omega,A^*\Omega`$. Both have total mass at most one. At the stated spacelike separations $|F|\le4\epsilon(R)$ by replacing each factor with a local approximant, then passing to the infimum.

Take the odd part in time divided by $i$ and the even part in space. This gives

```math
 D(x)=\frac{F(\tau,x)-F(-\tau,x)+F(\tau,-x)-F(-\tau,-x)}{4i}
     =\int \sin(\tau E)\cos(kx)\,(d\mu+d\nu).
```

All weights are nonnegative. In particular $D(iy)\ge p\sin(m\tau)$. The spectral bound gives $|k|\le bB$, so $G(z)=e^{ibBz}D(z)/2$ is analytic and bounded by one in the upper half-plane. Its boundary values obey

$$
 |G(x)|\le\min(1,2\epsilon(R))\quad (|x|>2R+a).
$$

For a bounded analytic function of modulus at most one, the Poisson average of $\log(1/|G|)$ on the real axis with weight $y/(\pi(x^2+y^2))$ is at most $\log(1/|G(iy)|)$. To see this, map the disk centre to $iy$, apply the subharmonic mean inequality for $\log |G|$ on circles of radii tending to one, then use Fatou's lemma on the nonnegative negative logarithm. Here the boundary values are continuous at every finite real argument. After substituting $|x|=2R+a$, monotonicity of $\epsilon$ gives the displayed formula. Strict separation affects at most the countably many jumps of the monotone function. This proves the bound.

The argument also gives a test for the **correlation** rather than the operator. Place $-\log(|D(x)|/2)$ itself under the boundary integral. Small vacuum commutators on a range of separations already spend part of the same finite allowance. An isolated zero costs no integral. Identifying $F$ experimentally requires phase-sensitive correlations and the ability to calibrate the reversed matrix element.

## 3 · Consequences at finite and infinite radius

For a single radius, use $L(r)\ge L(R)$ for $r\ge R$. The tail of the kernel has weight

$$
 w(R,y)=\frac{2}{\pi}\arctan\frac{y}{2R+a}.
$$

Consequently

$$
 \epsilon(R)\ \ge\
 \frac12\exp\left[-\frac{bBy+\log(2/(p\sin(m\tau)))}{w(R,y)}\right]
$$

for **every** $y>0$. One may maximize the lower bound in $y$. It can be very small. No claim that the bound is optimal at one radius is needed.

For several radii $`R_1<\cdots<R_n`$, multiply each $L(R_j)$ by $w(R_j,y)-w(R_{j+1},y)$ with $w(R_{n+1},y)=0$ and add. This lower sum cannot exceed the same right side of §2. Thus finite observations can challenge a proposed combination of bandwidth, excitation probability and localization accuracy. Upper bounds on local approximation error require independent justification. Small output errors on one run do not supply them.

At large radius the kernel is proportional to $1/R^2$. If $\epsilon(R)\le C e^{-c\omega(R)}$ for finite $C$, $c>0$ and a nonnegative measurable locally bounded function $\omega$, then necessarily

```math
 \int_1^\infty \frac{\omega(R)}{R^2}\,dR<\infty .
```

A hard boundary and an exponential envelope are both excluded. For $\omega(R)=R/\log^\gamma(e+R)$ the condition is precisely $\gamma>1$. For $\omega(R)=R^\alpha$ it is $\alpha<1$. These conclusions concern a **single** operation approximated at increasingly large radii. Changing the battery and operation at every radius is a different limit. The [Lean inequalities](Locality.lean) handle the finite logarithmic arithmetic and the contradiction from a uniform positive cost per scale. The analytic estimates are written arguments.

## 4 · The other direction

[Device](Device.md) constructs a positive-energy controller, with a finite energy band and a continuous spectrum, that meets every allowed rate in the class of continuous increasing subadditive weights with $\omega(0)=0$. Its success block is nontrivial and conserves total four-momentum. Local approximation is for a prepared apparatus packet or a fixed matrix element. It is not asserted uniformly over all translations of an unprepared apparatus. The norm of a branch, its particle mass and the overall scale of the localization bound can depend on the chosen weight.

The threshold in the example with logarithms is attainable on the allowed side. If the formula for $\omega$ is not increasing near the origin, replace it there by a line through zero joining the eventually increasing part. The ratio $\omega(R)/R$ is then nonincreasing, sufficient for subadditivity.

The mathematical precedent is the classical logarithmic criterion for Fourier decay of compactly supported functions. See [Bhowmik, Ray and Sen, Theorems 1.1 and 1.2](https://arxiv.org/pdf/1605.09616#page=2). The application here is to a causal commutator with positive sine weights, an explicit finite-radius inequality and a matching class of conserving device transitions. No priority claim is made.

## 5 · Which assumption bears the load?

* Without a spectral bound relating the spatial generator to the energy, finite energy need not imply bounded spatial frequency. Take bosonic Fock space over $L^2(\mathbb R^3)$ with $H=MN$, $N$ the number operator, and ordinary spatial translations. The mode algebras over disjoint spatial regions commute at all times. A compactly supported mode admits a local swap between its vacuum and one quantum, exchanging energy with a resonant two-level battery. Its spatial momentum is unbounded at energy $M$. This model retains continuous translations.
* Without commutation outside a finite cone the estimate on $F$ disappears. A projection or a swap onto selected global wave packets can have compact energy support. Its availability in a bounded room is precisely the disputed point.
* Without the energy restriction, the local sine of a compactly smeared free field excites the vacuum with finite mean energy and arbitrarily high possible energies. In [Barrier](Barrier.md) even an exponential moment in the forward direction is enough to rule out strict localization for a nontrivial excitation.
* A thermal or already excited field, or energy stored in unresolved initial correlations, changes the input. The proof uses a translation-invariant vacuum and counts all parts of the battery which can provide energy.

The result is consistent with exact microcausality. The field algebras commute exactly wherever required. A battery-selected transition is only approximately a member of a single bounded algebra. This is a statement about localization of the **entire preparation**, with no faster-than-light signalling mechanism implied.
