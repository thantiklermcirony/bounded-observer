# Five fixed profiles or three affine ones

**Daniel John Murray · The Bounded Observer · R197 · A sharp obstruction and its countermodels**

[Guide](README.md) · [Why low momentum suffices](Continuation.md) · [Polynomial lemma](Polynomial.md) · [Lean inference](Profiles.lean) · [Replay](five.py) · [Results](five.txt)

What must a single interaction do to conceal a faster clock? In the model here it needs at least **five fixed emission profiles**, or **three if each can vary linearly with total momentum**. Both counts can be attained by a positive Hamiltonian with bounded momentum derivative. The clock can then stay sharp and visible at every momentum, including inside a cheaper continuum.

The counts concern a particular one-dimensional interaction class. They do not count fundamental particles, spatial dimensions or the number of detectors. They supply a boundary between models where a common speed follows and models where it can fail.

## 1 · What counts as one profile?

Use a massive incoming branch and recoil $E(P)=\sqrt{M^2+a^2P^2}$, two emitted energies $B=\sqrt{m^2+b^2y^2}$ and $C=\sqrt{m^2+b^2z^2}$ and recoil energy $R=E(P-y-z)$. Set $W=R+B+C$. A common drift drops out. Assume $a>b>0$. There is a first opening at finite positive $P$. At zero the gap is positive, and equal sharing gives negative gap at large positive $P$. At any positive zero the minimizing $s=y+z$ is strictly positive, so $E'(P-s)-E'(P)<0$. Thus there is a single transverse opening on this ray.

In [the block Hamiltonian](Continuation.md), let the $r$ columns of $U(P)$ include the profiles of **both** emission and rescattering. Each column has the form

$$
 U_j(P;y,z)=g(y,z)\sum_{\ell=0}^D P^\ell h_{j\ell}(y,z),\qquad
 \deg_{y,z} h_{j\ell}\le6 .
$$

Here $g$ is a common rapidly decreasing envelope nonzero on some patch of each tested shell. Require independent columns in the full outgoing space at those momenta. Their restrictions to the shell may be dependent. A fixed profile has $D=0$. An affine one has $D=1$. The internal matrices, including the coefficients used to combine these columns, can vary analytically with $P$. The count is for a representation with this degree restriction. Arbitrary momentum-dependent changes of basis need not preserve it.

Assume the analytic and visibility conditions of [Continuation](Continuation.md) and an exact candidate line on an open interval below threshold. Alternatively, assume exact visible eigenstates at the five distinct momenta above threshold used below. For this alternative the free equation $(E-W)y_{\rm bath}=U d$ directly requires cancellation, since a nonzero numerator on a regular shell would give infinite squared norm. As in the determinant proof, $d=0$ would force a dark bare level or the zero vector.

## 2 · Lower bound

At five distinct momenta immediately above the opening we need a nonzero combination of the columns vanishing on the corresponding energy shell. [Polynomial](Polynomial.md) proves that a polynomial vanishing on an open arc of that shell is divisible by the irreducible polynomial $F(P;y,z)$ of total emitted degree six. Thus in our degree budget every required numerator after removing $g$ is a **nonzero scalar multiple** of $F(P;y,z)$. A lower budget than six cannot work at a single such momentum with any number of these columns.

Write $F=\sum_{j=0}^4 P^j f_j(y,z)$. These five coefficient polynomials are independent. To see this, restrict to $y=z=s/2$. The top homogeneous part in $P,s$ is

$$
 a^4(a^2-b^2)s^2(2P-s)^2
 \big[a^2(2P-s)^2-b^2s^2\big] .
$$

The coefficients at powers zero through four of $P$, after removing common factors and the relevant powers of $s$, are $a^2-b^2,-8a^2+4b^2,24a^2-4b^2,-32a^2,16a^2$. Each is nonzero. Hence the five $f_j$ have distinct degrees $6-j$. Values $F(P_i;\cdot)$ at five distinct $P_i$ are independent by the Vandermonde determinant.

All five must fit in the span of the $r(D+1)$ fixed polynomials $h_{j\ell}$. Therefore

$$
 r(D+1)\ge5 .
$$

In particular, four fixed profiles or two affine profiles cannot hide a faster branch under the hypotheses. A family tested in both directions on a strongly connected comparison graph can use this to align speeds. The present count assumes common drift. The more general drift argument in [Continuation](Continuation.md) requires its own conditions on the allowed shells.

[Profiles.needed](Profiles.lean) verifies this inference from analytic zeros, the limiting matrix equations and a shape premise. To instantiate the linear map in that premise, take any linear projection onto the span of the five $f_j$ fixing them, express vectors there in that basis, and compose with synthesis from the $h_{j\ell}$. The shape premise then follows from the polynomial argument above. The projection and the irreducibility argument are outside Lean.

## 3 · Fixed Hamiltonians attaining both counts

Use dimensionless $a=2,b=1,M=m=1$. Set $s=y+z$, $g=s^2g_0$ and $g_0=\exp[-(y^2+z^2)/2]$. The physical shell has $s>0$ for positive momentum above threshold. The negative side follows by reflection.

| Profiles | Columns of $U(P)$ after removing $g$ | Unnormalized internal direction $w$ |
|---|---|---|
| 5 fixed | $f_0,f_1,f_2,f_3,f_4$ | $(1,P,P^2,P^3,P^4)$ |
| 3 affine | $f_0+P f_1,f_2+P f_3,f_4$ | $(1,P^2,P^4)$ |

Both lists have independent columns in the full outgoing space. Put $`N=\|w\|`$, $x=w/N$. By the sign-product identity in [Polynomial](Polynomial.md),

$$
 Ux=gF/N=(E-W)y_0,\qquad
 y_0=\frac{g_0}{N}\prod_{\sigma\ne(-1,-1,-1)}
 (E+\sigma_1 R+\sigma_2 B+\sigma_3 C).
$$

The product is over the seven other signs. It is well defined even on the shell. Let $t=U^\dagger y_0$ and form the Hermitian matrix

$$
 L=t x^\dagger+x t^\dagger-(x^\dagger t)x x^\dagger.
$$

The scalar $x^\dagger t$ is real since it equals $\langle(E-W)y_0,y_0\rangle$. Thus $Lx=t$. With one constant $\lambda>0$ define

```math
 H(P)=\begin{pmatrix}E I-\lambda^2 L&\lambda U^\dagger\\
 \lambda U&W\end{pmatrix},\qquad
 H(P)\binom{x}{\lambda y_0}=E(P)\binom{x}{\lambda y_0}.
```

This is a single translation-invariant direct integral. The correction to the bare matrix is designed once as a function of the momentum operator. No control needs to know an incoming packet's momentum. Both block equations hold even when the continuum opens. All quantities are locally analytic for real $P$ by the positive masses and Gaussian domination. The full source is injective on internal vectors. The failure of the exclusion occurs on the outgoing energy shell alone.

## 4 · Positive energy and visibility at every momentum

We give conservative constants so the construction does not rest on finite samples. Write $r_0=\sqrt{y^2+z^2}$ and $J=1+r_0$. For the Gaussian, $`\|J^8g_0\|_2<73000`$ since its square is at most $2^{15}\pi(1+8!)$ by radial integration. With $|P|=1$ in the complex plane the auxiliary polynomials $S,T,H,L$ of [Polynomial section 2](Polynomial.md) have moduli at most $84,12,256,4$ respectively times $J^2$. Hence $|F|\le600000 J^6$ there. The coefficient estimate on the unit circle gives $|s^2 f_j|\le2400000 J^8$.

For real $P$, $E\ge\max(1,|P|)$, so summing five terms gives $`\|U\|<10^{12}E`$ in either construction. In $y_0$ the three factors containing $E-R$ are bounded in modulus by $6J$ since $|E-R|\le2|s|$. The other four are at most $12J\max(1,|P|)$. As $N\ge\max(1,|P|^4)$, $`\|y_0\|<4\cdot10^{11}`$ uniformly. The bounds deliberately overestimate the scales.

The triangle inequality on the three rest-energy and momentum vectors gives $W\ge\sqrt{9+P^2}\ge E/2$. Also $`\|L\|\le3\|U\|\|y_0\|`$. The perturbation of the diagonal operator has norm at most $`\lambda\|U\|+\lambda^2\|L\|`$. For $\lambda=10^{-13}$ this proves $H>0.38 E I$ in every fiber. Self-adjointness in each fiber follows from bounded perturbation of the multiplication operator. The measurable direct integral has its usual self-adjoint domain.

A single fixed port $b=(e_{\rm first}+e_{\rm last})/\sqrt2$ sees squared weight

```math
 \frac{(1+P^4)^2}{2N^2(1+\lambda^2\|y_0\|^2)}>0.099 ,
```

since $N^2\le5\max(1,|P|^8)$. This is a lower bound on a genuine spectral atom including at the opening. The other internal components need no momentum-dependent measurement.

**Velocity bound.** The derivatives of $E,W,U$ are bounded. The vector $x$ has bounded derivative decaying at least as $1/|P|$ at infinity. The same estimate holds for $y_0$ in norm. In the seven-factor product, differentiating a factor containing $E+R$ removes one possible power of $|P|$. For a factor containing $E-R$, split into $|s|\le |P|/2$ and its complement. In the first region $|E'(P)-E'(P-s)|$ is bounded by a constant times $|s|/|P|^3$ by the massive second derivative. In the second, Gaussian decay controls every remaining polynomial factor. Finally $N'/N=O(1/|P|)$. Thus the derivatives of $t,L$ and $H$ are bounded even in the affine example. A bounded velocity operator does not give strict spatial locality. The bare matrix uses momentum-dependent functions, and positive square-root energies are spatially nonlocal.

A smooth compactly supported relative-position function can replace the inverse transform of $g_0$, provided its transform is nonzero at the opening. Then the columns have compact relative support and the estimates hold with new constants and sufficiently small $\lambda$. The bare propagation still has the locality limitation just stated.

## 5 · Checks and physical limits

[The replay](five.txt) checks the rank with exact arithmetic, applies the full matrix to the encoded direction in 66 finite models and tests the same port at both signs of momentum. To make mixing visible it uses $\lambda=10^{-6}$ for those sampled matrices. The analytic all-momentum guarantee above uses the more conservative $10^{-13}$. At $3\cdot10^{-6}$ one sampled three-profile Hamiltonian has negative energy. Preserving the desired line alone would miss this failure.

There is a further reason to examine the affine case. In this free-complement class, assume $H\ge0$, a bare block of norm $O(1+|P|)$ and an actual polynomial coupling $U_{\rm actual}(P)$ into the free sector with fixed square-integrable coefficients. Compress positivity onto one internal direction and a fixed compactly supported outgoing vector. Their two diagonal expectations are $O(1+|P|)$, so the modulus of the off-diagonal element is also $O(1+|P|)$ by the two-by-two determinant. Every polynomial coefficient above first order therefore vanishes by density. This restricts the **actual coupling**. It gives no such conclusion for an arbitrary factorization, rapidly changing profiles or unbounded auxiliary energies.

## 6 · A single profile needs even less structure

Consider one actual source $v=g_0(y,z)+P g_1(y,z)$ with arbitrary real-analytic square-integrable profiles. There is no common-envelope or emitted-degree restriction in this paragraph. Use the same one-dimensional massive dispersion, the analytic low-band conditions and a single profile direction. A cancellation on a whole interval of open shells forces both $g_j$ identically zero.

Indeed fix $d=y-z$ near zero. For $s=y+z$ with $as>B+C$, [Polynomial section 5](Polynomial.md) gives the physical momentum $P(s)=s/2+X$ with

$$
 X=\frac{B+C}{2a}\sqrt{1+\frac{4M^2}{a^2 s^2-(B+C)^2}} .
$$

The recoil energy from this expression is positive since $as>B+C$, so there are no spurious solutions on this interval. Each open shell has a point at $d=0$ by symmetry and strict convexity. By continuity an open set in $(s,d)$ maps to momenta in the required interval. At each of those fixed $d$, analytic continuation in $s$ gives $g_0+P(s)g_1=0$ all the way down to the unique endpoint $as=B+C$. There $X$ has an inverse square-root singularity. In the local square-root coordinate its contribution is odd, whereas $g_0+(s/2)g_1$ is even. Both terms must vanish separately. Vanishing on this open set implies identical vanishing on the connected plane. This closes the single-profile loophole for fixed or affine coupling even with arbitrary real-analytic derivative shapes. Extra profile directions or nonanalytic dependence invalidate the inference.

These examples settle the minimum profile counts in the stated class. They leave a physical problem. Can the bare correction above follow from the same local process that prepares the clock? [Device](Device.md) builds a fully local example with a real phase readout on a lattice. It has periodic momentum. The continuum example here and that lattice device are separate constructions.
