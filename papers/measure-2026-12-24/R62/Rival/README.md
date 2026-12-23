# Can an unmarked experiment determine the curvature of its controls?

**R62 · Two projections of one field theory and a conditional uniqueness theorem**  
[Inverse problem](../Inverse.md) · [Exact checks](check.py) · [Results](results.txt) · [Lean](Rival.lean) · [Log](Lean-log.txt)

Suppose the geometry of a four-dimensional space of field values has been measured exactly. Nobody marked which two directions describe the controls and which two belong to a receiver. Can the control surface be flat in one description and curved in another?

**Yes for general projections. No for the Euclidean plane connection metric below.** In that class, three numbers computed from the curvature operator at one point give the signed Gaussian curvature of the surface. They do not require the receiver to be tangent to the surface. In the tangent case another equality can falsify the model.

## 1. What the observer gets

Consider Einstein gravity with $8\pi G=1$, zero cosmological constant and a minimally coupled wave map $X$ into a Riemannian target $(T,G)$, with no additional unknown source. Then

```math
 \mathrm{Ric}(g)_{\mu\nu} = (X^*G)_{\mu\nu}.
```

There are two metrics in this display. The observed spacetime metric $g$ is Lorentzian. On a patch where source and target are four-dimensional and $dX$ has rank four, the tensor on the right is a **positive definite metric**. The map $X$ is a local isometry from that metric to the target by the inverse function theorem. Consequently the curvature operator used below is that of the metric $\mathrm{Ric}(g)$ on the patch. It is not the Lorentzian curvature operator of $g$.

This route assumes knowledge of the complete spacetime Ricci tensor and its first two derivatives in a neighborhood, or equivalent data, and the stated matter law. A single tidal trace along one worldline does not suffice. An unknown spare fifth field would break the dimension argument. A spare constant throughout the patch works by restricting the target to the four active fields. The algebra below also applies when the total target is known by other means. It makes no claim to generate full rank from a launch at rest.

Here an **unmarked** experiment means that available data do not separately specify which field displacements cost only receiver energy, which control value a preparation sets, or which bundle projection is to be used. Rotating coordinates on a known control surface would preserve its curvature. Changing a projection can do more.

## 2. A counterexample with free fields

Take the same total target $\mathbb R^4$ with flat metric $|dZ|^2+dz^2+ds^2$, $Z$ complex and $z,s$ real. For every real $a$ put
$$
 \pi_a(Z,z,s)=e^{-iaz}Z .
$$
Declare the cost of a control velocity to be the **least squared length** of any lift. This defines a Riemannian submersion if the answer depends only on the projected point and velocity. The fiber action $(Z,z,s)\mapsto(e^{iat}Z,z+t,s+q)$ is free, isometric and transitive on every fiber, so this condition holds.

Write $Z=r e^{i(\theta+az)}$ and $D=1+a^2 r^2$. Completing the square gives
$$
 G= dr^2+\frac{r^2}{D}d\theta^2
 + D\left(dz+\frac{ar^2}{D}d\theta\right)^2+ds^2 .
$$
The first two terms give the minimum. The smooth global projection in Cartesian coordinates includes the axis. With $b=r/\sqrt D$, $b'=D^{-3/2}$ and $b''=-3a^2rD^{-5/2}$, the projected curvature is
$$
 \kappa_a=-b''/b=\frac{3a^2}{(1+a^2r^2)^2}.
$$
In particular at $Z=z=s=0$ all projections have **the same differential**, and the curvatures range from zero to arbitrarily large positive values. A single labeling of two infinitesimal axes cannot resolve this example.

For any common Einstein and free-field solution, the full field, spacetime and stress histories are literally unchanged for every $a$. Even an observer given the flat target itself has no geometric rule here for selecting the projection. A preparation labeled by $\pi_a$ at several points or a measured rule for lifting controls would add data. For example at $r>0$ the minimizing axial velocity is $-ar^2\dot\theta/D$.

Each fiber is intrinsically a Euclidean plane. For $ar\ne0$ its unit screw tangent has ambient acceleration of magnitude $a^2r/D$. The fibers therefore fail to be totally geodesic. By contrast, in the metric of §3 use a local orthonormal bundle frame with connection zero at the chosen base point. The vertical metric is constant and all mixed metric entries and their vertical derivatives vanish over that point. The Christoffel symbols for two vertical directions vanish there. This excludes the screw description from that class.

A different ambiguity survives if only total geodesy is imposed. In the product of a unit sphere and a unit hyperbolic plane, either factor can be declared the base. Projection gives curvatures $+1$ and $-1$, both with totally geodesic fibers. These fibers are intrinsically curved. Neither counterexample changes a law between runs.

## 3. Recovery without choosing the projection

Assume a local splitting exists into a two-dimensional Riemannian base $(\Sigma,h)$ and a real Euclidean plane bundle with a linear metric connection, with total metric
$$
 G=h+|dF-AJF|^2,\qquad J(M,B)=(-B,M).
$$
Here $F=(M,B)$ in an orthonormal fiber frame and $A$ is a base one-form. A local orientation suffices. This is a kinetic assumption. It fixes the length of pure fiber motions and the horizontal lift. Neither flatness of the fibers by itself nor the Einstein equations impose it.

Let $\kappa$ be the base Gaussian curvature and write $`dA=-f\,\mathrm{vol}_h`$ in a local orientation. Set
$$
 z=f^2,\quad r=|F|,\quad m=r^2z/4 .
$$
Use the symmetric operator $\mathcal B$ on target two-vectors with entries $\langle R(e_k,e_l)e_j,e_i\rangle$ in an orthonormal wedge basis $ij,kl$. The sign is chosen so a unit sphere has sectional curvature $+1$. Form the three basis-independent scalars

```math
 T=\mathrm{tr}\,\mathcal B,\qquad D=\det\mathcal B,\qquad
 E=\text{sum of the six principal minors of order five}.
```

Equivalently the characteristic polynomial starts $x^6-Tx^5+\cdots$ and ends $-Ex+D$. The letter $D$ here denotes a determinant, independent of the screw example.

**Theorem.** In every splitting of this class,
$$
 T=\kappa-m,\qquad D=-z^3/16,\qquad E=z^2(\kappa+5m)/16 .
$$
Consequently

```math
 \boxed{
 z=\sqrt[3]{-16D},\qquad
 \kappa=\begin{cases}
 T,&D=0,\\[2mm]
 (5T+16E/z^2)/6,&D\ne0.
 \end{cases}}
```

The branch at $D=0$ is exact even if the connection curvature has a nonzero gradient. In that case $z=m=0$. When $D\ne0$, the fiber distance also follows from $r^2=4(\kappa-T)/z$. The inversion does not select the projection, the sign of $f$, the fiber direction or a unique matter law.

For a tangent receiver with Levi-Civita transport and the stated kinetic normalization, $|f|=|\kappa|$. It follows that
$$
 D=-\kappa^6/16 .
$$
This supplies a necessary test once $\kappa$ has been recovered independently of tangency. More generally $D>0$, $`\kappa<T`$ or $D=0$ with $E\ne0$ rules out this whole class under the observation assumptions. Passing the tests is insufficient to construct the splitting.

## 4. The determinant calculation

Use a base orthonormal coframe $\theta^1,\theta^2$ with connection $\omega$ satisfying

```math
 d\theta^1=-\omega\wedge\theta^2,\quad
 d\theta^2=\omega\wedge\theta^1,\quad
 d\omega=\kappa\,\theta^{12},\qquad
 \theta^{ij}=\theta^i\wedge\theta^j.
```

Pull these forms to the bundle. For $F=r(\cos\phi,\sin\phi)$, $r>0$, take
$$
 \theta^3=dr,\quad\theta^4=r(d\phi-A),\quad
 a=rf/2,\quad d\theta^4=\theta^{34}/r+2a\theta^{12}.
$$
Write $da=(f/2)\theta^3+X_1\theta^1+X_2\theta^2$ with $X_i=r f_i/2$ for the base gradient components $f_i$. The nonzero upper-triangular connection forms, given by antisymmetry and $d\theta^i=-\sum_j\omega_{ij}\wedge\theta^j$, are
$$
 \omega_{12}=\omega-a\theta^4,\quad
 \omega_{14}=-a\theta^2,\quad
 \omega_{24}=a\theta^1,\quad
 \omega_{34}=-\theta^4/r .
$$
The coefficients of $\Omega_{ij}=d\omega_{ij}+\sum_l\omega_{il}\wedge\omega_{lj}$ are the matrix rows. In particular

```math
 \begin{aligned}
 \Omega_{12}&=(\kappa-3a^2)\theta^{12}-f\theta^{34}
             -X_1\theta^{14}-X_2\theta^{24},\\
 \Omega_{14}&=-X_1\theta^{12}+a^2\theta^{14}+(f/2)\theta^{23},\\
 \Omega_{24}&=-X_2\theta^{12}+a^2\theta^{24}+(f/2)\theta^{31}.
 \end{aligned}
```

In order $(12,34,14,23,24,31)$ this gives

```math
 \mathcal B=
 \begin{pmatrix}
 \kappa-3m&-f&-X_1&0&-X_2&0\\
 -f&0&0&0&0&0\\
 -X_1&0&m&f/2&0&0\\
 0&0&f/2&0&0&0\\
 -X_2&0&0&0&m&f/2\\
 0&0&0&0&f/2&0
 \end{pmatrix}.
```

The trace follows immediately. Put $q=x^2-mx-z/4$ and $H=X_1^2+X_2^2$. In $xI-\mathcal B$ each of the last two diagonal blocks has determinant $q$ and first inverse entry $x/q$ for $q\ne0$. Eliminating both blocks subtracts $Hx/q$ from the first diagonal entry. Taking the remaining two-by-two determinant gives
$$
 \det(xI-\mathcal B)=q\left[(x^2-(\kappa-3m)x-z)q-Hx^2\right].
$$
The equality extends to $q=0$ as a polynomial identity. **The gradient terms first enter at degree two or higher.** The constant and linear coefficients give the two claimed minors. At $r=0$ continuity of the invariant coefficients proves the same result without a polar frame. This completes the proof.

## 5. Measurement limits and replication

The formula at nonzero $D$ divides by $z^2$. A nearly vanishing determinant needs special care with finite precision. If an independent preparation bound gives $r\le R$ and measurements of $T,D$ have absolute errors at most $\delta_T,\delta_D$, then
$$
 |\kappa-T_{\rm obs}|
 \le\delta_T+\frac{R^2}{4}\bigl[16(|D_{\rm obs}|+\delta_D)\bigr]^{1/3}.
$$
This estimate uses the model and measured invariant errors. It does not bound the errors in extracting curvature from noisy spacetime data. The exact uniqueness theorem addresses only the value of curvature at the image point. Associating values at distinct points with the same base, or performing a specific launch using the putative controls, still requires further information.

Run `python -B check.py` with assertions enabled. The [script](check.py) independently uses Cartesian fiber coordinates and a two-derivative coordinate calculation of the Riemann tensor. At $(x,y,M,B)=(0,0,r,0)$ it uses $h=(1-\kappa y^2)dx^2+dy^2$ locally and $`A=(f\,y+f_x\,x y+f_y\,y^2/2)dx`$, where $f_x,f_y$ are prescribed gradient components. These realize arbitrary values of the parameters in the displayed matrix. The [transcript](results.txt) covers 125 exact rational choices including the zero section, zero curvature with nonzero gradient and both signs of $\kappa$. The characteristic polynomial is checked at seven distinct arguments for each instance. A separate test verifies the screw minimum and curvature.

The [Lean file](Rival.lean) checks the low coefficients after block elimination, the scalar uniqueness and inversion including zero curvature, a tangent specialization, and screw algebra. The [log](Lean-log.txt) lists the axiom dependencies. The geometric assumptions, choice of frame, block elimination and observation argument are written proofs. The numerical cases are synthetic.
