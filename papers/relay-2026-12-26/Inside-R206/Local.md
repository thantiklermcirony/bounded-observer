# Preparing and reading records in separate spacetime rooms

**Daniel John Murray · The Bounded Observer · R206 · 26 December 2026**

[Guide](README.md)

Counting momenta can miss a relative phase. An abstract projector on outgoing waves could read that phase, but its physical localization needs proof. Here we construct a binary effect in a bounded region of the original local theory. Different readers can use mutually spacelike regions. The same argument gives preparation by local unitaries with no conditioning on success.

## 1 · Setting and result

Take a massive local theory in one spatial dimension with a neutral scalar shell of mass $m>0$, allowing finite multiplicity. Use the convention $U(t,x)=e^{i(tH-xP)}$, vacuum $\Omega$ and $\alpha_{t,x}$ for conjugation by $U(t,x)$. Assume isotony, translation covariance, ordinary commutation at spacelike separation, a unique invariant vacuum cyclic for the global algebra, and joint spectrum consisting of the vacuum, the positive shell $\omega(p)=\sqrt{m^2+p^2}$ and the region at and above the two-particle threshold. These are sufficient hypotheses in [Dybalski and Gérard, §2.1](https://arxiv.org/pdf/1308.5187#page=6). We use their [transfer rule (2.4)](https://arxiv.org/pdf/1308.5187#page=7) and [Haag–Ruelle construction, Lemma 6.4, Theorem 6.5 and Proposition 6.6](https://arxiv.org/pdf/1308.5187#page=18). For the scalar factorizing model see also [Lechner, equations 6.129–6.130](https://arxiv.org/pdf/math-ph/0601022#page=33) for the incoming and outgoing conventions. No asymptotic completeness is needed for this local statement.

Use local von Neumann algebras so the initial compact translation averages below are available as weak integrals. Choose finitely many disjoint velocity intervals with positive gaps between their closures. Velocity is $\tanh\theta$ for rapidity $\theta$. Call each such interval a cell. In cell $l$ choose finitely many orthonormal one-particle vectors $u_{l,a}$ supported compactly inside it. Different alternatives $a$ may use **the same velocity packet in different species**. Each cell is empty or contains one of its alternatives. The finite code has one orthonormal basis vector per occupation pattern. A reader may use multiple cells, provided its cells fit inside a common open interval $J_j$ with closure disjoint from the other readers and source. Under the incoming or outgoing scattering isometry $V_\pm$ each pattern maps to the corresponding scattering vector. Orthogonality and the unit normalization of the symmetric products follow from the disjoint cells and orthonormal alternatives. The empty pattern maps to $\Omega$.

**Result.** For any positive tolerance and fixed finite code, each reader's logical unitaries and binary projective measurements can be approximated on the code by local unitaries and binary effects at sufficiently early or late finite time. The approximation is uniform on the unit sphere of the code, including entangled inputs. The readers' double cones are bounded and mutually spacelike at each such time. They can grow with time, accuracy and the number of packets.

This needs access to the local field algebra in which the indicated vectors are reachable and the phase comparisons are allowed. A restriction to separately conserved charges or a smaller observable algebra can invalidate the premise. The finite code uses a tensor product of occupation labels. The proof imposes no tensor factorization on local field algebras.

## 2 · The vacuum and one-particle identities

First use modes drawn from the following dense family. Suppress the indices. Let $C$ be a bounded local operator smooth in norm under translations. Such operators suffice by averaging local operators against smooth compact approximate identities, enlarging their regions slightly and converging strongly to the originals. Choose a Schwartz function $b$ with smooth compact Fourier support in a closed neighborhood $D$ of a compact shell patch, using $`\widehat b(E,p)=\int b(z)e^{i(Ez^0-pz^1)}\,dz`$. In each cell use a common $D$ for all alternatives. Require $D$ inside the positive timelike cone, meeting the spectrum only on the isolated shell and satisfying

```math
 (D-D)\cap\mathrm{Sp}\, U\subseteq\{0\}.
```

Indeed differences of distinct points on one massive shell are spacelike. The compact set of differences of the unthickened patch misses the closed nonvacuum spectrum by a positive coordinate distance. A small thickening works. For a smooth compact momentum envelope $a$ define

```math
 f(t,x)=\frac1{2\pi}\int a(p)e^{i(px-\omega(p)t)}\,dp,\qquad
 B(t)=\iint f(t,x)b(z)\,\alpha_{(t,x)+z}(C)\,dx\,dz .
```

The transfer of $B(t)$ lies in $D$ and $B(t)\Omega=a(P)\widehat b(H,P)C\Omega$ is independent of $t$. Given a target vector choose $\widehat b$ and $a$ equal to one on its support, keeping the velocity support of $a$ inside the cell. Global cyclicity and directedness of bounded regions give local $C$ whose vacuum vector approximates the target before this bounded spectral cutoff. Approximate the whole orthonormal list, then orthonormalize within each cell by finite linear combinations, using those combinations on the operators too. This yields exactly orthonormal vacuum vectors as close to the targets as desired. For now take $u_{l,a}$ to be these vectors, with the letter $a$ again indexing alternatives.

The transfer rule and uniqueness of the vacuum imply, in each cell,

```math
 B_{l,a}(t)^*\Omega=0,\qquad
 B_{l,a}(t)^*B_{l,b}(t)\Omega=\delta_{ab}\Omega .
```

The second vector lies over $D-D$ and its vacuum coefficient is the indicated inner product. No commutation between alternatives in the same cell is needed.

## 3 · Strictly local approximants

Write $q=|t|$. Call an error rapid when it is $O(q^{-k})$ for every fixed $k>0$, with constants allowed to depend on the entire finite packet list. Enlarge the compact velocity supports within each cell to a common closed interval strictly inside it. Retain only $x/t$ in that interval and $|z^0|+|z^1|\le \rho q$ for small fixed $\rho>0$. Write $c_{l,a}(t)$ for these cut-down operators, including the same finite linear combinations as above.

If the retained velocity interval has midpoint $v$ and half-width $w$, its translates lie in a double cone centered at $(t,tv)$ of radius $wq+R+\rho q$ plus small slack in the norm $|z^0|+|z^1|$. Here $R$ bounds the initial localization radii. Choose $\rho$ less than one quarter of the minimum positive velocity margin to the cell boundaries. For large $q$ the cones of distinct cells have disjoint closed base intervals at time $t$, so are spacelike separated. Each reader's cones fit together in a larger bounded double cone with base inside $t J_j$. These larger cones for different readers are spacelike separated too. This works for either sign of time.

The following estimates control products whose operator norms can grow with $q$.

* The spatial $L^1$ norm of $f(t,\cdot)$ is $O(q^{1/2})$. Inside the retained interval use Plancherel and Cauchy–Schwarz. Outside, put $y=x/t$ and integrate by parts $k$ times using $y-\omega'(p)$ bounded away from zero on the support. Each step contributes $q^{-1}$ and an additional $O(|y|^{-1})$ at large $|y|$. The spatial tail is $O(q^{1-k})$ for $k\ge2$. The discarded $z$ integral is rapid by Schwartz decay.
* Thus each $B_{l,a}(t)$ and $c_{l,a}(t)$ has polynomially bounded norm and their difference is rapid in operator norm. The estimates apply to adjoints. For $\dot B_{l,a}(t)$ replace $(a,b)$ in the integral by the two terms $(-i\omega a,b)$ and $(a,-\partial_0 b)$, moving the time translation onto the kernel. Cut down those integrals separately, avoiding any moving-boundary derivative. All commutators between distinct cells, including adjoints and these derivatives, are rapid by locality of the cut-down integrals.
* For a product with one creator per occupied cell acting on the vacuum, each term of its derivative is rapid. Commute the differentiated creator to the right, where $\dot B_{l,a}(t)\Omega=0$. The remaining factors have polynomial norms. Integration to the relevant time infinity gives rapid convergence to the scattering vector. Replacing each creator by its $c_{l,a}(t)$ preserves that rate.

For the special modes, write $V_t$ for the linear map from the finite code sending each occupation pattern to its product of cut-down creators on $\Omega$. Then $`\|V_t-V_\pm\|`$ is rapid as $t\to\pm\infty$ by the finite number of columns. For arbitrary target modes the initial replacement in §2 introduces a separate error, made arbitrarily small before taking large $q$. Indeed the scattering isometry and telescoping the finite products of normalized modes bound each column error by the sum of its one-particle errors.

## 4 · Logical operators without leakage from double creation

In one cell omit $l,t$ and put

```math
 N=\sum_b c_b c_b^*,\qquad W_a=c_a(1-N).
```

On $V_t$ the operator $N$ acts as zero on an empty cell and as identity on an occupied cell, up to rapid errors. To see this, commute spectator creators in other cells past these localized operators. Use §2 with $B$ replaced by $c$ at rapid cost, obtaining $`c_a^*\Omega\simeq0`$ and $`c_a^*c_b\Omega\simeq\delta_{ab}\Omega`$. The symbol $\simeq$ here allows a rapid vector error. Multiplication by any fixed number of polynomially bounded factors preserves it. Therefore

```math
 W_a V_t \simeq V_t |a\rangle\langle0|,\qquad
 W_a^* V_t \simeq V_t |0\rangle\langle a|
```

in operator norm from the code, with the other cells understood as spectators. The factor $1-N$ suppresses the unwanted creation of a second particle in an already occupied cell. It need not be a projection on the field Hilbert space.

The remaining logical matrix units are represented by $`W_aW_b^*`$ and $1-N$ for $|a\rangle\langle b|$ and $|0\rangle\langle0|$. Products over a reader's cells realize their tensor products. For example a species interference measurement between $a,b$ in a single occupied cell uses the off-diagonal $`W_aW_b^*`$ and its adjoint. For a reader with two distinct cells $f,g$, $K=W_f W_g$ takes the empty pattern to the pair. The operator $`e^{i\theta}K+e^{-i\theta}K^*`$ has approximate eigenvalues $\pm1$ on $(|00\rangle\pm e^{i\theta}|fg\rangle)/\sqrt2$. This second option requires phase access between different occupation numbers.

Any fixed Hermitian reader matrix $M$ thus has a self-adjoint realization $D_t$ by linear combination and symmetrization, satisfying

```math
 \|D_t V_t-V_t M\|=O(q^{-k})
```

for every $k$, with $`\|D_t\|`$ at most polynomial. This argument also applies to a finite set of spectators and all their superpositions. The norm of $D_t$ on arbitrary field states need not be close to the norm of $M$.

## 5 · Bounded readout and deterministic preparation

For a logical binary projector $P$ put $M=2P-I$. Use the local positive contraction

$$
 E_t=\frac12\left(I+\frac{2D_t}{I+D_t^2}\right).
$$

Its spectrum lies in $[0,1]$. For a logical eigenvector $\xi$ of $M$ with eigenvalue $s=\pm1$, the weight of the wrong outcome on $V_t\xi$ is at most $`\|(D_t-sI)V_t\xi\|^2/2`$. This follows by spectral calculus from $`(1-s\,2x/(1+x^2))/2=(x-s)^2/(2(1+x^2))`$. Hence $E_t V_\pm$ approaches $V_\pm P$ in norm on the finite code. Indeed the effect error in norm on either eigenspace is bounded by the square root of the wrong weight since each effect is a contraction. Pass first from $V_t$ to $V_\pm$ for the special modes, then include the mode replacement tolerance. The same estimate for the square roots of the correct and wrong effects follows from $(1-\sqrt{x})^2\le1-x$ for $0\le x\le1$. Thus an ideal square-root instrument can also leave the correctly read state close to its input on an eigenstate.

For any desired logical unitary choose a Hermitian $M$ with that unitary equal to $e^{-iM}$. Use $e^{-iD_t}$ in the reader's algebra. Differentiating $e^{-i(1-r)D_t}V_t e^{-irM}$ for $0\le r\le1$ gives

```math
 \|e^{-iD_t}V_t-V_t e^{-iM}\|\le\|D_tV_t-V_t M\| .
```

Thus local unitary preparation from the vacuum suffices for arbitrary independent input vectors in the cells grouped by room. For instance a vacuum-to-pair rotation through $\pi/4$ uses the logical Hermitian matrix represented by $`i\pi(e^{i\theta}K-e^{-i\theta}K^*)/4`$. Finite products of room unitaries have errors bounded by the sum of the separate errors. All are in the incoming rooms for large negative time. The subsequent collision needs no inserted logical operation.

**Energy of preparation.** For fixed special modes this convergence on the vacuum also holds in the norm $`\|\psi\|+\|H\psi\|`$. To check it, note that $B,c$ have polynomial bounds on $[H,B],[H,c]$ by replacing the underlying smooth $C$ with $[H,C]$. The difference of commutators is rapid by the same tail estimates. Products of uncut operators and adjoints on the vacuum have a common bounded energy support for each fixed finite list, by repeated transfer with the fixed compact sets $\pm D$. The same holds for their scattering limits when present. Thus the rapid uncut vector estimates also hold after applying $H$. Cutting down changes them by rapid errors in this norm by the commutator estimates and the product rule. In particular $(D_tV_t-V_tM)\xi$ is rapid in this norm uniformly on unit code vectors. The exponential $e^{-irD_t}$ preserves the domain of $H$ and has commutator norm at most $`|r|\|[H,D_t]\|`$ by differentiating its norm-smooth time translates. This is polynomial for $|r|\le1$, enough in the integrated estimate above. General mode replacements within the fixed compact patches have a common energy bound on their scattering vectors. Hence the prepared state's mean energy can approach that of the intended incoming state. This controls the state, with no bound on the cost of building, timing or powering the preparing apparatus.

## 6 · Combining errors

For one bit value let $F_j$ be each reader's local effect for its correct answer, and $F=\prod_j F_j$. They commute by spacelike separation. On an ideal outgoing code vector with deterministic answers the failure weight $r$ of $I-F$ is bounded by the sum of individual errors, since $I-F\le\sum_j(I-F_j)$. No independence assumption is needed. All these errors can be made arbitrarily small at fixed finite packet count. If the actual normalized outgoing vector differs from the ideal one by at most $\delta$ in norm, the joint failure probability is at most

$$
 \left(\sqrt r+\delta\right)^2
$$

by the triangle inequality for the contraction $\sqrt{I-F}$. The displacement $\delta$ can include the incoming preparation error, carried forward by unitary dynamics, and the deviation of the scattering phase from the target. This bound avoids charging a single global state error once per reader.

The retained integrals can be approximated at each finite time by finite sums of local translates within the same enlarged regions. Norm continuity on compact integration domains suffices, with the same argument for the commutators using smooth $C$. The required tolerance may depend strongly on the packet list and time. The result establishes availability in a local algebra under the stated control assumptions. It does not supply a microscopic detector design, a uniform room size, an external phase reference for free, or a mechanism for spontaneously preparing the input state.
