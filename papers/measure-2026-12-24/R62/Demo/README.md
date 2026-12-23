# Find the hidden surface

**R62 · [Open the offline exhibit](index.html)**  
[Three-dimensional proof](../Median/README.md) · [Launch](../Launch.md) · [Four-dimensional result](../Rival/README.md) · [Tests](test.js) · [Transcript](results.txt)

Download the folder and open the HTML file in a browser. It needs no server or network. The input panel sets a simulated law at one point. The recovery calculation receives just a symmetric matrix and a tolerance.

## What to try

1. Keep the curvature fixed and change the twist or its gradient. The middle value or the separation between the outer two can move, yet the extreme sum stays fixed. The sign of the twist has no effect on this matrix.
2. Rotate the frame or drag the sphere sideways. Each point is a **direction** in a three-dimensional tangent space. The color encodes the sign and size of the directional intrinsic Ricci tensor, with shading, a grid and saturation of the color scale for large magnitudes. The sphere does not depict the shape of the hidden surface.
3. Try the triple tie. The readings become the same in all directions. The direction of the receiver is unavailable, yet the curvature is fixed for exact data.
4. Select Mismatch. Its central values are deliberately inconsistent with the model. Raise the tolerance to $0.420$. Every compatible curvature is **positive** even though the sum of the measured extremes is negative.

## What the instrument would need

Under the [source assumptions](../Inverse.md), restrict spacetime Ricci to a transverse spacelike slice of a rank-three region. This gives a positive metric $q$. The input is the intrinsic Ricci tensor **of $q$**, expressed in a $q$-orthonormal frame. It requires the variation of the first readings over the slice. This exhibit starts at the resulting matrix. It does not simulate wave propagation, gravitational measurements, or differentiation of noisy data.

The model assumes an unmarked unit Killing field of $q$. In a frame aligned with that field the [median theorem](../Median/README.md) gives

```math
 M=\begin{pmatrix}a&0&-\tau_2\\0&a&\tau_1\\-\tau_2&\tau_1&b\end{pmatrix},
 \quad b=2\tau^2,\quad a=\kappa-b .
```

The simulator uses $(\tau_1,\tau_2)=(0.8d,0.6d)$ for gradient magnitude $d$. The slider conjugates the tensor by a rotation about the second axis through twice the selected angle followed by a rotation about the third through the selected angle. The readout diagonalizes the new matrix by Jacobi rotations. Its eigenvalues come from the matrix entries independently of the slider values.

## Exact feasible interval under bounded error

Let $\ell\le a\le h$ be the eigenvalues of the measured matrix. Suppose a candidate true matrix differs by at most $\eta\ge0$ in operator norm in the same orthonormal frame. The following interval gives **all** compatible curvatures under the pointwise model,
$$
 \boxed{
 I=\left[\max(\ell+h-2\eta,\ a-\eta),\quad \ell+h+2\eta\right] .
 }
$$
Use the empty set if the lower endpoint exceeds the upper endpoint **or** $h+\eta<0$. The latter check is essential. For three equal negative readings, an overlap of the numerical endpoints alone can be misleading.

**Why the model has just one spectral restriction at a point.** For ordered candidate eigenvalues $x\le y\le z$, the necessary inequality is $x+z-y\ge0$. It is sufficient here. Choose
$$
 \kappa=x+z,\qquad \tau^2=(x+z-y)/2,\qquad
 d^2=(y-x)(z-y).
$$
The surviving eigenvalue is $y$, and the remaining two-by-two block has trace $x+z$ and determinant $xz$. A local metric with these values at the point exists. Choose a surface of curvature $\kappa$ and a smooth function of the desired value and gradient in a chart. Its prescribed twist two-form $`-2\tau\,d\mathrm{vol}`$ has a local primitive $\alpha$ by integrating one coordinate. Then $q=g_B+(du+\alpha)^2$ has the required unit Killing field. A change of basis places the spectrum in the desired measured axes, including at repeated roots. This construction matches a point. It does not assert that a measured tensor field on a neighborhood satisfies all integrability requirements.

**Why the interval is sharp.** For a perturbation of norm at most $\eta$, every unit directional quadratic reading changes by at most $\eta$. Taking the subspace extrema in the eigenvalue min-max formulas bounds each ordered eigenvalue change by $\eta$. Conversely any ordered triple satisfying those bounds can be placed in the measured eigenbasis, giving matrix error at most $\eta$.

Write $L=\ell-\eta,\ U=\ell+\eta,\ A=a-\eta,\ B=a+\eta,\ H=h-\eta,\ V=h+\eta$. Necessarily $z\ge0$ since $x+z\ge y\ge x$. Thus $V\ge0$ and the candidate sum $k=x+z$ lies between $\max(L+H,A)$ and $U+V$.

Conversely, for **any** $k$ in these bounds take
$$
 x=\max(L,k-V),\qquad z=k-x=\min(k-L,V),\qquad y=\max(x,A).
$$
Then $L\le x\le U$, $H\le z\le V$ and $z\ge0$ since $k\ge A\ge L$. If $x=L$ then $z\ge H\ge x$. Otherwise $z=V\ge U\ge x$. Also $A\le y\le B$ and $x\le y\le z$ because $z\ge H\ge A$. Finally $k\ge x$ and $k\ge A$, so $k\ge y$. These choices realize every candidate, including the endpoints.

## Examples

- **Triple tie.** $(\ell,a,h)=(1/2,1/2,1/2)$ gives curvature 1 exactly at zero error. At $\eta=1/40$ the endpoints $0.95$ and $1.05$ are realized by shifting all three entries down and up by $1/40$ respectively.
- **Mismatch.** $(-1.75,0.50,1.00)$ has $b=-1.25$. Its first feasible tolerance is $5/12$ and the interval then collapses to $1/12$. At $0.420$ the feasible endpoints are $0.08$ and $0.09$. The first is realized by $(-1.34,0.08,1.42)$ and the second by $(-1.33,0.08,1.42)$. Both have operator error $0.42$ in the measured basis.
- **Highest value check.** $(-1,-1,-1)$ at $\eta=1/2$ gives numerical endpoints $-1.5$ and $-1$. Every allowed highest eigenvalue is still negative. There is no compatible model.

“Hyperbolic” and “spherical” denote the local curvature sign. No global topology or constant curvature follows. If the interval includes zero and another value, the display withholds a sign. The displayed values are rounded to three decimals, with a numerical zero tolerance of $10^{-11}$ for classification. The interval is a deterministic condition on matrix error, not a statistical confidence interval.

## Replay

Run `node test.js` in this directory. The script executes the embedded browser code with a simulated document and canvas. It compares eigenvalues with independent quadratic roots, checks endpoint witnesses against spectral errors, and exercises presets, rotation and controls. The tests use floating-point arithmetic. The exact endpoint proof is the argument above.
