# The price of hiding a source on a weighted network

**R371 · Companion to [the finite counterexample](../Draft-R365/Boundary.md) · Written proof and synthetic checks**

A current can move a signed local excess away from a source. Moving it costs energy, and that energy must itself be carried farther out. How much source can be hidden when half the cost of each edge is assigned to each endpoint?

For this rule a positive source can be hidden at finite cost exactly on a transient network. The answer at a specified budget is a nonlinear capacity. Ordinary electrical capacity gives its leading behaviour. The first correction that depends on more than that capacity can be read from a fourth power of the ordinary voltage drops.

This is a toy balance law. There is no claim that a physical coupling adopts this allocation of energy. The network and its rates are supplied. No measurements or priority claims are involved.

[Calculation](price.py) · [Output](price.txt)

Run `python price.py` with Python 3 and its standard library. The finite certificates use exact rational arithmetic. The ray calculations use 70-digit decimal arithmetic with a bound on the omitted tail.

## 1. The model and the answer

Use a connected, locally finite, infinite undirected graph rooted at $o$. Each edge $e$ has conductance $`0<c_e<\infty`$. Count each undirected edge once. Fix arbitrary reference orientations. Write $dh_e=h_u-h_v$ on $e=(u,v)$, allow either sign of current $J_e$, and take divergence positive for net outflow.

Define the total cost and its local shares by

$$
E(J)=\sum_e J_e^2/c_e,\qquad
q_v(J)=\frac12\sum_{e\ni v}J_e^2/c_e.
$$

The assigned local excess is $`q_v-\mathrm{div}\,J(v)`$. Cancellation of a source $m\ge0$ at the root, with zero signal at every other vertex, requires

```math
\mathrm{div}\,J(v)-q_v(J)=m\,\mathbf1_{\{v=o\}} .
\tag{1}
```

Let $m(B)$ be the largest such $m$ at cost $E(J)\le B<\infty$. Write $`m_*`$ for the supremum with any finite cost. Throughout, test functions $h$ have finite support, $0\le h\le1$, $h_o=1$. Define

$$
\mathcal E(h)=\sum_e c_e(dh_e)^2,\qquad
C=\inf_h\mathcal E(h),\qquad
D_\lambda=\inf_h\sum_{e=(u,v)}
\frac{c_e(dh_e)^2}{4(\lambda+(h_u+h_v)/2)},\qquad\lambda\ge0 .
\tag{2}
$$

At $\lambda=0$ a zero numerator and denominator contribute zero. $C$ is the ordinary conductance from $o$ to infinity.

**Theorem.** For every finite budget the maximum exists, and

```math
\boxed{\displaystyle
m(B)=\inf_{\lambda>0}\{D_\lambda+\lambda B\},\qquad
m_*=D_0,\qquad C/2\le m_*\le C.}
\tag{3}
```

Every $`0\le m<m_*`$ is attainable at finite cost. The endpoint may or may not be attainable. Both universal comparison constants are sharp. Positive hiding at finite cost is equivalent to $C>0$, or transience of the conductance random walk.

## 2. Where the excess goes

For a finite set $A$ containing the root, (1) gives the outward flux

$$
\sum_{e\in\partial A}J_{e,\mathrm{out}}
=m+\sum_{v\in A}q_v(J).
$$

Along an exhaustion the right side increases to $m+E(J)$. It would be incorrect to cancel all divergences in the infinite sum. On a finite graph with (1) imposed everywhere there is no outlet and summation forces $m=E=0$.

Writing $c(\partial A)=\sum_{e\in\partial A}c_e$, Cauchy–Schwarz gives $\sum_{e\in\partial A}J_e^2/c_e\ge(m+\sum_{v\in A}q_v)^2/c(\partial A)$. For edge-disjoint cuts around the root this implies

$$
m^2\sum_i c(\partial A_i)^{-1}\le B .
$$

The variational result also treats graphs for which a chosen family of cuts is inconclusive.

For a finite interior $\Omega$ containing $o$, impose (1) only there, keep all edges touching it and set the exterior test voltage to zero. Charge the **entire** cost of each boundary edge, including the exterior half. The exterior receives the escaping signal. Section 3 produces currents pointing outward on these edges. The budget maxima for nested connected interiors decrease to $m(B)$ along any exhaustion. Indeed restriction to a smaller interior preserves its equations and cannot increase cost. Conversely, bounded-cost solutions have a coordinatewise convergent subsequence by diagonal selection. Local finiteness passes each equation to the limit, and the sum of nonnegative edge costs is lower semicontinuous. This also proves existence directly for fixed $B$, since the root current is bounded by $\sqrt{B\sum_{e\ni o}c_e}$.

## 3. Exact duality with a cost penalty

Fix $\lambda>0$. For a current satisfying (1), summing against $h$ and subtracting $\lambda E$ gives

```math
m-\lambda E
=\sum_{e=(u,v)}
\left[J_e\,dh_e-
  \left(\lambda+\frac{h_u+h_v}{2}\right)\frac{J_e^2}{c_e}\right]
\le D_\lambda .
```

The inequality follows by completing each square and then taking the infimum over $h$. It holds also under the relaxed constraints $`\mathrm{div}\,J-q\ge m\mathbf1_o`$, since the tests are nonnegative.

For the reverse bound minimize (2) over tests vanishing outside a finite connected $\Omega$. Call the minimum $D_{\lambda,\Omega}$. Compactness gives a minimizer. One can minimize over all nonnegative values with the root fixed at one, since clipping at one decreases the sum. On a nonconstant edge, lowering the larger endpoint toward the smaller strictly decreases the term. At a zero vertex adjacent to a positive vertex the derivative in the increasing direction is strictly negative. Hence all interior vertices have positive voltage by connectedness.

Put

```math
J_e=\frac{c_e\,dh_e}{2(\lambda+(h_u+h_v)/2)} .
\tag{4}
```

The derivative in the tail voltage is $J_e-J_e^2/(2c_e)$ and in the head voltage it is $-J_e-J_e^2/(2c_e)$. Vanishing derivatives away from the root give exactly (1) inside, with $m$ defined by the root residual. Equality in the completed squares yields

$$
m=D_{\lambda,\Omega}+\lambda E,\qquad
\lambda E\le D_{\lambda,\Omega}\le \frac{\sum_{e\ni o}c_e}{4\lambda}.
$$

The first bound follows from (4), the second from the test supported at the root. In particular the mass is nonnegative.

Along an exhaustion $D_{\lambda,\Omega}\downarrow D_\lambda$. Extend the finite currents by zero off the retained edges. The preceding uniform cost bound gives a coordinatewise convergent subsequence, with (1) at every fixed vertex in the limit. The root residual converges, and lower semicontinuity gives $m-\lambda E\ge D_\lambda$. Consequently

```math
D_\lambda=\max_{(1),\,E<\infty}(m-\lambda E).
\tag{5}
```

The relaxed constraints have the same optimum, and the limiting current satisfies every exact equation.

## 4. From a penalty to a hard budget

Let $(m_\lambda,J_\lambda)$ attain (5) and write $E_\lambda=E(J_\lambda)$. The relaxed feasible set is convex. Interpolate the optimizer with any other relaxed feasible $(m,J)$, apply the upper bound to this interpolation and expand the squared norm. Dividing by the weight of the new point and letting that weight decrease to zero gives

$$
\lambda E(J-J_\lambda)
\le D_\lambda-(m-\lambda E(J)).
\tag{6}
$$

Thus the optimizer is unique. $D_\lambda$ is finite and convex for $\lambda>0$ by (5). Equation (6) at a neighbouring optimizer, continuity of this convex function and local boundedness of $E_\lambda$ give continuity of $J_\lambda$ in energy norm. The last boundedness follows from $\lambda E_\lambda\le D_\lambda$ by the construction in Section 3. The inequalities from testing two optimizers against each other's penalties now give $D_\lambda'=-E_\lambda$. As $\lambda$ decreases, both $E_\lambda$ and $m_\lambda$ increase weakly and continuously.

By (2),

$$
\frac{C}{4(1+\lambda)}\le D_\lambda\le\frac{C}{4\lambda}.
\tag{7}
$$

Thus $E_\lambda,m_\lambda\to0$ as $\lambda\to\infty$. As $\lambda\downarrow0$, (5) gives $`D_\lambda\to m_*`$ by testing each fixed finite-cost realization, and $`D_\lambda\le m_\lambda\le m_*`$. The bound $D_\lambda\le D_0\le C$ is verified below. All masses strictly below the supremum are now reached.

Put $`B_*=\lim_{\lambda\downarrow0}E_\lambda`$. For $`0<B<B_*`$ choose a penalty with $E_\lambda=B$. This proves equality in the budget formula by (5). If $`B_*<\infty`$, the same compactness argument as before attains $`m_*`$ at cost at most $`B_*`$. Conversely any realization of $`m_*`$ at cost $B'$ gives $`m_\lambda-\lambda E_\lambda\ge m_*-\lambda B'`$, so $`B'\ge B_*`$. Thus the endpoint exists exactly when $`B_*`$ is finite and then costs precisely $`B_*`$. Taking $\lambda\downarrow0$ in the budget formula deals with $`B\ge B_*`$. For $B=0$ use $\lambda\to\infty$.

A useful coarse consequence of (7) is

$$
\sqrt{CB}-B\le m(B)\le\sqrt{CB}.
$$

## 5. Removing the penalty without exchanging the limits

For $a,b\ge0$ let $R(a,b)=(a+b)^2/[2(a^2+b^2)]$ when the denominator is positive and put $R(0,0)=1$. The ratio lies between $1/2$ and $1$ and increases weakly when the same nonnegative amount is added to both arguments. This follows from $R=1-(a-b)^2/[2(a^2+b^2)]$ away from the origin.

Set $t=(\sqrt{1+\lambda}-\sqrt\lambda)^2$. The substitution

```math
h_v=(\sqrt\lambda+\sqrt t\,u_v)^2-\lambda
```

is a bijection of the test class onto itself. The edge term in (2) becomes

```math
t\,c_e(du_e)^2
R(\sqrt\lambda+\sqrt t\,u_i,\sqrt\lambda+\sqrt t\,u_j).
```

At zero penalty this proves $C/2\le D_0\le C$. At positive penalty the common shift gives $tD_0\le D_\lambda\le D_0$, where the upper bound uses (2) directly. As $\lambda\downarrow0$ we get $`m_*=D_0`$ without interchanging a limit and an infimum.

For clarity, in a finite interior the minimizer for ordinary capacity is the voltage one at the root and zero outside, harmonic at other interior sites. It is the probability of hitting the root before exit. Summing by parts at the root shows its energy equals $\sum_{e\ni o}c_e$ times the probability of exiting before the first return when starting at the root and choosing neighbours proportionally to conductance. Exhaustion therefore gives $C$ as the same root factor times the probability of never returning. The walk almost surely leaves every fixed finite set eventually. This proves the transience criterion, including the zero-capacity case.

## 6. The first two corrections to the electrical answer

Assume $C>0$. Let $v$ be the equilibrium voltage, the energy limit of the ordinary finite-interior minimizers. To justify the limit, the difference of two nested minimizers vanishes at the root and is an allowed variation for the larger problem. Orthogonality gives the energy of the difference as the decrease in capacity. The gradients are Cauchy, and fixed paths from the root give pointwise convergence. Thus $0\le v\le1$, $v_o=1$ and $\mathcal E(v)=C$. The same orthogonality gives $\mathcal E(u)=C+\mathcal E(u-v)$ for every test $u$.

Define two absolutely convergent sums

$$
C_4=\sum_{e=(i,j)}c_e(dv_e)^4,\qquad
C_{41}=\sum_{e=(i,j)}c_e(dv_e)^4(v_i+v_j-1).
$$

Then $|C_{41}|\le C_4\le C$. As $B/C\to0$,

```math
\boxed{\displaystyle
m(B)=\frac{\sqrt{B^2+4BC}-B}{2}
-\frac{C_4}{8C^{3/2}}B^{3/2}
+\frac{C_{41}}{8C^2}B^2
+O\!\left(\frac{B^{5/2}}{C^{3/2}}\right).}
\tag{8}
```

The remainder has a graph-independent constant in this scaling. The first correction distinguishes networks having the same ordinary capacity but different distributions of voltage drop.

**Expansion of the variational problem.** The substitution in Section 5 gives $\lambda=(1-t)^2/(4t)$ and

$$
D_\lambda=t\inf_u\left[\mathcal E(u)-t^2 Q_t(u)\right],
\qquad
Q_t(u)=\sum_{e=(i,j)}
\frac{c_e(du_e)^4}{[(1+t(2u_i-1))^2+(1+t(2u_j-1))^2]/2}.
$$

The denominators are between $(1-t)^2$ and $(1+t)^2$. For $`0<t\le1/4`$ write $f=u-v$ and $p^2=\mathcal E(f)$. A uniform estimate is

```math
|Q_t(u)-Q_t(v)|\le K(\sqrt C\,p+p^2)
\tag{9}
```

for an absolute constant $K$. For the fourth powers alone use $|a^4-b^4|\le2(|a|+|b|)|a-b|$ for drops of magnitude at most one and Cauchy–Schwarz. To control the change in reciprocal denominators, their derivatives in both endpoint voltages are uniformly bounded. It remains to bound $\sum c_e|dv_e|^4(|f_i|+|f_j|)$.

Put $A=\sum c_e(dv_e)^2(f_i^2+f_j^2)/2$. Orthogonality against $vf^2$ gives

```math
0=\sum c_e\,dv_e\,d(vf^2)_e
=A+\sum c_e\,dv_e\,\frac{v_i+v_j}{2}(f_i+f_j)df_e .
```

One may first use the finite-interior minimizer in place of $v$ on an interior containing the test support, with $f$ replaced accordingly. Bounded pointwise convergence and energy convergence pass the identity and estimate to the limit. Cauchy–Schwarz gives $`A\le2\sqrt A\,p`$, so $A\le4p^2$. A second application gives $`\sum c_e|dv_e|^4(|f_i|+|f_j|)\le4\sqrt C\,p`$, proving (9).

The upper estimate uses the finite approximants to $v$ in the infimum. For the lower estimate complete the square in $p$ using (9), which costs at most a constant times $C t^4$ inside the infimum for sufficiently small $t$. Thus

$$
D_\lambda=Ct-t^3 Q_t(v)+O(Ct^5)
=Ct-C_4t^3+2C_{41}t^4+O(Ct^5).
$$

The last step expands the reciprocal denominators uniformly on $[0,1]^2$.

**Optimizing the penalty.** Write $b=B/C$ and
$G(t)=Ct+B(1-t)^2/(4t)$. Its minimizer is $t_0=\sqrt{b/(4+b)}$ and

$$
G(t_0)=\frac{\sqrt{B^2+4BC}-B}{2},
\qquad G(t)-G(t_0)=(C+B/4)\frac{(t-t_0)^2}{t}.
$$

The budget infimum can be restricted to $t\le2\sqrt b$, since $D_\lambda\ge Ct/2$ and the value at $t_0$ is at most $\sqrt{CB}$. On this interval changing $t$ from $t_0$ changes the two correction terms by at most a constant times $Cb|t-t_0|$. The displayed quadratic gap absorbs this variation at cost $O(Cb^{5/2})$ by completing another square. Evaluating the corrections at $t_0$ proves (8).

## 7. A ray where the endpoint changes character

Use vertices $0,1,\ldots$ and edge conductances $c_n=c_0 q^n$ with $q>1$. The ordinary voltage is $v_n=q^{-n}$ and $C=c_0(q-1)/q$. Orient the ray outward and put $y_n=J_n/c_n$. Positive mass forces every current positive by (1). Write $\phi(y)=y-y^2/2$ and $\psi(y)=y+y^2/2$. Then

$$
m=c_0\phi(y_0),\qquad q\phi(y_{n+1})=\psi(y_n).
$$

The positive fixed point is $`y_*=2(q-1)/(q+1)`$. On $[0,1]$, $\phi$ increases to its peak. For $`1<q\le3`$ the fixed point is at or below this peak's argument. Starting at $`y_0\ge y_*`$ forces every subsequent $`y_n\ge y_*`$ whenever the recursion exists, giving infinite cost. For any $`0<y_0\le1`$ strictly below $`y_*`$, taking the smaller root produces a decreasing sequence tending to zero. Its successive ratio tends to $1/q$, hence $c_ny_n^2$ is summable. If $q>3$ this argument includes $y_0=1$. Therefore

```math
m_*=
\begin{cases}
2c_0(q-1)/(q+1)^2 & 1<q\le3\quad\text{unattained},\\
c_0/2 & q>3\quad\text{attained}.
\end{cases}
```

The smaller root also minimizes cost at any given feasible positive mass. It gives the smallest possible $y_0$ and, since $\psi$ is increasing, the smallest possible $y_n$ at every later step by induction. Any strictly larger mass requires strictly larger initial current and no smaller current elsewhere. Thus for the cost $B$ of this branch we have $m(B)=c_0\phi(y_0)$, allowing a direct check of (8) without optimizing the dual.

The ratio $`m_*/C`$ tends to one as $q\downarrow1$ and to one half as $q\to\infty$. For $c_0=1,q=2$ the voltage sums give $C=1/2$, $C_4=1/14$, $C_{41}=1/35$. The corrections to the first term of (8) are $-B^{3/2}/(28\sqrt2)$ and $+B^2/70$. This gives an explicit case where omitting the second correction leaves a genuine order-$`B^2`$ error.

The script checks the ray using the bound $y_{n+1}/y_n\le (1+y_n/2)/[q(1-y_n/2)]$. Once $q$ times the square of this bound falls below one, it bounds all subsequent cost ratios and supplies a geometric tail estimate. The script also constructs three finite networks by choosing rational voltages and penalties first, distributing the required residuals along a branching graph, and solving (4) for conductances. For each network it verifies every interior equation, all sixteen cuts and the exact dual equality. The conductances differ between these three examples.

## 8. Context and limits

For background on electrical networks and escape, see [Lyons and Peres, Probability on Trees and Networks](https://rdlyons.pages.iu.edu/prbtree/book.pdf). For comparison with earlier nonlinear network work see [László A. Végh, Concave Generalized Flows with Applications to Market Equilibria](https://arxiv.org/abs/1109.3893). The proof here uses the specific half-edge assignment in (1). Its numerical thresholds are not asserted for a different local energy rule.

The result concerns the price of a current on a supplied network. Its geometry and its optical coupling remain physical inputs.
