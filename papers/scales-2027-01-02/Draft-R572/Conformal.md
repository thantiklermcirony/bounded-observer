# Why the vertex scale has one sign

**R572 · A geometric proof.** Use the conventions of [the index theorem](Global.md). The background is a periodic strict Euclidean Delaunay triangulation in dimension $d=3$ or $4$. Work in the cover and count one representative of each incidence orbit. The statement concerns the flat Hessian in the **independent squared edge lengths**, before any choice of integration measure.

For a scalar field $u$ on the vertices let $u$ also denote its continuous piecewise affine interpolant. Set

```math
(Cu)_{ij}=s_{ij}(u_i+u_j),\qquad
w_e=\frac{|e^*|}{\ell_e},\qquad
c_3=2,\quad c_4=6 .
```

A star denotes the closed Voronoi dual. Bars on a cell denote volume in its dimension. With $\Delta_e u=u_j-u_i$ the following identity holds for periodic real fields,

```math
K[Cu,Cv]
=2\sum_h |h|\,|h^*|\,\nabla_h u\cdot\nabla_h v
=c_d\sum_e w_e\Delta_e u\,\Delta_e v .
\tag{1}
```

Here $h$ is a codimension-two hinge. See [Glickenstein](https://arxiv.org/abs/0906.1560) for the three-dimensional conformal variation and [Hirani, Kalyanaraman and VanderZee](https://arxiv.org/abs/1204.0747) for signed circumcentric dual volumes. We give the signs and factors explicitly since $K$ depends on the action convention and $C$ on the length convention.

## 1. The angle response

Write $c_a$ for the circumcenter of a face $a$ in its own affine hull. For a facet $b$ of $a$ let $n_{ab}$ point outwards within $a$ normal to $b$ and let $\delta_{ab}=(c_b-c_a)\cdot n_{ab}$. Orthogonal projection of $c_a$ to $b$ gives $c_b$. Heights are signed even if a simplex is obtuse.

In a simplex $\sigma$, assign velocity $u_i(p_i-c_\sigma)$ to corner $i$. Differentiating a squared distance gives $Cu$ since both endpoints are equally far from $c_\sigma$. These velocities need only realize the distances within **one** simplex.

For a hinge $h\subset f\subset\sigma$ let $\eta=-n_{fh}$ point into the facet $f$ along the ray of the dihedral sector. Write $a$ for the vertex of $f$ outside $h$ and $q=\sum_{i\in h}\alpha_i p_i$ for its orthogonal foot in the affine hull of $h$. The component of the variation of $p_a-q$ along $n_{\sigma f}$ is

$$
\delta_{\sigma f}\left(u_a-\sum_{i\in h}\alpha_i u_i\right).
$$

Indeed each vector $p_i-c_\sigma$ for $i\in f$ has the same normal component, and the variation of the foot coefficients has sum zero and contributes only tangentially. Divide by $|p_a-q|$ to get $\delta_{\sigma f}\partial_\eta u$. This is the outward angular rate in a frame of the moving normal plane with zero instantaneous rotation within the plane. Such a frame is obtained by projecting a fixed orthonormal basis and orthonormalizing at first order. A common frame rotation cancels between the two rays. The sum of their outward rates is the change in the interior angle.

For the two simplices across $f$, the two signed heights sum to the length of $`f^*`$. The common bisector line contains both centers, in the Delaunay order since the opposite point lies outside the first sphere. Taking the negative of the angle changes therefore gives

```math
d\epsilon_h[Cu]=\sum_{f\supset h}|f^*|\, n_{fh}\cdot\nabla_f u.
\tag{2}
```

## 2. The face response

Within $h$ use velocities $v_i(p_i-c_h)$. The trace of the affine velocity gradient equals the logarithmic volume change. The barycentric gradients satisfy $\nabla\lambda_i\cdot(p_i-c_h)=1-\lambda_i(c_h)$. Consequently

$$
d|h|[Cv]=|h|\left(\sum_{i\in h} v_i-v(c_h)\right)
$$

where values outside a face use its own affine extension. Fix a facet $f$ of dimension $k=d-1$. In sums over $h\subset f$ abbreviate $n_h=n_{fh}$ and $\delta_h=\delta_{fh}$. For $i$ opposite $h$, $|h|n_h=-k|f|\nabla_f\lambda_i$. The divergence theorem gives $\sum_h |h|n_h=0$ and $\sum_h |h|\delta_h=k|f|$. Substitute $v(c_h)=v(c_f)+\delta_h n_h\cdot\nabla_f v$. It follows that

```math
\begin{aligned}
\sum_{h\subset f} d|h|[Cv]\,n_h
&= k|f|\nabla_f v-\sum_{h\subset f}|h|\delta_h n_h(n_h\cdot\nabla_f v)\\
&=\sum_{h\subset f}|h|\delta_h\nabla_h v .
\end{aligned}
```

Multiply (2) by the hinge variation and sum, using $K=\sum_h d|h|\otimes d\epsilon_h$ at flatness. For each fixed $h$, the polygon $`h^*`$ has sides $`f^*`$ with signed supports $\delta_{fh}$ measured from $c_h$. Indeed the dual outward direction points toward the extra vertex of $f$, and its side plane passes through $c_f$. Hence $`\sum_{f\supset h}|f^*|\delta_{fh}=2|h^*|`$ by divergence in the dual plane. This proves the first equality in (1).

## 3. From hinges to edges

For $d=3$ the gradient along the hinge is the difference divided by the edge length. For $d=4$ use the affine triangle formula

```math
|h|\nabla_h u\cdot\nabla_h v
=\sum_{e\subset h}\frac{\delta_{he}}{\ell_e}\Delta_e u\,\Delta_e v .
```

The coefficient for an edge is half the cotangent of its opposite angle, by the dot product of the two endpoint barycentric gradients with a minus sign and the area factor. This equals the signed distance to the edge from the triangle circumcenter divided by its length. Now $`\sum_{h\supset e}|h^*|\delta_{he}=3|e^*|`$ by the same support calculation for the three-dimensional dual cell. This proves the factor six. Individual heights need no positivity assumption. Each final edge weight is strictly positive.

## 4. Periods, phases and the lower bound

The right side vanishes only for a field constant on the connected cover. For a character $\chi$, use conjugation in the first factor and take the difference on a lifted edge, including its translation phase. The identity follows first for finite-order characters by passing to a larger period and dividing by its index. Both matrices have finite Fourier expansions, so density gives every character. A nontrivial character admits no nonzero constant field. The scale image therefore gives at least $N-1$ positive directions at zero and at least $N$ elsewhere. Uniform scale is itself flat since dilation preserves all angles.

A positive subspace need not be invariant under the matrix in the original coordinates. Formula (1) is a restriction of a bilinear form. The [global count](Global.md) is what makes its $K$-orthogonal complement negative definite after removing the null space.
