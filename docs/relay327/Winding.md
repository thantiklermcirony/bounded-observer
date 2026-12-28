[R331](README.md) · [R327–R333](../../papers/relay-2026-12-28c/README.md) · [Archived source](../../papers/relay-2026-12-28c/Inside-R331/Winding.md) · [Rebuild these reading pages](build.py)

# The same shape with two different speeds

**Daniel John Murray · The Bounded Observer · R331 · 28 December 2026**

[Overview](README.md) · [The finite spectral test](Tones.md) · [An equilibrium with equal speeds](Flat.md) · [Verification](../../papers/relay-2026-12-28c/Inside-R331/Checks.md)

## 1. What is supplied?

Take a finite connected graph drawn cellularly on an oriented torus. Each face is a disk. Form its dual by putting one site in each face and joining sites across the edges. Fix the same two oriented primitive cycles forming a homology basis of intersection number one for both fields. A change of this basis must act on both. The two directions are topological winding counts. They need no lengths or right angles.

Write $V,E,F$ for counts. Let $B,D$ be the edge-by-vertex incidence of the original graph and the edge-by-face incidence of the dual. Orient the dual edges by positive crossing. Closed boundaries give $B^tD=0$. Put $C=\mathrm{diag}(c_e)$ with $c_e>0$. Give the two scalar fields stiffnesses $B^t C B$ and $D^t C^{-1}D$. Put arbitrary positive diagonal masses on the two sets of sites, with sums $M_P,M_D$. Use linear, second-order, lossless wave motion in a common time. Overall squared-frequency factors $a,b>0$ may multiply the two stiffnesses respectively.

These hypotheses are substantial. The common clock, the torus, scalar fields, reciprocal weights, and the identification of crossings are all inputs. No claim here identifies either field with a physical photon.

## 2. Cost of a winding

Choose columns $W$ of closed integral edge differences with unit periods, so $D^t W=0$. For winding vector $p$ define

$$
p^tG p = \min_{\phi} (Wp+B\phi)^t C(Wp+B\phi).
$$

The minimizing differences are $Hp$ with $D^t H=0$ and $B^t C H=0$. The potential is unique modulo a constant. Changing representatives by a gradient only changes the minimizing potential. Thus $G=H^t C H$ is positive definite. Define $`G_*,H_*`$ in the same way on the dual with $C^{-1}$.

**Claim.** With $d=\det G$,

```math
G_* = G/d,\qquad d = \left(\prod_e c_e\right) \frac{\tau_{1/c}(D)}{\tau_c(P)} .
```

Here $\tau$ sums the products of edge weights over spanning trees. This uses established period-matrix theory. The determinant formula is [Lam, Lo and Yuen, Corollary 1.5](https://arxiv.org/pdf/2506.02317). See also [Lam, Theorem 1.2](https://arxiv.org/abs/2203.03846). We include the details connecting conventions.

**Proof of shape.** The two harmonic subspaces are interchanged by multiplying by $C$ or $C^{-1}$, with orientations taken into account. The crossing sum $`H^tH_*`$ is the skew matrix $J$ with off-diagonal entries $1,-1$, up to sign. To see this, represent each integral cocycle by a signed line on the opposite graph crossing its edges with the given multiplicities. Closure makes the line a cycle. Exact changes pair to zero by summation around its boundary. The dot product counts signed intersections of the two cycles. The two unit period classes have intersection one, each with itself zero. Extend by linearity over the reals. Hence $`H_*=\pm CHG^{-1}J`$. For a two by two symmetric matrix,

```math
G_* = J^tG^{-1}J = G/\det G .
```

The last equality is special to two period coordinates. This argument gives no analogous universal scalar in higher dimension.

**Proof of count.** Delete one column each from $B,D$ to give $B_0,D_0$. The columns of $X=[B_0,W]$ are an integral basis of the integer kernel of $D_0^t$. Indeed subtract the periods of an integral cocycle using $W$ and integrate the remaining zero-period differences along paths to get an integer potential. A dual spanning tree gives a unit minor of $D_0$. Consequently maximal minors of $X$ and complementary maximal minors of $D_0$ agree in magnitude. Explicitly, order the rows so that a tree block of $D_0$ is at the bottom and use its inverse over the integers to make $D_0$ into $[A;I]$ in block row notation. A kernel basis is then $[I;-A^t]$. Expanding the identity rows proves the complementary-minor assertion. Changing integer bases preserves it.

Eliminating the potential columns in $X^t C X$ gives the Schur complement $G$. Cauchy–Binet and the tree formula for the reduced Laplacian now give

```math
\tau_c(P)\, d = \det(X^t C X)
 = \det C\, \det(D_0^t C^{-1}D_0)
 = \det C\, \tau_{1/c}(D).
```

The tree formula here follows from the same expansion since an incidence minor is zero off trees and has magnitude one on trees.

## 3. What a wave sees

Impose a phase $`e^{it(Wp)_e}`$ on the head of each oriented bond in the incidence matrix, and the analogous phase on the dual. This defines the Bloch problem of the periodically repeated room or, equivalently, a family of finite twisted boundary problems. In this paragraph $t$ is a small winding parameter. Take the lowest generalized eigenvalue with the given mass matrix.

At zero the eigenvector is constant and the eigenvalue is simple. Finite Hermitian perturbation theory gives a smooth branch near zero. Normalize the leading vector to all ones. In the first-order correction, the real part contributes only a nonnegative gradient cost and the imaginary part gives exactly $Wp+B\phi$. Minimizing this quadratic term is necessary by the Rayleigh principle and sufficient by using the minimizing potential as a trial vector. The leading mass denominator is $M_P$. Complex conjugation reverses the twist and leaves the eigenvalue unchanged, so odd powers vanish. Thus

```math
\omega_P^2(tp)=a\,t^2 p^tGp/M_P+O(t^4),\qquad
\omega_D^2(tp)=b\,t^2 p^tGp/(dM_D)+O(t^4).
```

The ratio of the two squared acoustic slopes in **every** nonzero direction is

```math
\mathcal R=(a/b)\,k,\qquad k=(M_D/M_P)\,d.
```

A common change of period coordinates alters both quadratic forms together. A common clock change multiplies both squared frequencies by the same number. Neither removes $\mathcal R$. The two angular responses are proportional, however anisotropic each one is. The factor $b/a=k$ gives equal acoustic speeds. It need not give equal dispersion away from zero. There is no strict statement of zero propagation outside a cone on the finite graph.

## 4. Why six is the floor for unit triangulations

Assume from here a simplicial triangulation of the torus with unit conductances and unit mass per site. Then $F=2V$, so $k=2d$. Let $T=d^{1/4}G^{-1/2}$. The determinant of $T$ is one. Integrate the edge rows of $HT$ on the universal cover, and extend across each triangle by affine interpolation. This is an auxiliary drawing used to prove an inequality. It was not used to define the wave operator.

The periods are the rows of $T$, so the map to the torus with these periods has degree one. Its total signed area is one, even if triangles overlap. The sum of squared edge lengths is $\mathrm{tr}(T^tGT)=2\sqrt d$. Each edge belongs to two faces. For a face with sides from one corner $u,v$, write $S=|u|^2+|v|^2+|u-v|^2$. Then

```math
S-2\sqrt3\,\det(u,v)=2|v-R_{60}u|^2 ,
```

where $R_{60}$ is rotation by positive sixty degrees. Sum with consistent orientation to obtain the exact excess

$$
4(\sqrt d-\sqrt3) = 2\sum_f |v_f-R_{60}u_f|^2 .
$$

Hence **$k\ge 6$**. Equality makes all faces positively equilateral. A collapsed face would force collapse across each shared edge and contradict degree one. The angle sum at each vertex is a positive multiple of $2\pi$, so every degree is at least six. The average is six, hence all are six. Conversely, equilateral faces at all degrees six give a flat torus. The developed edge vectors are harmonic since the six neighboring vectors sum to zero. Normalize the period area to one. The cost is $2\sqrt3$ by the face identity. Since any area-one period transform costs at least $2\sqrt d$ by the arithmetic-geometric mean inequality, this gives $d\le 3$, proving equality.

[Eight Lean statements](../../papers/relay-2026-12-28c/Inside-R331/Angle.lean) include the local identity and the aggregate implication given the two sums. The topology, harmonicity and equality classification above remain written mathematics.

## 5. There is no universal upper value

Put a new vertex in every triangle and connect it to all three corners, retaining every old edge. Give every new edge the same unit conductance. For old values $x,y,z$, minimize the three added costs over the new value $w$. The minimum is one third the sum of squared boundary differences, at the mean. The calculation uses a local lift on each triangular disk, so it preserves both winding periods. Each old edge is counted twice. Consequently $G$ becomes $5G/3$, the mass ratio stays two and $k$ is multiplied by $25/9$ at each subdivision. Starting at six gives $50/3$ after one step. Iteration is unbounded. Vertex degrees can grow in this construction.

The value near seven is a property of the particular sampling scheme. It cannot be read off just from six neighbors on average.
