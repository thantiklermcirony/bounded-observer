# What does a fixed bias actually cost?

**R524 · Independent check and extension · 31 December 2026**  
[Reproduction](biascheck.py) · [Output](biascheck.txt)

Two physically different models give the same high-reliability scaling. They have different optimal settings. A speed dial tied to a site can quietly alter the thermodynamic force, even on a path whose programmed directions are symmetric.

## 1. A one-dimensional solution with backtracking

At positions $i=0,\ldots,B-1$ take forward, backward and destructive rates $\nu u^a$, $r_i\nu u^a$ and $C\nu u^{a+1}$, where $r_0=0$, $r_i\ge0$, $0\le u\le1$ and $a,C,\nu>0$. Stop at $B$ or the first destructive event. Use arbitrary predictable settings and require almost sure termination. Write $x=Cu$ and $\theta=C^a/\nu$.

The flux proposal works. There is a shorter optimality certificate that handles even the cap $u\le1$. For a real seed $y_0$, put $y_{-1}=y_0$ and propagate

```math
x_i=\begin{cases}
 C & y_i\le a C^{-a-1},\\
 (a/y_i)^{1/(a+1)} & \text{otherwise},
\end{cases}
\qquad
y_{i+1}=y_i+r_i(y_i-y_{i-1})+x_i^{-a}+x_i y_i.
```

This minimizes $x^{-a}+xy_i$ over $`0<x\le C`$. Assign terminal values $y_B$ at success and zero at failure. Under any policy the conditional rate of increase of $y$ is at most $1/\theta$, with equality at the indicated stationary setting. Indeed the rate times $\theta$ is $x^a[x_i^{-a}+x_i y_i-xy_i]\le1$, also valid at zero. Integrating to the earlier of termination and a finite time, then using boundedness of $y$ on finitely many sites, gives

$$
\mathbb E[\tau]\ \ge\ \theta\left(y_B\Pr[\text{success}]-y_0\right).
$$

The stationary policy has finite mean duration by positive move and failure rates. Its success probability is $1/z_B$, with $z_{-1}=z_0=1$ and

$$
 z_{i+1}=z_i+r_i(z_i-z_{i-1})+x_i z_i.
$$

The normalized $z_i/z_B$ obey the first-event equations, unique by the maximum principle with positive killing. Also $z_i=dy_i/dy_0$ by differentiating the minimized expression, whose derivative is $x_i$ even at the join. Hence all $y_i$ increase in the seed. All $x_i$ decrease weakly. The increment form of the $z$ recurrence gives strict increase of $1/z_B$ whenever any $x_i$ decreases. As the seed varies from very negative to very positive, success runs continuously from $p_C$, the all-fast probability, to 1 in the limit.

For any required $`p_C<p<1`$, bisect the seed for $z_B=1/p$. Here $y_B>0$, since a first unsaturated site has positive $y$ and the positive increments continue from it. More explicitly, while $y_i\le-C^{-a-1}$ the drift term is nonpositive, so a seed there never reaches an unsaturated site. For a higher seed all increments are positive. Thus the exact minimum time per attempt is $\theta(py_B-y_0)$, with equality only at the minimizing setting on the occupied histories up to null times. For $p\le p_C$ use the seed with $y_B=0$, which has all sites saturated. This derivation needs no arrival-time measurement by the controller. It assumes the specified competing events and stopping rule.

## 2. A hidden contribution to the force

For stationary site settings the actual interior edge log ratio is

$$
\log\frac{k_{i,i+1}}{k_{i+1,i}}=-\log r_{i+1}+a\log(u_i/u_{i+1}).
$$

At the unconstrained high-reliability optimum $u_i$ decreases along the path. Even with $r_i=1$ this gives a positive end-to-end log ratio $a\log(u_0/u_{B-1})$. The position chain with failure turned off and reflecting ends is nevertheless reversible, with weights proportional to $u_i^{-a}\prod_{k=1}^i r_k^{-1}$ when $r_k>0$. A static potential gradient does not imply stationary entropy production. Preparation, latching and reset need their own accounting. A rate ratio alone cannot identify work unless the bath and microscopic conventions are specified. Neither stopped endpoint supplies a reverse rate.

## 3. Keeping the physical ratios fixed

Choose constant settings **per edge**. From $i$ to $i+1$ use $\nu u_i^a$, and from $i+1$ back to $i$ use $e^{-A_i}\nu u_i^a$ for $`i<B-1`$. At $i$ retain destructive rate $C\nu u_i^{a+1}$. The last forward step stops the attempt. This variant preserves prescribed interior log ratios $A_i$ independently of the settings. It is a stationary design problem. An adaptive controller that opens only forward edges would be a different resource.

Let $P$ be actual success and $t_i$ unconditional mean occupation. Set $h_i=\nu t_i/P$, $h_B=0$, $f_{B-1}=1$. Sweep from $B-1$ down to zero, omitting the reverse term at the final edge.

$$
 h_i=f_i u_i^{-a}+e^{-A_i}h_{i+1},\qquad
 f_{i-1}=f_i+C u_i^{a+1}h_i .
$$

Here $f_i$ is net forward flux across edge $i$ divided by $P$. The second equation accounts for destructive losses. Starting mass one gives $P=1/f_{-1}$ and mean time $P\sum h_i/\nu$. For $p\ge1/(1+C)$, $p<1$, the exact design problem is

$$
\text{minimize }\ \sum h_i\qquad
\text{subject to }\ f_{-1}\le1/p,\quad -\log u_i\ge0 .
$$

One can jointly choose $A_i\ge0$ with $\sum A_i\le A$ as well. The recursions use sums and products of exponentials of affine functions in these variables, so the objective and inequality are convex. The objective contains the terms $u_i^{-a}$ and $e^{-A_i}u_{i+1}^{-a}$, giving a positive definite Hessian in all free variables. Bounded objective bounds $-\log u_i$, and small common $u$ is feasible. The minimum exists and is unique.

To verify exactness, if the probability constraint is slack, then $1/p>f_{-1}\ge1+Cu_0$ gives $u_0<1$. Increasing only $u_0$ strictly decreases $\sum h_i$ and increases $f_{-1}$ continuously. Thus the optimum uses exactly $P=p$. For any other feasible design the mean time is at least $p$ times this minimal objective divided by $\nu$. If $B>1$, any remaining budget for $A_i$ could decrease the objective while preserving feasibility. This proves saturation of the bias budget too. This optimization does not identify the energy required to implement the independent edge barriers.

## 4. Scaling survives the change

Put $`D=\sum_{0\le i\le k<B}\exp(-\sum_{j=i}^{k-1}A_j)`$ and $d=a+1$. For $A_i\ge0$ and fixed $a$, the optimal time in Section 3 is of order $C^a D^d/[\nu(1-p)^a]$ uniformly at high reliability. Here is one proof.

**Upper bound.** Take all settings equal to $u=(1-p)/(CD)\le1$. Without killing, the same flux recursion gives mean passage $D/(\nu u^a)$. Killing can only shorten this. Failure probability is therefore $C\nu u^{a+1}\sum t_i\le CuD=1-p$.

**Lower bound.** Set $\beta=d/a$. The actual loss $\ell_i=C\nu u_i^d t_i$ obeys

$$
\ell_i\ \ge\ C p^\beta \nu^{-1/a}
 \frac{t_i}{(t_i-e^{-A_i}t_{i+1})^\beta}
\ \ge\ C p^\beta \nu^{-1/a} d^{-\beta}
 (z_i-e^{-A_i/d}z_{i+1})^{-\beta},\qquad z_i=t_i^{1/d}.
$$

The first inequality uses the positive forward flux of at least $p$. The second uses the tangent inequality for $z^d$ at $z_i$. For the final edge put $t_B=0$.

Group consecutive sites into slabs where $`P_i=\sum_{j<i}A_j`$ has the same integer part. In a slab of length $L$, total time $T$ and loss $\ell$, let $w_i=e^{-(P_i-\lfloor P_i\rfloor)/d}z_i$. Within the slab the difference in the bound is at most $e^{1/d}(w_i-w_{i+1})$ and $w_i$ decreases. At its last site use zero for the following $w$. On the final $\lceil L/2\rceil$ sites the starting $w$ is at most $(2T/L)^{1/d}$. Jensen on their positive consecutive differences gives

$$
\ell\ge C p^\beta \nu^{-1/a}d^{-\beta}e^{-\beta/d}
 (L/2)^{1+\beta}(L/(2T))^{\beta/d}.
$$

Equivalently $T\ge c_a C^a p^d L^{2d}/(\nu\ell^a)$ for a positive constant depending only on $a$. Summing by Hölder replaces $L^{2d}/\ell^a$ by $(\sum L^2)^d/(1-p)^a$. Finally $D\le[1+1/(1-e^{-1})]\sum L^2$ since slabs $k\ge1$ bins apart contribute at most $e^{1-k}$ per pair, and $\sum_j L_j L_{j+k}\le\sum_j L_j^2$ with empty bins included. This proves the lower estimate.

A bounded total drop therefore retains diffusive passage costs, since $e^{-\sum A_i}B(B+1)/2\le D\le B(B+1)/2$. A constant positive drop on each edge gives $D$ of order $B$. The exponent change is robust in these two stationary models. It is not a theorem about all possible physical controllers.

## Direct antecedents

Reversible computation and reverse excursions are longstanding ideas. [Bennett (1973)](https://www.cs.princeton.edu/courses/archive/fall06/cos576/papers/bennett73.html) treats logical reversibility. [Strasberg et al.](https://arxiv.org/abs/1506.00894) develop a thermodynamic master-equation model, and [Utsumi, Golubev and Peper](https://arxiv.org/abs/2304.11760) explicitly account for reset in a first-passage protocol. [Optimizing Brownian escape rates by potential shaping](https://arxiv.org/abs/1912.08071) treats optimal profiles in diffusion, including plateaus and a descending middle section under a bounded potential. The distinction between force and kinetic activity is central to [Maes and Netočný](https://arxiv.org/abs/0705.2344). [Continuous-time Markov decision processes with finite-horizon expected total cost criteria](https://arxiv.org/abs/1408.5497) develops occupation-measure techniques for a related class of control problems. The calculations here concern a specified first-passage model with a coupled failure rate. No priority claim is made.
