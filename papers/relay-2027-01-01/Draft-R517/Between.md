# What happens between two readings?

**R517 · Sharp interpolation theorem · [Three-record theorem](Three.md) · [Lean path estimate](Arc.lean) · [Code](path_test.py) · [Checks](path_test.txt)**

A clock that agrees at every third reading can be completely wrong about what happens in between. Here the observer can test a proposed refinement using only how often neighboring records agree. The finest conclusion needs a further extremum. It is an experimental condition, not a consequence of the three-record observation alone.

## 1. A counterexample before a rule

Use three mutually orthogonal real two-dimensional blocks. One unitary moves block 1 to block 2, 2 to 3, and 3 back to 1 with a rotation by $60^\circ$ on state vectors. On real pure-state projectors this last rotation turns their disk coordinates by $120^\circ$. Start in the first block. Every three steps the successive coarse records form exactly the trine of the main theorem. At every single step the consecutive states are orthogonal. Their mean comparison sign is zero.

The smooth planar rotation by $40^\circ$ in disk coordinates at every fine step gives the very same coarse readings. Its single-step mean sign is about 0.883022. Both models are ordinary finite quantum systems. They can even be embedded in the same carrier. The coarse data cannot select between them.

## 2. A variational problem stated in observations

Let $x,y,z$ form an exact trine and $c=(x+y+z)/3$. Insert $k-1$ arbitrary normalized records between $q_0=x$ and $q_k=y$ for $k\ge2$. They can lie anywhere in the physical cone. For each adjacent pair take the true comparison mean of independent preparations. Set
$$
S(q)=\sum_{i=0}^{k-1}G(q_i,q_{i+1}),\quad
\theta=2\pi/(3k),\quad r=\cos\theta,\quad s=\cos(\pi/k).
$$
There is a unique maximizing path $p_i$ in the full model. It is the shorter circular arc on the trine disk with equal angle $\theta$ per step. More precisely,

```math
\boxed{\quad \frac{k(1+r)}2-S(q)\ \ge\ (r-s)\sum_{i=1}^{k-1}\|q_i-p_i\|_G^2 .\quad}
```

The coefficient is strictly positive. The bound is sharp even if orthogonal directions outside the disk are available. A common mixture of contexts with the same path labels preserves the inequality with an expectation on the right. If the circumstances sampled for each edge differ, that pooling step has to be independently justified.

| Fine steps per coarse step | Largest average mean sign | Corresponding plus frequency |
|---:|---:|---:|
| 2 | 0.750000 | 0.875000 |
| 3 | 0.883022 | 0.941511 |
| 4 | 0.933013 | 0.966506 |
| 6 | 0.969846 | 0.984923 |

For two steps the unique midpoint is $m=2c-z$. The full bound specializes to $`\|q_1-m\|_G^2\le2(3/2-G(q_1,x)-G(q_1,y))`$. [Return.midpoint](Return.lean) proves the implication and equality case in the device model.

## 3. Why no hidden direction can improve the score

Let $e=2c$. It is an idempotent. For any normalized record $q$, $G(q,e)\le1$. Indeed for any idempotent $a$, positivity against squares gives
$$
0\le G(a,(a-e)^2)=t(a)-G(a,e).
$$
Apply the R510 reduction to idempotents to this linear inequality. [Return.cap](Return.lean) gives the proof. No upper bound on dimension is required.

On the trine disk select an oriented orthogonal pair $U,V$ of squared $G$-length $1/2$ such that
$$
p_i=c+U\cos(i\theta)+V\sin(i\theta),\qquad p_0=x,\quad p_k=y .
$$
Concretely $U=x-c$ and $V=(y-z)/\sqrt3$. These states are physical by the disk proof. Put $d_i=q_i-p_i$. Since $G(p_i,p_i)=1$ and $G(c,p_i)=1/2$, we have

```math
2G(d_i,p_i)\le-\|d_i\|_G^2,\qquad G(d_i,c)\le0 .
```

The recurrence $p_{i-1}+p_{i+1}=2r p_i+2(1-r)c$ and the zero endpoint errors give

```math
S(q)-S(p)=\sum_{i=1}^{k-1}G(d_i,p_{i-1}+p_{i+1})
  +\sum_{i=0}^{k-1}G(d_i,d_{i+1})
\le-r\sum_{i=1}^{k-1}\|d_i\|_G^2 +\sum_{i=0}^{k-1}G(d_i,d_{i+1}).
```

For the last sum use $w_i=\sin(\pi i/k)$, positive inside with zero endpoints. Each interior edge satisfies

```math
2G(d_i,d_{i+1})\le
\frac{w_{i+1}}{w_i}\|d_i\|^2+
\frac{w_i}{w_{i+1}}\|d_{i+1}\|^2.
```

This is a square. Boundary edges contribute zero. Summing and using $w_{i-1}+w_{i+1}=2s w_i$ proves the estimate, including $k=2$ where there is no interior edge. This is the discrete Dirichlet inequality on a path. [Arc.deviceArc](Arc.lean) checks the estimate under the displayed recurrence and two local inequalities. The circular substitution and the following applications are written arguments.

**Sharpness.** In the full qubit ball, take unit disk vectors $v_i$ of the reference path and a unit normal $n$. Give the perturbed path Bloch vectors $`\sqrt{1-h^2w_i^2}\,v_i+h w_i n`$. Its endpoints remain fixed. Each interior self-overlap still equals one and its center pairing still equals $1/2$. The first-order displacement is proportional to the sine weights in one normal direction. Thus the ratio of loss to summed squared error tends to $r-s$ as $h\to0$. For $k=2$, going through $z$ itself attains the bound exactly. The [numerical checks](path_test.txt) include these cases and 600 other paths.

## 4. When agreement selects a generator

Suppose the records on the maximizing path really are iterates of **one** positive weight-preserving map $A$. The first two steps send $p_0,p_1$ to $p_1,p_2$. Their distance is preserved. The disk contains the two endpoints of the diameter parallel to $p_0-p_1$ and the corresponding diameter parallel to $p_1-p_2$. Substituting these equal-length chords into the two-endpoint argument of [Three](Three.md) gives $Ac=c$. Since the first two centered vectors are independent, linearity determines $A$ on the entire disk. It is precisely a rotation by $\theta$. The remaining $3k$-step cycle and **every** comparison between iterates are then fixed,
$$
G(A^i x,A^j x)=\frac{1+\cos((i-j)\theta)}2,\qquad
\Pr(+)=\frac{3+\cos((i-j)\theta)}4 .
$$
Thus the simplest sinusoidal prediction has an explicit operational price. It requires the largest possible sum of neighboring comparison means and a repeatable step. No condition of unitary motion on the larger apparatus has been imposed.

If a consistent family of positive steps at subdivisions of a coarse interval $h$ forms a continuous semigroup and the maxima hold along a sequence $k\to\infty$, the same conclusion holds at every real time $t\ge0$ by continuity and density of the corresponding meshes. The angular frequency is $2\pi/(3h)$. Equivalently on this disk, in a chosen two-state representation, one may use rotations generated by a Pauli operator with half that angular frequency in units where $\hbar=1$. This is a representation of the observed motion. It does not fix a scalar offset in the Hamiltonian, the duration $h$ in external units or the dynamics outside the generated sector.

**An equivalent limiting criterion.** Under the same continuous clock and exact coarse trine, it suffices that the excess loss
$$
k\left[k(1+\cos(2\pi/(3k)))/2-S(q)\right]\to0 .
$$
Indeed $k^2(r-s)\to5\pi^2/18$. The inequality forces the average squared deviation from the reference arc to vanish, and continuity makes this a vanishing integral of a nonnegative continuous function. Thus the first arc is the equal-rate circle. The semigroup then implies the same rotation on the disk for every sufficiently small step by using two initial points of that arc. Larger steps follow by composition. Equivalently the least asymptotic scaled loss $k[k-S(q)]$ is $\pi^2/9$. This condition does not follow from time ordering alone.

## 5. If the coarse observations are imperfect

In one R514 context let $x,y,z$ be arbitrary normalized endpoints and auxiliary record. Denote by $\tau$ the largest absolute difference of their Gram entries from trine values. Put $e=2c$, $`\rho=\|e-e^2\|_G`$. The number $\rho^2$ is a combination of two-, three- and four-input measurements, since it is $G(e,e)-2G(e,e^2)+G(e^2,e^2)$. Use fresh inputs and weight branches by their signs. Write $p_i$ for the same linear formula in Section 3, now an analysis vector which can lie outside the physical set. A conservative bound on the same path error is

```math
(r-s)\sum_{i=1}^{k-1}\|q_i-p_i\|^2
\le k(1+r)/2-S(q)+3k\tau
 +(k-1)\left[3r\tau+(1-r)(\rho+2\sqrt3\,\tau)\right].
```

Indeed each $p_i$ has coefficient norm at most $\sqrt3$ in the sum-of-absolute-values norm on the three sources. Its own reference Gram entries vary by at most $3\tau$ and its pairing with $c$ by at most $\sqrt3\tau$. Expanding $G(q,(1-e)^2)\ge0$ with the ambient unit gives $G(q,e)\le1+\rho$ by Cauchy–Schwarz. Insert the resulting two errors in Section 3. This argument compares actual means within one common model. One cannot substitute a pooled norm or pooled maximum for the mean of the corresponding context errors without justification.

The point of the check is that a discrete period and its smooth interpolation have different evidential requirements. The example in Section 1 shows exactly how the second claim can fail while the first remains true.
