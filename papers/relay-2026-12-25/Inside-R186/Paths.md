# Can two local clocks reproduce one common phase?

**Daniel John Murray · Bounded Observer · R186 · Consistency of separate advances**

[Guide](README.md) · [Replay](paths.py) · [Transcript](paths.txt)

Suppose advancing both clocks together produces the square-root law of R185. When only the left clock advances, should a gap on the left accumulate exactly the phase it would have accumulated in the common advance? Should the right clock have the same privilege?

**Granting both privileges counts the mixed phase twice.** A nonzero mixed phase rules this out even when every generator commutes with every other. Path independence by itself permits the phase. The distinction can be tested with a remote coherence, without reconstructing the full generator.

For one square-root model the least uniform discrepancy in separate gap readings is about **5.92% of the initial weak-gap rate** on a sufficiently large energy range. Requiring an empty patch to contribute no evolution doubles this figure. These are exact optimization results for a specified calibration task. They are not universal percentage predictions about gravity.

## 1. Which advances are being compared?

Take two finite registers on a fixed tensor product, with separately controlled readings $s,t$. Use the same calibrated units along the diagonal $s=t=u$. A linear two-time evolution on their joint states has equations

$$
 i\hbar\partial_s\Psi=G_A(s,t)\Psi,\qquad
 i\hbar\partial_t\Psi=G_B(s,t)\Psi .
$$

For smooth matrices, equality of mixed derivatives for every initial vector requires

$$
 \partial_sG_B-\partial_tG_A+\frac{i}{\hbar}[G_A,G_B]=0 .              \tag{1}
$$

On a rectangle this suffices. Evolve along the bottom edge then vertically. Differentiating the residual of the first equation up the vertical segment gives the homogeneous second evolution for that residual by (1). Its initial value is zero, so both equations hold. Uniqueness along every path follows. If only rays matter a scalar curvature can be removed on the rectangle by adding scalar generators. The phase comparisons below cancel these additions.

A path with prescribed clock rates $N_A,N_B$ has generator $N_A G_A+N_B G_B$. In particular the common generator is $G_A(u,u)+G_B(u,u)$. This is the chain rule with two independently adjustable parameters. It can also be written with ideal canonical clock momenta as two constraints $P_s+G_A$ and $P_t+G_B$ annihilating the state, where $P_s=-i\hbar\partial_s$ and likewise for $P_t$. Their commutator is $-i\hbar$ times (1). This encoding assumes a common solution space and omits a microscopic clock source. Actual material clocks must justify those assumptions and the equal-reading convention.

For background on consistency of several time evolutions see [Petrat and Tumulka](https://arxiv.org/abs/1308.1065). Their work concerns particle equations. Here the unknowns are finite generator tables and the extra premises concern clock calibrations.

### Three distinct requirements

1. **Path independence** requires that each route to a pair of readings gives the same result.
2. **Local action** requires that advancing A alone leave every B observable unchanged for every input, and conversely.
3. **Gap calibration** requires that advancing A alone give an A transition its full simultaneous rate at the specified B energy, and conversely.

The last requirement is a physical hypothesis about how to compare clocks, not a consequence of (1). It makes sense even when both clocks respond to the full energy. It is stronger than merely choosing a common unit at one reference energy.

**Local action alone excludes an entangling free evolution.** The second requirement gives $[G_A,I\otimes O_B]=0$ for all $O_B$. Commuting with the B matrix units forces $G_A=A_0\otimes I$. Similarly $G_B=I\otimes B_0$. Every prescribed path then has a product propagator, even for time-dependent noncommuting local controls. Equation (1) further makes $\partial_t A_0$ and $\partial_s B_0$ matching scalars. Shared classical randomness over such paths preserves separability of product inputs. This argument assumes the stated tensor product and no additional mediator.

## 2. The double count at a common reading

Restrict now to the free part of the experiment with fixed energy labels and diagonal generators. At one common reading let their values be $A(x,y),B(x,y)$ for nonnegative local energy increments $x,y$. Suppress the reading parameter. Denote the desired common table by $F(x,y)$ after subtraction of its value at the origin. The square-root example is

$$
 F(x,y)=c\big(\sqrt{m+x+y}-\sqrt m\big),\qquad m,c>0.                 \tag{2}
$$

Here $m$ includes every fixed background contribution. For proper energies at scale $a$ the reduced generator of R185 gives $c=2\sqrt{a/\alpha}$. This subtracts the same phase on every branch *after* evaluating the square root. The background still contributes to its curvature.

Synchronous consistency requires $A+B=F$ up to a common scalar. For a rectangle of energies write $\Delta_x$ for the right value minus the left at fixed $y$, $\Delta_y$ for the top minus the bottom at fixed $x$, and $D=\Delta_y\Delta_x F$.

Exact gap calibration requires $\Delta_x A=\Delta_x F$ and $\Delta_y B=\Delta_y F$ on both parallel edges. Taking the remaining difference gives

$$
 \Delta_y\Delta_x A=D,\qquad \Delta_y\Delta_x B=D,\qquad
 \Delta_y\Delta_x(A+B)=2D .
$$

The common law requires $D$ on the left. **Exact agreement holds precisely for additive tables** if all energy rectangles are tested. Necessity follows above and sufficiency by taking $A=F(x,0)$ and $B=F(0,y)$ when $F(0,0)=0$ and every $D=0$. For a twice differentiable function of $x+y$ this forces affinity on the probed interval. In (2) every rectangle of positive widths has $D<0$.

This argument uses four energies, two gap comparisons on each side and the sum law. It does not require access to a continuous energy spectrum. With gap errors at most $\epsilon_A|\Delta x|,\epsilon_B|\Delta y|$ on the edges and common table error at most $\eta$ at each corner after a common phase adjustment, the triangle inequality gives

$$
 |D|\le 2\epsilon_A|\Delta x|+2\epsilon_B|\Delta y|+4\eta .          \tag{3}
$$

The same necessity applies to diagonal entries of more general generators if those entries are independently calibrated as infinitesimal phase rates. Off-diagonal transitions require separate tests.

### Flatness can conceal the failure

For the static table (2) put $R(x,y)=F(x,y)-F(x,0)-F(0,y)$. Every real $\gamma$ gives a split

$$
 A=F(x,0)+\gamma R,\qquad B=F(0,y)+(1-\gamma)R .
$$

These diagonal matrices are constant in $s,t$. They commute and satisfy (1) and the sum law. Both vanish when their own energy increment is zero. For $\gamma=1/2$ they share the mixed difference equally. The isolated A advance then gives a B superposition a phase depending on A's energy. Treating a conserved B population as the whole B record would miss this change.

For a prescribed family of such tables in a common basis one may take the A split evaluated at $s$ and the B split at $t$. The cross derivatives and commutator again vanish. This requires access to the corresponding full tables, including spectator energies. It is a consistent extension with joint couplings.

## 3. The exact error over a whole energy range

Fix $[0,X]\times[0,Y]$. Impose $A+B=F$ exactly. Demand the two gap inequalities of §2 on **every** horizontal and vertical interval, including the boundary. These are absolute tolerances per unit energy. We optimize over real phase generators, without separate positivity or monotonicity restrictions. A Lipschitz split suffices. It need not have a derivative at every energy. The path construction below also works on a finite rectangular grid.

**Free boundary theorem.** For $F$ twice continuously differentiable with mixed derivative of one sign, a split exists exactly when every subrectangle of widths $h,k$ satisfies

$$
 |\Delta_y\Delta_x F|\le 2(\epsilon_A h+\epsilon_B k).               \tag{4}
$$

**Empty patch theorem.** Suppose in addition $F(0,0)=0$ and $|F_{xy}|$ is nonincreasing in each coordinate, as in (2). Require $A(0,y)=B(x,0)=0$. Such a split exists exactly when for all $0\le h\le X,\ 0\le k\le Y$,

$$
 |F(h,k)-F(h,0)-F(0,k)|\le\epsilon_A h+\epsilon_B k .               \tag{5}
$$

The extra requirement concerns the generator of the entire pair when one patch has no **increment**. It is stronger than preserving a vanishing gap. It is optional when a clock with its own background can still act.

**Proof.** Use $B$ as the unknown. Its horizontal increments must have magnitude at most $\epsilon_A$ times the distance. Its vertical increments must match the vertical increments of $F$ to within $\epsilon_B$ times the distance. This proves (4) by taking a circuit around a rectangle. For (5) start at the origin, use $B(x,0)=0$ and $B(0,y)=F(0,y)$. Only the top and right edges have errors.

For sufficiency give each oriented horizontal segment cost $\epsilon_A|dx|$ and each oriented vertical segment cost $\Delta_y F+\epsilon_B|dy|$, using the signed increment in the direction travelled. In the empty case drop the distance penalties on the bottom horizontal boundary and the left vertical boundary.

Every closed path of finitely many axis-parallel segments has nonnegative cost. To see this, split all crossings and overlaps into a finite grid and decompose the walk into simple circuits and reversals. A reversal has nonnegative cost. On a simple circuit the sum of the signed vertical increments is, up to orientation, the integral of $F_{xy}$ over its interior. This also follows by adding rectangles until the interior edges cancel. By the sign condition its magnitude is at most the absolute mixed difference on the bounding rectangle of widths $h,k$. Horizontal and vertical travel are at least $2h,2k$, so (4) pays that cost. In the empty case at most $h,k$ of a simple circuit can lie on the respective free edges. At least $h,k$ still cost distance. Monotonicity bounds the absolute integral by the rectangle of those widths based at the origin. Apply (5).

Define $B$ at each point by the infimum of path costs from the origin. A fixed return path bounds the infimum below since there are no negative circuits. The direct two-segment path bounds it above. Appending any edge in either direction proves the desired increment inequalities. In the empty case the two free boundaries enforce the required values exactly. Taking $A=F-B$ finishes the proof. On a grid, cell mixed differences replace the mixed derivative integrals. The constructed tables are static commuting generators, hence automatically admit a flat extension.

With exact synchronous consistency, the A gap defect is identically $-\Delta_x B$ and the B gap defect is $-\Delta_y A$. Thus these error budgets also measure how far each advance moves the other register's coherences. The theorem optimizes over diagonal splits allowing that remote action. If strict local action is imposed first, §1 excludes (2) outright.

**Alternatively keep every gap exact.** How wrong must the common generator then be? With free boundaries and one sign of $F_{xy}$ the least uniform common-table error is precisely $|D_{\rm full}|/4$, using the mixed difference on the full rectangle. The lower bound is (3). For attainability take

$$
 A(x,y)=F(x,y)-\tfrac12[F(0,y)+F(X,y)]+K/8,\qquad
 B(x,y)=F(x,y)-\tfrac12[F(x,0)+F(x,Y)]+K/8
$$

where $K$ is the sum of the four corner values. Then $A+B-F$ is the average of the four expressions $F(x,y)-F(u,y)-F(x,v)+F(u,v)$ with $`u\in\{0,X\},v\in\{0,Y\}`$. Their absolute values sum to $|D_{\rm full}|$ because their four subrectangles partition the domain. This proves the upper bound. Equivalently the same number is the smallest uniform error of approximating $F$ by an additive table, since exact own-gap calibration permits $A=F+u(y),B=F+v(x)$.

## 4. A dimensionless threshold

Take the square (2) with $X=Y$, equal tolerances $\epsilon_A=\epsilon_B=\epsilon$ and reference rate $r_0=c/(2\sqrt m)$. The largest absolute mixed difference for any widths occurs at the origin because $|F_{xy}|=c/[4(m+x+y)^{3/2}]$ decreases. At a fixed sum of widths the largest mixed difference occurs for equal widths by concavity of the square root. With $t=h/m=k/m$ put

$$
 g(t)=2\sqrt{1+t}-1-\sqrt{1+2t}.
$$

Equations (4) and (5) give the exact minima

```math
 \frac{\epsilon_{\rm free}}{r_0}
 =\max_{0<t\le X/m}\frac{g(t)}{2t},\qquad
 \epsilon_{\rm empty}=2\epsilon_{\rm free}.                           \tag{6}
```

To find the maximum, the derivative has the sign of $H=tg'-g$. We have $H(0)=0$, $H'=t g''$ and

$$
 g''(t)=(1+2t)^{-3/2}-\tfrac12(1+t)^{-3/2}.
$$

The last expression changes once from positive to negative. Since $H\to-\infty$, it has just one positive zero $`t_*`$. Use $`t=\min(t_*,X/m)`$. The [integer square-root bounds](paths.py) enclose the zero and the resulting plateau,

```math
 3.43910910685<t_*<3.43910910686,\qquad
 0.05917554286<\epsilon_{\rm free}/r_0<0.05917554287
 \quad(X/m\ge t_*).
```

The empty-patch ratio is then about $0.11835109$. When $X/m$ is small, the free ratio starts at $X/(8m)$ by Taylor expansion. These numbers concern a **uniform absolute** calibration error divided by one reference slope. They do not bound the fractional error of each individual transition by that percentage. The [replay](paths.txt) also solves finite rational grids, checks every gap and verifies failure when the critical tolerance is decreased.

## 5. A finite test that does not require a phase lift

Suppose the free evolution stays diagonal on a two-by-two energy rectangle throughout the two-clock domain. Denote the final unitary entries by $e^{-i\phi_{ij}}$ and let

$$
 \delta=\mathrm{dist}(\phi_{11}-\phi_{10}-\phi_{01}+\phi_{00},
                              2\pi\mathbb Z)\in[0,\pi].
$$

Compare a simultaneous advance with the route that advances A first and B second. Suppose both routes are available and equivalent up to phase. Let $\delta_A,\delta_B$ be the same circular distances on those two individual legs. Phase addition and the triangle inequality on the circle give $\delta_A+\delta_B\ge\delta$.

On the A leg prepare B in an equal superposition and compare A fixed at zero with A fixed at one. The two final B states have trace distance $|\sin(\delta_A/2)|$, by taking the inner product of the two phase-shifted superpositions. Use the reversed roles on the B leg with fresh inputs at its start. Thus

$$
 \boxed{\max(\text{remote trace distance on A leg},
             \text{remote trace distance on B leg})\ge\sin(\delta/4).}
$$

This assumes repeatable access to the start and end of each leg, coherent remote records, the same propagator for the alternative inputs and calibrated phase references. Fixed local phase conventions cancel. The half split in §2 saturates the bound for a static evolution whose unwrapped mixed phase has magnitude at most $\pi$. At a mixed phase of $\pi$ at least one leg gives trace distance $1/\sqrt2$ or more. This is an operational cost of implementing that pair of independent advances. It implies no signalling experiment unless the interventions and records are actually available at separated sites.

## 6. What falls outside the obstruction?

**Joint filtering.** Copy the two computational labels locally into two blank flags. Starting with data amplitudes $c_{ij}$ produces $\sum c_{ij}|ij\rangle|ij\rangle_{\rm flag}$. Project the two flags jointly onto $\tfrac12\sum e^{i\phi_{ij}}|ij\rangle_{\rm flag}$. Success has probability $1/4$ and the normalized data have exactly the prescribed phases $e^{-i\phi_{ij}}$. Discarding the flags without the filter removes all the data coherences. For nontrivial mixed phase the filter is an entangled measurement. Independent local flag measurements followed by ordinary classical selection preserve separability of product inputs, since each selected branch is a product and their mixture is separable. A joint clock record or a mediator therefore needs to be included in the account.

**Field constraints.** The homogeneous model supplies one scale and one gravitational momentum. It does not supply two independently readable local scale momenta. In canonical gravity, changing lapse can be a gauge deformation, and the bracket of normal deformations generally involves a spatial deformation. See [Teitelboim on the algebra of hypersurface deformations](https://doi.org/10.1016/0003-4916(73)90096-1). Even for disjoint lapse supports, a constraint bracket that vanishes does not by itself give two freely operable matter clocks, a factorization of physical records or the diagonal calibration in §2.

The next physical test is to construct the independent readings, their matter sources and the observables transported between slices in the same constrained theory. If that construction realizes exact local action and common gap calibration, the square-root correlation cannot survive as their unconditional two-register propagator. If it realizes a shared degree of freedom or a selected geometry record, the relevant prediction must retain that record. Path independence alone decides neither case.
