[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R105/Echo/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Two three-pulse comparisons select a volume law

[R105](../README.md) · [Finite quantum reader](../Clock/README.md) · [Algebra](../../../../papers/observation-2026-12-24/Inside-R105/Bridge.lean) · [Checks](../../../../papers/observation-2026-12-24/Inside-R105/Echo/check.py) · [Results](../../../../papers/observation-2026-12-24/Inside-R105/Echo/results.txt)

**What can records determine about the equation being measured?** Take two kinds of matter with known but different responses to volume. In a homogeneous expanding model there are three successive interactions that leave the quantum phase unchanged for any starting moment. Requiring this of both kinds of matter constrains the gravitational law. No absolute frequency calibration is required for an exact zero of the response. The dependence of the frequencies on volume is crucial.

## 1. A class of possible gravities

Use dimensionless units with $\hbar=1$. Let $V>0$ be the volume of a comoving cell and $p$ its canonical momentum. Assume an effective homogeneous constraint with gravitational term $-V g(p)$, $g>0$ smooth on an open interval. A rescaled scalar coordinate $s$ with positive charge $P$ contributes $P^2/V$. Introduce the canonical variables
$$
dx/dp=1/\sqrt{g(p)},\qquad L(x)=1/\sqrt{g(p(x))},\qquad
P_x=-W=-V/L .
$$
Indeed $`\{x,-W\}=1`$ and $V=L W$. With no other matter the constraint multiplied by $V$ becomes $P^2-W^2=0$. On $W=P>0$, scalar increments agree with $x$ increments. Arbitrary offsets remain. The scalar selects the scale of $x$ here. The data do not grant direct access to $p$.

Include extra matter with energies $M$ at rest and $K V^{-1/3}$ in balanced radiation. The reduced Hamiltonian in $x$ is the positive root
$$
W^2=P^2+L M W+L^{2/3}K W^{2/3}.
$$
For $P>0$ and nonnegative sources divide by $W^2$. The right side is strictly decreasing from infinity to zero. Hence the positive solution is unique. At zero loading,
$$
\partial_M W=L/2,\qquad \partial_K W=L^{2/3}/(2P^{1/3}).
$$

The free scalar and the gravitational clock remain in the model. Rest and radiation are assumed to respond to the same physical $V$. An instrument that couples to a different volume changes these derivatives. Nothing in the existence of a finite memory alone determines them.

## 2. Null experiments

Consider a qubit initially in an equal superposition. At three scalar marks separated by $h>0$ turn on the energy in branch zero at the first and last marks and in branch one at the middle mark. For exponent $a=1$ (rest) or $a=2/3$ (radiation), use the three nonnegative strengths $r,2,1/r$ with $r=e^{ah}$. At first order in a common scale, the relative phase, up to a fixed factor, samples
$$
D_a(x,h)=e^{ah} L(x-h)^a-2 L(x)^a+e^{-ah}L(x+h)^a .
$$
Here $x$ is the centre on the free scalar trajectory. Equal pulse profiles integrate this expression over the centre offset. At zero load each experiment is a derivative, accessible in principle by varying strength and reading a signed quadrature. A single return probability at finite strength cannot identify a zero phase modulo $2\pi$. A pointwise test assumes sharply localized limits or access to a separating family of profiles. The [finite example](../Clock/README.md) instead bounds a binary decision for two named hypotheses with fixed pulses.

Let $u(x)=(e^{-x} L(x))^{1/3}$. At any one triple write $a_-=u(x-h)$, $b=u(x)$, $a_+=u(x+h)$, and
$$
d_j=a_-^j+a_+^j-2b^j .
$$
The calibrated second differences are $d_3=e^{-x} D_1$ and $d_2=e^{-2x/3}D_{2/3}$. The two readings satisfy an exact identity.

```math
\boxed{2d_3-3b\,d_2=(a_--b)^2(2a_-+b)+(a_+-b)^2(2a_++b).}
```

For positive volumes, both tests vanish if and only if all three $u$ agree. Under $|d_j|\le\epsilon_j b^j$ the sum of the two squared relative deviations is at most $2\epsilon_3+3\epsilon_2$. The square-root loss in the individual deviations is real. Taking $a_\pm=1\pm t$, $b=1$ gives deviations of size $t$ with $d_2=2t^2,d_3=6t^2$. A single mass experiment can be fooled exactly by $a_\pm^3=1\pm t$. Unknown fixed positive multipliers preserve exact zeros. For errors one needs calibrated scales or ratios to the central responses.

**Intervals and periods.** If both signals vanish at every admissible centre for one spacing, $u$ is constant along the connected sampled chains of such triples. On the whole line the general answer is a positive continuous function of period $h$. In the unrestricted positive class a law $L=e^x(1+0.1\sin(2\pi x/h))^3$ passes every such test, including the equal-profile integrated tests. It fails at a suitable centre for spacing $h/2$. For a strictly expanding example replace 0.1 by a positive amplitude less than $h/(h+6\pi)$. This keeps the logarithmic slope of $L$ positive. If two spacings have irrational ratio, integer combinations of the spacings are dense, so continuity on the whole line makes $u$ constant. On a connected open interval, requiring all sufficiently small spacings at every centre directly makes $u$ locally constant. Two spacings without room to move between samples need not suffice on a restricted interval.

**Consequence.** For either global conclusion $L=A e^x$, $A>0$. Integrate $dp/dx=1/L$ to obtain $`p=p_* - e^{-x}/A`$. Therefore

```math
\boxed{g(p)=(p-p_*)^2}
```

on the tested expanding branch in the given units. Conversely this law passes. A reversed scalar orientation requires reversing the weights. The factors in the test encode the candidate exponential rate. A free fitted slope $\lambda>0$ gives $L=A e^{\lambda x}$ and $`g=\lambda^2(p-p_*)^2`$ by the same argument. The comparison selects a functional form **conditional on the observed zeros**, with the additive momentum origin invisible. No such universal experiment has been performed.

## 3. Which parts of the result depend on knowing the instruments?

One channel alone, tested on the complete real line, has extra strength from global positivity. A vanishing second difference makes its rescaled reading affine on every doubly infinite chain. A strictly positive affine sequence on all integers is constant. The benefit of two channels is the **three-point** inference without that extension. On a finite interval a positive affine distortion survives in one channel.

Allow a single common positive continuous gain $G(x)$ multiplying both pointwise responses. On the entire real line at two incommensurate spacings, the same positive-chain argument makes $G u^3$ and $G u^2$ separately constant. Division then fixes $u$, and also $G$. On a finite interval, all small-spacing zeros require only two positive affine functions $A_3=G u^3$ and $A_2=G u^2$. Conversely $u=A_3/A_2$, $G=A_2^3/A_3^2$ pass all such local tests. Independent arbitrary gains can conceal every volume law even globally. A passive change of canonical variables leaves all consistently transformed records intact.

One way to test a common gain on a finite triple is to supply an additional independently justified response proportional to $G$ alone. Require its ordinary second difference to vanish too. The outer values of $G$ divided by twice the central value now give positive weights summing to one. The two normalized tests state that the weighted means of $u^3$ and $u^2$ equal the corresponding central powers. The weighted version of the boxed identity again forces constant $u$ across the three marks. This would require a third calibrated physical response.

**Finite resolution.** Even testing two accurate spacings need not bound the local derivative of the inferred gravity. With $h$ fixed use $u_n(x)=1+0.1\sin(2\pi n x/h)$ and choose integers for which $nh'/h$ approaches an integer. The first spacing passes exactly, the two normalized defects at the second tend uniformly to zero, and the excursion stays fixed. The slopes grow. This fixed-amplitude example allows contraction. Even with strictly positive expansion there can be arbitrarily large slopes hidden in shrinking excursions. For integers $n\ge2$ let $r=1-1/n$, $`0<d<1/3`$ and $u_n=e^{f_n}$ with
$$
 f_n(0)=0,\qquad f_n'(x)=d\left[\frac{1-r^2}{1-2r\cos(2\pi n x/h)+r^2}-1\right].
$$
The fraction is positive with mean one on a period by its geometric Fourier expansion. Hence $f_n$ is periodic, $|f_n|\le dh/n$, $L'/L=1+3 f_n'>0$ and $u_n'(0)=2d(n-1)$. For any fixed spacings both defects for $u_n$ tend uniformly to zero. A uniform smoothness bound or short-scale coverage is necessary for quantitative inversion. [The computation](../../../../papers/observation-2026-12-24/Inside-R105/Echo/results.txt) includes rational near-repeats for the spacing ratio $\sqrt2$.

**Context.** A choice of geometric momentum as time and of volume as its conjugate has precedents in reduced cosmology, for example [Roser and Valentini](https://arxiv.org/abs/1406.2036). We use the specific canonical chart above. This section assumes homogeneous gravity, scalar charge, and two matter power laws. It neither establishes the full field constraints nor characterizes interactions that an Earth-based observer can actually switch.
