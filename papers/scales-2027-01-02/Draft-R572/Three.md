# R572 · Counting both signs on a flat three-torus

**Mathematical result on paper.** In three dimensions the count suggested by the finite trials is exact for every periodic Euclidean tetrahedral tiling under the assumptions below. It also holds when the triangulation fails the empty-sphere test. The reason for the subtraction of one becomes visible when a wave is made arbitrarily long.

Let a full-rank translation lattice $\Lambda$ act on a locally finite, face-to-face simplicial tiling of $\mathbb R^d$ by straight nondegenerate simplices. Use finitely many simplex orbits, $N$ vertex orbits and $E$ unoriented edge orbits. Keep distinct orbits even if their endpoints coincide in the quotient. A character $\chi(\lambda)=\exp(i k\cdot\lambda)$ prescribes how amplitudes change under translation. Write $k=0$ for the trivial character, modulo reciprocal periods. Dimensions within each character are complex dimensions. The ordinary periodic count at zero also holds over the reals.

In dimension three set $S=\sum_e\ell_e\theta_e$ where $\theta_e=2\pi-\omega_e$ and $\omega_e$ is the sum of interior dihedral angles. Use the Hessian $K$ at the flat metric in coordinates $\ell_e^2$, with increment $q_e=\delta(\ell_e^2)$. Equivalently work with the finite-range operator on the cover and its Hermitian matrix $K(k)$ on each character. Schläfli cancellation gives $`dS=\sum_e\theta_e\,d\ell_e`$ and hence

```math
(Kq)_e=\frac{\delta\theta_e(q)}{2\ell_e}.
```

**Theorem.** The inertia before removing any directions is

| Character | Positive | Zero | Negative |
| --- | ---: | ---: | ---: |
| $k=0$ | $N-1$ | $3N+3$ | $E-4N-2$ |
| $k\ne 0$ | $N$ | $3N$ | $E-4N$ |

Removing the displacements and, at zero, cell strains removes exactly the middle column. Every sign here uses the stated convention for $S$.

## 1. The kernel of the deficit derivative in dimensions three and four

Here $d=3$ or $4$, and $\theta_h$ denotes the angular deficit at a codimension-two simplex $h$. The following argument concerns **all individual linearized deficits**. In dimension four the Hessian pairs these with derivatives of triangle areas. Its kernel requires separate analysis.

An increment with every $\delta\theta_h=0$ can be written on the cover as

$$
 q_{xy}=2(y-x)\cdot(v(y)-v(x))
$$

for a vertex displacement $v$, unique modulo a single Euclidean Killing field $b+Ax$ with $A^\top=-A$. To see existence, first work over the reals. For each simplex vary its squared lengths linearly with parameter $s$. Nondegeneracy gives smooth Euclidean realizations near $s=0$ by factoring the edge Gram matrix. Start in one simplex and place successive adjacent simplices across their shared facets, on the opposite side. A dual circuit around $h$ returns with a motion fixing the developed hinge pointwise, a rotation in its normal plane by the deficit up to orientation. This follows by taking a transverse two-dimensional section and adding the sector angles. Its first derivative is zero when $\delta\theta_h=0$, since the rotation itself is identity at $s=0$. Motion of the hinge contributes nothing to the derivative of the identity.

These circuits and backtracks suffice. The dual cell decomposition of the cover is a subdivision into dual blocks of a triangulated $\mathbb R^d$, with the circuits bounding its two-cells. Its two-skeleton is simply connected since higher cells leave the fundamental group unchanged. Every finite loop is therefore a product of conjugated such relations, and each has trivial first-order return. Differentiating placement gives a path-independent displacement, agreeing at a vertex throughout its connected star. Only finite paths are needed. Conversely moving vertices preserves zero deficits to first order, since each finite star remains locally embedded for sufficiently small perturbations. For uniqueness, zero edge changes restrict to an infinitesimal rigid motion on each simplex by the edge Gram equations. Two such motions agreeing on a facet coincide, since a skew matrix vanishing on a hyperplane is zero. Complexification gives the same result for arbitrary complex amplitudes.

Now put $\Delta_\lambda v(x)=v(x+\lambda)-\chi(\lambda)v(x)$. The character condition on $q$ implies every $\Delta_\lambda v$ is Killing. These operators commute.

* For a nontrivial character choose $\lambda$ with $\chi(\lambda)\ne1$. On Killing fields $\Delta_\lambda$ has diagonal blocks $(1-\chi(\lambda))I$ in translation and rotation coordinates, so is invertible. Subtract the unique Killing field making $\Delta_\lambda v=0$. Commutation gives $\Delta_\lambda\Delta_\mu v=0$ for every $\mu$, so invertibility on Killing fields gives $\Delta_\mu v=0$. Thus $v$ has this same character and is unique. The dimension is $dN$.
* At zero write $\Delta_\lambda v=b_\lambda+A_\lambda x$. Comparing two orders of translation gives $A_\lambda\mu=A_\mu\lambda$. Composition shows $A_\lambda$ is additive in $\lambda$. Extend it linearly from the lattice. The trilinear form $x\cdot A_y z$ is symmetric in its last two slots and antisymmetric in its first and third. Alternating these two exchanges around the six permutations gives the negative of the original value, so it vanishes. Hence all $A_\lambda=0$, and $b_\lambda=L\lambda$ for a linear map $L$. The displacement is periodic plus $Lx$. Discarding translations and the skew part of $L$ gives dimension $d(N-1)+d(d+1)/2$. Uniqueness modulo Killing fields proves that no further redundancies remain.

For $d=3$ this proves both nullities of $K(k)$. The matrix varies continuously in $k$ and has constant rank on the punctured reciprocal torus. This set is connected, so the positive count there is a single integer $p$. Denote the count at zero by $p_0$.

## 2. The positive count away from zero

Use the fixed-boundary convex-polyhedron theorem of [Izmestiev and Schlenker, Definition 1.14 and Theorem 1.17, published version, p. 177](https://msp.org/pjm/2010/248-1/pjm-v248-n1-p10-s.pdf). For a triangulation of a convex polyhedron with $a$ interior vertices and $b$ flat boundary vertices, their matrix $M=(\partial\omega_i/\partial\ell_j)$ on interior edges has $a$ negative eigenvalues and nullity $3a+b$. The interior-edge operator in our convention is $-DMD$, with $D_{ee}=1/(2\ell_e)$. Thus its positive count is $a$. We arrange $b=0$ even though the quoted theorem allows flat vertices.

The quotient by $m\Lambda$ has positive count $p_0+(m^3-1)p$ by the finite Fourier decomposition of $\Lambda/m\Lambda$. Compare it to a convex triangulated region with the same interior stars.

1. Clip the cover to a generically translated fundamental parallelepiped of $m\Lambda$. Only $O(m^2)$ simplices meet its boundary. Indeed diameters are uniformly bounded and a fixed-width boundary layer intersects $O(m^2)$ original lattice cells. Triangulate polygonal faces of clipped cells consistently, keeping triangular faces intact. Cone triangulated faces to one interior point of each clipped nonsimplicial polytope. Keep all untouched tetrahedra. Each clipped cell has bounded complexity.
2. Choose four points whose tetrahedron strictly contains this entire box. Add them one at a time, each time coning the visible boundary triangles of the current convex hull to the new point. The choices can be generic so each new point avoids the planes of all current boundary triangles. Each is exterior when added, as a vertex of the final tetrahedron. Convexity makes these cones fill just the added region. With only four stages this adds $O(m^2)$ simplices. The final boundary consists of the four faces of the enclosing tetrahedron. All box vertices have become interior. The interior vertex count is $Nm^3+O(m^2)$.
3. Deep edges whose full incident tetrahedra stay away from the cut give the same principal matrix on the periodic and convex sides. Delete a fixed-width boundary layer wider than two maximal original simplex diameters so no surviving stars interact across the seam. Only $O(m^2)$ rows are discarded on either side, including all added edges. Restriction to a coordinate subspace of codimension $r$ can change the positive index by at most $r$, by intersecting a maximal positive space with that subspace.

The convex theorem therefore gives

$$
 p_0+(m^3-1)p=Nm^3+O(m^2).
$$

Dividing by $m^3$ and passing to the limit proves $p=N$. The estimate alone cannot decide $p_0$.

## 3. The three modes meeting zero

We determine the signs of the three modes lost at the trivial character. This is the linearized Regge finite-element calculation. See [Christiansen, On the linearization of Regge calculus, §§2–3, especially (57)](https://arxiv.org/pdf/1106.4266) for the strain, jump and distributional curvature methods. We give the signs and normalization explicitly.

Write $r_e=y-x$ and $t_e=r_e/\ell_e$. Each edge assignment $q$ represents a unique piecewise constant symmetric tensor $u(q)$ with $r_e^\top u(q)r_e=q_e$ on all edges of each simplex. Polarization in an edge basis proves uniqueness and existence. The tangential-tangential traces on a shared face agree. Define, with repeated indices summed,

```math
 (Cu)_{ij}=\epsilon_{iab}\epsilon_{jcd}\partial_a\partial_c u_{bd}.
```

Here $\epsilon$ is the alternating tensor. With $\delta_e$ the arclength measure, this convention gives

```math
 Cu(q)=-2\sum_e\delta\theta_e(q)\,t_e t_e^\top\,\delta_e .
```

For verification orient an edge by $t$ and in an incident face let $m$ be the inward ray perpendicular to the edge. Take $n=t\times m$ pointing from the minus to the plus tetrahedron. The jump $[u]=u_+-u_-$ is $na^\top+an^\top$ for some $a$. The first curl leaves the face measure with coefficient $(n\times a)n^\top$. The second curl has no normal derivative term since $n\times n=0$. On the edge it contributes $(n\times a)t^\top$ by planar integration by parts with outward conormal $-m$ and $m\times n=t$. The sum is symmetric, so its coefficient along $tt^\top$ is $-\sum m^\top[u]n$. In each sector the strain is realized by $I+su/2$. The angular velocity of a bounding ray in the normal plane is $n^\top u m/2$ in a frame with no spin around $t$. First-order tilt of the plane only changes the longitudinal component. Subtracting incoming from outgoing velocities for each sector gives $\delta\omega_e=-\sum m^\top[u]n/2$. This proves the distribution formula.

For a smooth symmetric test field $f$ of character $k$, set

```math
 (If)_e=\int_0^1 r_e^\top f(x+s r_e)r_e\,ds .
```

The distribution identity gives the exact pairing over one period $\Omega$ with conjugation in the first slot,

$$
 (If)^\dagger K(k)q=-\tfrac14\langle f,Cu(q)\rangle_\Omega
                  =-\tfrac14\langle Cf,u(q)\rangle_\Omega .
$$

Indeed each integrated tangential component is $`(If)_e/\ell_e`$. Opposite faces cancel under integration by parts because the paired characters agree. Equivalently, first pair on a finite periodic cover for torsion characters and divide by its multiplicity.

Fix a unit vector $\nu$, let $k=\tau\nu$, and take symmetric matrices $A,B$ transverse to $\nu$, meaning $A\nu=B\nu=0$. Set $f_A=e^{ik\cdot x}A$, $a_A=If_A$ and $Jv=\nu\times v$. We have $Cf_A=-\tau^2 e^{ik\cdot x}JAJ^\top$. On a period, $`u(a_B)=f_B+O(|\tau|\|B\|)`$ by exact reproduction of constants and the fixed finite list of simplex shapes. Hence

```math
 a_A^\dagger K(k)a_B
 =\frac{|\Omega|\tau^2}{4}\langle A,JBJ^\top\rangle_F
   +O(|\tau|^3\|A\|\|B\|).
```

The same exact pairing with arbitrary $q$ gives $`a_A^\dagger K(k)q=O(\tau^2\|A\|\|q\|)`$, since $u(q)$ has uniformly bounded norm per period for fixed mesh and unit character. On the transverse plane $J$ rotates by a right angle. Conjugation acts by $+1$ on the transverse trace and $-1$ on both traceless components. Thus the displayed three-dimensional block has one positive and two negative signs for small nonzero $\tau$.

To control mixing, fix $V=\ker K(0)^\perp$. The three vectors from a basis of transverse tensors are independent at zero by constant reproduction and lie in the kernel by §1. Together with $V$ they remain independent near zero. The compression to $V$ stays invertible with the old nonzero inertia. Its coupling to these three vectors is $O(\tau^2)$, so eliminating that block by congruence changes the three-dimensional block by $O(\tau^4)$. The leading signs persist. This compression already has rank $`\mathrm{rank}\,K(0)+3=\mathrm{rank}\,K(k)`$ by §1. It therefore accounts for the entire nonzero inertia. In particular $p=p_0+1$, giving $p_0=N-1$ and proving the theorem.

## 4. What this settles

The sign count is independent of the local triangulation within the stated class. With the opposite overall sign there are exactly $N-1$ negative directions on the periodic quotient. A prescription that rotates each of those directions by the same quarter turn would give a phase depending only on $N$ at fixed orientation. A contour still needs independent justification. This argument assumes a flat Euclidean covering, gives no dynamics selecting it, and leaves the four-dimensional Hessian question to a separate argument.

The [numerical check](three.py) independently differentiates angles in transverse sections and tests both the inertia and the small-wave coefficient. Run `python three.py` with NumPy and assertions enabled. The [transcript](three.txt) covers a symmetric lattice, a sheared non-Delaunay lattice and eight periodically perturbed vertices. For the last mesh with 56 edges the counts were $(7,27,22)$ at zero and $(8,24,24)$ at each of twelve nontrivial characters. The reported normalized errors are operator norms of the three-dimensional block, multiplied by $4/(|\Omega|\tau^2)$ and compared with $\mathrm{diag}(1,-1,-1)$ before and after eliminating $V$. The proof above is on paper, with the fixed-boundary theorem as a cited input. No priority or machine verification is asserted.
