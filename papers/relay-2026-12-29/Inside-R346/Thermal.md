# When one waiting procedure is enough

**Daniel John Murray · R346 · A stronger preparation and a shorter test**

[Guide](README.md) · [The observations](Square.md) · [Replay](thermal.py) · [Results](thermal.txt)

Assume the initial two-particle state is canonical at some finite positive inverse temperature $\beta$. Both that temperature and the clock law are unknown. In this model a single two-reading table with some crossings identifies the signed coupling and the inverse temperature **in hopping units**. The assumption of a Gibbs preparation does substantial work. For comparison, [the weaker passive assumption](Tables.md) admits a full interval of possible gaps from the same table.

## The inversion

Use $A,B,M,H,z,k,\Omega$ as defined in [Tables](Tables.md). In particular $M=1-A-B$ and $H=A+B$. The positive forward rate $r$ comes from the initial opposite population and the forward transitions. Either a parity measurement or the two local settings in [Square](Square.md) supply these counts.

Set $x=\beta J\Omega>0$ and $u=z/H$. The energies in units of $J$ are $\Delta/2-\Omega,\Delta,\Delta/2+\Omega$, each with multiplicity two. Subtract the common offset $\Delta/2$. The populations are proportional to $e^x,e^{-kx},e^{-x}$. Therefore

$$
u=k\tanh x,\qquad \frac{2M}{H}=\frac{e^{-u x\coth x}}{\cosh x}.
$$

The physical domain is $x>\mathrm{atanh}|u|$ for $|u|<1$. The logarithmic derivative of the right hand side is

```math
-\tanh x-u(\coth x-x\,\mathrm{csch}^2 x).
```

The bracket is positive because $\sinh x\cosh x>x$ and is less than $\tanh x$ because $x>\tanh x$. Both inequalities follow from differentiating at positive $x$ and equality at zero. Thus the expression decreases strictly even if $u<0$. The right side falls from $1-u$ to zero, using its limit at zero for $u=0$. Exactly when $`0<M<B`$ there is one solution for $x$. Then

$$
k=u\coth x,\qquad
\Delta=\frac{4k}{\sqrt{1-k^2}},\qquad
\beta J=\frac{x\sqrt{1-k^2}}{2}.
$$

Also require $`0<r\le1-k^2`$. This last condition is independent of the population test. Any rate in that range can be realized by some wait. These tests concern exact probabilities in this particular model. The ground-state limit and the uniform state are outside the finite positive-temperature inversion.

## What was gained and what was assumed

[The synthetic replay](thermal.txt) uses both signs and zero, five inverse temperatures, fixed and random delays, and two measurement procedures. In one case $A=0.51758$, $B=0.39322$ and $r=0.29629$. The inversion returns $\Delta=4/7$ and $\beta J=1$ from the unrounded values. The data were generated from the model.

The absolute energy and time scales remain free. Rescale every energy by the same positive factor and divide both the elapsed times and the inverse temperature by it. These observations are unchanged. A negative-temperature preparation coupled with sign reversal restores the ambiguity. Near a uniform state, near zero crossing probability, or when the middle population is too small to resolve, numerical inversion can be unreliable. Do not force noisy estimates through an impossible table.

[Hamiltonian learning from local measurements](https://arxiv.org/abs/1807.04564) and [estimating Hamiltonian parameters from thermal states](https://arxiv.org/abs/2401.10343) place this question in a broader literature. The claim here concerns a specified four-site Hamiltonian, two types of occupation measurements and a common unknown waiting law. No general priority claim is made. Agreement with a Gibbs fit cannot establish the thermal premise. An independent check is to compare the inferred coupling against the [multi-record method](Controls.md), which imposes different assumptions on the clock.
