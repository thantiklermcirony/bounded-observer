# How much can the rest of the clock change?

**Daniel John Murray · The Bounded Observer · R196 · Calibration**

[Guide](README.md) · [Spectral response](Window.md) · [Two speeds](Transport.md) · [Replay](drift.py) · [Results](drift.txt)

Turning a clock can change its surroundings. A single reference measurement at a different resolution can sometimes rule out a proposed reading **even when the surroundings change along with the clock**. The size of the allowed change must be established independently.

## 1 · A finite rejection test

Use the port, energy $E$ and score $`A=-\eta\,\mathrm{Im}\,G`$ from [Window](Window.md). Keep the same port and Hilbert space. Let the reference complement have self-adjoint generator $K$ and coupling vector $v$. At the new setting allow any bare energy and

```math
 K'=K+D,\quad D=D^\dagger,\quad \|D\|\le\kappa,\qquad
 v'=v+d,\quad \|d\|\le\delta .
```

These are operator and vector norms in energy units. The changes may be correlated. For a required score $`0<p\le1`$ at width $\eta>0$, set $c=\sqrt{1/p-1}$. Measure the reference at the same energy and a broader width $s>\eta$. A necessary condition for the new setting to reach $p$ is

```math
 X_0(s)=\frac{\mathrm{Im}\,[1/G_0(E+is)]}{s}-1
 \ \le\ c^2+\frac{(\delta+\kappa c)^2}{s^2-\eta^2}.
```

Use a lower confidence bound on the left and upper bounds on the allowances for rejection. No bare energy calibration enters the inequality.

**Proof.** Put $B=E-K$, $Q=B+i\eta$ and $f=(Q-D)^{-1}(v+d)$. The score ceiling gives $`\|f\|\le c`$. Write $v=Qf-Df-d$. The row operator $(QQ^\dagger+\tau^2)^{-1/2}[Q,\tau I]$ has norm one by the spectral theorem. Apply it to $(f,-(Df+d)/\tau)$ with $\tau^2=s^2-\eta^2$ and square the norm. The left side is $X_0(s)$.

For [the two-speed example](Transport.md), the reference coupling density is at least $0.045$ throughout an interval of width $0.2$. At any energy there $X_0(s)\ge(0.045/s)\arctan(0.2/s)$ since the integral is smallest at an endpoint. At $\eta=0.02$ this gives the following necessary allowances, rounded down.

| Target score | Reference width | Necessary change |
|---|---:|---|
| $1/2$ | 0.04 | $\delta+\kappa\ge0.025575$ |
| $2/3$ | 0.06 | $\delta+\kappa/\sqrt{2}\ge0.038345$ |

These numbers belong to that model. Satisfying one bound cannot ensure a line.

## 2 · The exact decision for bounded changes

Suppose any pair $D,d$ in the two balls is allowed and the bare energy is freely tunable. A score at least $p$ at this one energy and resolution is achievable **if and only if** for all $x>0$

```math
 F(x)=x X_0(\sqrt x)
 \ \le\ \max_{0\le b\le c^2}\{xb+C(b)\},\qquad
 C(b)=\left(\delta+\kappa\sqrt b+\eta\sqrt{c^2-b}\right)^2 .
```

Consequently every impossibility has a strict witness at some single reference width. Finding that width may require a search. A physical device may have locality, symmetry and joint control restrictions. Under those restrictions the inequalities remain necessary. Achievability here allows a separate perturbation for each requested score.

### Least residual at fixed norm

Define $`L(a)=\min_{\|g\|\le a}\|v-Bg\|`$ on the domain of $B$. Then

```math
 L(a)^2=\sup_{x>0}\{F(x)-xa^2\}.
```

Indeed the unconstrained minimum of $`\|v-Bg\|^2+x\|g\|^2`$ occurs at $g_x=B(B^2+x)^{-1}v$ and equals $F(x)$. If $`\|g_x\|=a`$, equality follows immediately. The norms vary continuously down to zero as $x$ grows. If $a>0$ exceeds or equals their limit at zero, the inverse of $B$ applied to the component of $v$ off its kernel exists by the spectral integral. It gives the minimizer with residual the projection of $v$ onto the kernel. The dual value follows as $x$ decreases to zero. For $a=0$ take $x$ to infinity. In every case a minimizer has real inner product with its residual.

### Choosing the two changes

The quantity $X'(\eta)$ is the minimum of $`\|g\|^2+\|t\|^2`$ subject to $(B-D)g+\eta t=v+d$. The minimizing pair is $(B-D,\eta I)$ applied as a column to $((B-D)^2+\eta^2)^{-1}(v+d)$. Hence feasibility implies, for $`a=\|g\|\le c`$,

$$
 L(a)\le \delta+\kappa a+\eta\sqrt{c^2-a^2}.
$$

Conversely take a minimizing $g$ for such an $a$. If the residual $r=v-Bg$ vanishes, use no changes. Otherwise, if $`\|g\|<a`$ the residual lies in the kernel of $B$ and we can extend the minimum-norm solution along $r$ to length $a$. Split $r=-Dg+\eta t-d$ into parallel portions of lengths within the three budgets on the right. The first portion is possible because normalized $g$ and $r$ have real inner product. Reflection in the hyperplane perpendicular to their difference sends the first unit vector to the second. Use the identity when they coincide and scale the reflection with the required sign. When $a=0$ omit that portion. The resulting pair has squared norm at most $c^2$. Adjust the bare energy to attain the ceiling.

### One width can witness failure

Set $b=a^2$. The last condition asks for one $b\in[0,c^2]$ satisfying $h_x(b)=F(x)-xb-C(b)\le0$ for all $x>0$. Each $h_x$ is convex in $b$ since the expansion of $C$ has only affine terms and nonnegative multiples of $\sqrt b$, $\sqrt{c^2-b}$ and $\sqrt{b(c^2-b)}$. Also $F$ is concave in $x$ by integrating $x/((E-\lambda)^2+x)$ against the reference measure.

For completeness, if no common $b$ exists, compactness gives finitely many offending constraints $h_i=h_{x_i}$ with no common solution. Minimize $\sum_i\max(h_i(b),0)^2$ at $`b_*`$. Its value is positive. Set $`w_i=\max(h_i(b_*),0)`$. For any $b$, move a fraction $u$ from $`b_*`$ toward $b$. By convexity the objective there is at most $`\sum_i\max((1-u)h_i(b_*)+u h_i(b),0)^2`$. This upper bound touches the minimum at zero so its right derivative is nonnegative. Thus $\sum_i w_i h_i(b)\ge\sum_i w_i^2>0$. Normalize the weights to sum to one. Concavity in $x$ gives a single violating width squared at the weighted mean of the $x_i$. This proves the test including endpoints.

## 3 · What survives at high resolution?

Suppose at each energy throughout an interval there are settings with a uniform positive score, and $\eta,\delta,\kappa$ tending to zero relative to one fixed reference. Hold $s>0$ fixed first. Section 1 gives $X_0(s)\le c^2$ in the limit. Now refine the interval cover of [Window](Window.md). The reference coupling measure vanishes inside. The allowances may go to zero more slowly than the resolution. Dense approximations to each energy also suffice by continuity at fixed $s$.

A small **fixed** allowance has a different meaning. In [Carrier](Carrier.md) changing the protected energy by $h$ changes $v$ by a vector of norm $|\lambda h|$ with $K$ fixed. An arbitrarily narrow sweep can therefore be protected inside a coupled band for any positive fixed coupling allowance. The calibration scale matters.

[The replay](drift.py) builds 120 exact-boundary examples numerically, evaluates full port returns and checks a strict witness after lowering the coupling allowance by one percent. It includes a zero mode and a unit-score target. The proof above is analytic.
