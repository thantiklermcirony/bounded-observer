# Does reaching every velocity force Lorentz symmetry?

**Daniel John Murray · The Bounded Observer · R204 · 26 December 2026**

[Guide](README.md) · [Calculation](axes.py) · [Transcript](axes.txt)

Two observers can agree about the light cone and reach any relative velocity while their instruments still single out one direction in the sky. There is a way to test this. When changing the motion of a laboratory, record how its **orientation** changes as well. If there is a common preferred light ray, transverse changes of motion must twist the axes by a minimum amount. We derive sharp bounds on that twist.

For example, consider two changes from the same rest frame along perpendicular axes, each of rapidity $0.5$ (speed about $0.4621$ in units of light speed). Under the coverage and continuity assumptions below, if both changes have less than **16.7945°** of residual rotation, the comparisons generate the entire proper orthochronous Lorentz group at unit scale. This is a conditional kinematic threshold. There is no experimental claim about what rotations real instruments undergo.

## 1 · Assumptions and alternatives

Take an already reconstructed four-dimensional future Lorentz cone $C$ with form $Q(t,x)=t^2-|x|^2$. Work with a group $G$ of invertible linear transformations of displacement labels that preserve $C$ onto itself. In the intended application each transformation is realized by an actual vacuum-preserving equivalence of local observables intertwined with translations. Products and inverses must still be valid comparisons on the same system. Matching selected probes separately, unrelated fits in different rooms or just mapping the shape of $C$ onto itself do not establish this premise.

Each $g\in G$ can be written uniquely as $sL$ with $s>0$ and $L$ a future-preserving Lorentz transformation. Indeed $Q(g(1,n))=0$ on the unit sphere. Comparing opposite points kills the time-space cross term. The coordinate axes and their pairwise sums show that the spatial block is scalar. Hence $Q(gv)=s^2Q(v)$ with $s=|\det g|^{1/4}$. Write $H$ for the group of normalized matrices $L$. This normalization is an analysis of the data. We have yet to prove which normalized matrices actually occur at unit scale.

Fix the rest clock $e=(1,0,0,0)$. Its normalized images form an orbit in the three-dimensional future unit hyperboloid. Assume the orbit contains an open set. It suffices that a neighborhood of velocities can be reached, without fixing the clock scale. Assume also that $H$ contains at least one nonconstant continuous path of matrices. A continuous variation of scale alone would give a constant normalized path.

**Result.** Exactly one of the following holds.

* Every proper orthochronous Lorentz transformation belongs to $G$, including with scale one.
* There is a unique future light ray $\mathbb R_{>0}(1,m)$, $|m|=1$, preserved as a ray by every comparison. Its magnitude may be rescaled.

The path condition is automatic if $H$ is closed and its orbit contains an open set. If data establish only the open orbit, the same dichotomy holds with closure in place of exact generation for the first alternative. A limit of realizable comparisons may require its own physical justification. At the other extreme, three independent velocity derivatives of smooth comparison curves already provide an open orbit by the inverse function theorem.

The group-theoretic background is the classification of connected transitive isometry groups on real hyperbolic space, [Castrillón López, Gadea and Swann, Theorem 3.1](https://arxiv.org/pdf/1111.5723#page=4). The proper groups include the motion groups used by [Cohen and Glashow in very special relativity](https://arxiv.org/pdf/hep-ph/0601236#page=1). The proof below makes the four-dimensional alternatives, scale cancellation and quantitative orientation tests explicit.

## 2 · Why the proper case has one preferred ray

Let $K$ be the closure of $H$ in the future-preserving Lorentz group. This closed matrix group is a Lie group. Its orbit map has constant rank by translations in the group and the hyperboloid. The rank is three, since otherwise countably many local constant-rank charts have images of three-dimensional measure zero, contradicting the open set. It follows that the Lie algebra $\mathfrak k$ projects onto all boost directions at rest.

For an elementary calculation write an infinitesimal Lorentz transformation as $(a,b)$ acting by

```math
 (t,x)\longmapsto (b\cdot x,\;tb+a\times x).
```

Here $b$ is the velocity derivative at rest and $a$ is the angular derivative. The bracket is

```math
 [(a,b),(c,d)]=(a\times c-b\times d,\;a\times d+b\times c).
```

The pure rotations in $\mathfrak k$ have dimension zero, one or three, since two independent axes give the third by cross product. All three rotations plus the surjective boost projection give the full Lie algebra.

**One rotation axis.** Choose its unit vector $n$. For each $b$ choose the unique $(A b,b)$ in the algebra with $A b\perp n$, by subtracting the rotation about $n$. The map $A$ is linear. Bracketing with $(n,0)$ shows $A$ commutes with $Jx=n\times x$. Thus $An=0$ and on the perpendicular plane $A=\alpha I+\beta J$. The bracket of $(0,n)$ with $(A x,x)$ for $x\perp n$ has rotation $-Jx$ and boost $J A x$. Hence $A J A x=-Jx$, which forces $A^2=-I$ on that plane. It follows $\alpha=0$ and $\beta=\pm1$.

**No pure rotations.** The algebra is now the graph $(A b,b)$ of a real three by three matrix $A$. The bracket conditions for arbitrary $b,d$ give

```math
 \mathrm{cof}(A)-I=A\big((\mathrm{tr}\, A)I-A^T\big).
```

Here $\mathrm{cof}(A)(b\times d)=(A b)\times(A d)$, and expanding the mixed cross products gives the factor on the right. Write $A=S+D$ with $S$ symmetric and $D$ skew. Set $`t=\mathrm{tr}\, A`$ and $`c=(t^2-\mathrm{tr}\, A^2)/2`$. Substitution of $\mathrm{cof}(A)=(A^T)^2-t A^T+c I$ yields

$$
 2S(S-D)-2t S+(c-1)I=0.
$$

Diagonalize $S$ by a spatial rotation. The off-diagonal equations give $S D=0$. If $D=0$ the diagonal entries $s_i$ satisfy $s_i s_j-1=(s_i+s_j)s_k$ for cyclic triples. Adding pairs forces all three pair products to be $-1$, impossible over the reals. Thus $D x=w\times x$ for some $w\ne0$. Since $S$ kills the perpendicular plane, $S^2=tS$. We obtain $c=1$, and here $c=|w|^2$.

Both proper cases have the following form for some fixed unit $m$,

$$
 a=-m\times b+\lambda m.
$$

In the first case $m=-\beta n$ and $\lambda$ is free. In the second $m=-w$ and $\lambda$ is a fixed multiple of $m\cdot b$. Applying this generator to $(1,m)$ gives $(b\cdot m)(1,m)$. The connected identity component of $K$ therefore fixes this ray. It cannot fix two different future light rays individually. Otherwise it preserves their timelike two-plane and its spacelike perpendicular plane, with only a one-dimensional boost group and one-dimensional rotation group available. That contradicts rank three at rest. Since the identity component is normal, every element of $K$ must preserve its unique ray. The same ray is unique for $H$ by density.

## 3 · From a dense image to actual unit-scale comparisons

If $\mathfrak k$ is full then $K$ contains the connected Lorentz group. To see when $H$ itself does, consider its identity path component $H_p$. This is a normal subgroup of $H$. The path condition makes it nontrivial. [Yamabe's theorem](https://ir.library.osaka-u.ac.jp/repo/ouka/all/6228/omj02_01_03.pdf#page=2) makes an arcwise connected subgroup of a Lie group an immersed Lie subgroup. Thus $H_p$ has nonzero Lie algebra. This algebra is invariant under conjugation by $H$, hence by $K$ because the algebra is a finite-dimensional linear subspace. Equivalently one can use the intrinsic description by one-parameter groups contained in $H_p$.

For completeness, any such nonzero invariant subspace is the full Lorentz algebra. Take a nonzero pair $(a,b)$. Averaging it with its image under a half turn about a suitable axis projects both vectors onto that axis with at least one nonzero projection. Rotations then give $(\alpha v,\beta v)$ for all $v$ with fixed coefficients not both zero. Bracketing with pure boosts, allowed by differentiating the ambient adjoint action, gives $(-\beta v,\alpha v)$ for all $v$. These span every pair. Consequently $H_p$ contains the connected Lorentz group.

Finally, an unknown positive scale on each realized transformation cancels from every group commutator. For a pure boost or rotation $T(t)$ choose a spatial half turn $J$ about a perpendicular axis. Since it reverses the axis, $J T(t) J^{-1}=T(-t)$. Therefore

```math
 [s_1 T(t/2),s_2 J]_{\rm group}=T(t)
```

for any positive $s_1,s_2$. Every proper orthochronous Lorentz map is a boost taking rest to its image followed on the right by a rest rotation. This proves the unit-scale assertion for $G$, or by continuity for its closure if only density was shown. A set of individual implementations need not provide a coherent continuous choice on Hilbert space.

## 4 · How many comparisons settle the orientation question?

These tests **supplement** the coverage and regularity in §1. A finite list alone cannot generate an uncountable group by finite words.

* A nonidentity proper rest rotation preserves just the two future light rays pointing along its axis. Two nonparallel such rotations exclude a common ray. A spatial inversion at rest, if physically implemented, excludes every ray by itself.
* A nonzero pure boost has the same pair of fixed rays along its boost axis. Two nonparallel pure boosts, or a boost and a rotation with different axes, therefore suffice. Without velocity coverage, two boost axes can stay in a three-dimensional spacetime subspace even if the boost strengths vary continuously.
* When no preferred ray survives, some pair of proper normalized comparisons always witnesses that fact. A nonidentity proper Lorentz map fixes at most two future light rays individually. Fixing three would fix their vectors since the three pairwise nonzero inner products force all three positive eigenvalues to be one. Their Gram determinant is twice the product of those inner products, so they span a nondegenerate three-plane, and the determinant fixes the remaining line. In the case with full closure the proper comparisons alone have no common ray. Pick a nonidentity proper comparison. If it fixes two rays, a second map moving both is available even if the individual witnesses each move only one and fix the other. Simply compose them. The case of one fixed ray is immediate.
* A single proper comparison always fixes at least one ray. Otherwise its action $f$ on the sphere deforms to the antipodal map by normalizing $(1-s)f(n)-s n$, giving degree $-1$. A proper orthochronous Lorentz transformation acts by a map homotopic to the identity, of degree $+1$.

### Infinitesimal readings with uncertainty

For each differentiable comparison through identity, remove the scalar as in §1. Record angular and velocity derivatives $a_i,b_i$. A fixed ray forces $b_i+a_i\times m=(b_i\cdot m)m$, so

```math
 \sum_i|a_i|^2\ \ge\ \sum_i|m\times b_i|^2
 \ \ge\ \mathrm{tr}\,M-\lambda_{\max}(M),
 \qquad M=\sum_i b_i b_i^T .
```

The bound is sharp for any prescribed list of $b_i$. Choose $m$ a maximizing eigenvector and $a_i=-m\times b_i$ in the proper subgroup of §6. For three unit orthogonal changes the minimum sum is two, so at least one angular speed is $\sqrt{2/3}$ or more in the chosen rates. Equality in this maximum is possible for a body-diagonal $m$.

Let $W,B$ be the matrices with columns $a_i,b_i$. Use measured matrices with hats and Frobenius error bounds $\epsilon_W,\epsilon_B$. A sufficient exclusion of the preferred ray is

```math
 \|\widehat W\|_F+\epsilon_W+\epsilon_B
 < \sqrt{\mathrm{tr}(\widehat B\widehat B^T)
                   -\lambda_{\max}(\widehat B\widehat B^T)} .
```

Indeed the right side is the minimum of $`\|(I-mm^T)\widehat B\|_F`$ over unit $m$, a 1-Lipschitz function of its matrix argument. If the smallest of the three singular values of $\widehat B$ exceeds $\epsilon_B$, the true boost derivatives span all three directions. This follows by bounding the action on each unit vector of the transpose. The same smooth curves then certify the open-orbit and path hypotheses. The errors must include calibration, differentiation and scale removal. These tests presuppose actual comparison symmetries. A close fit to approximate symmetries gives no guarantee about an exact group.

## 5 · Finite changes, without differentiating a clock

Take proper normalized comparisons $L_i$ from rest to $(\cosh r_i,d_i\sinh r_i)$ with $r_i>0$ and $|d_i|=1$. Their standard decomposition is

$$
 L_i=B_{d_i}(r_i)R_i,
$$

where $B_d$ is a rotation-free boost and $R_i$ a spatial rotation at rest with angle $\beta_i\in[0,\pi]$. The angle is what remains after removing the rotation-free boost. It uses the spatial metric already determined on the rest slice.

Suppose all $L_i$ preserve $(1,m)$ as a ray. Then $R_i m$ equals the unit spatial direction obtained by applying the inverse boost to that light ray. With $u_i=m\cdot d_i$ and $\delta_i$ the angle between $m$ and $R_i m$,

$$
 R_i m=
 \frac{m+\big((\cosh r_i-1)u_i-\sinh r_i\big)d_i}
      {\cosh r_i-u_i\sinh r_i},
 \quad
 \sin^2(\beta_i/2)\ge\sin^2(\delta_i/2)=
 \frac{\sinh^2(r_i/2)(1-u_i^2)}{\cosh r_i-u_i\sinh r_i}.
$$

The equality follows by taking the dot product with $m$. For a fixed $m$ and desired velocity the smallest possible $\beta_i$ equals $\delta_i$, since a planar rotation can take $m$ to the required direction. The resulting matrix lies in the group preserving $m$.

For $N$ changes define

```math
 \rho^2=\lambda_{\max}\!\left(\frac1N\sum_i d_i d_i^T\right),
 \qquad r_*=\min_i r_i .
```

At least one $|u_i|\le\rho$ by the mean square. Its numerator is bounded below using $1-\rho^2$ and its denominator above using $\cosh r_i+\rho\sinh r_i$. The resulting ratio increases with $r_i$ for $\rho<1$ by differentiation, since $\sinh r_i+\rho(\cosh r_i-1)>0$. Therefore

```math
 \boxed{\max_i\beta_i\ \ge\
 2\arcsin\!\left(\sinh(r_*/2)
 \sqrt{\frac{1-\rho^2}{\cosh r_*+\rho\sinh r_*}}\right).}
```

This bound is sharp for two or three mutually perpendicular directions at common rapidity. Choose $m$ opposite the normalized sum of the directions. Then each $u_i=-1/\sqrt N=-\rho$, and the minimal rotations attain equality simultaneously. For unequal configurations the bound can be conservative. Use a certified upper bound on $\rho$ and lower bound on $`r_*`$ for a conservative error test.

| Orthogonal directions | Minimum possible largest angular rate for unit boost rates | Minimum possible largest residual rotation at rapidity 0.5 |
|---|---:|---:|
| Two | 0.7071068 | 16.7945473° |
| Three | 0.8164966 | 19.8748537° |

The entries are rounded. A strict violation of the formula excludes the preferred ray. Meeting the inequality does not establish a preferred ray, since the axes of the rotations matter too.

## 6 · A proper group reaching every velocity

Write $x=t+z_3$, $y=t-z_3$, $w=(z_1,z_2)$ so $Q=xy-|w|^2$. The following transformations preserve $Q$ and the ray $y=w=0,\ x>0$,

$$
 A_s(x,y,w)=(e^s x,e^{-s}y,w),\qquad
 N_v(x,y,w)=(x+2v\cdot w+|v|^2y,y,w+vy).
$$

Starting at $(1,1,0)$ in these coordinates, use $s=-\log y$ followed by $v=w/y$ to reach any future unit clock. The transformed $x$ is forced by $Q=1$. The resulting group $AN$ has three parameters. At rest its generators obey $a=-m\times b$ for $m$ the positive third axis, as one sees by differentiating the two maps. Adding rotations of the transverse plane gives the four-parameter ray stabilizer, the connected group commonly called $\mathrm{SIM}(2)$. Locking a transverse rotation of angle $\gamma s$ to $A_s$ gives another three-parameter transitive choice. Transverse rotations commute with $A_s$ and send $N_v$ to $N_{Rv}$ by conjugation, so the locked choice is a group. A single independent axial rest rotation is thus compatible with a preferred ray.

Even dilation can remain tied to motion here. Since $y$ scales by $e^{-s}$, the parameter $s$ adds under composition. Multiplying each $N_v A_s$ by $e^{\kappa s}$ gives a group of cone comparisons with the same action on timelike rays. When $\kappa\ne0$ it need not contain the unscaled longitudinal boosts. This contrasts with the scale cancellation established for full projected Lorentz symmetry in §3.

The [replay](axes.txt) checks the bracket dimensions, matrix identities, error estimate, scale cancellation, finite-angle bound and equality configurations. These are explicit groups of displacement matrices. They do not exhibit a quantum net whose **maximal** symmetry group is exactly one of the proper groups. A fully symmetric theory could furnish the same restricted selection of comparisons. What is proved is which observations of actual equivalences would force the larger group, and what cannot be inferred from velocity coverage alone.
