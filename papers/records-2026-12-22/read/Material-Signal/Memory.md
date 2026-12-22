[All studies](../../ORDER.md) · [Original source](../../collection/Material-Signal/Memory.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A late reading after the pulse has passed

[Guide](README.md) · [Full field equations](Einstein.md) · [Continuation proof](Future.md) · [Rational checks](../../collection/Material-Signal/pulse.py) · [Output](../../collection/Material-Signal/pulse.txt)

We derive a lower bound on the signed response at a local material element and on its asymptotic value. We also derive a comparison with a nonexpanding wave equation. The bound refers to a derivative at the unperturbed history. [Future](Future.md) is needed to infer a statement about actual nonlinear solutions.

## 1. Why the clock is already in the answer

With the notation of Einstein §4 put $`A_1=\partial_\lambda A|_0`$, $`B_1=\partial_\lambda B|_0`$, $v=a(A_1-B_1)$ and $r=a B_1$. The background signal and memory vanish. Opposite signs share geometry, clock, ruler and auxiliary field exactly, so their first variations vanish in a common gauge. The conformal equations are
$$
 (\partial_\eta^2-\Delta)v=(W-2ba^2\chi_0)v,\qquad
 (\partial_\eta^2-\Delta)r=Wr+J,\qquad
 J=ba^2\chi_0 v,\qquad \chi_0=c(T_0)w(x).
$$
The initial values are zero, with $v'(0)=f,\ r'(0)=0$. These signs use $g$ of signature $(-,+,+,+)$ and $W=a''/a$. The coupling is a positive local potential that feeds back on the incident field. The first equation includes the depletion term. A first-order calculation in $b$ would omit that term.

[Outward bounds](../../collection/Material-Signal/pulse.txt) show that the switching window lies in $15/4<\eta<17/4$ and is fully open over $31/8\le\eta\le33/8$. On the outer interval $`3.4<a^2<4`$ and $W>0.018$. Since $b=1/500$ we have $W-2ba^2\chi_0>0.002$ during the switch and $W\ge0$ elsewhere. To check the window, compare $\tanh((u_0+2h\eta)/2)$ with $(\sqrt2-1)\exp(2hT)$ by using $\tanh(u/2)=\sinh(u)/(\cosh u+1)$. The script bounds the positive series with first omitted terms times two and uses a rational interval for $\sqrt2$. No floating-point inequality decides a sign.

The flat retarded fundamental solution in three spatial directions is the positive measure $G_0(t,x)=\delta(t-|x|)/(4\pi|x|)$ for $t>0$. Use its periodization. Iterating the retarded equations from zero time yields nonnegative series on every finite interval. For bounded coefficients the $`n`$th iteration on a bounded input is bounded in sup norm by a constant times $C^n\eta^{2n}/(2n)!$, since $`\int G_0(t,x)\,dx=t`$. Hence $v$ dominates the freely propagated initial velocity, $J\ge0$ and $`r\ge G_0*J`$.

## 2. An explicitly positive source

For $|x-y|\le1/8$, $y=(4,0,0)$ and $|\eta-4|\le1/8$, put $d=|x|$. Then $|d-\eta|\le1/4$, $d\le33/8$. The free radial contribution from the original image is

```math
 \frac1{2d}\int_{|d-\eta|}^{d+\eta} u f(u)\,du
 \ \ge\ \frac{1/4-1/16}{4(33/8)}=\frac1{88}.
```

The inner ball and time window are both fully active there. Thus the spacetime integral $`I=\int J\,d\eta\,d^3x`$ satisfies
$$
 I>\frac14\cdot\frac{4\pi}{3\cdot8^3}\cdot\frac{3b}{88}
 >\frac3{22528000}.
$$
This is a conservative estimate obtained by discarding much of the incident wave. No boundary image is needed to obtain it.

## 3. A local transient test of the geometry

At a receiver point $|x-y|\le1/4$ for $5\le\eta\le6$ the direct flat retarded response to any source with the outer support of $J$ is zero. The largest distance to the source is $1/2$ while at least $3/4$ of conformal time has elapsed. The other torus images are still too far away. Yet

```math
 r\ge G_0*(W(G_0*J))\ge 0.018\,(G_0*G_0)*J .
```

Here $W$ is increasing after the switch starts. In three dimensions the convolution of the two future cone measures is $\mathbf1_{t>|x|}/(8\pi)$ away from the cone. For instance the spatial Fourier transform of the convolution is $(\sin(kt)-kt\cos(kt))/(2k^3)$ by integrating the product of two sine kernels. This is the transform of a uniform ball of radius $t$ with density $1/(8\pi)$. All events of the source lie strictly inside the later cones. Since $a(6)<2.6$,

```math
 B_1(\eta,x)\ge \frac{0.018\, I}{8\pi(2.6)}>3.6\cdot10^{-11}.
```

This readout is **local**. The source integral enters the proof, not the receiver's instructions. If the wave equation were replaced by the flat one with the same compact source window in these coordinates, no such early tail would occur. This is a comparison at matched conformal supports, not a claim of a universal difference between every curved and every flat detector. Different material laws or media can also produce tails. In the actual spacetime compare events at the material values $T=T_0(\eta),X=x$ on this range. For small amplitude the coordinates are valid there, and the first-order value is unchanged because the background $B$ vanishes identically.

## 4. Charge and long-term memory

The covariant current $-\nabla^\mu B$ has divergence $b\chi(A-B)$. Integrating on compact sections after the switch gives the exactly conserved charge $`Q_B=\int nB\,d\mathrm{vol}_\gamma`$, with the sign chosen for positive time derivative. During activation the opposite term occurs for $Q_A$. Thus $Q_A+Q_B$ remains constant even when the coupling is on. This is a transfer between material fields. The conserved charge by itself does not establish a visible reading at a particular place.

At first order the equation before rescaling gives
$$
 \partial_\eta(a^2 B_1')-a^2\Delta B_1=a J .
$$
The final derivative of the charge is $\int aJ>2.39\cdot10^{-7}$. Let $\bar B_1$ denote the spatial average on the background torus of volume $V_0=16^3$ in comoving coordinates. Integrate twice and use $`\int_\eta^\infty a^{-2}d\eta'=T_*-T_0(\eta)`$. The result is

```math
 C_B=\bar B_1(\infty)=\frac1{V_0}\int a(\eta) J(\eta,x)
 [T_*-T_0(\eta)]\,d^3x\,d\eta
 >\frac{(1.8)(0.88)I}{4096}>5\cdot10^{-11}.
```

The same remaining range of the material clock multiplies each contribution to the late reading. Here $`T_*>3.11`$, $T_0\le2.23$ on the window, and $a>1.8$. The charge tends to reside in a decreasing proper velocity. Its integral in time can still leave a finite shift.

For a direct linear check after the switch, the nonzero modes of $r$ have equation $r_k''+(k^2-W)r_k=0$. Since $2\pi/16>h$ and $W\uparrow h^2$, their positive oscillator energy $`|r'_k|^2+(k^2-W)|r_k|^2`$ is nonincreasing. Summing with enough Sobolev weights and dividing by $a$ gives uniform decay of nonzero modes of $B_1$. Thus the calculated spatial average is the limit at each material location. The use of a compact torus and the expansion rate are explicit here. The gap condition is convenient for this direct check. The nonlinear energy argument in [Future](Future.md) also controls arbitrarily late times without using this mode gap.

Consequently $B_\infty(\lambda)=\lambda C_B+o(|\lambda|)$ and the two signs give distinct local limits. For all sufficiently small amplitudes the magnitude is above $2.5\cdot10^{-11}|\lambda|$. We have no effective bound on the upper end of that amplitude range. The constants do **not** establish a realistic detection probability. The late reading is a persistent real field value with a sign threshold. No assumption of infinite measurement precision is needed at any fixed nonzero amplitude if a resolution smaller than half its nonzero late separation is supplied. Producing that resolution at acceptable cost is a further physical problem.

## 5. What if a sign convention is missing?

With equal prior messages any measurement that factors through the metric, stress, $T,X,D$ has identical conditional probabilities, so its best accuracy is $1/2$. A sign-sensitive, sufficiently precise $B$ measurement in the ideal classical model can be correct for both messages. A reference can be made explicit by including a free scalar $Z$ with initial value a positive constant and zero velocity. It stays constant with zero stress. The sign of $BZ$ relative to zero is invariant under simultaneous reversal of $A,B,Z$. The two preparations differ **relative to** the same $Z$. This additional convention does not provide a dynamical measurement of $BZ$ for free. A theory forbidding any distinction under reversal of $A,B$ alone would disallow that observable. Under that restriction the sign channel has no operational content.

The final uniform field is one shared record. It does not imply statistically independent copies at different positions or protection against arbitrary noise. The conditional conclusions concern two prepared classical histories, with no extension to subjective experience.
