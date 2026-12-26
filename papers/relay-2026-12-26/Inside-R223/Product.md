# The other possible world in three dimensions

**R223 · Classification with the angular condition removed**

[Guide](README.md) · [Exchange argument](Exchange.md) · [Pressure prediction](Pressure.md) · [Numerical checks](exchange.py)

Here is the value of trying to break the derivation. In three dimensions, keeping the small swaps in positively spanning directions but dropping the cubic rank test leaves **exactly two** kinds of energy surface, up to invertible linear coordinates on the additive readings. One gives the familiar massive hyperboloid. The other is the product of four positive numbers held constant.

This result uses an external classification theorem for homogeneous convex cones. The more general angular proof in Exchange does not require it. The product surface belongs to a classical family of affine hyperspheres. See [Hu, Li and Vrancken on the Calabi product](https://arxiv.org/abs/0712.1073). The issue here is which reaction and observer tests this alternative can survive.

## 1 · The possible cone comes from the matter

Keep all of [Exchange](Exchange.md) section 1 except the trace-free cubic rank condition. In particular keep positive spanning, the unequal-count reaction and the global comparison requirement. Sections 3–5, stopping before the cubic argument, still give a transitive group on the shell $S$, with absolute determinant one. The unequal count makes every comparison linear.

The closed epigraph $K$ of $E$ is the closed convex hull of its graph. In fact opposite momentum displacements with fixed midpoint can realize any mean energy above the minimum at that midpoint. The strict convexity along their line makes the symmetric excess increase without bound. Thus $K$ is invariant. It contains no complete affine line, by strict convexity and the lower bound at any fixed momentum.

We must have $E(0)>0$. If zero, the origin on the graph would be fixed. If negative, $K\cap(-K)$ would be an invariant bounded body containing an open ball around the origin. Boundedness follows since an unbounded closed symmetric convex set containing zero contains a line by taking limits of normalized long segments. A group preserving such a bounded neighbourhood has bounded matrices and cannot act transitively on the unbounded graph.

Write $f(p)=E(p)-p\cdot\nabla E(p)$. The tangent transformation from Exchange gives $f(f_{\rm map}(p))=\lambda_p f(p)$ with $\lambda_p>0$, since the tangent offset is now measured from a fixed origin. Hence $f>0$ everywhere. On each nonzero momentum ray $t\mapsto E(tp)/t$ strictly decreases for $t>0$, with derivative $-f(tp)/t^2$. It has a finite limit $E_\infty(p)$ by a supporting plane bound and tends to infinity at zero. Put $E_\infty(0)=0$.

It follows that the union $C$ of all positive rescalings of $S$ is precisely $e>E_\infty(p)$. The finite convex positively homogeneous $E_\infty$ is continuous. The closed cone has no line since $E_\infty(p)+E_\infty(-p)>0$ for $p\ne0$ by the two distinct tangent slopes along that line. The interior is homogeneous under the comparisons and overall dilations. Each ray in $C$ meets $S$ exactly once. This construction required no postulate about the shape of a propagation front.

## 2 · Why the list is so short

Apply Vinberg's representation theorem in the form given by [Ito and Lourenço, Theorem 2 and the rank-two calculation](https://arxiv.org/abs/1701.05801). The open cone has a triangular algebra representation. In rank $r$ its dimension is $`r+\sum_{i<j}\dim A_{ij}`$, the number of real diagonal coordinates plus the independent upper blocks. Off-diagonal blocks of dimension zero separate uncoupled indices if there is no path of nonzero blocks between them. The triangular factorization then splits as a direct product, by the block multiplication rule.

In dimension four, rank one gives only a ray and is excluded. Rank two has two off-diagonal coordinates, giving the four-dimensional Lorentz cone. Rank three has just one one-dimensional off-diagonal block and a separate ray, giving the three-dimensional Lorentz cone times a positive ray. Rank four gives the positive orthant. These are all cases by the dimension count.

The middle case is impossible here. The separate ray is the unique isolated extreme ray, preserved under every cone automorphism. All other extreme rays form a circle in a complementary plane of projective directions, spanning the three-dimensional factor. Thus the coordinate on the separate ray transforms by a positive scalar. The square of each swap fixes an interior point, so that scalar must be one. The coordinate would be constant on the transitive orbit. A strictly convex graph cannot lie in an affine plane.

In the Lorentz case every linear cone automorphism preserves the defining quadratic up to a positive scalar, as is seen by evaluating it on $(1,n)$ for all unit $n$. Determinant modulus one forces scalar one. The shell is therefore a full future hyperboloid, since it meets each interior ray. The original energy axis points inside $C$, giving the graph form of Exchange (1) by completing the square. In the orthant case cone automorphisms permute the extreme rays with positive scale factors. Their product is one by the determinant. Consequently the surface is the entire positive product level set, again by the ray property.

## 3 · A full counterexample

Use coordinates $p=(x,y,z)$ and rows $u_i$ of the matrix

```math
 U=\begin{pmatrix}1&1&1\\1&-1&-1\\-1&1&-1\\-1&-1&1\end{pmatrix}.
```

Set $Y_i=E+u_i\cdot p$, $Y_i>0$, $\prod_{i=1}^4Y_i=1$. The product increases strictly from zero to infinity as $E$ rises from the largest lower bound. This defines a smooth global graph. Its energy is the mean of the $Y_i$ and at least one. Its gradient is a convex average of $-u_i$ with weights proportional to $1/Y_i$. Its Hessian is positive definite by differentiating twice,

$$
 H\sum_iY_i^{-1}=\sum_i(\nabla E+u_i)(\nabla E+u_i)^T/Y_i^2 .
$$

Every velocity in the open tetrahedron occurs by taking $Y_i$ proportional to the reciprocals of the required barycentric weights, normalized to product one. The speed is bounded. Positive diagonal matrices of determinant one act transitively and preserve all additive reaction records. A possible unequal-count event has two incoming vectors $(t,1/t,1,1)$ and $(1/t,t,1,1)$ with $t+1/t=9/2$. Their sum is three copies of $(3/2,3/2,2/3,2/3)$. All five vectors lie on the shell. This specifies possible kinematics, without asserting a nonzero dynamical rate.

## 4 · The missing direction

At $p=0$, all four coordinates equal one. To swap this state with $Y$, a monomial transformation must multiply by $Y$ after a permutation, and that permutation must send $Y$ to its componentwise reciprocal. Thus the logs must occur in opposite pairs. Conversely such a permutation supplies a swap. In the tangent space the four first variations $Uk$ must likewise form opposite pairs, which is exactly $k_x k_y k_z=0$. Every such tangent direction occurs by taking $Y_i(t)=\exp(t u_i\cdot k)$. Since $U^TU=4I$, its momentum derivative is $k$.

At the centre $H=I$ and the cubic is $-2\sum_i(u_i\cdot k)^3/4=-12 k_x k_y k_z$, already trace-free. Take the six directions

$$
 (1,0,0),\quad(0,1,0),\quad(0,0,1),\quad
 (-2,-1,0),\quad(-1,0,-1),\quad(0,-1,-1).
$$

They positively span. Each admits exchanges and their evaluations on trace-free cubics have rank six. Indeed the axes kill the pure cubes. In the remaining terms the trace equations make the coefficients of $xy^2$ and $xz^2$ opposite, and likewise cyclically. Write the residual other than $xyz$ as $a x(y^2-z^2)+b y(z^2-x^2)+c z(x^2-y^2)$. The last three rays give $-2a+4b=a-c=-b+c=0$, forcing all three coefficients to vanish. The explicit rank is checked in [exchange.py](exchange.py). The direction $(1,1,1)$ would expose the remaining term.

A failed direction can be seen without taking a derivative. For $Y=(e^{3h},e^{-h},e^{-h},e^{-h})$ at $h\ne0$ there is no reciprocal permutation. Another direct reading uses the tangent cost at each endpoint divided by the tangent intercept. In the product model this is $\frac14\sum_i Y_i'/Y_i-1$. Reversing the two states changes it by $(\sinh(3h)-3\sinh h)/2=2\sinh^3 h$. On a massive hyperboloid it is $[U,V]-1$ in both directions. These observations make the two candidate surfaces distinguishable in principle.

[Pressure](Pressure.md) gives a test which does not require choosing the privileged axes of this example.
