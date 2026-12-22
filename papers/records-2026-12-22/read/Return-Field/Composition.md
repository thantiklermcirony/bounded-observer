[All studies](../../ORDER.md) · [Original source](../../collection/Return-Field/Composition.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Does combining finite returns force a kinetic law?

[Guide](README.md) · [What is a return?](Metric.md) · [Coupling to gravity](Dynamics.md) · [Finite checks](../../collection/Return-Field/compose.py)

**Written derivation for review.** A rule for the cost of several infinitesimal return generators, compatible with flags, erasure and tensor composition in the senses below, has to be a quadratic trace form. The rule need not be analytic, differentiable or quadratic at small loads. It can start as a different continuous function in every finite dimension. The result covers tuples that cannot be diagonalized together. In the application to matter the cost is the local energy, an additional physical identification.

There is no assumption of a Euclidean distance on a set of observations. Vector addition here is addition of generators of infinitesimal operations, from differentiating their composition at the identity. The proof uses a norm on matrices as a mathematical estimate **after** the scalar formula has been obtained.

## 1. Precisely what has to agree

Fix $m$ slots, for example the momentum and three directional derivatives of a unitary field in a body frame. Write $X=(X_1,\ldots,X_m)$, with each $X_i$ a Hermitian $d$ by $d$ matrix. Let $\tau$ be trace divided by dimension. Allow arbitrary finite $d$. The observers need never manipulate an infinite-dimensional matrix. The extension to arbitrarily large finite composites is a substantive consistency hypothesis.

Assume a continuous real cost $E_d(X)\ge0$, zero on the zero tuple. It is unchanged by simultaneous unitary change of basis. Require these three rules.

* **Flag.** For two orthogonal alternatives, the cost of their block sum is the dimension-weighted average, $E_{d+e}(X\oplus Y)=(d E_d(X)+e E_e(Y))/(d+e)$. This is an unbiased trace preparation. Different weights are a different experiment.
* **Erase.** Removing the off-diagonal blocks of every generator with respect to one common orthogonal split cannot increase cost. This is a physical inequality on the cost of implementing the averaged infinitesimal controls. Discarding the output of a finished experiment would not imply it.
* **Independent composition.** For $`(X\boxplus Y)_i=X_i\otimes I+I\otimes Y_i`$, require $E_{de}(X\boxplus Y)=E_d(X)+E_e(Y)$ whenever $\tau Y_i=0$ in each slot. The formula for generators follows by differentiating the tensor product. The formula for costs is an extra rule. Two nonzero mean phase velocities on parallel paths add coherently and are excluded from this requirement.

Then there is one real positive semidefinite matrix $C$ of size $m$ such that

```math
 \boxed{ E_d(X)=\sum_{i,j}C_{ij}\,\tau(X_iX_j) . } \tag{1}
```

Real symmetric $C$ is understood. Null directions are possible unless nonzero controls have positive cost. Conversely all these costs pass the rules. Factor $C$ into real squares. Each resulting trace square splits into the squares of the diagonal blocks plus the nonnegative off-diagonal contribution. In the tensor rule each cross term contains the trace of the centered generator.

## 2. The scalar experiment and the effect of an erased flag

Put $f(x)=E_1(x)$ for $x\in\mathbb R^m$. The independent composition of the scalar $x$ with the flag $(y,-y)$ gives
$$
 f(x+y)+f(x-y)=2 f(x)+f(y)+f(-y). \tag{2}
$$
The even part $q$ therefore obeys the parallelogram identity. Its polarization $[q(x+y)-q(x-y)]/4$ is symmetric and additive in each input by applying that identity at $x\pm y$ with a third vector and then using oddness in the first input. Continuity makes it real bilinear, with diagonal $q$. The odd part obeys the midpoint equation and vanishes at zero, hence is linear. Nonnegativity on both signs of arbitrarily small multiples excludes a nonzero linear part. This proves (1) on scalars. The flag rule proves it on every commuting tuple by simultaneous diagonalization.

On equal-size blocks, conjugate $X\oplus Y$ by the two-port unitary with rows $(1,1)/\sqrt2$ and $(1,-1)/\sqrt2$. Erase the off-diagonal blocks. Each remaining block is $(X+Y)/2$. Thus $E_d$ is midpoint convex, hence convex by continuity. Conversely convexity and basis independence imply erasure by averaging the identity and the unitary reversing the sign of the second block. Erasure is exactly the needed convexity test under the flag rule.

Write $`\|X\|_2^2=\sum_i\tau X_i^2`$ and $L=m\max_i C_{ii}$. By writing the tuple as the average of its $m$ single-slot tuples multiplied by $m$, convexity gives

```math
 0\le E_d(X)\le L\|X\|_2^2. \tag{3}
```

The right side of (1), called $Q_d$, obeys the same bounds. For either functional $F$, on a ball of radius $R>0$,

```math
 |F(X)-F(Y)|\le 4 L R\|X-Y\|_2 . \tag{4}
```

Extend the line from $Y$ to $X$ by distance $R$ beyond $X$. The final point has norm at most $2R$. Convexity bounds the slope from $Y$ to $X$ by the slope over the extension. Use (3) and reverse the roles for the other direction. This gives dimension-independent continuity even though only separate continuity in each finite dimension was assumed.

## 3. The noncommuting step

First suppose every slot of $X$ has trace zero. On $k$ independent copies let
$$
 S_i=\sum_{r=1}^k X_i^{(r)},\qquad B_i=S_i/\sqrt k .
$$
A superscript indicates the single factor on which the matrix acts. Independent composition gives $E_{d^k}(S)=kE_d(X)$. The same holds for $Q$. We do **not** replace $E(S)$ by $kE(B)$. Such homogeneity has yet to be proved.

By the normalized product trace, $`\|B\|_2=\|X\|_2`$. Moreover

```math
 \|[B_i,B_j]\|_2^2=\frac1k\|[X_i,X_j]\|_2^2,\qquad
 \tau B_i^4=\frac1k\tau X_i^4+3(1-1/k)(\tau X_i^2)^2 .
```

For any matrix $Z$, $`\|Z\|_2^2=\tau(Z^\dagger Z)`$. The commutator formula uses zero trace of a commutator. The fourth moment uses zero trace of each slot, so that only one block of four or two pairs of site indices contribute.

**Approximation lemma.** There exist commuting Hermitian tuples $D^{(k)}$ of the same sizes with $`\|B-D^{(k)}\|_2\to0`$. To prove it, clip each slot spectrally to $[-M,M]$. The sum of squared clipping errors is at most $\sum_i\tau B_i^4/M^2$. Clipping cannot increase any pair commutator norm. Indeed in an eigenbasis of $A$ the entries of $[g(A),Z]$ are $(g(a_r)-g(a_s))Z_{rs}$ and clipping is 1-Lipschitz. Apply this argument twice. At fixed $M$, divide by $M$ and apply [Glebsky, Theorem 4](https://arxiv.org/pdf/1002.3082#page=10) to the finite family of Hermitian contractions. The comparison error tends to zero uniformly in matrix size. First taking the upper limit in $k$, then letting $M$ grow proves the lemma. The next section gives a separate elementary construction. Operator-norm approximation of the unbounded $B_i$ is not being used.

Now $\sqrt k D^{(k)}$ is commuting. Apply (4) to $S$ and $\sqrt kD^{(k)}$ in a ball of radius $`\sqrt k(\|X\|_2+\epsilon_k)`$ with $`\epsilon_k=\|B-D^{(k)}\|_2`$. Divide by $k$ to obtain

```math
 |E_d(X)-Q_d(X)|\le8L(\|X\|_2+\epsilon_k)\epsilon_k. \tag{5}
```

The left side is independent of $k$, hence is zero. Finally split any tuple into its scalar mean and a centered tuple using $1\otimes d$. The same composition rule gives (1) without centering. This also fixes the weight of the scalar phase relative to traceless directions.

The convergence mechanism concerns **independent repeated preparations**, each with possibly noncommuting controls. At no stage is the microscopic tuple declared jointly measurable.

## 4. A finite version with an explicit estimate

Here is a constructive alternative to the cited approximation lemma. For a tuple of $m$ contractions let $c$ dominate the pair commutator norms in normalized Hilbert–Schmidt norm. The following recursion bounds the **tuple** error to commuting contractions. Set $R_1(c)=0$. For $m>1$, choose any bin width $h>0$, set $r=\sqrt{(m-1)c/h}$ and use

```math
 R_m(c)\le\min\{\sqrt m,\ h/2+r+R_{m-1}(c+4r)\}.
```

Here $R_m$ denotes a usable worst-case bound, taking the right side recursively with $c=0$ treated separately. Diagonalize the first matrix. Group its eigenvalues into bins of width $h$ with a uniformly random offset, and round to the bin centres clipped to $[-1,1]$. Project each other slot onto its block diagonal for those bins. In slot $Z$ the expected squared error is at most

```math
 \frac{1}{dh}\sum_{a,b}|\lambda_a-\lambda_b||Z_{ab}|^2
 \le\frac{\|[A,Z]\|_2\|Z\|_2}{h}.
```

Choose an offset with combined error at most $r$. All resulting matrices remain contractions, and each remaining commutator increases by at most $4r$ by telescoping. Iterate **inside the existing blocks** with one global offset at each stage. The same expectation estimate uses their combined normalized trace. The zero tuple gives the other bound. Choosing $h=c^{1/3}$ at each positive stage proves convergence for fixed $m$ by induction.

With $D_4=\sum_i(\tau X_i^4+3(\tau X_i^2)^2)$ and $`c_X=\max_{ij}\|[X_i,X_j]\|_2`$, a finite witness for (5) is
$$
 \epsilon_k\le\sqrt{D_4}/M+M R_m(c_X/(\sqrt k M^2)).
$$
An actual measured or computed commuting approximation often gives a much better value. If centered-copy additivity has a total error at most $k\delta_k$ at level $k$, the right side of (5) acquires an additive $\delta_k$, provided the scalar calibration, flag and erasure assumptions still hold. Arbitrary independent composition can be weakened to (2), adding a scalar mean, and sublinear accumulated copy error on each centered tuple. A fixed maximum dimension alone does not justify passing to the limit.

## 5. What fails when a rule is removed

The counterexamples here are tests of logical dependence. They are not competing descriptions of particular particles.

* Keep flag and independent composition but drop erasure. Add $`\lambda\|[X_1,X_2]\|_2^2`$ to the sum of the trace squares with $\lambda>0$. The commutator is a sum on independent factors and has trace zero, so this term really is additive. For Pauli matrices $A,B$ on perpendicular axes, compare $(2tA,0)$ and $(0,2tB)$. Their mean has cost $2t^2+4\lambda t^4$, larger than the average $4t^2$ when $2\lambda t^2>1$. This is a two-branch erasure witness. A kinetic law with a positive commutator penalty can lose the test at large load while passing it on small loads.
* Keep flag and erasure but drop composition. The sum of trace fourth powers works by convexity of the fourth power of the Schatten 4-norm. Two independent balanced scalar signs have fourth moment 8 for their sum against 2 for their separate moments.
* Keep erasure and independent composition but drop the flag law. The sum of variances $\sum_i(\tau X_i^2-(\tau X_i)^2)$ works. A scalar phase has zero cost, while two opposite phases in a single coherent block have positive cost. Adding a positive trace-square term makes the example strictly positive away from zero without repairing flag consistency.

In particular, direct sums with trace weights, independent composition, and erasure concern **how one assigns a local energy to controls**, not merely which input-output probabilities an observer can see. One can test them separately. [Metric](Metric.md) gives another approach when a quadratic metric is granted at the outset. [Dynamics](Dynamics.md) explains why the present calculation has physical content only after identifying the microscopic variables and the energy that gravitates.
