[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R134/Recoil/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Three clocks and a change in head count

**Daniel John Murray · Bounded Observer R134 · Conditional derivation**

[Lean](../../../../papers/signal-2026-12-25/Inside-R134/Recoil/Recoil.lean) · [Dependencies](../../../../papers/signal-2026-12-25/Inside-R134/Recoil/Recoil-log.txt) · [Checks](../../../../papers/signal-2026-12-25/Inside-R134/Recoil/check.py) · [Numbers](../../../../papers/signal-2026-12-25/Inside-R134/Recoil/check.txt) · [Overview](../README.md)

What can we infer from the way three pieces of matter travel while keeping their own time? The most revealing failure occurs when all three agree perfectly and still give the wrong energy law.

## 1. Distances at equal times on the moving clocks

Use one signed additive momentum coordinate, a common laboratory ruler and a family of free tracers with continuously variable rest energy $m>0$. Set $E(m,0)=m$. For a differentiable dispersion assume group velocity $v=E_p$ and a positive clock rate $r=E_m$ measured at fixed momentum. Write $u_m(p)=v/r$. This is displacement per unit of each tracer's own calibrated time. Equal uncalibrated tick counts need not mean equal durations. The compared events need not be simultaneous in the lab.

A possible clock is a small splitting of rest levels. At fixed momentum the first-order energy difference is $E_m\Delta m$. Identifying a measured rate this way requires control of recoil, phase, preparation, the momentum spread and the rest reference. It cannot be inferred from energy divided by Planck's constant. Equating a normalized comoving phase rate $(E-pv)/m$ with $E_m$ would already assume an Euler homogeneity relation. We avoid that step.

**Balance hypothesis.** Launch three identical free tracers at $p,-p/2,-p/2$. After each has recorded the same duration on its own calibrated clock, the three signed displacements sum to zero. Test both signs of $p$. This is an extra physical regularity. Momentum conservation alone does not imply it.

$$
u_m(p)+2u_m(-p/2)=0.
$$

It gives $u_m(0)=0$. Twice around gives $u_m(p)=4u_m(p/4)$. Repeating makes $u_m(p)/p$ equal the derivative $k(m)$ at rest, if it exists. No reflection assumption is needed. A continuous rival $p[1+0.1\sin(2\pi\log_2|p|)]$ extended by zero passes every such test but has no rest derivative. The split $p,-p/3,-2p/3$ catches it. To see why both splits suffice, impose them at both signs and separate even and odd parts. The even part has period log 3 in log magnitude and doubles in magnitude when the argument doubles. Continuity away from zero and repeated shrinking by three force this part to vanish. For the odd part the two splits give scaling by two and three. Its ratio to momentum is constant by continuity and density of the logarithmic steps. Shrink before expanding to stay inside the interval. The derivative route is the one formalized.

For a finite comparison, suppose the residual from linearity is at most $Ct^2$ at the final small scale and the preceding $n$ triple sums have absolute errors at most $\eta$. Substitution gives

$$
|u_m(p)-k(m)p|\le Cp^2/2^n+(2^n-1)\eta.
$$

Lean assumes the bounds throughout the interval. A given evaluation only uses its listed scales. At $C=1,p=0.8,\eta=0.001$, five stages give 0.051. Deeper chains can make this bound worse. Measurement error, uncertainty in the impulses, clock calibration and model error all need budgets.

## 2. The loophole that survives perfect agreement

Let $w(m)=1/k(m)>0$. It measures the small-speed slope of momentum against ordinary velocity when $r(m,0)=1$. Along any differentiable path $t\mapsto(m(t),t)$ of constant energy with $m(P)=m$ and $m(0)=E(m,P)$, the chain rule gives

$$
m'(t)=-E_p/E_m=-u_{m(t)}(t).
$$

Thus if $F'=w$, the triple test gives $F(E)=F(m)+P^2/2$. Conversely, any smooth positive $w$ gives a local example by this formula wherever the inverse exists. For constant $w=M_0$ one gets $E=m+p^2/(2M_0)$ with $r=1$. A whole function is still free.

**Composition hypothesis.** For noninteracting tracers at a common infinitesimal lab speed, the sum of the measured slopes depends only on total rest energy, for the particular comparisons below. Assume additive momenta and known absence of binding and hidden support forces. Rest energies must be calibrated without already assuming inertia proportional to energy. This condition is independently demanding. It only compares near-rest responses and requires no extensivity of the full finite-speed law.

On $[L,H]$, take the straight line $gm+b$ through the two endpoint responses. For each interior point $x$ compare two tracers at $x$ with one at the nearer endpoint $z$ and one at $y=2x-z$. Give the difference in sums tolerance $\delta$. If $M$ bounds the absolute residual from the line, the midpoint comparison gives $2|w(x)-gx-b|\le M+\delta$. Taking the supremum gives $M\le\delta$ for a bounded table. This works on any uniform finite grid too. Same-count comparisons cannot detect $b$.

For $g>0$, put $a=1/g$ and $d=b/g$. Exact pair tests still admit the family

$$
E=\sqrt{(m+d)^2+a p^2}-d,\qquad m+d>0.
$$

It has the same rest energy, positive rate and exactly balanced triples. For $m=1,p=0.8,a=1,d=0.25$ the ordinary shell residual is **−0.117041**. A different head count detects the offset.

## 3. One unequal comparison

Choose $n=\lceil L/(H-L)\rceil$ for $`0<L<H`$`. Compare **`$n+1$ tracers at $L$** with **$n-1$ at $H$ and one at $z=(n+1)L-(n-1)H$**. The totals match and $z\in[L,H]$. Indeed $z-L=L-(n-1)(H-L)$ is positive and at most $H-L$. No smaller group of $`k<n`$ can match a larger one since $kH<(k+1)L$. If $z$ is missing from a grid, add measurements that control its interpolation error or choose another permitted comparison.

For example, five tracers with rest energy 10 each versus three at 13 and one at 11 both total 50. A fixed charge per tracer leaves exactly one copy of its offset. Testing is possible in principle by comparing separate calibrated slopes, provided additivity is independently valid. The head count is a requirement on the composition comparison, not a lower bound on simultaneous pieces of lab hardware.

At total comparison tolerance $\eta$, the affine part contributes $b$ and only the interior point can have interpolation error. Consequently

$$
|b|\le\eta+\delta,\qquad |w(m)-gm|\le\eta+2\delta .
$$

This assumes bounds on the **total** readings, which may grow with count. On an $N+1$ point grid with $z$ present, $N-1$ midpoint rows and the extra row leave exactly the slope. Fewer than $N$ linear equalities cannot select a one-dimensional subspace.

## 4. Energy law and limits

With exact tests, $w(m)=gm$. Along the level path the derivative of $m(t)^2+t^2/g$ vanishes. Hence

$$
\boxed{E(m,p)^2=m^2+a p^2.}
$$

**Recoil.recoilShell** proves the combined implication for $P\ge0$ with tests at both signs, reciprocal rest derivative, bounded residuals, endpoints, pairs, one unequal comparison and a positive path with the stated derivative. Its conclusion uses $m(0)$, interpreted as the energy by rest normalization and constancy. A reflected coordinate handles the other sign. The theorem assumes the path, the interpretation of its derivative and coverage along it. A finite list of species cannot by itself license those hypotheses.

A written error transfer is also possible. If $|w-gm|\le D$, $w\ge w_0>0$, then $|mk-a|\le D/(g w_0)=\xi$. If triple errors at each scale are at most $\epsilon t^2$, the geometric sum gives $|u_m(t)-k(m)t|\le 2\epsilon t^2$. Integrate the derivative along the same path with $m(t)\le H$ to obtain

$$
|E^2-m^2-a p^2|\le \xi p^2+(4/3)H\epsilon |p|^3 .
$$

There is no measured value here for these error budgets. In several dimensions a derivative at rest along with the vector balance makes the response linear via the same scaling. Its matrix at rest is a momentum Hessian when the assumed smooth energy and rest clock exist. Rotational symmetry, isotropy, a common limiting speed and interactions require separate justification. No Euclidean length was needed for the one-coordinate result.

A [stored-ion experiment](https://arxiv.org/abs/1409.7951) tests relativistic time dilation. It did not perform these joint comparisons. Our [electron check](../Electron/README.md) only addresses energy and momentum. A decisive test needs independently calibrated momentum, velocity, moving clocks, rest differences and composition, with no inferred variable calculated from the very shell being tested. A direct test of composition alone could already eliminate this route.
