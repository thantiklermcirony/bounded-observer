# Two wedges determine a cone of stable motion

**Daniel John Murray · The Bounded Observer · R203 · 26 December 2026**

[Guide](README.md) · [Observers](Clocks.md) · [Lean proof of the shape](Wedge.lean) · [Calculation](geometry.py) · [Interactive comparison](index.html)

Consider observers who record displacements, can repeat them in either order and can compare the resulting frequencies. Suppose there are four independent continuous translations. We will not give them spatial lengths, angles, a time coordinate, a speed of light, a quadratic interval or a law relating moving laboratories. We **do** give them a quantum theory of translations and two regions with precise inclusion properties. How much geometry does that already cost?

**Result.** In four dimensions two suitable wedges sharing one direction force the cone of nonnegative translation generators to be linearly equivalent to the ordinary Lorentz cone. A single wedge leaves examples with creases. Even two wedges do not fix the physical signal speed in every direction. [Clocks](Clocks.md) gives an additional condition that makes the two cones coincide, and derives the wedge inputs in that case.

## 1 · What is assumed

Let $V$ be a real four-dimensional vector space. Take a strongly continuous unitary representation $U(x)=\exp(iH_x)$ of its additive group, with invariant unit vector $\Omega$. Joint spectral labels are linear functionals $`p\in V^*`$ and $H_x$ has reading $p(x)$. Define

```math
 P=\{x:H_x\ge0\}=\{x:p(x)\ge0\text{ for every joint spectral point }p\}.
```

This cone is closed and convex. Require it to have interior and to be pointed, $`P\cap(-P)=\{0\}`$. The latter says no nonzero infinitesimal translation is invisible on the whole Hilbert space.

Choose independent $u_1,u_2,u_3\in P$ and linear forms $\ell_i$ with $\ell_i(u_i)=0$ and $a_{ij}=\ell_i(u_j)>0$ for $i\ne j$. At this point even nonnegativity of the forms on the rest of $P$ is unspecified. For $j=2,3$ take the wedge

```math
 W_{1j}=\{x:\ell_1(x)<0<\ell_j(x)\}.
```

Require a von Neumann algebra for each wedge, with $\Omega$ cyclic and separating. For the pair $i=1,j$, positive shifts along $u_i$ and $-u_j$ conjugate the algebra into itself. Translations in $K_{ij}=\ker\ell_i\cap\ker\ell_j$ preserve it in both directions. Ordinary isotony and translation covariance supply these relations for the displayed regions. No relation between the two modular groups is postulated.

## 2 · The operation supplied by the vacuum

Use the Tomita operator of a wedge, the closure of $`A\Omega\mapsto A^*\Omega`$, with polar decomposition $J\Delta^{1/2}$. We import the **Borchers commutation relations** for a vacuum-fixing group of nonnegative generator preserving a standard algebra by inclusion at positive times. See [Morinelli and Neeb, Theorem 4.4](https://arxiv.org/pdf/2010.07128#page=34) for the signs and [Mund, equations (3)–(5)](https://arxiv.org/pdf/0806.1940#page=3) for the wedge use. The theorem concerns a single one-parameter translation at a time. Its use does not require taking the Minkowski geometry in Mund as an input here.

For the second direction apply the same theorem to the commutant, whose modular operator is inverse and whose conjugation is the same. Each vacuum-fixing edge unitary commutes with the Tomita operator by its definition on the core, hence also with its polar factors. Put $D(t)=\Delta^{-it/(2\pi)}$, $\lambda=e^t$. Decomposing a translation into the two rays and the common kernel gives

```math
 D(t) U(x)D(t)^*=U(B_{ij}(\lambda)x),\qquad
 B_{ij}(\lambda)x=x+(\lambda-1)u_i\frac{\ell_j(x)}{a_{ji}}
 +(\lambda^{-1}-1)u_j\frac{\ell_i(x)}{a_{ij}}.
```

Thus $P$ is invariant in both directions. Conjugation by $J$ reverses both ray translations and preserves the edge translations. Because $J$ is antiunitary, the transformation on **generators** has the opposite sign. In particular $P$ is invariant under $R_{ij}$ fixing the two rays and negating $K_{ij}$. Nothing here identifies modular evolution with a geometric motion of every local observable.

Dividing $B_{ij}(\lambda)x$ by $\lambda$ and taking $\lambda\to\infty$ gives $u_i\ell_j(x)/a_{ji}\in P$ for $x\in P$. Pointedness forces $\ell_j(x)\ge0$. The other limit gives $\ell_i(x)\ge0$. Both wedges together thus supply all three supporting forms.

## 3 · The measurement around a triangle

Apply $\ell_3$ to $B_{12}(\lambda)u_3$. The result has to be nonnegative for every positive $\lambda$ and is zero at one. Writing

$$
 r=\frac{a_{31}a_{23}}{a_{21}},\quad s=\frac{a_{32}a_{13}}{a_{12}},\qquad
 F(\lambda)=(\lambda-1)r+(\lambda^{-1}-1)s ,
$$

gives $r=s$ by the derivative at one. This is a consistency test on the six cross-readings, independent of arbitrary positive row and column scales. Equivalently, products around the triangle agree in either order. For a complete set of such tests, multiplying row $i\ne o$ by $a_{oi}/a_{io}$ gives a symmetric matrix with reference row $o$ unchanged. [Contact.lean](Contact.lean) proves this and a finite version. If both $F(\lambda)$ and $F(1/\lambda)$ are at least $-\epsilon$ for some $\lambda>1$, then

$$
 (\lambda^2-1)|r-s|\le(\lambda-1)^2(r+s)+2\lambda\epsilon .
$$

The error here concerns the final supporting readings in common units. It is not automatically the error on each raw input. A violation rejects this configuration of contacts and stability assumptions.

Scale $u_1,u_2$ to $e=u_1a_{23}/a_{21}$ and $f=u_2a_{13}/a_{12}$. Put $h=u_3-e-f$. Then $\ell_1,\ell_2$ annihilate $h$ and $\ell_3(e)=\ell_3(f)>0$ by the triangle test. In particular $\ell_3(h)=-2\ell_3(e)$. The three forms are independent. Choose any nonzero $k$ in their common kernel. In coordinates $xe+yf+zh+wk$ the forms, up to positive factors, are

$$
 \ell_1=y,\qquad\ell_2=x,\qquad\ell_3=x+y-2z .
$$

This choice of basis used no orthogonality. The third ray has coordinates $(1,1,1,0)$.

## 4 · Two reflections and a continuous dilation

The first wedge supplies $(x,y,z,w)\mapsto(\lambda x,y/\lambda,z,w)$ and $R_{12}(x,y,z,w)=(x,y,-z,-w)$. The second signed reflection fixes $e,u_3$ and negates its edge. Projecting onto these rays gives

$$
 R_{13}(x,y,z,w)=(x-4z+4y,\ y,\ 2y-z,\ -w).
$$

The product $R_{13}R_{12}$ is $N_2$ in the family

$$
 N_t(x,y,z,w)=(x+2tz+t^2y,\ y,\ z+ty,\ w).
$$

Conjugation by the first dilation multiplies the parameter by $\lambda$ and inversion changes its sign. Consequently every $N_t$ preserves $P$. Here is precisely where the second wedge is used. The polynomial $xy-z^2$ is now invariant.

If $y>0$, apply $N_{-z/y}$ followed by the dilation of factor $y$. Membership reduces to $(xy-z^2,1,0,w)\in P$. If $w=0$, this requires and suffices that $xy-z^2\ge0$ by the two rays and the supporting planes. Otherwise reflection, positive scaling and one more dilation reduce it to

$$
 \left(\frac{xy-z^2}{w^2},1,0,1\right)\in P.
$$

The possible first entries form a closed upper interval. It is nonempty by interior, adding $f$ if needed before reducing. Its infimum $\kappa$ is nonnegative. If zero belonged, dilation and closure would put $(0,0,0,1)$ in $P$ and reflection would put its negative there too. Hence $\kappa>0$. At $y=0$ add a positive multiple of $f$ and take the limit. The inequality forces $z=w=0$, and the remaining ray is indeed present. We have proved

```math
 \boxed{P=\{(x,y,z,w):x,y\ge0,\quad xy\ge z^2+\kappa w^2\}.}
```

With $T=(x+y)/2$, $X=(x-y)/2$ and $Z=\sqrt{\kappa}w$ this reads $T\ge\sqrt{X^2+z^2+Z^2}$. The relative scale $\kappa$ depends on the choice of fourth unit and the actual cone. The three contacts alone do not measure that scale. [Wedge.shape](Wedge.lean) proves §4 from the scalar symmetry, order and closure inputs listed in Wedge.Input.

**What four contacts buy.** With a fourth independent contact and the same inclusions for all six pairs, each supporting form must be proportional to the Lorentz pairing with its ray. Indeed the displayed cone is self-dual under that pairing and equality between nonzero future vectors requires parallel null vectors. Each dilation is then a genuine Lorentz boost. The six infinitesimal generators are proportional to the exterior products of the four basis rays under the metric identification, so they span the Lorentz algebra. The derivative of the six-factor product at the identity is invertible. The inverse function theorem gives a neighborhood and products generate the connected group. Each product is implemented on translations, so the joint spectrum is invariant under all connected Lorentz transformations. This reasoning requires no choice of implementers satisfying a group law on the local algebras.

For four rays, symmetrize the six pairs as in §3 and denote the entries above the zero diagonal in row order by $a,b,c,d,e,f$. The determinant is $(af-be-cd)^2-4becd$ by expansion. It must be strictly negative. This is exactly the strict triangle test for $\sqrt{af},\sqrt{be},\sqrt{cd}$. Conversely the three by three leading submatrix has one positive and two negative eigenvalues by its trace and positive determinant. A negative four by four determinant then gives one positive and three negative eigenvalues by a Schur complement. A matrix passing the test realizes a Lorentz Gram matrix with future null basis vectors, since the pairings are positive. That test alone constructs no quantum system.

## 5 · Where it breaks

Take two independent massive scalar free fields in a product vacuum, each obtained from an ordinary field by an invertible spatial rescaling. Use the same time and longitudinal coordinate, with energies

$$
 E_1^2=m_1^2+p_x^2+4p_y^2+p_z^2,\qquad
 E_2^2=m_2^2+p_x^2+p_y^2+4p_z^2 .
$$

The longitudinal wedge $x>|t|$ is common, unchanged under the rescalings. Its product vacuum is cyclic and separating. The two positive ray translations are $(1,\pm1,0,0)$ with forms $t\mp x$. The cone $P$ at time one is the intersection

$$
 v_x^2+v_y^2/4+v_z^2\le1,\qquad v_x^2+v_y^2+v_z^2/4\le1 .
$$

These conditions follow by minimizing $E-v\cdot p$ in each species, or taking large momenta when either inequality fails. They suffice for arbitrary sums of such momenta. At a common boundary point with $v_y=v_z\ne0$ the two normals disagree. No invertible linear change turns this crease into a smooth Lorentz cone. One wedge does not suffice.

For a different test, let the speeds agree at one in $x,y$ and be one and two respectively in $z$. Any three distinct future null directions in the $t,x,y$ plane work with their usual supporting forms and wedges. $P$ has the slower unit speed, while the faster field propagates outside it. The two-point spectrum need not be invariant under boosts mixing $t,z$. For example choose the faster field of mass one and the slower of mass three. A small nonzero unit-speed longitudinal-in-$`z`$ boost of the faster rest momentum lies below both one-particle energies at the new momentum and below the two-particle minimum. Thus even the support of the joint spectrum can fail that symmetry. [The comparison](index.html) exhibits both examples.

There is a substantial literature on recovering spacetime from modular data, including [Summers and White](https://arxiv.org/abs/hep-th/0304179). The claim evaluated here is the stated sufficient configuration for the **positivity cone**, with explicit failures and a separate argument for identifying propagation. No historical priority or experimental verification is claimed.
