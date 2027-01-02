# Can hidden bands repair the exact echo?

**Proposed extension for independent mathematical review**  
[Elementary result](NoGo.md) · [Realized weaker conditions](Realize.md)

This argument uses finite free resolutions. It is separate from both the elementary no-single-cone argument and the explicit three-port example. It has no Lean certificate. The key comparison in section 4 works directly on the homology of the evaluated free complex. It makes no assumption that the resolution stays exact after evaluation.

## Proposed theorem

Assume all of the following.

* The finite microscopic matrix $U(k)$ is a unitary Laurent polynomial on the full three-torus. A fixed full spectator-qubit algebra commutes with it at every twist.
* A fixed isometry $J$ and a Hermitian Laurent polynomial $D$ obey $BJ=JD$ for $B=(U+U^{-1})/2$. The spectrum of $D(k)$ lies in $[-1,1]$, and $1$ is absent for every nonzero twist. This holds for the calibrated irreducible reciprocal case of [NoGo, section 3](NoGo.md) on the faithful closed-mark torus.
* At zero, the **whole** microscopic phase-zero eigenspace $E$ is a nonsingular Pauli cone times a spectator qubit, as in [NoGo](NoGo.md). A fixed pilot in $`E\cap\mathrm{im}\,J`$ is maximally entangled between the two cone and two spectator coordinates. The weaker requirement actually used below is that the span of the images of the ports under the conserved algebra contains $E$ at that point.

Then these assumptions are incompatible. The proposed strengthening is that adding other states at other twists, even if they have zero overlap with every measured port there, cannot restore all the assumptions simultaneously. Full microscopic conservation at every twist and a fixed observable representation are stronger than conservation of only the tangent matrices. A changing choice of basis for the spectator must be justified separately.

## 1. Isolate the algebraic part carrying the observed eigenvalue

Use $R=\mathbb C[z_1^{\pm1},z_2^{\pm1},z_3^{\pm1}]$. Every Laurent identity on the physical torus holds over $R$ by Fourier uniqueness. In particular $U^{-1}$ is Laurent. Let $N$ be the microscopic dimension and $m$ the number of columns of $J$. Form

$$
 p(X)=\det\big((X^2+1)I_m-2X D\big),\qquad
 S=\ker\big(p(U):R^N\longrightarrow R^N\big).
$$

The polynomial is monic with constant term one. The notation first takes the scalar-coefficient characteristic expression over $R$, then evaluates that scalar polynomial on $U$. By Cayley–Hamilton and $BJ=JD$, $S$ contains the columns of $J$ and their images under the fixed spectator algebra. Both $U$ and $U^{-1}$ preserve $S$. At each physical twist the roots of $p$ lie on the unit circle. The only possible root on the nonnegative real axis is $+1$, and only at the zero twist.

One must not identify the specialization of $S$ at a momentum with the ordinary matrix kernel there. Ranks can jump. The next steps keep all degrees of a free resolution.

## 2. A closed interpolation except at one point

Choose a bounded finite free resolution $F_\bullet$ of $S$ over $R$ in nonnegative homological degrees. For existence, take finite polynomial generators for a module before localization by clearing denominators from a finite presentation, apply Hilbert's syzygy theorem for the polynomial ring over the field, then localize. Finiteness of $S$ follows from Noetherianity. Lift the automorphism $`U|_S`$ to a chain endomorphism $u$ of this resolution. Here is the lifting argument. Choose the map on each basis vector of $F_0$ to lift the prescribed image in $S$ through the augmentation $\epsilon:F_0\to S$. In degree $n>0$ the desired image of a basis boundary is already defined and is a cycle, using the augmentation for $n=1$. Exactness over $R$ gives a preimage. This constructs a chain map. If a chain map $f$ induces zero on $S$, construct a homotopy $b$ by the same procedure. In degree zero lift $f_0$ into $F_1$ since $\epsilon f_0=0$. In degree $n>0$, lift $f_n-b_{n-1}\partial_n$ into $F_{n+1}$ since its boundary vanishes by induction. Thus $f=\partial b+b\partial$. In particular $p(u)$ is chain homotopic to zero.

Let $C(t)$ be the mapping cone of $u-tI$, for $0\le t\le2$. With differentials lowering degree and source shifted up one, its differential is

```math
 \partial_{C}=
 \begin{pmatrix}\partial_F&u-tI\\0&-\partial_F\end{pmatrix}.
```

Evaluate at a physical twist. On every homology group of the resulting fiber of $F$, the induced endomorphism is annihilated by $p_k$, since the polynomial homotopy still holds after evaluation. Consequently $u-tI$ induces isomorphisms on every such group except possibly at $(t,k)=(1,0)$. The mapping cone is therefore acyclic everywhere else. At $t=0$ it is also acyclic over the entire Laurent ring, since $`U|_S`$ is an automorphism.

## 3. Why the local charge in this cone must vanish

On any acyclic fiber with differential $d$ form the invertible matrix

```math
 W=(d+d^\dagger)_{\mathrm{odd}\to\mathrm{even}} .
```

Here the underlying bases are fixed. Invertibility follows from the acyclic finite-dimensional Hodge decomposition, since $\Delta=dd^\dagger+d^\dagger d$ has kernel equal to the harmonic representatives of homology. Use the trace three-form integral of [NoGo](NoGo.md) on $W$. Direct sums add. Shifting a complex by one negates the integral, since the matrix becomes minus its adjoint up to constant permutations. Polar deformation reduces this sign assertion to inversion of a unitary.

At $t=2$ the family can be contracted to the cone of $-2I$ by shrinking $u$ to zero, since its induced eigenvalues on fiber homology have modulus one. In that cone scale both occurrences of $\partial_F$ to zero. The result is constant.

At $t=0$ the bounded exact free complex over $R$ splits. Starting in its lowest degree, each surjection onto the preceding cycles splits because the target is projective by induction. This supplies a Laurent contraction $h$ with $dh+hd=I$ and $h^2=0$. The odd-to-even matrix of $d+h$ has Laurent inverse because the square on total degree is $I$. Its integral is zero by the elementary radial argument in [NoGo](NoGo.md).

For clarity, the fiberwise Hodge choice has the same integral as this Laurent choice. First deform $d+d^\dagger$ to $d+d^\dagger\Delta^{-1}$ by interpolating the positive factor from $I$ to $\Delta^{-1}$, which commutes with $d,d^\dagger$. The square stays invertible. Next interpolate linearly between $d^\dagger\Delta^{-1}$ and $h$. Each intermediate $b$ satisfies $db+bd=I$. Replacing it by $bdb$ preserves that identity and ensures square zero since $db^2d=(I-bd)(I-db)=0$. The endpoints are unchanged. This gives the required invertible homotopy.

Both end integrals therefore vanish. Stokes' theorem on the cylinder outside a small ball about $(1,0)$ gives zero integral on the enclosing three-sphere for $C(t)$.

## 4. Comparison to the physical cone at the singular point

Let $G_\bullet$ be $R^N$ in degree zero. The augmentation followed by inclusion gives $j:F\to G$ satisfying $ju=Uj$ as chain maps. Fix the **constant** orthogonal projector $P$ onto $E$ at $k=0$. It is not required to be a spectral projector at other twists. Every column of $P$ belongs to $S$ over the Laurent ring because the fixed pilot and its four spectator matrix-unit translates belong to $S$ and span $E$. Choose a chain map $h:G\to F$ lifting the columns through the augmentation, so $jh=P$ identically.

The point of this constant perturbation is that

$
 A=U-I-P,\qquad a=u-I-hj
$

satisfy three properties. First, $A$ preserves $S$ and $a$ lifts $`A|_S`$. Second, $A(0)$ is invertible, acting as $-I$ on $E$ and as $U(0)-I$ on $E^\perp$. Third, if $q(X)=\det(XI_N-A)$, then $q(a)$ is chain homotopic to zero by Cayley–Hamilton on $R^N$ and the lifting argument of section 2. Here $A(0)$ denotes the matrix at zero twist, with every Laurent variable equal to one.

Evaluate at that twist. A polynomial chain homotopy survives evaluation term by term, even though tensoring the resolution with the residue field can destroy exactness. On each finite-dimensional homology space $H_n$ of the evaluated $F$, the endomorphism $`a_*`$ is annihilated by the specialized $q$ whose constant term is nonzero. Therefore $`a_*`$ is invertible. The potentially nonzero spaces $H_n$ for $n>0$ are precisely the higher Tor terms that a calculation with the ordinary kernel could miss.

Consider the commuting square between $u-I$ on the evaluated $F$ and $U(0)-I$ on the evaluated $G$, with vertical maps $j$. Its induced maps on homology satisfy the following.

* For $n>0$, $`j_*=0`$, so $`(u-I)_*=a_*`$ is invertible.
* In degree zero, $`K=\ker(j_*:H_0\to\mathbb C^N)`$ is invariant under $`(u-I)_*`$ and $`a_*`$. These agree on $K$, hence are invertible there by finite dimensionality.
* The image $`V=\mathrm{im}\,j_*`$ contains $E$ because $`j_*h_*=P`$. It is invariant under $U(0)$. On $\mathbb C^N/V$ the induced $U(0)-I$ is invertible since the unitary is diagonalizable and the entire eigenvalue-one space lies in $V$.

Consequently $`j_*`$ identifies the kernels and cokernels of $`(u-I)_*`$ and $`(U(0)-I)_*`$ in every degree. Explicitly, passing from $H_0$ to $H_0/K$ does not change either because the action on $K$ is invertible. To lift a kernel vector, subtract the unique element of $K$ with the same image under the endomorphism. The cokernel is unchanged because all of $K$ is already in that endomorphism's image. Similarly enlarging $V$ to $\mathbb C^N$ leaves the kernel in $V$, and every cokernel class has a representative in $V$ by invertibility on the quotient. Any such representative in the full image has a preimage in $V$, again by quotient invertibility.

For a chain map $f$ from a complex to itself, the cone homology in degree $n$ is an extension of the kernel of $`f_*`$ in degree $n-1$ by its cokernel in degree $n$. Indeed a cycle $(x,y)$ obeys $\partial y=0$ and $\partial x=-fy$. Projection onto $[y]$ therefore hits exactly that kernel. When $[y]=0$, subtract a cone boundary to make $y=0$, leaving the class of $x$ modulo boundaries and the image of $`f_*`$. The construction commutes with maps of squares. The kernel and cokernel identifications just proved therefore imply that the natural map

$
 C(t)=\mathrm{Cone}(u-tI)\ \longrightarrow\
 C_{\rm phys}(t)=\mathrm{Cone}(U-tI)
$

induced by $j$ gives isomorphisms on homology at $(t,k)=(1,0)$. Its own mapping cone is acyclic there by the same cycle argument for maps between two complexes. Acyclicity is open by invertibility of the finite Hodge matrix. This double cone is therefore acyclic on a sufficiently small ball including its center.

On the boundary three-sphere the two individual cones are acyclic. For the physical cone this follows from the isolated Pauli contact and the gap of its complement there. The double cone's integral is zero since its matrix extends invertibly across the ball. Scaling the off-diagonal comparison map of the double cone to zero on the sphere preserves acyclicity because both individual complexes there are acyclic. At zero coupling the double cone splits as the physical cone plus the shifted algebraic cone. Thus their local integrals must agree.

The physical odd-to-even matrix is just $U-tI$. Its local integral has magnitude two by [NoGo, section 2](NoGo.md). This contradicts section 3 above.

## Scope and background

In fact it suffices that the **values at zero of Laurent sections in $S$** span a space containing $E$. To see this, replace $P$ in section 4 by a Laurent matrix whose columns lie in $S$ and whose value at zero is the orthogonal projector onto $E$. Choose the columns separately by the spanning condition. The proof only needs the projector property at zero, so every step remains valid. Fixed spectator conservation and the Bell pilot supply even the constant columns. Mere inclusion of $E$ in the kernel of the evaluated matrix $p(U)(0)$ would not suffice for this argument. No assumption on the number or dispersions of other hidden bands is used away from zero. At zero, another phase-zero band outside the stated cone would invalidate the invertibility test on $E^\perp$.

The proof is intended to separate phase-zero doubling of the full microscopic unitary from the more stringent question of which branches an exact finite Laurent observation can isolate. It relies on exact polynomial identities, the absence of other holonomy points in the chosen faithful torus and the complete microscopic phase-zero eigenspace at the origin. The [realized example](Realize.md) meets the weaker asymptotic conditions and visibly violates the polynomial echo requirement away from the origin.

For the use of algebraic methods in strictly short-range models see [Read, Compactly-supported Wannier functions and algebraic K-theory](https://arxiv.org/abs/1608.04696). For the underlying homological tools see [The Stacks Project on projective resolutions](https://stacks.math.columbia.edu/tag/0643). These sources supply background. The application to the marked echo problem above is a proposed argument.
