# What reaches a receiver at full strength?

**The Bounded Observer · R168 · Coherent transport · Research in progress**

[Overview](README.md) · [Checks](Checks.md) · [Python replay](wavecheck.py) · [Numerical receipt](wavecheck.txt)

Two worlds use the same six elementary shifts per tick. They agree on the small-momentum Weyl equation, preserve the same noisy backgrounds and have a nonzero amplitude at each extreme corner after any number of ticks. **Changing the order of the shifts changes which distant observers can exchange a reliable bit.**

At 1,024 ticks put two cubical devices of radius 96 at the origin and at $(1448,1448,1448)$. In one order a single prepared mode has a numerically calculated transfer probability above $0.993$. In the other an analytic bound puts the transfer probability of **every** mode between those cubes below $10^{-11}$. The same test works at any uniform background filling. This is a calculation in a model. No physical device was run.

There is a further distinction even when the limiting cone is round. To sustain any fixed positive contrast on its boundary, the necessary and sufficient growth of the two equal device radii is $t^{1/3}$ along an axis and $t^{3/5}$ along **every fixed non-axis direction**. The limiting cone forgets some features of the underlying dynamics. The cost of measuring it retains them.

## The experiment and the result

A one-particle state lives on $\mathbb Z^3$ with two components per site. Use the Fourier convention $\widehat f(k)=\sum_x e^{-ik\cdot x} f(x)$ with normalized measure on the torus. For Pauli matrices $\sigma_j$ put $D_j(k)=\exp(-ik_j\sigma_j)$. This shifts the two eigencomponents one site in opposite directions. One tick applies the factors in the indicated matrix product, rightmost first.

| Order | One tick $U(k)$ | Velocities at sustained contrast |
|---|---|---|
| Palindrome $S$ | $D_xD_yD_zD_zD_yD_x$ | $v_x^2+v_y^2+v_z^2\le4$ |
| Grouped $C$ | $D_xD_xD_yD_yD_zD_z$ | $v_i^2+v_j^2\le4$ for every pair $i\ne j$ |

The apparatus has a shared tick count, a specified lattice, coherent control of modes in each cube and a supply of bits to encode. These are physical inputs. For integer flight time $t$ let $n$ be $tv$ rounded componentwise, $A=[-W,W]^3\cap\mathbb Z^3$, $B=n+A$, and $\Pi$ denote spatial restriction including both components. The quantity studied is

```math
\alpha(t,W,n)=\|\Pi_B U^t \Pi_A\|_{\mathrm{op}}.
```

For any fixed $v$ in the indicated closed body and any fixed $`0<q_*<1`$, one can attain $`\alpha^2\ge q_*`$ for all sufficiently large $t$, with $W=o(t)$. For $S$ on the boundary the smallest such radius is $\Theta(t^{1/3})$ on the six axes and $\Theta(t^{3/5})$ elsewhere. In the interior of $S$ and throughout $C$, $W=O(\sqrt t)$ suffices. We make no optimality claim for those last radii. Outside the relevant body $\alpha$ decays exponentially for **every** choice $W=o(t)$.

The first body gives a future cone $|x|^2\le4t^2$, $t\ge0$, of Lorentzian quadratic form. The second is an intersection of three cylinders at unit time. For instance, it contains $(\sqrt2,\sqrt2,\sqrt2)$ of squared speed 6. Its boundary has straight segments, so an invertible linear change of spatial coordinates cannot turn it into an ellipsoid. Relabeling displacements by $x'=Mx$ turns the round inequality into $x'^\top(MM^\top)^{-1}x'\le4t^2$. The round case gives a cone in calibrated coordinates. It supplies neither a boost symmetry of the lattice nor agreement of every possible probe.

### What a bit means on a noisy background

One can perform the following finite experiment on a periodic box with side greater than $`2(2t+W+|n|_\infty+2)`$ to avoid wraparound. Lift the one-particle evolution to the number-preserving fermionic evolution. Fill each mode independently with probability $p$. The state is proportional to a function of total occupation and has the same product form in any orthonormal mode basis. This includes the empty and full limits. It is stationary for both laws.

Encode $b=0,1$ by replacing the occupation of one normalized mode $f$ in $A$ with $b$, leaving the orthogonal modes in that background. Let $\psi=U^tf$ and $`q=\|\Pi_B\psi\|^2`$. When $q>0$, use the normalized mode $g=\Pi_B\psi/\sqrt q$ in $B$. It equals $`\sqrt q\,\psi+\sqrt{1-q}\,h`$ for a complementary unit mode $h$ when $q<1$. All other receiver modes perpendicular to $g$ are perpendicular to both $\psi$ and $h$. Changing basis within the background leaves those modes independent and unchanged. Thus the entire reduced receiver state is a common product background times a single diagonal bit with occupation probability

$$
p_b=p+(b-p)q.
$$

The endpoints follow directly. The trace distance is $p_1-p_0=q$, so a mode sorter and occupation readout attain the optimal equal-prior success $(1+q)/2$. Maximizing over $f$ gives $q=\alpha^2$. Reading any prescribed normalized mode $g_0$ in $B$ instead gives the same formula with $q=|\langle g_0,U^t f\rangle|^2$. This last option needs no optimal receiver search.

The protocol needs control of order $W^3$ modes per device, a source or sink of occupation, and timing at preparation and collection. A single chosen mode can be sorted by two-mode rotations along a spanning tree, eliminating leaves toward the root. A bounded-degree tree of depth $O(W)$ permits $O(W)$ layers of disjoint rotations with local gates. This estimate assumes programmable local rotations and a way to stage or hold the modes while sorting. Preparation and decoding are separate from flight time. Each overwrite or read uses a finite apparatus, with its size growing in the limit. No coherent superposition of different total charges is required.

For independent repetitions of the same experiment with a fixed desired error strictly between zero and one half, a small $q$ costs $\Theta(q^{-2})$ trials if $p$ stays away from zero and one. The two Bernoulli laws have relative entropy at most $q^2/[p_0(1-p_0)]$ by $\log x\le x-1$. Additivity and Pinsker's inequality give the lower bound. Thresholding the sample mean midway and bounding its variance give the upper bound. In vacuum the exact error is $(1-q)^N/2$ for $N$ repetitions, giving $\Theta(q^{-1})$. The radius claims above fix a single use, one encoded mode and fixed contrast. They do not bound arbitrary encodings that spend a growing number of modes or trials.

## What the six shifts do

Direct multiplication using the Pauli relations gives determinant one and eigenvalues $e^{\pm i\omega}$, with

$$
\cos\omega_S=\prod_j\cos(2k_j),\qquad
\cos\omega_C=\prod_j\cos(2k_j)-\prod_j\sin(2k_j).
$$

Both have $U=I-2i k\cdot\sigma+O(|k|^2)$ at zero momentum. Both have a unique extreme path to each corner $(\pm2t,\pm2t,\pm2t)$. Its matrix is a product of rank-one Pauli projections. Consecutive equal projections coincide and differing axes have overlap modulus $1/\sqrt2$. The exact corner operator norms are $2^{-2t}$ for $S$ and $2^{-(3t-1)/2}$ for $C$. A detector that cares only about a nonzero first arrival misses the difference between the two reliable regions.

The two dispersion laws after rescaling momenta, the ball and cylinder regions and exterior decay have prior treatments in [Cedzich, Joye, A. H. Werner and R. F. Werner, §5.4](https://arxiv.org/pdf/2408.02108#page=16). See also [Białynicki-Birula on Weyl lattice dynamics](https://arxiv.org/abs/hep-th/9304070), [Osborne and Linden on small controlled regions in spin transport](https://arxiv.org/abs/quant-ph/0312141) and [Haselgrove on singular-value encoding](https://arxiv.org/abs/quant-ph/0404152). Our focus here is the aperture needed by a finite-strength device, including the converse for arbitrary supported modes. We give direct arguments for the regions so the detector conclusion can be checked from the shifts.

## Why a receiver outside fails

For a real vector $y$, multiplication by $e^{y\cdot x}$ conjugates the finite-range walk into the symbol $U(k+iy)$. Suppose its spectral radius is at most $e^{H(y)}$, $H(y)\ge0$, uniformly in $k$. The two eigenvalues have product one. By Cayley–Hamilton, the coefficient of $U$ in $U^t$ is the sum of $t$ products of $t-1$ eigenvalues and the coefficient of $I$ is minus the analogous sum for $t-1$. This works even at repeated roots. Each single-step matrix has norm at most $`e^{2|y|_1}`$. Undoing the weights at the two cubes gives the finite inequality

```math
\alpha\ \le\ 2t\exp\!\left(2|y|_1+tH(y)-n\cdot y+2W|y|_1\right). \tag{1}
```

### Exact complex bound for the palindrome

Here the sharp spectral exponent is

```math
H_S(y)=\mathrm{arcosh}\!\left(\prod_i\cosh(2y_i)\right).
```

To see this, write $E_A$ for the filled ellipse with semiaxes $A,\sqrt{A^2-1}$, degenerating to a segment for $A=1$. Complex cosine maps the strip $`|\mathrm{Im}\,z|\le h`$ onto $E_{\cosh h}$ and points outside the strip outside the ellipse. We need $E_A E_B\subseteq E_{AB}$ for pointwise products.

Set $a=\sqrt{1-A^{-2}}$, $b=\sqrt{1-B^{-2}}$, $r^2=a^2+b^2-a^2b^2$. If $r=0$ this is immediate. Otherwise multiply the boundary point $A(c+ias)$, $c^2+s^2=1$, by a point of $E_B$, then normalize the output by the axes of $E_{AB}$. The map on the input unit disk is

```math
M=\begin{pmatrix}c&-ab s\\ as/r&bc/r\end{pmatrix}.
```

The diagonals of $I-M^\top M$ are $s^2 b^2(1-a^2)/r^2$ and $c^2 a^2(1-b^2)/r^2+s^2(1-a^2 b^2)$. Its off-diagonal is $-abcs(1-a^2)(1-b^2)/r^2$. The product of the diagonals dominates the squared off-diagonal, so this is a contraction. Scaling handles the interior. Applying the product inclusion twice bounds the complex half-trace and hence both eigenvalues. Equality occurs at $k=0$.

The function $z\mapsto\log\cosh(2\sqrt z)$ is concave on $z\ge0$ because $\tanh s/s$ decreases for positive $s$. Hence the maximum of $H_S$ at fixed $|y|$ is exactly $\mathrm{arcosh}(\cosh^3(2|y|/\sqrt3))=2|y|+O(|y|^3)$. This supplies an analytic check of the radial maximization illustrated near Eq. (5.21) in the cited preprint.

### Bound for the grouped order

Take $y$ supported on a coordinate pair $i,j$. Cyclically order the three doubled factors with the two weighted factors adjacent. The spectrum is unchanged. The real rotations about $i,j$ commute with their own imaginary shifts and can be placed outside the pair. The remaining real factor is unitary. Thus the spectral radius is bounded by the norm of $e^{2y_i\sigma_i}e^{2y_j\sigma_j}$, which equals $e^{H_C(y)}$ with

$$
H_C(y)=\tfrac12\mathrm{arcosh}(\cosh(4y_i)\cosh(4y_j))=2|y|+O(|y|^3).
$$

This follows by taking the half-trace of the positive squared product, whose determinant is one.

For $S$ choose a small fixed $y$ parallel to $v$ if $|v|>2$. For $C$ use the projection of $v$ onto any violated pair in the same way. In each case $v\cdot y>H(y)$ and $W=o(t)$, so (1) is exponentially small.

## Why the indicated velocities can be used

At a simple eigenvalue $e^{-i\omega(k)}$ the group velocity is $\nabla\omega(k)$. We first construct all required velocities and then bound the packet error.

### Palindrome

For the principal branch,

$$
\frac{|\nabla\omega_S|^2}{4}=
\frac{\sum_i\sin^2(2k_i)\prod_{j\ne i}\cos^2(2k_j)}
{1-\prod_j\cos^2(2k_j)}\le1.
$$

For independent binary trials of probabilities $\sin^2(2k_i)$ this is the chance of exactly one success divided by the chance of at least one. At a regular momentum equality requires a single active coordinate, giving axial velocity.

For a non-axis unit vector $u$, set $\tan(2k_i)=s u_i$ with all cosines positive and $s>0$. Put $`A(u)=\sum_{i<j}u_i^2u_j^2`$ and $B(u)=\prod_i u_i^2$. Direct differentiation gives

$$
\nabla\omega_S=\frac{2u}{\sqrt{1+A(u)s^2+B(u)s^4}}.
$$

This covers all nonzero interior speeds in that direction. For $v=(v_1,0,0)$ set $2k_1=\pi/2$, $2k_2=\arccos(v_1/2)$, $k_3=0$, including the origin. On the positive axial boundary use $k_0=(\pi/4,0,0)$, where $\omega_S(k_0+q)=\pi/2+2q_1+O(|q|^3)$. Reversals and permutations cover other axes. Non-axis boundary velocities require a limit near an eigenvalue crossing.

### Grouped order

A normalized two-component eigenvector has a unit Bloch vector whose coordinates are its Pauli expectations. The factors, in action order $z,y,x$, rotate this vector about their respective axes by angles $4k_j$. The final vector is the initial one. Differentiating the eigenphase, or taking the expectation of $iU^\dagger\partial_j U$, gives $v_j/2$ as component $j$ immediately before and after rotation $j$. At the join of rotations $i,j$ both components are prescribed, hence the pair inequalities.

Conversely write $w=v/2$. At each join put the two prescribed coordinates into a unit vector, with either sign for the remaining square root. For example the join after $x$ and before $z$ has vector $(w_x,\pm\sqrt{1-w_x^2-w_z^2},w_z)$. Successive joins have the required common component, so some rotation about that axis maps one to the next. Set $k_j$ to one quarter of the corresponding angle. The resulting closed sequence gives an eigenstate.

We must ensure the eigenvalue can be made simple. Degeneracy requires $|\cos\omega_C|=1$. Cauchy–Schwarz in the last angle bounds its square by $\cos^2(2k_x)\cos^2(2k_y)+\sin^2(2k_x)\sin^2(2k_y)$. Equality at one requires all three Bloch rotations to be identities or all three to be half-turns. In either case the absolute coordinates at every join coincide, so $|w|=1$. For $|w|=1$ and at least two nonzero components, choose two joins equal to $w$ and reverse one nonzero free component at the third. Of the two rotations touching that join, one has another nonzero, unchanged component in its rotation plane. Its angle is neither zero nor a half-turn. For a unit axial $w$, use a single nontrivial rotation about that axis. This completes the construction, including the boundary. As a direct check $k_j=\pi/8$ for all three gives $v_j=\sqrt2$.

### Compact packets with finite error

Choose a smooth nonzero envelope $\phi$ supported strictly inside $(-1,1)^3$, a carrier $k_0$ and its normalized eigenvector $\chi$. Prepare

$$
f_W(x)=c_W\phi(x/W)e^{ik_0\cdot x}\chi
$$

with $c_W$ normalizing the norm. The receiver tests its translate by $n$. With $q=k-k_0$ reduced to the nearest torus representative, for $j=1,2,3$ we have $`\||q|^j\widehat f_W\|_2\le C_j W^{-j}`$. Indeed each order-$`j`$ finite difference of the demodulated envelope costs $O(W^{-j})$ in normalized norm, and $|q_i|\le(\pi/2)|e^{iq_i}-1|$ on the fundamental interval.

At a fixed simple carrier, replacing the constant spinor by its projection onto the varying eigenbranch costs $O(|q|)$ locally. After matching a global phase the error of its evolution from pure translation is controlled by $|q|+O(t|q|^2)$, allowing for rounding. The complement of that neighborhood contributes $O(W^{-1})$ in norm by the first moment bound. Thus the state error in norm is $O(W^{-1}+t/W^2)$. The cubic axial expansion improves this to $O(W^{-1}+t/W^3)$.

For $S$ with target $2u$ off-axis take $k_0=r u$, $r=t^{-1/5}$. On $|q|\le r/2$ the projection derivative and phase Hessian are $O(1/r)$ and the carrier velocity is $2u+O(r^2)$. These follow from the polar expansion below. The discarded norm outside this neighborhood is $O(1/(rW))$. In total the state error is at most

$$
C\left(\frac{1}{rW}+\frac{tr^2}{W}+\frac{t}{rW^2}\right).
$$

Taking $W$ a sufficiently large constant times $t^{3/5}$ makes the error arbitrarily small for large $t$. The other cases use the corresponding earlier estimates. A norm error $\eta$ between unit vectors after phase matching gives overlap at least $1-\eta^2/2$. This proves the stated existence claims.

## Why smaller devices fail on the round boundary

These upper bounds allow **any** supported sender and receiver modes, including non-product and momentum-dependent polarization. Constants may depend on the fixed direction. They need not remain bounded as a non-axis direction approaches an axis.

### Non-axis rays

Fix $v=2u$, $|u|=1$, $A(u)>0$. We prove

$$
\alpha(t,W,n)\le C_u W^{5/3}/t,\qquad W\ge1. \tag{2}
$$

In an arbitrary normalized matrix element translate the receiver back to the origin. Both Fourier amplitudes now have $L^2$ norm one, first derivatives of $L^2$ norm at most $CW$ and supremum at most $CW^{3/2}$ by support and Cauchy–Schwarz. The phase on each eigenbranch is $n\cdot k-t\omega(k)$. In local charts absorb $e^{i(n-2tu)\cdot k}$ into the amplitude, costing a bounded derivative. A fixed smooth partition handles torus seams.

The only crossings occur when $2k_i\in\pi\mathbb Z$ for all $i$. In a small ball about each crossing write momentum relative to it as $q=re$, $|e|=1$. Apart from an additive constant each phase branch takes the form

$$
\omega=\epsilon\left(2r-\tfrac43 A(e)r^3+O(r^5)\right),
\qquad \epsilon=\pm1.
$$

Indeed the product of cosines up to sign is $1-2r^2+(\tfrac23+\tfrac83 A(e))r^4+O(r^6)$. Writing the positive small phase as twice the arcsine of the square root of half the cosine deficit shows that the remainder is smooth after factoring out the indicated polar powers. The branch projector, obtained from $U$ by subtracting the opposite eigenvalue and dividing by the eigenvalue separation, is smooth in $(r,e)$ down to $r=0$ and has spatial frequency derivatives $O(1/r)$ of first order.

Put $d=2-\partial_u\omega$. Away from these balls $d$ is bounded below by a positive constant since regular speed 2 is axial. Inside them

$$
d\ \ge\ c_u\left(|e-\epsilon u|^2+r^2\right),\qquad
|\partial_u d|\le C_u d/r.
$$

The leading deficit is $2(1-\epsilon u\cdot e)$. At alignment the $r^2$ coefficient equals $4A(u)>0$ and remains positive in a neighborhood by continuity. Elsewhere the leading term dominates for small $r$. Differentiating that leading term costs at most $2(1-(u\cdot e)^2)/r$, and the remaining derivative is $O(r)$.

For $`0<R`$ smaller than a fixed chart radius, isolate the part $r\le2R$ in a small fixed angular neighborhood of $\epsilon u$ by smooth radial and angular cutoffs. They equal one for $r\le R$ in a narrower angular neighborhood and their first derivatives are bounded by $C/r$. On the complement $d\ge c R^2$. Integration by parts once along $u$ there bounds the matrix element by

$$
C_u W/(tR^2).
$$

In detail, differentiating the amplitudes costs $O(W)$ in the integrated product. Differentiating the cutoff, projector or reciprocal deficit contributes an additional weight at worst $C/r$ after extracting the common factor $1/(tR^2)$. For either Fourier amplitude $F$ we have $`\|F/r\|_2\le CW`$ on a chart. Inside $r<1/W$ integrate the squared supremum bound against $r^{-2}$ in three dimensions, and outside use the $L^2$ bound. Puncture the crossings before integration by parts. The boundary terms vanish with the areas of the punctures at fixed $W,R$ on this complement.

It remains to bound the isolated aligned part without assuming the sender is a packet. Choose coordinate 3 with $|u_3|\ge1/\sqrt3$ after relabeling. Fourier transform only along that coordinate. At fixed longitudinal frequency in a crossing chart write $s=|q_3|$. On the isolated support $r\asymp s\le2R$. For $s>0$ scale the transverse variables as $q_\perp=s z$. The phase $\omega$ after subtraction of its constant and division by $s$ has the form

```math
\epsilon\,2\sqrt{1+|z|^2}+O(s^2)
```

on a fixed bounded disk, with uniformly bounded derivatives of each fixed order. Its Hessian is uniformly definite there for small $R$. The cutoff and projector also have bounded derivatives in $z$, since $s/R$ stays bounded. The transverse kernel between **any** two transverse sites has norm at most

$$
Cs^2\min(1,(ts)^{-1})\le CR/t.
$$

For clarity, the oscillatory estimate is uniform in the linear phase from the site difference. Square the absolute value of a scalar integral and use the difference variable $h$ between the two integration points. For a phase $F$ with uniformly definite Hessian on the disk, the derivative of $F(z+h)-F(z)$ along $h/|h|$ has magnitude at least $c|h|$. The added linear term becomes constant in $z$. Higher derivatives of the difference are $O(|h|)$. Integrating by parts three times on the smooth compact support bounds the inner integral by $C(1+ts|h|)^{-3}$. Its two-dimensional integral in $h$ is $O((ts)^{-2})$ for $ts\ge1$. Take the square root and restore the Jacobian $s^2$. The elementary area bound handles $ts<1$.

Each transverse window contains $O(W^2)$ sites. The operator norm between these windows is therefore at most $CW^2R/t$, uniformly in longitudinal frequency, even allowing unrestricted longitudinal extent. Partial Plancherel and restriction back to the cubes preserve the bound. Summing the finitely many pieces gives

$$
\alpha\le C_u\left(\frac{W}{tR^2}+\frac{W^2R}{t}\right).
$$

Choose $R=c W^{-1/3}$ with sufficiently small fixed $c$. This proves (2) and the non-axis necessity.

### Axial rays

Take $u=e_1$, put $a=\cos(2k_2)\cos(2k_3)$ and $D=1-a^2\cos^2(2k_1)$. On either branch

$$
F=\tfrac12\partial_1\omega=\pm a\sin(2k_1)/\sqrt D,\qquad
1-F^2=(1-a^2)/D.
$$

For $`0<R\le1/2`$ the transverse set $1-a^2\le R^2$ has area $O(R^2)$ because each transverse sine has magnitude at most $R$. At fixed $k_1$ its contribution to any transverse kernel is bounded by that area times a constant by unitarity. As above this gives operator norm $O(W^2 R^2)$.

On the complement $d=2(1-F)\ge R^2$. The eigenprojection derivative in $k_1$ is $O(1/R)$ by the eigenvalue gap $2\sqrt D\ge2R$ and bounded derivative of $U$. Direct differentiation gives $|\partial_1 F|\le 2(1-F^2)/\sqrt D$, so $|\partial_1 d|/d\le4/R$. The transverse cutoff is independent of $k_1$. One longitudinal integration by parts bounds the whole matrix element by

$$
\alpha\le C\left(W^2R^2+\frac{W}{tR^2}+\frac{1}{tR^3}\right).
$$

With $R=\tfrac12(tW^2)^{-1/5}$ this gives

$$
\alpha\le C\left[(W/t^{1/3})^{6/5}+(W/t^{1/3})^{9/5}\right].
$$

The same argument with the appropriate sign and axis covers each axial boundary velocity. Together with the compact packets this proves both sharp powers. The two mechanisms differ. A regular axial carrier has zero quadratic phase curvature. An oblique carrier approaching speed 2 must approach a crossing, where transverse spreading increases as the speed deficit decreases.

## Checking a finite separation

The [replay](wavecheck.py) prepares the product envelope proportional to $\prod_j(1-(x_j/W)^2)^2$ on the cube, modulates it by $k_0=(\pi/8,\pi/8,\pi/8)$ and chooses the eigenvector with eigenvalue $e^{-i\omega_C}$. At $t=1024$, $W=96$, test its exact translate by $n=(1448,1448,1448)$. The grouped transfer probability is approximately $0.99339$ to $0.99379$. These endpoints include a Fourier truncation estimate and are rounded for display. Floating-point roundoff is not interval certified.

The translated overlap is an integral of a trigonometric polynomial of degree at most $2t+2W+|n_j|$ in coordinate $j$. A shifted uniform grid with $4t+2W+3$ points per coordinate integrates it exactly before truncation. The code evaluates the central block only. Its omitted amplitude is bounded by the missing Fourier probability mass of the packet, since the spin matrix element has modulus at most one. This gives the displayed numerical range without simulating the entire box.

For the palindrome use (1) with $y_j=0.32/\sqrt3$ and $H_S=\mathrm{arcosh}(\cosh^3(2y_j))$. One has $`0.1847<y_j<0.18476`$ and $\cosh^3(0.36952)<\cosh(0.655)$. The last inequality follows already by summing the hyperbolic cosine series through degree eight and bounding the remaining positive tail by twice the degree-ten term. Thus

$$
\alpha \le 2048\exp(6\cdot0.18476+1024\cdot0.655-3\cdot0.1847\cdot1256)
<2048e^{-24}.
$$

Its square is below $10^{-11}$ for the same two cubes. Thus the contrast differs sharply even with a stationary mixed background. The replay also checks complex spectral bounds, corner amplitudes, inverse velocity constructions and full receiver trace distances on four fermionic modes. The asymptotic powers follow from the estimates above.

## What remains open

R167 separated an internal spin cone from physical routes. Here even the same local shifts, linearized dynamics, extreme first arrivals and stationary filling leave room for different reliable cones. A derivation of a common physical metric must constrain how the shifts compose or explain which momentum sectors real apparatus can use. A law limited to the Weyl tangent cannot by itself exclude the grouped counterexample at finite momentum.

This analysis assumes exact coherent propagation and access to all lattice momenta. It leaves open how interactions, imperfect timing, high-frequency suppression and restricted preparation change the measured region. It also leaves open a physical argument selecting one ordering, a universal time standard, and the dynamics of a changing metric.
