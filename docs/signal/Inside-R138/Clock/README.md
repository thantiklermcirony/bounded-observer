[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R138/Clock/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# A clock and a probe in one autonomous field theory

[Source](../../../../papers/signal-2026-12-25/Inside-R138/Clock/check.py) · [Numerical results](../../../../papers/signal-2026-12-25/Inside-R138/Clock/check.txt) · [Resonances](../Spectrum/README.md) · [Longer follow-up](../Time/README.md) · [Algebra](../../../../papers/signal-2026-12-25/Inside-R138/Motion/Motion.lean)

We want one energy to govern the waves used to identify the law, the motion of a body and a local reading of its phase. Here is one classical construction. Its couplings are chosen. The [inference from frequency balances](../Resonance/README.md) leaves the full potential undetermined.

## One example

Use a spatial line, real fields $q=(r,a,h)$, $p=q_t$, and the Hamiltonian

$$
H=\int\left(\tfrac12|p|^2+\tfrac12|q_x|^2+V_\kappa(q)\right)dx,
$$

$$
V_\kappa=2(a+gr^2)^2+8[1-\cos(h+g(r^2+ar))]+\tfrac12\kappa r^2(1-\cos h),\qquad g=1/8 .
$$

Start at $\kappa=0$. Also test $\kappa=2$ in the longer runs. The energy is nonnegative for both. The selected vacuum is zero. At $\kappa=0$ there is a valley of vacua with $a=-gr^2$ and $h=-g(r^2+ar)$ modulo $2\pi$. Use the same vacuum for every frequency measurement. Near zero,

$$
V_\kappa=2a^2+4h^2+4gar^2+8ghr^2+8ghar+O(|q|^4).
$$

The nine weak resonances follow for both values of $\kappa$. The equation $q_{tt}=q_{xx}-\nabla V_\kappa$ advances everything after the initial conditions are set. Coordinate time, space and classical fields have been assumed. There are no switching instructions during the evolution.

## Motion and energy flow

For **any** differentiable potential and this kinetic term set

$$
e=\tfrac12(|q_t|^2+|q_x|^2)+V,\quad
j=-q_t\cdot q_x,\quad
P_{\rm density}=-q_t\cdot q_x,\quad
S=\tfrac12(|q_t|^2+|q_x|^2)-V.
$$

The current $j$ follows by differentiating $e$. Momentum follows from the generator of $q(x)\mapsto q(x-b)$ in the canonical brackets. The equations give $\partial_t e+\partial_x j=0$ and $\partial_t P_{\rm density}+\partial_x S=0$. If $G$ had remained free, the energy current would have been $-q_t^\top Gq_x$. The equality of these two local quantities uses precisely what the resonance theorem fixes, **provided** there are no extra derivative interactions and we use the canonical density.

Consequently the energy centre moves at constant velocity $P/H$ for localized data with finite first moment, positive energy and vanishing boundary fluxes. The first moment of energy minus $tP$ is constant. Local densities can still be changed through improvements. See [the gravity question](../Moment/README.md).

For any solution at rest coordinates $T,X$, define

$$
T=\gamma(t-bx),\qquad X=\gamma(x-bt),\qquad
\gamma=1/\sqrt{1-b^2},\qquad |b|<1.
$$

The differential operator $\partial_t^2-\partial_x^2$ becomes $\partial_T^2-\partial_X^2$ by direct differentiation. Local potential terms remain unchanged. This proves a solution symmetry from the selected principal part and the restricted interaction class. It does not identify an arbitrary physical laboratory with that transformed solution.

## A finite-energy periodic body

The surface $r=a=r_t=a_t=0$ is invariant. Its remaining equation is $h_{TT}-h_{XX}+8\sin h=0$. Use a scaled version of the familiar [sine-Gordon breather](https://arxiv.org/pdf/2007.13222#page=3). See also [Ferreira, Piette and Zakrzewski](https://arxiv.org/abs/0708.1088).

$$
s=\mathrm{sech}(2X),\qquad z=s\sin(2T),\qquad h=4\arctan z .
$$

Indeed $z_{TT}=-4z$, $z_{XX}=4z(1-2s^2)$, $z_T^2=4(s^2-z^2)$ and $z_X^2=4z^2(1-s^2)$. Using $\sin h=4z(1-z^2)/(1+z^2)^2$, the equation after multiplication by $(1+z^2)^2/4$ reduces to the polynomial identity in Motion.breath. Lean checks the algebra after the differentiation.

At $T=0$, $h_T=8\mathrm{sech}(2X)$ and the other energy terms vanish. Rest energy is 32. A moving centre $x=bt$ reads $T=t/\gamma$, hence one period in lab time is $\pi\gamma$. The angular frequency 2 of this nonlinear oscillator differs from the gap $\sqrt8$ of a small $h$ wave.

For a direct check of the total charges write $e_0,j_0,S_0$ in the rest frame. The transformed densities are $\gamma^2(e_0+2bj_0+b^2S_0)$ and $\gamma^2[(1+b^2)j_0+b(e_0+S_0)]$. On a fixed lab slice $T=t/\gamma-bX$, $dx=dX/\gamma$. The integrals of $(e_0+bj_0)$ and $(j_0+bS_0)$ over $dX$ equal the rest charges 32 and 0 by continuity across the tilted slice. Exponential spatial decay controls the tails. Thus $H=32\gamma$, $P=32b\gamma$. A separate numerical integral at $t=1$ recovers both charges and centre $b$ at four speeds.

## Can a wave read the phase?

Compare $h$ with $-h$, a half-period shift. At a point with $a=a_{xx}=0$ and $r=\epsilon$ the difference in $a$ acceleration is

$$
-16g\epsilon\sin h\cos(g\epsilon^2).
$$

There are blind phases. At $\kappa=0$ the initial perturbation of the $h$ acceleration there is at most $8|g|\epsilon^2$ by the Lipschitz bound for sine. These instantaneous orders motivate a propagation check.

At $t=0$, launch $r=\epsilon\exp[-((x+3)/0.45)^2]$ with $r_t=-r_x$ into the rest clock. Start $a=a_t=0$. At $(x,t)=(2,7)$ take half the difference between the two $a$ readings. Separately compare the entire positive-phase $h$ profile against an unprobed one on the same grid. Use periodic endpoints at ±16 and a centred spatial difference with velocity Verlet, $\Delta t=\Delta x/4$. The read is a contrast between two preparations. A single calibrated detector with persistent storage has yet to be constructed.

| Incident height | Phase contrast | Largest clock change at $t=7$ |
|---|---:|---:|
| 0.04 | 0.00050729 | 0.00066485 |
| 0.02 | 0.00026765 | 0.00016728 |

These are the finest of three grids, with 64 cells per unit length. The largest relative energy drift at the final time is below 0.00003 on that grid. Between 32 and 64 cells the first contrast changes by about 2%. The unprobed profile's maximum error is 0.0003224, larger than the smaller paired effect. Use the paired difference, its refinement and the analytic short-time calculation together. No controlled error certificate follows from two refinements.

## What this clock does not settle

Add $\eta h_x^4/4$ to the Hamiltonian density at $\kappa=0$. The new force is $3\eta h_x^2 h_{xx}$. All linear modes and cubic vertices agree exactly, yet the original moving breather fails wherever this term is nonzero. At speed 0.6 and $t=3$, the finest grid has a maximum error of 0.00315 relative to the analytic profile in the unaltered theory and a difference of 1.578 for $\eta=0.01$. The [characteristic test](../Motion/README.md) can detect this change.

Even when $\eta=0$, a reading can disrupt the clock long afterwards. The [delayed failure](../Time/README.md) is a separate question about the potential. All calculations here concern classical waves. No quantum particle spectrum, universal time, biological inference or experimental detection is implied.
