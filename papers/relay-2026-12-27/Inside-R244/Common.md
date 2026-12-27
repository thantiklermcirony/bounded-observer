# One source, many possible worlds

**Daniel John Murray · The Bounded Observer · R244 · Simultaneous control in one mode**

[Guide](README.md) · [Nonlinear gravitating experiment](Rods.md) · [Formal statements](Record.lean) · [Check](common.py)

For a finite list of candidate laws, the observer can design one nonzero drive that gives every candidate exactly zero final signal and momentum. If the list is infinite with an accumulation point, that requirement can force the entire drive to vanish. This is a result for **one prescribed linear drive**, independent of the unknown parameter. Feedback, approximate returns and parameter-dependent clock dynamics require separate arguments.

The same question occurs in other settings. [Niu](https://arxiv.org/abs/2002.08060) studies control of wave systems with a common source. [Palmero et al.](https://arxiv.org/abs/1609.01892) design oscillator forces with no final motional excitation. The following argument is for a scalar mode on a varying clock background.

## 1 · Factor the whole space of exact controls

On $[0,d]$ let $B,W$ be positive smooth functions, $A=W^{-1}\partial_t(B\partial_t)$ and $h=J/W$ smooth with compact support in the interior. Set

$$
 (A+g)q_g=h,\qquad q_g(0)=q_g'(0)=0.
$$

A return means $q_g(d)=q_g'(d)=0$, so uniqueness makes $q_g$ compact in the interior too. For distinct $g_1,\ldots,g_n$ the following description is exact,

$$
 \boxed{h=\prod_{i=1}^n(A+g_i)u,\qquad
 q_{g_i}=\prod_{j\ne i}(A+g_j)u,\qquad u\in C^\infty_c(0,d).}
$$

The factors commute because only scalar constants are added to the same differential operator. Compact solutions immediately verify sufficiency. For necessity first divide by $A+g_1$ using $q_{g_1}$. For each remaining $g_i$,

$$
 (A+g_i)\frac{q_{g_1}-q_{g_i}}{g_i-g_1}=q_{g_1}.
$$

This is again a compact solution. Iterate. The representation is unique since each factor is injective on compact functions by zero initial data. There is no Euclidean distance between alternative laws in this proof. What matters is that they differ by a scalar after division by the same positive weight.

## 2 · Why small corrections can hit all endpoints

Let each $w_i$ solve $(A+g_i)w_i=0$. Integration by parts gives

```math
 [B(w_i q_{g_i}'-w_i'q_{g_i})]_d=\int_0^d W w_i h\,dt .
```

Final values and derivatives of $w_i$ can be chosen freely. If the drive-to-endpoint map were not onto $\mathbb R^{2n}$, some nonzero functional would annihilate its range. It would give $\sum w_i=0$ on the permitted open control region. Applying $\prod_{j\ne i}(A+g_j)$ leaves only $\prod_{j\ne i}(g_j-g_i)w_i=0$. Each $w_i$ vanishes there, hence everywhere. This contradicts the nonzero functional. A basis of smooth compact controls can therefore be selected for correcting a terminal error. The proof gives no uniform bound on their size.

## 3 · The accumulation obstruction

Both terminal values are entire functions of complex $g$. In first-order form the system matrix is affine in $g$ and the time-ordered integral series converges uniformly on every compact set by the factorial bound. If both values vanish on a set with a finite accumulation point, both vanish for every real $g$.

Consider the Dirichlet realization of $-A$ in $`L^2(W\,dt)`$. It has a complete orthonormal eigenbasis. To see this directly, its inverse has symmetric kernel

$$
 K(t,s)=\frac{z(\min(t,s))[z(d)-z(\max(t,s))]}{z(d)},
 \qquad z(t)=\int_0^t B(r)^{-1}dr ,
$$

integrated against $W(s)ds$. The jump in $B\partial_tK$ is $-1$, and the endpoints vanish. This continuous kernel gives a compact self-adjoint operator, for example by uniform step approximation. Its kernel as an operator is trivial by the differential equation. The compact spectral theorem gives completeness and the differential equation gives regularity. Take the $w_i$ in §2 successively to be these eigenfunctions at their eigenvalues. All coefficients of $h$ vanish. Thus the only such drive is zero.

This also excludes a regular nonlinear family having one **nonzero leading profile** that closes for a continuum of constant weak stiffnesses on the common blank. Differentiation at its first nonzero order would supply a forbidden linear profile. A singular limit or a controller that changes the leading source in response to the system can escape the argument.

## 4 · Between the design points

There is an exact error formula. Put $P(x)=\prod_i(x+g_i)$ and let $v_g$ solve $(A+g)v_g=u$ from rest. Polynomial division gives

```math
 q_g=\left[\frac{P(x)-P(-g)}{x+g}\right]_{x=A}u+P(-g)v_g .
```

The first term is compact. The terminal vector therefore equals $`P(-g)(v_g,Bv'_g)`$ evaluated at $d$. Repeating a factor protects against parameter errors to the corresponding order. Repeated factors here impose flatness constraints. Repeating the same physical candidate does not by itself require them.

In fixed nondimensional variables take $M=\max(\sup 1/B,\sup |g|W)$. Integrating the first-order equation for $v_g,Bv_g'$ gives

```math
 \|(q_g,Bq_g')(d)\|_\infty
 \le |P(-g)|e^{Md}\int_0^d W|u|\,dt .
```

For $g\in[m-r,m+r]$ choose the $n$ roots $g_i=m+r\cos((2i-1)\pi/(2n))$. Then $\max|P(-g)|=2^{1-n}r^n$. This is the smallest possible uniform **monic factor** since subtracting a better polynomial would give a lower-degree polynomial changing sign across the $n+1$ alternating extrema. It does not minimize the force, the true terminal error or the total experiment cost. The source contains derivatives through order $2n$.

## 5 · A continuum can still be distinguished

Return to the **quadratic** family of [Rods §3](Rods.md) on a compact interval $`0<g_-\le g\le g_+\le\alpha`$. Use its short bump with $n$ fixed distinct design points in the interval. Use the same profile corrections that close the full nonlinear gravitational experiment at those points.

At first order the preceding bound gives terminal error $O(\delta^{2n-1}|P(-g)|)$ uniformly, since $u_\delta=\delta^{2n-2}\phi(t/\delta)$. Also $v_g=O(\delta^{2n})$ on the interval by integrating the momentum bound once. Differentiating its equation in $g$ replaces the input by $-v_g$, with zero initial data, so $\partial_g v_g=O(\delta^{2n+2})$. In the compact quotient polynomial, the leading coefficient is one and **independent** of $g$. Each lower power loses at least a factor $\delta^2$ after rescaling. Consequently the first-order signal profile converges in $C^1$ with respect to $g$ to the same nonzero shape as at the nodes.

Let $C_0>0$ be the coefficient multiplying $g_i$ in the limit in [Rods §3](Rods.md). Smooth dependence on the fixed parameter interval, the shear kernel and the previous estimates give

$$
 \lim_{\delta\downarrow0}\lim_{\epsilon\to0}
 \frac{\mathcal R(g)}{\delta\epsilon^2}=C_0g
 \qquad\text{uniformly in value and first derivative in }g.
$$

In particular, for sufficiently short fixed duration followed by sufficiently small nonzero amplitude, the **actual** map $g\mapsto\mathcal R(g)$ is strictly increasing with slope at least $C_0\delta\epsilon^2/2$. At off-grid values the scaled terminal pair $(q,Vp)$ has norm at most $C|\epsilon|\delta^{2n-1}|P(-g)|+O_\delta(|\epsilon|^3)$ by smooth dependence and sign symmetry. A calibrated reading with absolute error $\eta$ leaves an interval in $g$ of width at most $4\eta/(C_0\delta\epsilon^2)$ in this regime, also capped by the original range. Calibration errors must enter $\eta$. The constants implicit in “sufficiently small” have not been made uniform over model classes.

Thus one fixed instrument can order a continuous family and give exact silence at selected settings. Asking the same nontrivial leading drive for exact silence everywhere is what fails. Small pulses reduce disturbance while making the measurement harder.

[Replayed checks](common.txt) test the algebra with changing coefficients, near-root errors and a family of first-order profiles. The nonlinear example is in [echo.py](echo.py).
