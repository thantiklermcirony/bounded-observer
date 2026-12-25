[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R138/Motion/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# How many backgrounds would expose a hidden gradient interaction?

[Exact calculation](../../../../papers/signal-2026-12-25/Inside-R138/Motion/check.py) · [Transcript](../../../../papers/signal-2026-12-25/Inside-R138/Motion/check.txt) · [Lean algebra](../../../../papers/signal-2026-12-25/Inside-R138/Motion/Motion.lean) · [Axiom report](../../../../papers/signal-2026-12-25/Inside-R138/Motion/Motion-log.txt)

The [nine weak resonances](../Resonance/README.md) fix a principal speed at the vacuum. A finite clock explores nonzero gradients. Those two regimes can disagree.

## 1. One component

Write $v=h_t$, $u=h_x$. For the Lagrangian density

$$
L=\tfrac12(v^2-u^2)+a v^4+b v^2u^2+d u^4-V(h)
$$

the conjugate variable is $L_v$, energy flux is $J=v L_u$, and momentum density is $P=-uL_v$. This flux follows by differentiating $v L_v-L$ on a solution. Thus

$$
J-P=2uv[(2a+b)v^2+(b+2d)u^2].
$$

Demand equality at $(v,u)=(1,1),(2,1)$. Subtracting the equations leaves $b=-2a$ and $d=a$. The remaining term $a(v^2-u^2)^2$ is invariant under ordinary boosts and can still alter a finite-amplitude clock. In fact $J-P$ is the derivative of $L$ in the infinitesimal boost direction $(u,v)$. Requiring equality everywhere would put that symmetry in by hand.

Instead consider the local propagation of small high-frequency disturbances on finite backgrounds. The leading equation is $L_{vv}h_{tt}+2L_{vu}h_{tx}+L_{uu}h_{xx}$ plus lower order terms. With $L_{vv}$ nonsingular, the squared speed at $(1,0)$ is $(1-2b)/(1+12a)$. A unit reading here removes the last quartic after the two current checks.

With no current checks, test both directions. Require unit speed in magnitude at $(1,0)$ and $(0,1)$ and opposite roots at $(1,1)$. This gives $1-2b=1+12a$, $1-12d=1+2b$ and $8b=0$. So $a=b=d=0$. Motion.characteristics verifies these implications. The derivative measurements are assumptions. Different perturbations can in general propagate differently in a multicomponent theory. See [Langlois and Renaux-Petel](https://arxiv.org/abs/0801.1085).

## 2. Three fields, a sharp finite count

Consider a fixed quadratic kinetic term already identified, an arbitrary potential and any homogeneous quartic $Q(v,u)$ with **constant coefficients** and independent time and space reflection. Here $v=q_t,u=q_x$ are three-vectors. Fifteen monomials use only $v$, fifteen use only $u$ and 36 use two of each. No assumptions about internal rotations are needed.

At a specified background, test if a small disturbance of **every polarization** can propagate with speed $+1$ and $-1$ to principal order. Substitution of a travelling profile into the linearized equation requires both three-by-three matrices

$$
L_{vv}+L_{uu}\mp(L_{vu}+L_{uv})
$$

to vanish, using block Hessians. This uses access to all three independent polarizations in each direction. Observing one arrival time or one zero determinant would be much weaker. Assume a nonsingular time block and well-defined local dynamics. The calibrated quadratic part cancels. Adding and subtracting yields twelve scalar linear conditions on the 66 coefficients per background, namely the upper triangles of $Q_{vv}+Q_{uu}$ and $Q_{vu}+Q_{uv}$.

**At least six backgrounds are needed for these tests.** Five supply at most 60 independent linear constraints. An invisible nonzero polynomial can be scaled small to keep the time block positive on a bounded neighbourhood of those settings. This lower bound concerns the specified local measurements. Global positivity or structure assumptions would change the admissible set.

**Six suffice.** Read the columns as $v_r,v_a,v_h$ and then $u_r,u_a,u_h$ in the same units.

| Setting | $v_r$ | $v_a$ | $v_h$ | $u_r$ | $u_a$ | $u_h$ |
|---|---:|---:|---:|---:|---:|---:|
| 1 | −1 | 1 | −1 | 1 | 1 | 0 |
| 2 | 0 | 1 | −1 | −1 | 1 | 0 |
| 3 | 1 | 1 | −1 | 0 | 1 | 1 |
| 4 | −1 | 0 | −1 | 0 | −1 | 1 |
| 5 | 0 | 1 | 1 | −1 | −1 | −1 |
| 6 | −1 | 0 | 1 | −1 | 0 | 0 |

The accompanying code enumerates quartic monomials as sorted four-tuples of variable indices. It differentiates by deleting two ordered factors. Stacking these rows gives a 72 by 66 integer matrix $A$. Elimination modulo 1,000,003 gives rank 66. An independent exact rational calculation verifies $MA=I$ with $M=(A^\top A)^{-1}A^\top$ and largest absolute row sum less than 5.242. Thus if each of the twelve entries on each background has magnitude at most $\epsilon$, each monomial coefficient has magnitude at most $5.242\epsilon$. This bound uses the matrix entries in the stated coordinates. Speed errors alone do not give these residuals without polarization and normalization information.

Any common nonzero rescaling of the settings preserves rank, but the coefficient bound deteriorates as the inverse square of the rescaling. This is an ideal design calculation. No claim is made that all six preparations can be realized in a laboratory.

## 3. Which assumptions are doing the work?

Drop the degree ceiling. A positive energy correction proportional to $u_h^4(u_h^2-1)^4$ hides at all six settings and in all the resonance tests. Its second derivative at $u_h=1/2$ is $-135/256$. Take a sufficiently small coefficient for local regularity. A finite list of additional backgrounds can be hidden by adding further factors with fourth multiplicity.

There is a stronger **continuum** statement. For a twice differentiable first-derivative Lagrangian at fixed field value, suppose both full propagation matrices vanish for every $(v,u)$ on the entire gradient space. Change variables to $z=v+u,w=v-u$. The two tests are exactly $4L_{zz}=4L_{ww}=0$. For each fixed $w$, the function is affine in $z$. Evaluate it at zero and at three coordinate vectors to see that each coefficient is affine in $w$ too. Consequently

$$
L=z^\top C(q)w+\ell(q)^\top z+m(q)^\top w-V(q).
$$

Parity exchanges $z,w$, requiring $C$ symmetric and $\ell=m$. Time reversal also requires $\ell=-m$. The remaining theory has a field-dependent quadratic kinetic metric and a potential, a familiar [sigma model form](https://arxiv.org/pdf/hep-th/9307013#page=2). This argument recovers the form from full propagation data, under the stated reflections. Neither the field metric away from the vacuum nor the potential is selected. Even **perfect propagation in both directions on every background** leaves the [delayed disturbance of a clock](../Time/README.md) undetermined.

The continuum argument is written mathematics. The finite three-field rank and error certificate are checked in rational arithmetic. Lean covers the one-component identities, conservation algebra and the substitutions listed in [Checks](../Checks.md).
