# One reader for a joint interaction

**Daniel John Murray · Bounded Observer · R182 · Working derivation**

Can a clock discover a three-system interaction without putting three different clocks into one coherent control circuit? Yes in the model below. The first two systems can be prepared independently, at unrelated times before the third runs. Their phase relationship drops out exactly. All three systems participate before reset. Only the reader needs a coherent choice of pulse times. A single clock can read the distribution of occupied interaction energies. The observation has a precise blind spot.

This is a continuation of [the R181 three-clock calculation](https://github.com/thantiklermcirony/bounded-observer/blob/1e02b07e2e72faebf7b9bc3fb2132d299f64e8ec/papers/relay-2026-12-25/Inside-R181/Echo.md). The interactions and control resources are inputs. All probabilities below are predictions in the model.

## 1. The experiment

Let a spectator system with generator $H_S$ carry a bounded nonnegative observable $B$ **strongly commuting** with $H_S$. Let $N$ count quanta of one local oscillator, $\Pi=1-|0\rangle\langle0|$ and
$$
 H=H_S+N+B\Pi .
$$
Operators on different factors are written without identities. For the R181 model $H_S=N_1+N_2$ and $B=\lambda\Pi_1\Pi_2$. The reader is oscillator 3. Prepare an arbitrary spectator state $\rho$ and the reader vacuum. During readout the spectator drives are off. The only control is the R181 clock term $D_p$ at the reader. Take $\hbar=1$, $M=1$, $b=10^{-4}$, $p=100\sqrt3$ and $\tau=\pi$. First work in the central momentum fiber.

One local register compares applying a pulse then waiting $\Delta=r\pi$, versus waiting that long then applying the same pulse. Here $r$ is a positive integer. Both schedules have identical duration. Measure the minus output. The entire spectator evolution is common to the arms and factors out. On the spectral value $x$ of $B$ the reader pulse produces

```math
 \psi_x=e^{-i\tau(N+x\Pi+D_p)}|0\rangle,\qquad
 q(x)=\|\Pi\psi_x\|^2 .
```

Parity is even throughout. The free number phase after $r\pi$ is therefore one. The late arm waits in the reader vacuum, whereas the early arm acquires $e^{-ir\pi x}$ on its excited component. Spectral integration gives the exact probability

```math
 \boxed{P_r=\int q(x)\sin^2(r\pi x/2)\,d\mu(x)},\qquad
 \mu(S)=\mathrm{tr}[\rho E_B(S)] .                         \tag{1}
```

No spectator phase calibration or measurement enters. Off-diagonal spectator coherences disappear on tracing the spectator. Preparing it earlier and allowing it to evolve for an unknown time under $H_S$ while the reader stays in vacuum leaves $\mu$ invariant. The same is true of arbitrary phase randomization within each spectral sector. This does not allow arbitrary noise that changes sector populations.

## 2. Visibility and one exact three-duration test

Choose any integer $h\ge1$ and compare waits $h\pi,2h\pi,3h\pi$ on identically prepared ensembles. Put

```math
 z=\sin^2(h\pi x/2),\qquad d\zeta=q(x)z\,d\mu(x),\qquad A=P_h,\quad C=P_{2h},\quad D=P_{3h}.
```

The double- and triple-angle identities give

```math
 A=\int d\zeta,\qquad C=\int4(1-z)\,d\zeta,\qquad D=\int(3-4z)^2\,d\zeta .
```

If $A>0$ define $\widehat\zeta=\zeta/A$. Hence

```math
 \boxed{AD-(C-A)^2=16 A^2\mathrm{Var}_{\widehat\zeta}(z)\ge0.}       \tag{2}
```

For $A=0$ the other two probabilities are zero. The difference in (2) must vanish if there is just one visible interaction shift, however uncertain the fraction of excited spectators. A positive value forces at least two distinct visible values of $z$ in this model. A negative value outside the error budget rejects the assumptions. Finite errors should be propagated through the undivided expression.

On $0\le x\le1/h$, $z$ is strictly increasing. Given this support condition and positive $q$, equality in (2) with $A>0$ identifies exactly one nonzero occupied value, possibly mixed with zero. It is

```math
 x_*=\frac{2}{\pi h}\arccos\sqrt{\frac C{4A}}.
```

The absolute population is $`A/[q(x_*)z(x_*)]`$ if the pulse response is calibrated. The shift requires no such calibration. This conclusion concerns occupied spectral values. Multiple states can share a shift, and unoccupied levels remain invisible.

**Exact example.** An active population with $x=1/1000$ and $h=500$ gives probabilities in the ratio $1:2:1$. A mixture with visible weights equal at $x=1/1500$ and $x=1/750$ gives $1:2:2$. For the latter shifts $z$ equals $1/4$ and $3/4$. Choosing masses proportional to $1/(qz)$ equalizes the visible weights. Both cases can have exactly the same $A$ and $C$ by adding a suitable mass at zero. Only the third comparison breaks this tie.

The test fails to count levels outside the assumed interval. At $h=500$ the shifts $1/1000$ and $3/1000$ give the same $z$. With arbitrary occupied fractions the same alias can persist at every multiple of this wait. Changing the wait grid can resolve that example. Even every integer wait confuses $x$ with $2-x$ if the larger range is permitted.

## 3. The entire occupied spectrum

For $h=1$ assume $0\le B\le1$. Put $`d\nu=q\,d\mu`$. The central second differences of (1) are cosine moments,

```math
 P_{r+1}+P_{r-1}-2P_r=\int\cos(r\pi x)(1-\cos(\pi x))\,d\nu(x).
```

For $r=0$ use $P_{-1}=P_1$ and $P_0=0$. The functions $\cos(r\pi x)$ are the Chebyshev polynomials of $\cos(\pi x)$, which is one-to-one on this interval. Polynomial approximation uniquely determines $`(1-\cos(\pi x))\,d\nu`$. Divide on every set bounded away from zero and take increasing limits. [The uniform pulse theorem](Gap.md) gives $q(x)>1/200$ across $[0,1]$ for this pulse. With that calibrated response this recovers $\mu$ off zero, then its remaining mass from normalization. This is an ideal uniqueness theorem. Near zero, division can be arbitrarily ill-conditioned.

## 4. Proving that the pulse responds

The pulse bound in R181 gives single-site trial excited amplitude $1/\sqrt5$, with state error at most $\pi\cdot42b/8$. For an additional shift $x\Pi$ first remove the scalar $x/2$. The remaining generator difference has norm $x/2$. Thus
$$
 \sqrt{q(x)}\ge\frac1{\sqrt5}-\pi\left(\frac{42b}{8}+\frac{x}{2}\right).
$$
This proves $q(x)>0.06$ throughout $[0,1/8]$ and $q(x)>0.19$ on $[0,0.004]$. The stronger [spectral argument](Gap.md) covers the whole unit interval. For example, taking $A=1/100$ in §2 gives legitimate probabilities for both mixtures because the required masses sum to less than one.

Prepare spectators 1 and 2 from vacuum using separate pulses of the stipulated duration and momentum, with the reader left at rest. The three-body term vanishes during preparation. Their excitation probabilities are each $q(0)>0.198$. Their uncontrolled individual rest phases never enter (1). Set $\lambda=1/1000$. At $r=1000$ the ideal minus probability is at least $0.198^2\cdot0.19>0.0074$ for the joint law and zero for the free one. Only the reader pulse must be coherent across two times. The other two clocks can be driven by classical choices.

## 5. A time error that does not grow with the pulse momentum

The large momentum of the visible clock could make a tiny duration error look disastrous. In this comparison the same pulse is applied in both arms. Remove its common scalar phase and set $V=D_p-p^2/2$. Evaluating at the trial velocity and comparing to the free maximum gives $-3P^2/8\le V\le0$ as momentum multipliers. With $H_x=N+x\Pi$,

```math
 \|(H_x+V)\psi_x\|=\|V|0\rangle\|\le3\sqrt3/16<0.325 .
```

The exact generator differs from $N$ by a bounded perturbation at these fixed parameters. On the number domain, $P^2=N+1/2-(a^2+a^{\dagger 2})/2$ in the usual oscillator convention. For a normalized vector the annihilation square has norm at most $`\|N\psi\|`$, and the creation square at most $`\|N\psi\|+3/2`$ since $(n+1)(n+2)\le(n+3/2)^2$. Hence $`\|P^2\psi\|\le2\|N\psi\|+5/4`$. As $x\ge0$, $`Y=\|H_x\psi_x\|`$ satisfies
$$
 Y\le0.325+\tfrac38(2Y+5/4),\qquad Y<3.2 .
$$

In the central comparison the minus vector is $(e^{-i\Delta H_x}-I)\psi_x/2$ after removing common phases. Changing the wait by at most $d$ changes this vector by at most $1.6d$ in norm, by the spectral integral. Changing the pulse duration by the same signed amount on the two arms, at most $c$ in absolute value, adds at most $0.325c$ after discarding the common phase. Split the errors by first comparing waits at the nominal pulse duration. The bounds hold uniformly over the spectator spectrum, including mixtures. Independent pulse duration errors between arms may introduce a large differential phase and require a different budget. For example a duration mismatch of $10^{-7}$ gives a scalar phase difference of $0.0015$ radians at $p^2/2=15000$. That phase alone can contribute up to $0.00075$ in minus amplitude.

**An example with normalized packets.** Keep the spectator state fixed at the start of the readout. Permit every clock a packet supported within $\sigma=10^{-7}$ of zero. During the reader pulse the reader momentum differs from the central command by at most $\sigma$. The speed bound gives generator error at most $(174+\sigma)\sigma$ there and at most $\sigma^2/2$ per idle clock. Even allowing three separate nominal pulses including spectator preparation, each shorter than $3.15$, and total time at most $10^4$, the packet error in state norm is less than $0.00017$. The comparison uses the same pulse commands on the central and packet models. If spectator populations are supplied directly only the reader pulse is needed.

For $d=0.0005$, $c=0.001$ and the stated packet bound, the change of $\sqrt{P_r}$ is below $0.0013$. Assume no additional errors, independent fresh trials, and the nominal spectator populations. The free comparison at $r=1000$ thus has $P_r<0.0013^2$. In the separate two-spectator example of §4 with exact spectator pulse durations, the joint probability is above $(0.086-0.0013)^2>0.0071$. With 900 repetitions the false alarm probability under free is below 0.0016 by the union bound, and the miss probability under joint is below 0.0017 by the exponential bound. All bounds are sufficient and expressed in model units.

For the two occupied spectra of §2 with $A=0.01$, at the third wait the probabilities fall below $0.0103$ or above $0.0196$ respectively, even allowing that same readout error. Here the two prescribed ensembles are hypotheses, with exact preparation weights. The conclusions do not cover an arbitrary spectator whose populations drift across waits. A negative result is informative only with the access and error assumptions stated.

[Exact arithmetic checks](one.py) · [Transcript](one.txt)
