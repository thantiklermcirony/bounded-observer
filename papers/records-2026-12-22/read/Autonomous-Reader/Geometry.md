[All studies](../../ORDER.md) · [Original source](../../collection/Autonomous-Reader/Geometry.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Recovering spatial information from the cost of a record

[Guide](README.md) · [Quantum cost theorem](Capacity.md) · [Radial replay](../../collection/Autonomous-Reader/capacity.txt) · [Tensor calculation](../../collection/Autonomous-Reader/chart.py) · [Tensor results](../../collection/Autonomous-Reader/chart.txt) · [Earlier wave measurements](../Joint-Geometry/Ruler.md)

Three quantities agree in a particular canonical model. One is the leading energy cost of suppressing a momentum fluctuation. Another is the classical energy of displacing the field. The third is the first slope of a commutator. This gives a route from a finite record's spatial footprint to information about a geometry. It also shows how the properties of the reference material can imitate that geometry.

## 1. Three ways to get the same number

Use the positive static quadratic Hamiltonian and regular regions in [Capacity](Capacity.md). For a particular weight $w$, put $`C[w]=\int A^{ij}\partial_iw\,\partial_jw`$. At a fixed weight the proof of the sharp quantum coefficient works with *all* compact dual tests, since the pairing with $w$ is known. Their inverse images under $L$ are dense in the form space. Hence the optimal fixed-weight energy obeys $\lim_{\sigma\to0}8\sigma^2 E_{\min,w}=C[w]$. When the weight is optimized too the corresponding number is the capacity.

A position displacement by $\pm d w$ with unchanged momentum has energies $H_\pm$ from the same initial data, with unshifted energy $H_0$. The symmetric difference cancels the linear cross term, giving
$$
 \frac{H_++H_--2H_0}{d^2}=C[w] .
$$
The identity also holds for mean energies after canonical displacements. One can test the coefficient by applying these changes in separate runs without the large cost of extreme squeezing.

For a second test put $h=B^{-1/2}w$ and $\Omega=(B^{1/2} L B^{1/2})^{1/2}$. Free canonical evolution with $[\phi,\pi]=i$ in smeared form gives

```math
 \frac{i}{t}[P(w,t),P(w,0)]
 =\langle h,\Omega\,\sin(t\Omega)h\rangle/t
 \ \longrightarrow\ \|\Omega h\|^2=C[w].
```

Use form convergence under the spectral measure since $|\sin(t\omega)/t|\le\omega$. Equivalently measure the negative initial slope of the momentum response to a unit position displacement. The equality of the classical response and this commutator follows from linear canonical dynamics. Measuring the response by itself cannot establish quantization. To test the quantum part one must also test the fluctuation tradeoff.

For an arbitrary fixed finite state, there is no guarantee that its energy and variance attain the lower envelope. A reproducible point below a valid finite lower bound such as [equation (3)](Capacity.md) would directly challenge the stated assumptions after normalization, state preparation and measurement error are checked. Missing the upper construction could just signal lack of control.

## 2. What a spherical experiment sees

Assume a geodesic radial coordinate $r$ and a spherically symmetric medium with area $\mathcal A(r)$ and radial coefficient $D(r)>0$ relative to the proper gradient energy. For constant boundary values on the two spheres, angular averaging cannot increase the energy. The radial minimum has constant $\mathcal A D w'$ and
$$
 \boxed{\frac1{\mathrm{Cap}(a,b)}
   =\int_a^b\frac{dr}{\mathcal A(r)D(r)},\qquad
 \left(\partial_b\frac1{\mathrm{Cap}(a,b)}\right)^{-1}=\mathcal A(b)D(b).}
$$
This follows by weighted Cauchy–Schwarz with the unit drop in $w$, with equality for the displayed flux profile. With $D$ calibrated the variation of optimum cost with the outer radius recovers the sphere's area. With finite samples the difference of reciprocals gives an integral between the two outer surfaces. Differentiating noisy data requires extra error control.

For a three-space of constant sectional curvature $K$, write $\mathcal A_K=4\pi S_K^2$. For negative, zero and positive curvature respectively, $S_K(r)$ is $\sinh(kr)/k$, $r$, or $\sin(kr)/k$, with $k=\sqrt{|K|}$ in the curved cases. Use a spherical normal neighbourhood inside the injectivity radius. An earlier cut locus can change the result on a quotient. For $D=1$ the reciprocal capacity is $[S_K'(a)/S_K(a)-S_K'(b)/S_K(b)]/(4\pi)$. In the regime $|K| b^2\ll1$,

```math
 \frac{\mathrm{Cap}_K}{\mathrm{Cap}_0}
 =1-\frac{Kab}{3}+O(K^2 b^4).
```

The flat formula is the leading term of this finite experiment. It becomes exact at zero curvature. A universal sign of spatial curvature does not follow.

| $a=1,\ b=2$ | Capacity divided by 8 | Bound on $\sigma^2 E$ in the finite chain at $\sigma=0.003$ | Constructed value |
|---|---:|---:|---:|
| $K=-0.25$ | 3.69200344 | 3.69198391 | 3.69199340 |
| $K=0$ | 3.14159265 | 3.14157365 | 3.14158305 |
| $K=+0.25$ | 2.64355906 | 2.64354050 | 2.64354988 |

The [radial replay](../../collection/Autonomous-Reader/capacity.py) uses exact continuum segment resistances to set the links of a radial chain. Agreement of static capacity is built into that discretization. It separately computes the frequency modes with nonuniform kinetic weights, the commutator, displacement energies, quantum lower estimate and squeezed covariance. The chain tests radial dynamics only. A finite outer boundary avoids a constant zero mode in the positive curvature example.

**An alternative material.** On flat space choose $D(r)=(S_{-0.25}(r)/r)^2$ and the usual kinetic term. This gives the **same radial capacity for every pair of radii** as canonical negative curvature. At $a=1,b=2$ both give a factor 1.17520 above the homogeneous flat result. But radial transit takes 1 in the curved canonical case, and $\int_1^2 dr/\sqrt{D(r)}\simeq0.90977$ in this flat medium. This additional comparison presumes independent knowledge of the radial distance and kinetic term. More general coefficient changes can also change transit times.

## 3. Recover the tensor without assuming a Euclidean spatial metric

Use the labels $y^i$ as coordinates only. Do not assume their coordinate axes are orthogonal or equally spaced in physical distance. Polarization of the spatial cost gives

```math
 F(u,v)=(C[u+v]-C[u-v])/4=\int A^{ij}\partial_i u\,\partial_j v .
```

For any smooth local weight $\rho$, cut off the coordinates outside a neighbourhood of its support. The product rule gives
$$
 \boxed{\int \rho A^{ij}=
 \frac{F(y^i,\rho y^j)+F(y^j,\rho y^i)-F(y^iy^j,\rho)}2 .}
$$
All terms containing derivatives of $\rho$ cancel. Known coordinate values label the test profiles. The identity reconstructs a local average at **finite** support. The cutoff must equal one also on a neighbourhood of the supports of the derivatives. A possible extra zeroth-order potential would have to be measured and subtracted separately.

The momentum displacement energy gives $\int B f^2$ by the same symmetric test. Polarize with $f=\rho$ and a second profile equal to one on that support to obtain $\int B\rho$. Taking normalized shrinking weights at points of continuity yields the coefficients. Products of separately averaged coefficients are approximations to the local product. The [three-dimensional test](../../collection/Autonomous-Reader/chart.txt) uses a position-dependent non-diagonal tensor. As the half-width decreases from 0.40 to 0.05 the maximum error in the recovered principal matrix falls from about 0.00256 to 0.000040. The shape is supplied, so this checks reconstruction against known data.

## 4. How far does the reconstruction go?

Hamilton's equations give $\partial_t^2\phi=B\partial_i(A^{ij}\partial_j\phi)$. The principal cone is
$$
 \omega^2=B A^{ij}k_i k_j.
$$
This is a second route to the [earlier wave test](../Joint-Geometry/Ruler.md). Several independent scalar species can share one cone only if these recovered matrices agree in common coordinates with the same time calibration. A measured discrepancy is a direct test of that premise. The assumption of canonical scalar dynamics at this step is substantial.

For a static metric $ds^2=-N^2dt^2+h_{ij}dy^idy^j$ with zero shift and canonical scalar normalization, $`A=N\sqrt{\det h}\,h^{-1}`$ and $B=N/\sqrt{\det h}$. In three spatial dimensions the positive lapse and spatial metric are then
$$
 N=(B\det A)^{1/4},\qquad h=N^2(BA)^{-1}.
$$
With an unknown field normalization $\alpha>0$ multiplying the Lagrangian, $A$ gains a factor $\alpha$ and $B$ a factor $1/\alpha$. For **any** positive smooth $\omega_0$ the transformation
$$
 h\mapsto\omega_0^2h,\qquad N\mapsto\omega_0 N,\qquad
 \alpha\mapsto\alpha/\omega_0^2
$$
leaves both measured matrices exactly unchanged. Even perfect access to this massless scalar action cannot distinguish those choices. If $\alpha$ is unknown but constant, the rescaling freedom within that class is constant. A separately calibrated massive field or an independent length or time standard could constrain it.

This route uses a smooth chart, a static positive local quadratic field law, known displacement and energy normalization, and access to specified profiles. It reconstructs spatial information *within* those premises. It does not derive dimension, the field law, the existence of those controls, or the Einstein evolution from boundedness. The new link to the quantum reading is the equality of the leading precision price and the spatial form, including on curved domains. The static calculation must not be transplanted unchanged into the expanding [gravity example](Gravity.md).
