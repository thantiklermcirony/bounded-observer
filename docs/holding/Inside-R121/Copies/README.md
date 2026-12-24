[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R121/Copies/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# How many internal records can one physical bit leave?

**Daniel John Murray · Bounded Observer R121 · Research draft**

[Calculations](../../../../papers/records-2026-12-25/Inside-R121/Copies/check.py) · [Transcript](../../../../papers/records-2026-12-25/Inside-R121/Copies/check.txt) · [Selected algebra in Lean](../../../../papers/records-2026-12-25/Inside-R121/Copies/Copies.lean) · [Dependencies](../../../../papers/records-2026-12-25/Inside-R121/Copies/Copies-log.txt)

One field carries a binary parity. The others start out blank. How many disjoint groups of fields can later tell which parity was present? Even when every field gravitates, a positive kinetic metric can make **all the copies exactly at once**. Without a load this happens at a particular volume and can subsequently undo itself. With a winding load the angle available to each copy is finite. The same effect that preserves a record can stop it forming in the first place.

The central results here are a resource inequality, a metric attaining equality, a persistent version with a joint error bound, and a finite example. In the example five disjoint groups can each read both the parity and which of two gravitational couplings was used. The bound on **any** wrong answer is below 0.711% at each sufficiently late inspection. All numbers are predictions within specified models using synthetic parameters.

The groups are different matter degrees of freedom in one homogeneous cell. No propagation between spatially separated observers has been established. The construction supplies a new parity carrier. A limitation on connecting it to the original R120 carrier comes first.

## 1. Which bit can spread?

Suppose the interaction preserves every Fourier charge of the original R120 meter. Write its evolution as $\sum_q |q\rangle\langle q|\otimes U_q$. For a source $\rho$ and independently prepared apparatus $\sigma$, the latter ends up in

```math
 \sum_q \langle q|\rho|q\rangle\, U_q\sigma U_q^\dagger .
```

The two angular flags proportional to $\cos\alpha_1\cos\alpha_2$ and $\sin\alpha_1\sin\alpha_2$ have identical charge populations. **A fresh apparatus of this form cannot distinguish them at all.** The statement also holds if $\sigma$ includes additional fields independent of the flag. A pre-existing correlated record or an interaction mixing the charges changes the question. Local angular readings of the original flags remain possible.

Use instead a conserved sign with a geometrical parity interpretation. It can be either a pre-existing record or a superposition of both signs. We will also let the blanks learn something about the expansion itself. The source sign never changes. A superposition produces correlations between copies, with all amplitudes retained globally.

Redundant spin records have a substantial literature, including [Blume-Kohout and Zurek](https://arxiv.org/abs/quant-ph/0408147) and [Zwolak, Riedel and Zurek](https://arxiv.org/abs/1603.01916). Here the question is how to implement them inside a constrained kinetic system and bound their cost. No priority claim is needed.

## 2. One covariant kinetic action

Take Einstein gravity with zero cosmological constant, signature $(-,+,+,+)$, and $\hbar=1$. Let $G$ contain $m+1$ pairs $(g_i,\tilde g_i)$ of $SU(2)$ scalar fields. In the invariant frame with basis $i\sigma_a/2$ write $L_\mu=G^{-1}\partial_\mu G$ in real components. Use a constant positive definite inverse kinetic metric $K$ in this frame. Add three scalar fields $R^i$ of period one when the load is present.

$$
 S=\int\sqrt{-g}\left[
 \frac{\mathcal R}{2\kappa}
 -\frac12g^{\mu\nu}\left(L_\mu^T K^{-1}L_\nu+
 \epsilon\sum_i\partial_\mu R^i\partial_\nu R^i\right)\right]d^4z .
$$

There is no time-dependent switch. The principal classical scalar wave operator has the common metric cone. Its invertible field-space coefficient also permits cross terms in the angular energy. Use the spatially flat unit coordinate three-torus and $V=a_{\rm FRW}^3$. Keep homogeneous angular modes. For $\epsilon>0$ set $R^i=z^i$ modulo one and keep zero temporal momentum. This winding solves the field equations and supplies isotropic density $3\epsilon/(2a_{\rm FRW}^2)$, pressure $-\epsilon/(2a_{\rm FRW}^2)$ and local marker

```math
 J=\sqrt{\det[g^{\mu\nu}\partial_\mu R^i\partial_\nu R^j]_{ij}}=1/V .
```

Use $`u=\log(V/V_*)`$, $C=\sqrt{2/(3\kappa)}$, $x=Cu$, $\beta=2/(3C)=\sqrt{2\kappa/3}$, $`D=\sqrt{3\epsilon}\,V_*^{2/3}`$. Multiplying the lapse constraint by $2V$ yields

$$
 -p_x^2+H_0+D^2e^{2\beta x}=0,\qquad H_0=P^T K P .
$$

Use the expanding reduced Hamiltonian $\sqrt{H_0+D^2e^{2\beta x}}$ with initial data at $x=0$. The matter ordering is the negative Laplace–Beltrami operator. These choices, the homogeneous truncation and the state preparation are inputs. See also [Husain and Qureshi on volume time](https://arxiv.org/abs/1508.07664). The case $D=0$ omits the winding fields altogether and uses homogeneous volume as a relational label.

### Angular sector and intrinsic parity

On one pair of groups use normalized Haar measure and the functions

```math
 f_s(g,\tilde g)=\sqrt{2}\,v^\dagger\tilde g^{-1}g |s\rangle,\qquad
 v=|+\rangle,\qquad Z|s\rangle=s|s\rangle,\quad s=\pm1 .
```

Here $X,Y,Z$ are Pauli matrices. Haar averaging the rotated rank-one projector gives $I/2$, so these columns are orthonormal. Common left rotations cancel. Conjugating $\tilde g^{-1}g$ by $iZ$ is an involution, under which $f_s$ has parity $s$. This observable refers to an axis of the apparatus. It needs no absolute group origin.

Right multiplication of $g$ by $e^{it\sigma_a/2}$ followed by $`-i\,d/dt`$ acts on the column as $\sigma_a/2$. The reference group acts on the row. Only diagonal squares of its generators will occur, each equal to $I/4$ in this representation. The invariant vector fields have zero Haar divergence, so the quadratic operator in these generators is precisely the chosen ordering. Compare [Lauret on invariant metrics of the three-sphere](https://arxiv.org/abs/1801.04259). These are internal two-state representations of scalar rotors. No elementary fermion has been assumed or deduced.

Index zero carries the source. Initialize the $m$ remaining pairs in the product of $+X$ states, uniform over target signs $t_j=\pm1$. Take cross terms only among active $Z$ generators. A basis vector $(s,t)$ has squared angular frequency $h_s(t)^2$. The kinetic energy averaged in this preparation is $B/(2V)$ where $B=\mathbb E_t h_s^2$ is the same for both signs. The winding adds $3\epsilon V^{1/3}/2$ to the energy of the cell. That last term grows without bound at infinite volume even as its density falls. Bounds on $B$ are angular budgets, not bounds on all future integrated matter energy.

### Accumulated relative phase

Remove the common phase of the winding alone. Then each amplitude acquires $e^{-iF_x(h)}$ with

$$
 F_x(h)=\int_0^x\left(\sqrt{h^2+D^2e^{2\beta r}}-De^{\beta r}\right)dr
 =Q(h,D)-Q(h,De^{\beta x}),
$$

```math
 Q(h,D)=\frac{h\,\mathrm{asinh}(h/D)-\sqrt{h^2+D^2}+D}{\beta},
 \qquad
 \tau_x(h)=\partial_h F_x(h)=
 \frac{\mathrm{asinh}(h/D)-\mathrm{asinh}(he^{-\beta x}/D)}{\beta}.
```

Differentiation verifies these formulas for $D>0$. At $D=0$ use $F_x(h)=xh$ and $\tau_x=x$ for nonnegative $h$. A positive load gives a finite limiting relative phase $Q$ as expansion continues.

## 3. A resource bound for any disjoint fragments

Consider a fixed diagonal quadratic charge law, written as a Gram form

```math
 h_s(t)=\left\|s v_0+\sum_{j=1}^m t_j v_j\right\|,\qquad
 B=\sum_{j=0}^m\|v_j\|^2,\qquad \ell_j=\|v_j\| .
```

An additional constant squared cost can be included as an orthogonal component of $v_0$. The vectors parametrize a positive quadratic form. They do not specify a background spatial geometry. The bound holds for any such representation on the sign sector.

Let $`d_A=\tfrac12\|\rho_A^+-\rho_A^-\|_1`$ distinguish the two conditional output states on a fragment $A$ of targets. For disjoint fragments and arbitrary measurements within each fragment,

$$
 \boxed{\displaystyle \sum_A \arcsin^2 d_A
 \le 4\tau_x(\sqrt B)^2 \sum_{j\in\cup A}\ell_j^2 .} \tag{1}
$$

**Proof.** Trace out the signs outside $A$. For each fixed exterior the two conditional vectors on $A$ have uniform amplitudes and differ by the diagonal phase $f=F_x(h_+)-F_x(h_-)$. Interpolate by $e^{i\lambda f}$, $0\le\lambda\le1$. Removing the mean phase gives a unit sphere path of speed $`\sqrt{\mathrm{Var}_A f}`$. Its length bounds the angle $\arccos$ of the absolute overlap. Pure-state trace distance is the sine of that angle. Convexity of trace distance and concavity of $\sin(\min(y,\pi/2))$ for $y\ge0$ give

```math
 \arcsin^2 d_A\le\mathbb E_{\bar A}\mathrm{Var}_A f
 \le \frac14\sum_{j\in A}\mathbb E_t|f(t)-f(t^{(j)})|^2 .
```

The last inequality follows by expanding the interior variables in products of independent signs. Each nonconstant squared coefficient is counted once in the variance and once per participating coordinate on the right. Superscript $(j)$ flips sign $j$.

For either source sign, flipping $j$ moves $h$ by at most $2\ell_j$. Interpolate linearly between the two scalar values. Each interpolated $h'$ has root mean square at most $\sqrt B$ by the triangle inequality. At time $r$ the squared phase derivative $h'^2/(h'^2+D^2e^{2\beta r})$ is concave in $h'^2$. Jensen's inequality and the triangle inequality for the integral in root mean square therefore bound the phase change by $2\ell_j\tau_x(\sqrt B)$ in that norm. Add the two source contributions, square and sum. This proves (1).

With equiprobable inputs a binary test with error at most $e<1/2$ requires $d_A\ge1-2e$, by the definition of trace distance. Thus $k$ such disjoint fragments require

$$
 k\arcsin^2(1-2e)\le
 4 B_{\rm mem}\min\left(x^2,\frac{\mathrm{asinh}^2(\sqrt B/D)}{\beta^2}\right),
 \qquad B_{\rm mem}=\sum_{j=1}^m\ell_j^2 . \tag{2}
$$

This is a constraint on this family with uniform product blanks. It permits collective measurements per fragment. At fixed budgets a positive fixed winding caps the number of reliable readers even given unlimited expansion. Keeping up with growing $k$ requires a load at most exponentially small in $\sqrt k$ or a change in resources or dynamics.

## 4. Equality without a singular metric

Pick $`0<b<1`$ and $\Omega>0$. We want

$$
 h_s(t)=\Omega(1+s b z),\qquad z=m^{-1}\sum_j t_j .
$$

A rank-one matrix would give the desired squared law, but would have no inverse. The signs have fixed squares, which lets us redistribute the diagonal cost. Put

$$
 a=(1-b^2)/2,\quad k=1-a,\quad w=a^2/(2k),\quad
 c=(1,b/m,\ldots,b/m)^T .
$$

On the $m+1$ active $Z$ axes choose the following block of $K/(4\Omega^2)$,

$$
 cc^T+\mathrm{diag}(-(a+w),a/m,\ldots,a/m).
$$

Distribute $w$ equally on the remaining $5(m+1)$ diagonal entries with all other terms zero. To check positivity take an arbitrary real input $(r,y_1,\ldots,y_m)$, mean $\bar y$, and $v=\sum_j(y_j-\bar y)^2$. The active quadratic form $Q_0$ satisfies

$$
 k Q_0=(k\bar y+br)^2+kw r^2+k(a/m)v .
$$

All three terms can vanish together only at zero. Every remaining diagonal entry is positive. On the spin sector each axis has square $1/4$, so the diagonal corrections cancel exactly and the root is the desired positive $h_s$. Consequently $B=\Omega^2(1+b^2/m)$. We may use the rank-one representation of the **sector energies** in (1), giving $B_{\rm mem}=\Omega^2 b^2/m$. This effective coefficient measures the sign dependence. The actual spectator kinetic energies have already been included in $B$.

At $D=0$ and $`x_*=\pi m/(4\Omega b)`$ the conditional target ket, up to a common phase, is exactly

$$
 \bigotimes_{j=1}^m e^{-is\pi Z_j/4}|+X\rangle_j
 = |sY\rangle^{\otimes m}
$$

with the phase convention fixed by the first expression. Every target distinguishes the two signs perfectly. Both sides of (1) are $m\pi^2/4$. A coherent source is mapped to the superposition of the two correlated branches. Losing access to even one target kills the accessible cross term exactly at $`x_*`$. Waiting until $`2x_*`$ returns all conditional target rays to the same ray. Global unitary dynamics retains the information.

**Why the linear time here?** There is also a restricted converse. At $D=0$ suppose each single target perfectly distinguishes the signs and $x\ell_j<3\pi/4$ for every $j$ in a Gram representation. Orthogonal supports in a two-dimensional target force the two reduced states to be pure, so each conditional joint ket factors. Its one-spin rays lie on the equator by the uniform charge weights. Since $h_-(t)=h_+(-t)$, the two rays are related by $X$ and must point along opposite $Y$ axes. Each oriented edge increment of $xh_+$ is therefore a fixed $\pm\pi/2$ modulo $2\pi$ for that coordinate. Its magnitude is below $3\pi/2$, so the increment is fixed as a real number. Thus $xh_+$ is affine with all slope magnitudes $\pi/4$. Nonnegativity at the lowest corner forces $x\sqrt B\ge x\mathbb E h_+\ge m\pi/4$. The construction approaches this coefficient as $b$ approaches one and $m$ grows. Large wrapped phase increments lie outside this converse.

### A positive load making the copies last

Keep this metric, choose $`L=\beta x_*`$ and $D=\Omega/\sinh L$. Write $G_x(y)=F_x(\Omega y)$ on $1-b\le y\le1+b$. Its linear term around one rotates each spin by $s\theta_x$ with

```math
 \theta_x=\frac{2b\Omega}{m\beta}
 \left[L-\mathrm{asinh}(\sinh L\, e^{-\beta x})\right],\qquad
 \theta_\infty=\pi/2 .
```

Convexity of the integrand gives $0\le G_x''(y)\le G_\infty''(y)=\Omega^2/(\beta\sqrt{\Omega^2 y^2+D^2})$. Using $|e^{ir}-1|\le |r|$ and $\mathbb E z^4=(3m^2-2m)/m^4$, Taylor's inequality gives a **whole-state norm** bound against that product rotation,

```math
 E_m=\frac{\sqrt3\,\Omega b^2}{2\beta(1-b)m}.
```

It holds also for a superposed source by orthogonality. Relative to the desired perfect copies, add at most $`\sqrt m\,|\theta_x-\pi/2|/2`$ by taking the root mean square of the residual linear phase. For every $`x\ge x_*`$ the total is at most

$$
 E_m+\frac{b\Omega}{\beta\sqrt m}\mathrm{asinh}(1/2) . \tag{3}
$$

The chance of any wrong projective $Y$ reading is bounded by the square of (3), uniformly at each of those inspections. At the limiting plateau only $E_m$ remains. The example with $b=1/4$, $\Omega=\beta=1$ and $m=512$ has a limiting whole-state norm error about $0.000106$. The price is severe. $`x_*`$ grows linearly, the winding scale falls exponentially in $m$, and kinetic eigenvalues can shrink as the number of fields grows. No repeated nondestructive observations over an entire history are inferred.

## 5. Faster local records and the cost of interference

The square-root scaling of (2) can also be approached when the demand is accurate **individual** records. For $p,d>0$ choose a different strictly positive metric

$$
 K=4\Omega^2\left(cc^T+\frac{d}{6(m+1)}I\right),
 \qquad c=(1,p/\sqrt m,\ldots,p/\sqrt m,0,\ldots,0)^T ,
$$

with the active $Z$ axes first. Thus

$$
 H_0=\Omega^2\left[\left(Z_0+\frac p{\sqrt m}\sum_j Z_j\right)^2+d I\right],
 \quad B=\Omega^2(1+p^2+d),\quad
 \mathrm{cond}(K)=1+\frac{6(m+1)(1+p^2)}d .
$$

Set $h_0=\sqrt{1+d}$, $L=\mathrm{asinh}(\Omega h_0/D)$, $S_x=\Omega\tau_x(\Omega h_0)/h_0$, $\theta_x=2p S_x/\sqrt m$ and $G_x(y)=F_x(\Omega\sqrt{y^2+d})$. Then $G_x'(s)=sS_x$. Each instantaneous integrand is an even convex square root. Its second derivative is at most $\Omega^2/\sqrt{\Omega^2(y^2+d)+D^2e^{2\beta r}}$. Integrating gives

$$
 0\le G_x''(y)\le\frac{\Omega}{\beta}
 \frac{\mathrm{asinh}(\Omega\sqrt{y^2+d}/D)}{\sqrt{y^2+d}} .
$$

A global upper bound is $S_\infty h_0/\sqrt d$ since $\mathrm{asinh}(q)/q$ decreases for $q>0$. For one target conditional on the other charges of sum $M$, its equatorial angle is the difference of $G_x$ at $s+p(M\pm1)/\sqrt m$. Integrating the derivative over the interval, using Jensen's inequality and $\mathbb E(M+r)^2=m-2/3$ for independent uniform $r$ on $[-1,1]$, gives

$$
 \mathbb E(\text{angle}-s\theta_x)^2
 \le\theta_\infty^2(1+1/d)p^2(1-2/(3m)).
$$

Tune $L=\pi\beta h_0\sqrt m/(4p\Omega)$, giving $\theta_\infty=\pi/2$. The late error of one projective $Y$ test is at most $\pi^2(1+1/d)p^2/16$ since $\sin^2(q/2)\le q^2/4$. At $x=L/\beta$ the remaining ideal angular deficit is at most $2p\Omega\mathrm{asinh}(1/2)/(h_0\beta\sqrt m)$. For fixed $p,d,\Omega,\beta$, the angular budget is bounded uniformly and this exposure grows as $\sqrt m$. The load must be tuned correspondingly. Correlated errors may remain. A per-spin result alone gives no joint success guarantee.

For a joint calculation take $p=b/\sqrt m$ with $`0<b<1`$. Now $|y-s|\le b$ and the curvature bound on this band is at most $S_\infty/(1-b)$, by the same monotonicity. Taylor expansion as in section 4 yields a uniform state vector error

```math
 E\le\frac{\sqrt3\,b\theta_\infty}{4(1-b)}
```

from the ideal product of $s\theta_x$ rotations, up to a common phase. For a superposed source, the overlap of the two ideal conditional states on each target is $\cos\theta_x$. Keeping the source and $l$ targets, the trace distance to the ideal mixture with the cross term removed is therefore at most

$$
 E+\tfrac12|\cos\theta_x|^{m-l}.
$$

This follows by tracing the other targets and bounding the product of the source amplitudes by $1/2$. The global interference can still be recovered in principle.

## 6. Five groups read two answers from the same angles

Can ordinary angular observations suffice? For one relative rotation $U=\tilde g^{-1}g$ let $n\cdot\sigma=2U^\dagger vv^\dagger U-I$. Under Haar measure $n$ is uniform on the sphere. A spin state with Bloch vector $r$ gives density $1+n\cdot r$ relative to that measure, directly from the wave functions. Bin each observation by the two signs $i,j$ of $n_x,n_y$. The corresponding effects on the sector are

```math
 E_{ij}=\frac{I+(iX+jY)/2}{4},\qquad i,j\in\{+1,-1\}.
```

Indeed each quadrant has measure $1/4$, and each signed first moment is $\pm1/8$. A chosen sign is positive with probability $1/2+r_{x,y}/4$. This is a single joint, unsharp readout of two components using actual coordinates. It avoids assuming simultaneous sharp measurements of incompatible operators.

Use the metric in section 5. Adopt one common calibration in fixed units for both alternatives,

```math
 m=605,\quad d=1,\quad b=0.01,\quad p=b/\sqrt m,\quad
 \Omega=\frac{(5\pi/4)\,\beta(0.8)\sqrt2\,m}{2b},
 \qquad D=\frac{\Omega\sqrt2}{\sinh 1}.
```

Here $\beta(\kappa)=\sqrt{2\kappa/3}$. Allow both $\Omega$ and $D$ to be multiplied by the **same** factor $\lambda\in[0.99,1.01]$. Nominally $\Omega\approx122687.3$, $D\approx147639.4$ and $\mathrm{cond}(K)\approx3637$. This finite example spends a large amount on momentum scales to keep the required expansion modest in log volume. The two candidate $\kappa$ values are benchmark settings. No dimensionful constant can be inferred without the assumed calibration.

Consider any one inspection at $u\ge6$, equivalently $`J/J_*\le e^{-6}`$. The ideal angles obey

```math
 \theta_x=\lambda\,\frac{5\pi}{4}\sqrt{\frac{0.8}{\kappa}}\,
 [1-\mathrm{asinh}(\sinh(1)e^{-2u/3})].
```

At $\kappa=0.8$ the angle lies between $\pi+0.65$ and $3\pi/2-0.65$. At $\kappa=0.4$ it lies between $3\pi/2+0.65$ and $2\pi-0.65$. Both $|\sin\theta_x|$ and $|\cos\theta_x|$ exceed $0.60$ since $\sin(0.65)>0.60$. The sign of $\cos\theta_x$ identifies the coupling and the sign of $s\sin\theta_x$ identifies the source.

Divide the targets into five groups of 121 each. Count the signs in the two columns within each group.

| Angular majority | Decision |
|---|---|
| Positive $n_x$ | $\kappa=0.4$ |
| Negative $n_x$ | $\kappa=0.8$ |
| Negative $n_y$ | Source $s=+1$ |
| Positive $n_y$ | Source $s=-1$ |

In the ideal product state each marginal sign is correct with probability at least $0.65$. The probability of a wrong majority is at most

$$
 q=\sum_{i=0}^{60}{121\choose i}(13/20)^i(7/20)^{121-i}<0.000356 .
$$

Use a union bound over ten decisions, allowing dependence between the two columns. For the effect $P$ of any failure, $`\|\sqrt P\|\le1`$, so an error $E$ in the entire ket increases the square root of its probability by at most $E$. Here $E<0.0246$ for both couplings and the full scale interval. Therefore

$$
 \boxed{\displaystyle \Pr(\text{any of the ten decisions wrong})\le
 (\sqrt{10q}+E)^2<0.00711 .} \tag{4}
$$

The probability is conditional on either source sign. It also applies to comparison with a final sharp source parity measurement in a superposed input because the source sectors are orthogonal. All groups read one common source. Their agreement supplies no extra independent trials of the law that generated that source.

### A second ordering and boundary prescription

Quantizing the quadratic constraint first gives $y''+\omega^2y=0$ for each mode with $\omega^2=h^2+D^2e^{2\beta x}$. For comparison only, impose unit expanding incidence at zero and no contracting incidence from the inspection boundary. Count any return as failure. This is an extra two-boundary prescription.

Put $`t=\int_0^x\omega\,dr`$ and $`q_0=\sqrt\omega\,y`$. Then

```math
 (q_0)_{tt}+(1+W)q_0=0,\qquad
 W=\frac{3(\omega')^2}{4\omega^4}-\frac{\omega''}{2\omega^3}.
```

Both $\omega'/\omega\le\beta$ and $0\le\omega''/\omega\le\beta^2$ follow by writing the ratios as $\beta z$ and $\beta^2 z(2-z)$ where $z=D^2e^{2\beta x}/\omega^2$. Thus $\int |W|dt\le 5\beta/(4D)$ on every interval starting at zero. In the basis $`(q_0\pm i(q_0)_t)/2`$ the free transfer is a diagonal phase rotation and the perturbation has operator norm $|W|$. At either endpoint this basis differs from the instantaneous flux coordinates $`(\sqrt\omega\, y\pm i y'/\sqrt\omega)/2`$ by a shear, with norm of its departure from identity and of the inverse departure at most $\omega'/(2\omega^2)\le\beta/(2D)$.

Expanding the transfer in iterated integrals and including both shears bounds its departure from the diagonal phase by

$$
 \delta\le \exp(9\beta/(4D))-1 < 0.000012 .
$$

The bound is uniform over the prepared modes and the inspection interval in section 6. With first row $(\alpha,\gamma)$ the second row is $(\bar\gamma,\bar\alpha)$ by reality. Wronskian conservation gives $|\alpha|^2-|\gamma|^2=1$. Transmission $1/\bar\alpha$ differs from the free phase by at most $\delta$, and reflection $-\bar\gamma/\bar\alpha$ has magnitude at most $\delta$. Taking transmitted and reflected outcomes in orthogonal channels adds at most $\sqrt2\delta$ to the norm error. The enlarged bound $(\sqrt{10q}+E+\sqrt2\delta)^2$ still lies below $0.00711$. No equivalence of quantizations is asserted.

## 7. What was checked and what remains

Run **python -B check.py** with Python and NumPy. The [transcript](../../../../papers/records-2026-12-25/Inside-R121/Copies/check.txt) includes rational bounds on the angles, budget and tail in section 6. The rational check uses Machin's identity with alternating arctangent sums, a positive series lower bound for $e^4$ and an upper bound for $\sinh 1$ by twice the first omitted term for its tail. It uses $`\mathrm{asinh}\, y\le y`$ and $e^y-1\le y/(1-y)$ for $0\le y<1$.

The numerical checks test the full small spin matrices, 315 disjoint fragment splits, 20 independent phase integrals, 60 positive completions, and the loaded scaling in section 4. A separate permutation-symmetric computation includes the full 605-target pure state, without sampling or replacing it by a product state. It diagonalizes the collective $X$ or $Y$ matrix on one group and evaluates the corresponding majority marginal by independent one-quarter sign flips conditional on the sharp outcomes. Those two marginals provide a union bound. They are not treated as independent. The last scaling test uses the large-$`L`$ expression for $Q$ with a discarded common phase and corrections of order $D^2/h$ at $L>44$. Numerical tests supplement the estimates.

[Copies.lean](../../../../papers/records-2026-12-25/Inside-R121/Copies/Copies.lean) checks nine real and finite algebra statements covering the positive completion, sign-sector square and root, phase and equality relations and final numerical margin. The field reduction, Hilbert-space arguments, integration, probability bounds and choice of physical inputs are written mathematics.

The winding and the targets all contribute to the constraint. What still needs a mechanism is conversion of a record in the old incompatible basis, preparation of low-entropy blanks, physical computation of the majority after readout and spatial distribution of the records beyond a homogeneous cell. The calibrated angles also have periodic ambiguities outside the two stated hypotheses. The construction allows recoverable records to coexist with expansion in a specified family. It does not select that family, derive Einstein gravity or establish an observed effect.
