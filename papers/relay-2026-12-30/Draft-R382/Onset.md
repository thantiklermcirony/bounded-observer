# When a quick response requires uniform absorption

Daniel John Murray · Bounded Observer · R382 · 29 December 2026

**Question.** Could we obtain a strong, fast response to a slowly varying change just by running each part of a passive world at a slightly different speed? A global rescaling of its Hamiltonian cannot excite the initial state. The test below relates that fact to the first moment a patterned change can be seen. It works for overlapping, noncommuting energy densities.

## A finite measurement

Set $\hbar=1$. Let $H$ be finite dimensional and $\rho$ passive on its unitary orbit. Choose a common eigenbasis with energies $E_s$ and populations $p_s$ that do not increase across strictly increasing energies. Within degenerate blocks use a basis diagonalizing $\rho$. Write $\langle O\rangle=\mathrm{Tr}(\rho O)$. On $N$ sites take fixed Hermitian $B_i$ and $A_f=\sum_i f_i B_i$ with real weights. For $t\ge0$ turn on $H-h A_f$ at zero and read $A_f$. Define $D_f(t)$ as the derivative of the reading in $h$ at zero. Keep preparation and readout fixed. Explicit dependence of the instrument on the source adds a separate term.

Differentiation of the propagator gives $i\int_0^t\langle [A_f(s),A_f]\rangle ds$ with free evolution inside the integral. Pair the two directions of each transition $`E_l<E_r`$ and put $\omega=E_r-E_l$. Then

```math
w_{lr}=\frac{2(p_l-p_r)}{\omega}|(A_f)_{lr}|^2,\quad
D_f(t)=\sum w_{lr}(1-\cos\omega t),\quad \chi_f=\sum w_{lr}.
```

Equal energies contribute zero to this self-response. Here $\chi_f$ is the long-time **average of the derivative**. The function can keep oscillating. Equating this average with a re-equilibrated thermal susceptibility would require more evidence.

The initial curvature $F_f=D_f''(0)=\sum w_{lr}\omega^2$ is $f^TKf$ for

$$
K_{ij}=\langle[B_i,[H,B_j]]\rangle .
$$

For each pair take real and imaginary parts of $`(B_i)_{lr}`$ as two coordinates $z_{ia}$. The kernel is a Gram matrix with weights $2(p_l-p_r)\omega$ on each coordinate, by expansion of the trace. Thus it is real symmetric positive semidefinite. This also supplies the spectral hypotheses of [Onset.lean](Onset.lean).

## A sharp time

If $\chi_f>0$, $`0<a\le\pi/2`$ and $D_f(t)\ge(1-\cos a)\chi_f$, then

$$
t^2 F_f\ \ge\ a^2\chi_f. \tag{1}
$$

Indeed $2a\cos x+x^2\sin a$ has its minimum on $x\ge0$ at $x=a$. On $[0,\pi]$ its derivative changes sign there because $\sin x/x$ decreases, by concavity of sine. Beyond $\pi$ the expression is at least its value at $\pi$ since $\cos x\ge-1$. Sum the inequality at $x=\omega t$ against $w$ and use the reading. One positive frequency attains equality. The same paper proof actually works up to $a<\pi$, covering overshoot too, with $a=\pi$ by passage to the limit. Lean checks the range through $\pi/2$, including half the time average at $a=\pi/3$. The simpler bound $2D_f(t)\le t^2 F_f$ works without estimating the time average.

## Paying for the pattern

Put $u_i=1/\sqrt N$ and choose two real profiles satisfying $f_i^2+g_i^2=1/N$ at each site. For example use cosine and sine divided by $\sqrt N$. Then

```math
F_f+F_g=F_u-\frac12\sum_{ij}K_{ij}\,d_{ij}^2,
\quad d_{ij}^2=(f_i-f_j)^2+(g_i-g_j)^2 .
```

This follows by expanding each squared difference. Since $F_g\ge0$, seeing half the average by time $T>0$ requires

```math
F_u\ge D_*=\frac{\pi^2\chi_f}{9T^2}-L,\qquad
L=\frac12\sum_{ij}|K_{ij}|d_{ij}^2. \tag{2}
```

Use a lower bound on the gain and upper bounds on time and variation. If only a calibrated reading $D_f(t)\ge R>0$ is available by $T$, substitute $2R/T^2$ for the first term. This version avoids waiting for an average. When measuring both quadratures at possibly different times, replace the first term by the sum of their separate curvature lower bounds.

No coordinates are needed. For a local Hamiltonian $H=\sum_X H_X$, a summand in $K_{ij}$ vanishes unless $B_j$ meets $X$ and $B_i$ meets their union. Its magnitude is at most $`4\|B_i\|\|H_X\|\|B_j\|`$. Uniformly bounded supports, participation counts and strengths therefore give a computable upper bound on $L$. If $d_{ij}^2\le C p/N$ on all contributing pairs, $L=O(p)$. A periodic lattice with $p$ proportional to squared wave number is one illustration. An eigenvalue label on an arbitrary graph alone does not guarantee that estimate.

Suppose $\chi_f\ge c/p$, $T\le b/\sqrt p$ and $L\le Cp$ with fixed positive constants. Each such test requires $F_u\ge\pi^2c/(9b^2)-Cp$. Conversely $F_u=0$ forces $T\ge(\pi/3)\sqrt{c/C}/p$. On those periodic examples the wait grows at least as wavelength squared. With $L=0$ too, positive response is impossible. A whole-system clock change $C_0=\sum B_i=H$ has $F_u=0$, even for noncommuting pieces. More generally $[H,C_0]=0$ suffices. The reverse implication can fail with equal populations or missing occupied transitions.

## A second experiment with a finite pulse

Start again from the passive state. Pulse the uniform field using $H_h=H-hC_0$ for $\tau>0$ at fixed nonzero strength and switch it off. The net work per site is

$$
P=\langle e^{i\tau H_h} H e^{-i\tau H_h}-H\rangle/N.
$$

The first derivative at zero vanishes by stationarity. The second is $h^2F_u$ by expanding the double commutator and dropping the expectation of a commutator with $H$. Unitary invariance bounds the absolute third derivative by $h^2 M$ where

```math
M=\|[H_h,[H_h,[H_h,H]]]\|/(Nh^2).
```

For the bounded interactions just described, at fixed $h$ there are $O(N)$ connected triples added to local terms in $H$. Counting overlapping supports at each successive commutator bounds $M$ independently of $N$. Taylor's theorem gives

```math
P\ge h^2\tau^2(F_u/2-\tau M/6)
\ \ge\ h^2\tau^2 D_*/4
\quad\text{if } D_*>0,\quad \tau M\le 3D_*/2. \tag{3}
```

The work can remain coherent. This does not establish thermalization. A positive lower bound on $`D_*`$ and a common upper bound on $M$ permit one pulse length across all sizes. An upper confidence bound below (3) challenges the joint model, instrument and calibration. It cannot identify which assumption failed.

**Scale check.** Use independent two-level sites with $H_i=\mathrm{diag}(0,1)$ in their ground states and $B_i=X_i$. Take alternating signs divided by $\sqrt N$ on an even ring, $g=0$. Then $K=2I$, $L=0$, $\chi_f=2$, $T=\pi/3$, $`D_*=2`$. For $h=0.4$ and $\tau=0.3$, $M=2\sqrt{1+4h^2}$. The bound is 0.0072, while the exact work $4h^2\sin^2(\tau\sqrt{1+4h^2}/2)/(1+4h^2)$ is about 0.014224. This checks sharpness of (1) and (2) at a fixed size, without a long-wave pole.

## A test using three finite field settings

Let $Y(s)$ be the reading at a fixed time $t>0$ under $H-sA_f$. Use two fresh preparations at $+s,-s$ with $s>0$. For the ideal difference $Q_s=(Y(s)-Y(-s))/(2s)$,

```math
 |Q_s-D_f(t)|\le \tfrac43 s^2 t^3\|A_f\|^4 .
```

To see this, expand the Heisenberg evolution in a shift of the drive about any real setting. The third derivative has three insertions of commutation with $A_f$ interleaved with isometric conjugations. Each insertion has norm at most $`2\|A_f\|`$. The ordered integration volume $t^3/6$ cancels the derivative factorial. The reading operator contributes $`\|A_f\|`$ and the state has trace norm one. Thus $`|Y'''|\le8t^3\|A_f\|^4`$ uniformly. Central differencing cancels the quadratic term, leaving at most $s^2/6$ times this bound.

If $\underline Q$ is a joint lower limit on the difference quotient including instrument and sampling errors, use $`R=\underline Q-4s^2 t^3\|A_f\|^4/3`$ in $`D_*=2R/t^2-L`$. Whenever positive, test (3) on a third preparation with the uniform field. Pulse duration, amplitude, $L$, $M$ and the work estimate must share a joint uncertainty budget. A positive noiseless prediction is no guarantee of an affordable experiment. For example a per-setting error $\eta$ costs $\eta/s$ in the quotient. The norm bound can deteriorate quickly with system size.

For the independent spins above take $N=4$, $t=1$, $s=0.05$, $f=(1,-1,1,-1)/2$, so $`\|A_f\|=2`$. Direct calculation gives

$$
 Q_s=\frac{2(1-\cos\sqrt{1+s^2})}{1+s^2}=0.91920059\ldots
$$

The derivative allowance is $0.05333334$ rounded up. With exact readings this gives $`D_*>1.7317`$. The earlier uniform pulse satisfies the duration test and must leave more than $0.00623$ work per site. Even allowing a further $0.01$ loss in the quotient gives more than $0.00616$ under otherwise exact calibration. This is an internal consistency example, with no acquired measurements.

## Other observables and limits

For a drive $A$ and a different fixed reading $B$ let $R(t)=i\int_0^t\langle[B(s),A]\rangle ds$. The first derivative at zero is $i\langle[B,A]\rangle$. The absolute second derivative is bounded by $`\sum_{l,r:E_l<E_r}2(p_l-p_r)\omega |B_{lr}||A_{lr}|\le\sqrt{F_A F_B}`$ by pairing transitions. Hence

$$
|R(t)|\le t|\langle[B,A]\rangle|+t^2\sqrt{F_A F_B}/2 .
$$

Even with a different bounded local readout, a silent uniform drive with $F_A=O(p)$ and $F_B=O(1)$ gives only $O(p^{-3/4})$ by $O(p^{-1/2})$ time if the initial commutator stays bounded. Two costs of order $p$ force a wait of order at least $1/p$ to see $c/p$. These are normalized patterns. Passing from a single compact source to those patterns needs additional information such as translation symmetry or a reconstructed response matrix.

Dropping passivity breaks (1). Take a direct sum of two pairs with gaps 1 and 2, populate the lower level of the first with $2/3$ and upper level of the second with $1/3$, and flip within each pair. The weights $4/3,-1/3$ give $F=0$, $\chi=1$, $D(\pi)=8/3$. A stationary state alone is insufficient. Other exceptions include changing sectors, unbounded mediators and a field inferred from a constraint, as in [Constraint.md](Constraint.md). A global rescaling may also require an external time standard to implement. A test presupposes operational control of the stated drive.

[Finite checks](heat.py) · [Results](heat.txt) · [Finite strength](Budget.md) · [Constructive comparison](Twins.md)

For context see [Carabba, Hörnedal and del Campo on correlation and response speed limits](https://arxiv.org/abs/2207.05769), [Kapustin and Spodyneiko on dipole symmetry and infrared bounds](https://arxiv.org/abs/2208.09056) and [Zambelli and Stringari on sum rules in a rotating gas](https://arxiv.org/abs/cond-mat/9805068). The comparison here uses a paired spatial pattern to predict the work of a different, uniform pulse. Priority is unassessed.
