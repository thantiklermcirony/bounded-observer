# A curved stationary example with a real interior edge

**R565 · Classical Euclidean length Regge calculus, fixed boundary, zero cosmological term**  
[Full numerical action](regge.py) · [Tests](regge.txt) · [What the matching cost controls](Shapes.md)

## 1. The distinction that changes the proposed test

Glue the four-simplices 01234 and 01235 along 0123. At unit lengths every derivative of a triangular area with respect to one of its squared side lengths equals $1/(4\sqrt3)$. The incidence matrix on a single simplex is invertible. Indeed identify each triangle with its complementary edge. The resulting disjointness matrix $M$ obeys $M^2=2I-M+\mathbf1\mathbf1^T$ by counting common neighbors, hence has no null vector. Restricting a null length variation to each simplex separately proves full column rank 14 after gluing. The left nullity is $16-14=2$.

These two normals are compatibility conditions. For example give opposite edges 01/23, 02/13, 03/12 weights $x,y,-x-y$ respectively. Place the corresponding edge weight on triangle $ij4$, its negative on $ij5$ and zero on triangles inside 0123. All edge sums vanish. But every triangle and every edge in this patch belongs to a boundary tetrahedron. There is no interior length to vary and no interior triangle on which to evaluate a bulk deficit angle. An arbitrary left null vector cannot be reported as a curved solution.

## 2. A replacement with four interior hinges

Use the join of the edge 01 with the boundary of the tetrahedron 2345. The four 4-simplices are 01 together with any three of the four outer vertices. There is exactly one interior edge, 01, and four interior triangles $01i$. The link of 01 is a two-sphere. Let $L$ be its length, varied near 2. Hold the following boundary lengths fixed for positive radii $r_i$:

$$
l_{0i}=l_{1i}=\sqrt{1+r_i^2},\qquad
l_{ij}=\sqrt{r_i^2+r_j^2},\quad i,j\ge2,\ i\ne j .
$$

At $L=2$ realize each simplex separately by placing 0 and 1 at $\pm e_0$, and its three other vertices along three mutually orthogonal axes at their prescribed radii. Each simplex is nondegenerate. The induced metrics coincide on shared faces. At each interior triangle the two remaining axes span a right angle normal to the triangle, so the three incident dihedral angles are each $\pi/2$. The geometric deficit is **$\pi/2$ at every interior hinge**.

For an interior edge the variation of the Regge action including its boundary term is the sum of interior deficits times area derivatives. The angle derivatives cancel by the Euclidean Schläfli identity. See [Dittrich and Höhn, §5](https://arxiv.org/abs/1108.1974) and [Barrett, Roček and Williams on area variables](https://arxiv.org/abs/gr-qc/9710056). Dropping an overall action prefactor, we obtain

$$
A_i(L)=\frac{L}{2}\sqrt{1+r_i^2-L^2/4},\qquad
A_i'(2)=\frac{r_i-r_i^{-1}}2,\qquad
S'(2)=\frac{\pi}{4}\sum_{i=2}^5(r_i-r_i^{-1}).
$$

Choosing radii $a,1/a,b,1/b$ therefore solves **every interior length equation** at $L=2$, with nonzero curvature. Taking $a=b=2$ gives two derivatives $+3/4$ and two $-3/4$. Independent variation of the four areas with the same angle coefficients would instead demand zero deficits. The control $r_i=2$ for every vertex gives $S'(2)=3\pi/2$. The supplied script reconstructs all simplex normals from boundary lengths, computes both bulk and boundary angles and differences the entire action. Two stationary choices and the control pass.

This is a finite classical example in a geometry explicitly supplied at the start. No equivalence with a quantum area spectrum, no stable continuum limit and no emergence of gravity are claimed.

## 3. What the other three gravity checks establish

* The fixed-volume three-sphere calculation is a **first variation**. Put $x=(\ell_0/R)^2$ and match $`4\pi\int_0^\ell R^2\sin^2(r/R)\,dr`$ to the flat volume of radius $\ell_0$. Expansion gives $\ell/\ell_0=1+x/15+2x^2/175+O(x^3)$ and $A/(4\pi\ell_0^2)=1-x/5-3x^2/175+O(x^3)$. The omitted relative error of the leading deficit is $3x/35+O(x^2)$, explaining the measured ratio.
* The coefficient $8\pi$ follows upon supplying the conformal ball modular kernel, the area normalization in natural entropy units and a fixed-volume stationarity condition. The kernel integral alone gives no stationarity. [Jacobson's paper](https://arxiv.org/abs/1505.04753) makes the equilibrium hypothesis explicit. If a symmetric residual $D$ has $D(u,u)=0$ for every timelike unit vector, homogeneity and polarization give $D=0$. A metric multiple arises if there is an observer-independent offset or only the traceless part is fixed. Covariant conservation then makes the multiplier constant. Its sign and any other dark component require additional input.
* A transverse traceless basis at a nonzero wave vector has two directions. Its orthonormality in a chosen Euclidean matrix norm is unchanged on reversing the sign of a kinetic action. Testing physical energy positivity requires dynamics and a constraint analysis. Neither counting directions nor recovering the coefficient of an assumed continuum law supplies that test.
