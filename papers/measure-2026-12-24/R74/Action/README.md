# One local action for a wave, a clock and a compensated record

**R74 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [R73 selection theorem](../../R73/Diamond/README.md) · [Record experiment](../../R73/Record/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Action.lean) · [Compiler](Lean-log.txt)

R73 imposed an internal current and a gravitational cost separately. Can both come from one function? **Yes, on a finite region with auxiliary variables at the centers of the cells.** A displacement of those variables tests current balance. A local change in the time scale measures the gravitational cost. Free variation of the physical fields forces every auxiliary displacement back to zero. The stationary histories on the regular patch are exactly the prescribed classical histories.

There is a limit to what this explains. Even imposing the variational relation leaves a family of expanding worlds with different wave damping. We classify that family below, give a test separating its members and show when the time dependence used in R73 is forced. The action is a stationary principle for a given record branch. It supplies neither the quantum amplitudes of the alternatives nor a microscopic Hamiltonian.

## 1. Why varying a single vertex fails

Use the [staggered cells](../../R73/Record/README.md). Each cell has a bottom $S$, two sides $L,R$ one tick later and a top $N$ after a further tick. Let $k=t_{\rm mid}/h$ on each directed edge. Write $k_-,k_+$ for successive levels and $\rho=k_-/k_+$. The two past corners of the star of a vertex $V$ are its immediate predecessors. The two future corners are the corresponding successors.

Suppose a smooth action on the wave alone is a sum of functions of single vertices and pairs on these null edges. Require stationarity on every sufficiently small solution of the R73 update. Hold $V$, its predecessors and the rest of its row fixed except for the site two places to its right. This changes only one future corner of its star. At a constant state the derivative of the right successor with respect to that remote site is $(1+\rho)I/2$, by the midpoint formula. Thus near that state we can vary that successor independently over an open set. The two adjacent rows are free local data here.

The vertex equation at $V$ can then hold only if the derivative of the intervening edge term with respect to $V$ is independent of the other endpoint. Varying $V$ too gives an open neighborhood of pairs. Repeating on both sides at every interior vertex forces all these mixed derivatives to vanish. Locally the terms separate into sums of single-vertex terms and cannot specify the wave propagation. The argument already works on a short slab with arbitrary first two rows. It excludes this particular class of ordinary actions. It leaves larger stencils, extra variables and constrained variations available.

## 2. An edge function with two responses

Take the four constant-curvature field targets of R73. Use $U$ for the field, $T$ for the material clock and $F=\sigma+\log(t)/4$ for the gravitational variable in the record experiment. For a directed edge $P\to Q$ put
$$
X=X_q(\ell(U_P,U_Q))=4S_q(\ell/2)^2,\qquad \tau=T_Q-T_P .
$$
Here $S_q$ is the solution of $S_q''=-q S_q$ with $S_q(0)=0,S_q'(0)=1$. The squared chord $X$ is measured with the [ambient metric](../../R73/Audit/README.md). Write $r_0=1/4096$, $B=h/16$. Let $f$ be the charge of the carrier crossing this edge and $E$ its extra price. They are fixed labels on the branch being varied.

Choose a constant reference $`k_*>0`$. Use the same function on every edge,

```math
\mathcal L(k,X,\tau;f,E)=\frac{k}{2}(r_0^2 X+\tau^2)
+ f\tau +(B+E)\log(k/k_*).
```

Its two derivatives are
$$
\partial_\tau\mathcal L=k\tau+f,\qquad
k\partial_k\mathcal L=\frac{k}{2}(r_0^2 X+\tau^2)+B+E .
$$
The first is the clock plus carrier charge. The second is exactly the proposed increment in $F$. The scale derivative holds the endpoints and the carrier spectrum fixed. Once these two responses and the coefficient of $X$ are specified, integration leaves only terms independent of $k,\tau,X$. In particular the logarithm encodes a constant price per crossing.

In this precise sense the gravitational source is a **variational scale response**. The full action below also subtracts a reference contribution. Varying the common background scale in both copies at zero displacement gives zero. The relevant variation changes one copy locally. A conserved Hamiltonian for time translations does not follow, and the schedule explicitly depends on time.

## 3. A finite action with an exact stationary set

Take a finite periodic strip with the first two rows fixed and compatible, and the last row free. Prescribe the carrier trajectories and any writes allowed in section 4. The write conditions on the incoming clocks are checked on the resulting history. In taking variations, the vertex labels after the first two rows remain independent and the branch labels stay fixed. At every cell introduce four auxiliary real variables.

- Two specify a small target isometry $G$ acting jointly on $L,R$. Let $M$ be their field midpoint. Choose the two parameters to move $M$ freely in a neighborhood, with no independent rotation fixing $M$.
- One, $\eta$, shifts both side clocks equally.
- One, $s$, rescales $k$ to $ke^s$ on the edge $LN$ only. One scale equation suffices for each newly created $F_N$.

For concreteness, in a frame with $M$ at the pole write the homogeneous field as $(x,z)$ with $x\in\mathbb R^2$ and $q|x|^2+z^2=1$, $z>0$. For a small vector $a$ put $c=\sqrt{1-q|a|^2}$. A suitable isometry is

```math
G_a(x,z)=\left(x+a\left[z-\frac{q\,a\cdot x}{1+c}\right],\;cz-q\,a\cdot x\right).
```

Substitution preserves the ambient form and sends the pole to $(a,c)$. In the plane use $z=1$, giving a translation. Use a smooth choice of local frame. At $a=0$ the map is the identity for all side data.

Each edge occurs **once** in the action. Along an interior edge $P\to Q$, one incident cell has $P$ as a side and the other has $Q$ as a side. Apply the first cell's $G,\eta$ to $P$ and the second's to $Q$. Missing boundary frames are the identity. Denote the resulting arguments by $\widetilde X,\widetilde\tau$. Set $s_e=s$ if this edge is the chosen $LN$ of a cell and zero otherwise. The action is
$$
\boxed{\mathcal A=\sum_{e=P\to Q}
\left[\mathcal L(k_e e^{s_e},\widetilde X_e,\widetilde\tau_e)
-\mathcal L(k_e,X_e,\tau_e)-s_e(F_Q-F_P)\right].}
$$
The same $f,E$ appear in both terms. The two incident cells share the edge function. A frame attached to a cell depends on its side fields through their midpoint. Its identity value at zero displacement is independent of those fields. Treating the four edges of every cell as a separate copy would change the variation.

### What the auxiliary variations imply at zero displacement

1. For the wave, vary the common side isometry. On a curved target the part depending on this displacement is proportional, up to constants, to
$$
-[k_-U_S+k_+U_N,\ G(U_L+U_R)]/q ,
$$
where $[P,Q]=q(P_1Q_1+P_2Q_2)+P_3Q_3$. Since $U_L+U_R$ is a positive multiple of $M$, the two variations test every tangent direction at $M$. Thus $k_-U_S+k_+U_N$ is parallel to $U_L+U_R$. This is the three-component wedge balance, with two independent equations. In the plane, the translation derivative gives $k_-U_S+k_+U_N=(k_-+k_+)M$ directly. The nearby branch in either case is exactly the [R73 update](../../R73/Diamond/README.md).
2. The clock variation sets the sum of the two incoming charges equal to the sum of the outgoing charges. Without a transfer the carrier sums cancel, giving $T_N=(1+\rho)(T_L+T_R)/2-\rho T_S$.
3. The scale variation gives $F_N-F_L=k_+\partial_{k_+}\mathcal L_{LN}$. The wave has equal two-route prices by the wedge equation. The clock and carriers have equal two-route prices under the conditions below. Starting with compatible lower edges therefore also gives the equation on $RN$. This is why one scale variable per cell is enough.

### Why stationary solutions cannot hide extra displacements

Work backwards from the free top row. At a terminal vertex $N$ the derivative with respect to $F_N$ is $-s$. Therefore $s=0$. The $T_N$ derivative of the difference of the two copies on the entering edges is now $-2k_+\eta$, forcing $\eta=0$. The fixed charge terms cancel in this derivative.

Vary $U_N$ tangentially. In the plane the two copies differ by a side translation and the derivative forces that translation to vanish. On the quadrics the difference $GM-M$ must be normal at $U_N$, hence $GM=M+bU_N$. Equal norms give $b(2[M,U_N]+b)=0$. On the short branch both $[M,U_N]$ and $[GM,U_N]$ are positive, so $b=0$. The chosen isometry has no free stabilizer. Thus $G$ is the identity.

The same argument applies one row earlier. Later frames are now identically zero in displacement and their dependence on earlier data contributes no derivative. Continuing backwards forces every displacement to vanish. Conversely, at zero displacement the action vanishes identically as a function of the physical labels. Their derivatives vanish too. The remaining stationarity equations are exactly those above. This is an enlarged stationary action on a regular patch. It does not minimize the physical history cost.

## 4. What the write must pay

At a free meeting the incoming carrier labels pass to the opposite edges with their prices and charges intact. The clock equation gives equal sums of its two quadratic costs along both paths. To see this, factor the difference of squares on the two lower edges as $(T_L-T_R)(T_L+T_R-2T_S)$ and the corresponding difference on the two upper edges as $(T_R-T_L)(2T_N-T_L-T_R)$. The multipliers make them cancel.

For the [R73 writing event](../../R73/Record/README.md), take equal side clocks, two ready incoming charges and unit incoming clock charge per edge. Give each outgoing carrier charge $f$ with $0\le f\le1/4$. The clock variation gives $T_N-T_L=(1-f)/k_+$. Require the cost of each outgoing edge to remain what it would have been without the write. Then
$$
E=\frac{f-f^2/2}{k_+}.
$$
The two paths agree. The assignment of a particular word and the demand of exact local compensation are inputs. The calculation fixes the required clock and price conditional on those inputs. It makes no claim about choosing the word by extremizing over alternatives.

**A carrier cannot keep retuning that price.** Suppose that free streams cross with independent labels $f,g$, with prices $A$ on the lower and $D$ on the upper edges, and no additional source. Both path prices agree exactly when
$$
A(f)+D(g)=A(g)+D(f).
$$
The zero-price ready state $A(0)=D(0)=0$ gives $A(f)=D(f)$ just by choosing $g=0$. More generally only a common price offset is allowed. Thus the denominator in $E$ is the multiplier **at the write**, fixed during later propagation and during the scale variation. Replacing it by the current multiplier at every crossing breaks the constraint. With $f=3/16$ and successive multipliers $73.5,74.5$, a crossing against the ready stream then has a path disagreement of $3.10317\cdot10^{-5}$ in $F$. A compensating source would have to carry precisely the missing amount.

## 5. How much of this function is selected?

Consider only the wave part, initially an unknown invariant two-endpoint function $L(k,X)$. Put
$$
W(k,X)=\partial_X L,\qquad D(k,X)=k\partial_k L .
$$
Assume $L$ is $C^2$, $W>0$, and $D$ is strictly increasing with $X$. Use the side isometry variation and require equal gravitational path costs given by $D$. Work on the regular two-dimensional patch with continuous nearby output for all sufficiently small triples, including the symmetric and independently perturbed tests at every claimed radius. The inputs at each pair of multipliers must admit those local tests. A single measured orbit does not give them.

Write $a,b,c,d$ for $X$ on $SL,SR,LN,RN$. For lower and upper multipliers $`i<j`$, denote the profiles by subscripts. The two-route condition is
$$
D_i(a)-D_i(b)=D_j(d)-D_j(c).
$$
For curved targets the joint isometry variation gives the full weighted wedge equation if **all three generators** are tested. For a general weight the rotation fixing the midpoint need not be redundant. Accordingly, in this selection argument require the three symmetry currents to balance, including that rotation. In the plane include translations and rotation. The two-parameter stationary action of section 3 suffices for the selected constant-in-distance weight. We do not infer three weighted equations from two arbitrary variations.

The [R73 component comparison](../../R73/Diamond/README.md) for independent homogeneous $U_S,U_L,U_R$ now gives
$$
W_i(a)W_j(d)=W_i(b)W_j(c).
$$
Take $L,R$ symmetric about $S$ at a tested value $x>0$. Equal path prices and current balance put $N=S$ on the nearby branch. Perturb $S$ slightly toward $L$ and off the line. Then $`a<b`$, $`d<c`$, and all four arguments approach $x$. The product equation is impossible if the two profiles have the same strict sense of monotonicity there.

### A. A continuous family of expansion rates

Suppose every sufficiently close pair of distinct multipliers $`i<j`$ in an interval is allowed. If $\partial_X W(k,x)\ne0$, continuity would give exactly the forbidden pair of locally monotone profiles. Hence $L(k,X)=A(k)X+C(k)$ with $A>0$. The additive part contributes equally on the two routes.

With these weights, the midpoint update has ratio $A(i)/A(j)$. Expansion of the chord squares gives $d-c=A(i)(a-b)/A(j)$. The gravitational equation now requires
$$
\frac{iA'(i)}{A(i)}=\frac{jA'(j)}{A(j)}
$$
on every such pair, by any test with $a\ne b$. Thus the logarithmic derivative is a positive constant $p$ on the interval. Integrating gives
$$
\boxed{L(k,X)=C_0 k^p X+C(k),\qquad C_0>0,\quad p>0.}
$$
Conversely every member satisfies these local tests, since the current and price coefficients have identical time ratios. This classifies an escape from the linear-in-time-factor assumption while retaining the chord shape. The R73 choice $p=1$ follows if the wave multiplier must track the clock's linear multiplier, or if the distance-dependent response is calibrated proportional to $k$ at two distinct levels. This is additional information.

**A separating test.** Set both side fields to the same point $M$ and choose a nonzero short displacement for $S$. Along the common geodesic compare the distances to the midpoint. The predicted ratio is
$$
\frac{S_q(\ell(M,N))}{S_q(\ell(M,S))}=(i/j)^p .
$$
At $i=64.5$, $j=65.5$, exponents 1 and 2 give 0.98473282 and 0.96969874 even when the prices agree at the first level. Absolute error below 0.0075 in the ratio separates them. This presumes calibrated access to target distances and to the two time factors. It is a model discriminator, with no experimental data offered here.

### B. Only three scale levels, with a calibrated response

A different assumption suffices for just two consecutive expansion cells at $`i<j<k`$. Suppose **on a scale interval containing them** the wave response is $`D(t,X)=t\,g(X)`$ with a common strictly increasing $g$. This is a constitutive assumption about continuous variation of the scale. Three sampled response values alone would leave the derivative between them arbitrary.

Integrating in $t$ gives $L(t,X)=t g(X)+b_0(X)$. Thus $W_t=t g'+b_0'$ and no separability in time and distance has been imposed on the current. At a point $x$ where $g'(x)>0$, use the shrinking perturbations above. Subtract the two sides of the product identity and divide by the common positive number $i[g(b)-g(a)]=j[g(c)-g(d)]$. Taking secant limits yields
$$
jW_j(x)W_i'(x)+iW_i(x)W_j'(x)=0.
$$
Only the profiles are differentiated. The output map needs continuity. The same identity holds for $j,k$.

Write $u_t=W_t'(x)=t g''(x)+b_0''(x)$. The two equations imply $u_i u_j\le0$ and $u_j u_k\le0$. Affinity gives
$$
(k-j)u_i u_j+(j-i)u_j u_k=(k-i)u_j^2 .
$$
Thus $u_j=0$, and the positive coefficients in the secant equations give $u_i=u_k=0$. It follows that $g''=b_0''=0$. Points with $g'>0$ are dense by strict increase and the mean value theorem. Continuity completes the argument on the tested interval.

Write $g'=m>0$ and $b_0'=n$. The current ratio $(im+n)/(jm+n)$ must equal the price ratio $i/j$ for unequal costs. Hence $n=0$. After subtracting field-independent terms the only possibility is $mtX$. The short-distance normalization sets $m=r_0^2/2$. This obtains the R73 current and price without assuming the current has a separate time factor. It still uses the variational coupling, three local symmetries, a scale law and a sufficiently rich class of preparations.

### C. One expansion pair actually suffices with collinear tests

There is a shorter, stronger route under the same calibrated response on the interval, if we test all nearby collinear inputs as well. Fix one pair $`i<j`$ and use signed arc coordinates on a target geodesic. Put $L,R$ at $+v,-v$, $v>0$, and $S$ at $y$ near zero. The output $N$ lies on that geodesic at some $z(y)$. Indeed the incoming weighted wedge has only the geodesic plane component. The outgoing weighted combination of $L,R$ is a nonzero vector in that plane. Its wedge with any transverse part of $N$ would have a nonzero transverse component. At $y=0$ the nearby solution is $z=0$.

Define the even functions $G(v)=g(X_q(|v|))$, $B_0(v)=b_0(X_q(|v|))$ and $P_t=tG+B_0$. The path equation becomes
$$
i[G(v-y)-G(v+y)]=j[G(v+z)-G(v-z)] .
$$
At every $v$ with $G'(v)>0$ the implicit function theorem gives $z'(0)=-i/j$. Now shift **both** side points by the same small signed arc distance, holding bottom and top fixed. This is a target isometry along the geodesic. Its stationarity condition is
$$
P_i'(v-y)-P_i'(v+y)+P_j'(v-z)-P_j'(v+z)=0 .
$$
Differentiate along the solutions at $y=0$. It gives
$$
P_i''(v)-(i/j)P_j''(v)=(1-i/j)B_0''(v)=0 .
$$
The tested $v$ are dense. Hence $B_0$ is affine, and evenness with differentiability at the origin forces it to be constant. Smoothness at coincidence matters here. A term proportional to absolute arc length would have a cusp.

We are left with $W_t=t g'$. The independent off-axis perturbations at this **same pair** exclude any point with $g''\ne0$, since the two weights would there be strictly monotone in the same direction. Thus $g$ is affine in squared chord. One expansion ratio, with a full family of on-axis and off-axis probes, suffices. A single diamond measurement does not. The three-level calculation in B is a separate check that uses shrinking off-axis perturbations for its derivative comparison.

## 6. Checks and limits

Run **python -B check.py** with mpmath. The [80-digit calculation](results.txt) varies the actual finite action on one writing cell for all four targets. It checks the four auxiliary derivatives, the two gravitational paths and the absolute determinant of the mixed matrix of derivatives in the four terminal and four auxiliary variables. In the pole chart this determinant is $(2C_V k_+r_0^2)^2(2k_+)$ where $C_V$ is the third coordinate of each side. Removing the term $f\tau$ makes the writing clock derivative $2f$. Removing the extra price makes the scale derivative $-E$.

A separate flat periodic strip has 12 cells sharing 32 distinct edges. All 48 auxiliary derivatives are below $10^{-65}$ in magnitude. The derivative between neighboring clock displacements is $-73.5$, checking that an edge is shared and counted once. These are numerical diagnostics. The proofs of the stationary set and classification are given above.

The [26 Lean statements](Action.lean) cover the scale integral, collinear, secant and three-level algebra, derivative identities, response prices, backward elimination steps, compensation, power-law test and local obstructions. The target geometry, frame incidence, smoothness arguments and the assembly of the full variational proof remain written mathematics. Nothing here establishes physical realization, a path-integral measure, uniqueness among all possible actions or a microscopic origin for the material clock.
