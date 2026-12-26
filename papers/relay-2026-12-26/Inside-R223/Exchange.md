# Which changes of observer preserve a collision record?

**Daniel John Murray · The Bounded Observer · R223 · Main analytical draft**

[Guide](README.md) · [Other species](Common.md) · [Counterexample](Product.md) · [A second test](Triangle.md)

If two observers can trade their roles, can each still reproduce the reactions recorded by the other? It matters what is exchanged. Being able to send a clock to the other observer's motion does not imply that **one and the same** change of description exchanges the two motions and preserves the reaction table.

Here is a conditional reconstruction from that distinction. There is no assumed velocity ball, isotropy, speed ceiling, light signal, particular boost formula or metric. The input still includes additive readings, a regular shell of possible states, informative elastic reactions and a substantive comparison principle for observers.

## 1 · What is in the record?

Use $d\ge2$ independent momentum readings. A particle state $p\in\mathbb R^d$ has additive readings $X(p)=(p,E(p))$. Assume $E$ is $C^5$ on the whole space with positive definite Hessian $H_p$. Labels for distinct incoming particles need only distinguish their slots. Equalities below refer to exact kinematics of separated participants. A closed record includes all changed participants, including apparatus recoil. Unseen energy exchange can defeat the argument.

A comparison is a continuous bijective relabelling $f$ of this one-particle table, applied separately to every slot. The observer can compare elastic records

$$
 X(p)+X(q)=X(r)+X(s).
$$

Require these equalities to survive the comparison. It is enough to have this on a neighbourhood of every momentum for reactions within that neighbourhood. Even a dense subset of the local elastic relation suffices by continuity. An apparatus that only detects forward transmission or permutations of the same two states usually does not have this coverage.

Fix a reference preparation $a$. A **swap** of $a$ and $p$ is a comparison sending $a$ to $p$ and $p$ to $a$. Its square need not be identity on the other states. Assume swaps are available in the following sense.

* In each of a set of directions $k$ at $a$, there are points $p_n=a+t_n k+o(t_n)$, $t_n>0$ tending to zero, admitting swaps. A different global comparison is allowed for every $n$.
* The rays positively span the tangent space. In particular the origin is interior to their convex hull after positive normalizations.
* They determine the trace-free cubics for $H_a$. Precisely, a symmetric three-tensor with zero contraction in two slots by $H_a^{-1}$ that vanishes on $(k,k,k)$ for all those rays is zero.

All small swaps near one reference suffice. In three dimensions **seven** suitably chosen rays suffice. [Product](Product.md) exhibits seven and explains how six can fail. These are directions with arbitrarily short comparisons and a common reaction table. Seven individual collision events do not suffice.

Finally assume each of these comparisons preserves a specified closed reaction of this species with **unequal** positive numbers of incoming and outgoing particles and equal totals of $X$. A separate such reaction for each comparison would suffice too. This last condition can instead be replaced by a subquadratic growth test if one allows unknown offsets.

## 2 · Result

With the unequal counts, the energy is necessarily

$$
 \boxed{E(p)=\alpha\cdot p+\sqrt{m^2+p^T Gp},\qquad m>0,\quad G=G^T>0.} \tag{1}
$$

Thus a finite limiting velocity ellipsoid follows. Choosing momentum coordinates to express $G$ as the identity is optional. If there is a global lower bound, $\alpha^TG^{-1}\alpha\le1$, with strict inequality for a finite minimum. We use the term mass for $m$ in the energy units and drift convention of (1). An overall tilt of the energy by a multiple of momentum cannot be fixed by collisions alone.

Without the unequal counts, a strictly convex quadratic or a shifted version of (1) is possible. Growth $E(tk)=o(t^2)$ along any single nonzero ray excludes the quadratic. The remaining offsets are an energy constant and a shift of the momentum origin. The proof below also implies the balanced triple test of R222 for the massive branch. Its interference requirement is absent from the premises here.

## 3 · Why a relabelling becomes affine

This step uses the classical idea of collision invariants. Compare [Spohn, Collisional Invariants for the Phonon Boltzmann Equation](https://arxiv.org/abs/math-ph/0605069), for a different domain and assumptions. We give the local argument to make the regularity requirement explicit.

For each scalar component $h$ of $X\circ f$, $h(p)+h(q)$ is constant on fibres of $(p+q,E(p)+E(q))$ in a small common ball. Write $v=\nabla E$. The map to totals is a submersion off the diagonal since $v(p)\ne v(q)$ there. Tangent derivatives of the constant-on-fibres function vanish. This gives, with the wedge denoting all antisymmetric pairs of components,

$$
 (v(p)-v(q))\wedge(\nabla h(p)-\nabla h(q))=0. \tag{2}
$$

Initially take derivatives in the weak sense. In submersion coordinates the continuous sum depends only on the totals. Approximate that function of totals locally uniformly by smooth functions and pass the first derivative identity against compactly supported tests. The tangent fields have coefficients $v_i(p)-v_i(q)$ multiplying $\partial_{p_j}-\partial_{q_j}$ minus the expression with $i,j$ exchanged. This proves (2) without differentiability of the relabelling.

Fix a smaller ball for $p$. Average (2) in $q$ against a unit-integral smooth bump supported away from that ball within the common chart. In terms of the corresponding averages $b=\bar v$, $c=\overline{\nabla h}$, $D=\overline{v\wedge\nabla h}$, it reads

$$
 (v(p)-b)\wedge\nabla h(p)=v(p)\wedge c-D .
$$

Subtract the equations for two bumps. Since the velocity map is locally open, the differences of the $b$'s can be chosen to span all directions. The map from a vector to its wedges with these differences is injective for $d\ge2$. Solving this constant linear system gives $\nabla h=A v+B$ with constant matrix and vector on the smaller ball. In particular the derivative is continuous and (2) now holds pointwise. Every sufficiently small vector $z$ is a velocity difference, so $z\wedge Az=0$. Applying this to basis vectors and their sums gives $A=\lambda I$. Integration yields $h=\lambda E+B\cdot p+c_0$. On overlapping balls the coefficients coincide by strict convexity. Connectedness gives the global conclusion

$$
 X(f(p))=L X(p)+b . \tag{3}
$$

The graph affinely spans the ambient space. Surjectivity makes $L$ invertible. In particular inverse relabellings preserve all elastic incidences. No global smoothness or linearity of the comparisons was postulated.

## 4 · What an exchange forbids

Define the excess above a tangent plane and its normalized version by

$$
 D_p(q)=E(q)-E(p)-v(p)\cdot(q-p),\quad
 s_p=(\det H_p)^{-1/(d+2)},\quad B_p(q)=s_pD_p(q).
$$

Here determinants use any one volume convention. A change in that convention rescales all $B$ equally. Strict convexity makes every off-diagonal excess positive.

Let $n_p=(-v(p),1)$ denote the conormal. By (3), $n_{f(p)}L=\lambda_p n_p$, with $\lambda_p>0$ by the signs of the excesses. Differentiating twice on the graph gives $J_p^T H_{f(p)} J_p=\lambda_p H_p$ for $J_p=df_p$. In graph tangent bases completed by the vertical vector, $|\det L|=|\det J_p|\lambda_p$. Consequently

$$
 B_{f(p)}(f(q))=|\det L|^{2/(d+2)}B_p(q). \tag{4}
$$

For a swap the same factor acts in both directions between its endpoints. It is positive and its square is one. Thus every generating comparison has $|\det L|=1$ and at its exchanged pair $B_a(p)=B_p(a)$. Every product and inverse preserves $B$ everywhere.

## 5 · From small exchanges to a global result

Let $\mathcal G$ be the closure in the affine group of the group these comparisons generate. It preserves the graph since both each map and its inverse are limits of maps preserving the closed graph. Its orbit of $a$ is closed. Here are the details needed for that claim.

If $g_n a$ converges in momentum space, the images of every fixed state $q$ are bounded. Their excess from $g_n a$ is bounded by (4) and continuity of $s$ on a compact neighbourhood. Uniformly for a base point in a compact set, tangent excess grows at least linearly beyond unit distance. Indeed take the positive minimum at unit displacement by compactness and use convexity on each ray. Apply this bound to $d+2$ affinely independent graph points. Their images bound all entries of the affine maps. A convergent subsequence has invertible limit since absolute determinants are one. This proves closedness.

If the orbit were proper, take a point outside and a nearest orbit point $x$ in an arbitrary coordinate norm induced by an inner product. Expanding the squared distance shows that all one-sided limiting directions of the orbit at $x$ lie in a single closed half-space through zero. But some $g$ sends $a$ to $x$. Its invertible derivative transports all our positively spanning directions to that point. This is impossible. Thus the orbit is the entire graph. The inner product in this compactness argument supplies no physical geometry.

Write $C_p=D^3E(p)$ and define the cubic tensor $T_p$ by its diagonal values

```math
 T_p(k,k,k)=C_p(k,k,k)+3\,d\log s_p(k)\,H_p(k,k).
```

It is trace-free because $d\log\det H$ contracts $C_p$ with $H_p^{-1}$, and the trace of the three symmetrized terms adds $(d+2)d\log s_p$. Taylor expansion gives

$$
 B_p(p+h)-B_{p+h}(p)=-\tfrac16 s_p T_p(h,h,h)+O(|h|^4).
$$

This vanishes for every swapped pair. Divide by $t_n^3$ and use the directional test to get $T_a=0$. The difference in the last display is invariant under $\mathcal G$ by (4). Taking its third-order term transports that zero to every point in the orbit. No small exchange assumption at a second laboratory is required.

## 6 · Integrate the forced equation

For clarity we include the graph argument that also appears in R222. Vanishing of this cubic is closely related to the classical Pick–Berwald characterization of quadrics. See [Cubic Form Theorem for Affine Immersions](https://archive.mpim-bonn.mpg.de/id/eprint/3879/1/preprint_1986_66.pdf).

Use subscripts for coordinate derivatives. The tensor equation is
$\partial_k(s H_{ij})=-s_i H_{jk}-s_j H_{ik}$. Differentiate in $l$, exchange $k,l$ and contract the resulting equality in $j,k$ with $H^{-1}$. Symmetry of the third derivatives cancels their terms. One obtains $`d\,s_{il}=\mathrm{tr}(H^{-1}s'')H_{il}`$ where $d$ is the dimension. Thus $s''=\mu H$. Commuting third derivatives gives $\mu_k H_{ij}=\mu_i H_{kj}$. Rank at least two makes $\mu$ constant. Therefore $s=\mu E+\ell\cdot p+c$.

If $\mu<0$, $s$ is positive and strictly concave on every full line, impossible by the tangent bound. At $\mu=0$ the positive affine $s$ is constant and $E$ is a positive-Hessian quadratic. At $\mu>0$, $D^3(s^2)=0$ by the same cubic identity, while $`(s^2)''=2s\mu H+2\,ds\otimes ds`$ is positive definite. Complete the square and use the strictly positive minimum of $s$. This yields

```math
 E(p)=\beta+\alpha\cdot p+\sqrt{m^2+(p-p_*)^T G(p-p_*)}.
```

## 7 · One unequal count removes both ambiguities

For an observed reaction with equal totals and different counts, inserting (3) leaves the count difference times $b$ equal to zero. Thus $b=0$ for each generator and for the closed group.

In the quadratic case the momentum component of $LX$ cannot involve $E$. Otherwise substituting into the positive quadratic gives a nonzero fourth-degree term, while the energy component has degree at most two. Every map then fixes momentum zero, contradicting transitivity.

In the square-root case use coordinates $Y=(E-\alpha\cdot p,G^{1/2}p)$ and $`c=(\beta,G^{1/2}p_*)`$. The shell is $c+mU$ for $[U,U]=1$, $U^0>0$, with $[U,V]=U^0 V^0-\mathbf U\cdot\mathbf V$. Every linear graph automorphism fixes $c$ and preserves this Lorentz form. To see this, a degree at most two polynomial vanishing on the future unit hyperboloid must be a multiple of $[U,U]-1$. Substitute $U^0=\sqrt{1+|\mathbf U|^2}$, reduce its square, and square the remaining equation. Unique factorization and the nonsquare irreducible polynomial $1+|\mathbf U|^2$ force both remaining coefficients to vanish. Apply this fact to the pulled-back defining polynomial. Its unique centre is preserved, and evaluation at that centre fixes the multiplier at one. Time orientation follows from preservation of the sheet.

If $c\ne0$, the function $U\mapsto[c,U]$ would be constant on the transitive orbit, which is impossible. This proves (1).

## 8 · Sufficiency and limitations

Conversely on (1) there is a linear comparison exchanging any two states. In the displayed coordinates use reflection across the Lorentz-orthogonal complement of their spacelike difference, which fixes their timelike sum. This preserves every additive reaction equality. A kinematically possible example of unequal count is two opposite momenta each of untilted energy $3m/2$ converting to three particles at rest. Whether an interaction allows it is an additional question. Conservation of a species charge can forbid this channel. Any unequal positive counts with a physically available channel work.

This proof replaces a frequency or phase condition with a condition on records under a change of observer. It does not deduce the availability of swaps from bounded memory. The [product shell](Product.md) has ample ordinary communication kinematics and transitive relabellings but an obstruction to the last swap. [Common](Common.md) shows how a single mixed exchange can propagate the result beyond the reference species.
