# A short-distance bound can replace the symmetry tests

**R211 · Main analytical result · Four translations · Proposed proof for independent review**

[Guide](README.md) · [Geometry from four contacts](Contacts.md) · [Complex boosts](Finite.md) · [From two readings to any number](Wedges.md)

We would like to avoid postulating the very balance that accounts for the geometry. The following result uses a different input, a bound on the short-distance fluctuations of the fields that generate the observations. It uses no exact mass shell, no choice of mass distribution and no measured equality of spectral weights between moving frames.

## 1 · The statement

Take a Lorentz form $G$ in four dimensions, for example the one derived from [four contacts](Contacts.md). Choose four independent future null vectors. For all six pairs require the vacuum commutator of each centered Hermitian field with itself to vanish on the corresponding open wedge and its opposite. Each wedge consists of displacements on which the two null forms have strictly opposite signs in a specified order. Take each diagonal connected spectral measure $\mu$ positive tempered and supported in the ordinary closed dual future for $G$. We have **not** assumed an invariant measure. For $x$ in the future interior define $Z(x)=\int e^{-p(x)}d\mu(p)$.

**Sufficient condition.** For one interior time unit $e$ require

$$
\lim_{t\downarrow0} t^4 Z(te)=0. \tag{1}
$$

Then $\mu$ is invariant under the entire connected Lorentz group of $G$. This holds field by field. With the stronger algebra and domain hypotheses of [the wedge argument](Wedges.md), the same group preserves all ordered vacuum correlations in the indicated sense. The [spectral triangles](Triangle.md) follow wherever the readings are nonzero.

The scale in (1) can be read as high-energy weight. Write $`M(R)=\mu\{p:p(e)\le R\}`$. Then (1) is equivalent to $M(R)=o(R^4)$. One direction follows from $M(R)\le \exp(1)Z(e/R)$. Conversely $`Z(te)=\int_0^\infty e^{-u}M(u/t)\,du`$ by Tonelli, so the growth bound and dominated convergence suffice. Every interior unit gives the same little-oh condition by comparison on the dual cone.

## 2 · The six differential equations

Write $X_i$ for the infinitesimal pure boost in each of the six null planes, normalized to rapidity. As vector fields on the future interior these are a basis of the six-dimensional Lorentz Lie algebra up to the harmless sign of the action. Indeed the corresponding exterior products of the four rays form a basis. For each generator choose a time unit $v_i$ in its plane. The complex boost calculation of [Finite](Finite.md) gives

$$
Z(a\exp(sX_i)v_i+i y)=\sum_{j=-N}^N c_j(a,y)e^{js}
$$

for $a>0$, real $s$ and real transverse $y$. Only even $j$ occur at $y=0$. A single integer $N$ works for all six by temperateness. The conclusion is about boosts acting on the **argument** of $Z$ and requires no physical boost operator. A transverse component is fixed under the boost. Thus, writing $D_i$ for the action by differentiation, we have

$$
P(D_i) Z=0,\qquad P(\lambda)=\prod_{j=-N}^N(\lambda-j). \tag{2}
$$

Initially this holds on the displayed slice. It holds throughout the connected tube by holomorphic uniqueness. In plane coordinates the first two variables range over a real open set and the transverse two over imaginary intervals. Power series or one-variable uniqueness in succession suffice. It matters that the complex boost argument handles the imaginary transverse components. Restricting it to the central time line would not justify (2).

## 3 · A finite space of functions

Let $\mathcal V$ be the complex span of all words in the $D_i$ applied to $Z$, including the empty word. It is finite dimensional. Interchanging two adjacent generators makes a commutator error of strictly lower word length, since their commutator is a linear combination of the same six generators. Work by induction on length. If any generator occurs $2N+1$ or more times, move that many copies to the far right modulo shorter terms. Equation (2) reduces the result to shorter words again. In the other case one can sort the word modulo shorter terms. Thus at most $(2N+1)^6$ ordered words span. Only the rightmost powers applied to $Z$ have been reduced. No assumption that the same polynomial kills every derivative has been made.

Each generator preserves $\mathcal V$ by definition. Evaluating a basis of functions along a real boost orbit solves a finite linear system with constant coefficients. Its matrix exponential gives invariance of this function space under the boost. Products generate the connected group by the local coordinate argument in [Wedges](Wedges.md), so this includes the spatial rotations about *any* timelike unit $v$. This argument proves a finite-dimensional action on a space of functions. It gives no finite-dimensional unitary model for the physical states.

## 4 · The two powers lost by angular averaging

Fix one of the planes and put $v=v_i$. Use orthonormal coordinates in which $v$ is at rest. Set $x_s=\exp(sX_i)v$. As $R$ ranges over the spatial rotation group fixing $v$, the functions $R\mapsto Z(Rx_s)$ for all $s$ lie in a **fixed finite-dimensional** space of continuous functions of $R$. Indeed they are linear combinations of the matrix entries of the action of §3, with coefficients given by basis functions at $x_s$. The supremum norm is bounded by a constant times the Haar $L^1$ norm on that space by norm equivalence and full support of Haar measure. Since $Z$ is positive on real future labels, for a constant independent of $s$,

```math
Z(x_s)\le C\int Z(Rx_s)\,dR .
```

No uniform angular smoothness of the laboratory was assumed. Without the finite-dimensional argument a narrow peak might beat this bound.

Let $r=|s|\ge1$, $E=p(v)$ and $k$ the spatial momentum with $|k|\le E$. On averaging the exponential in three spatial directions one obtains

$$
e^{-E\cosh r}\frac{\sinh(|k|\sinh r)}{|k|\sinh r}
\le \frac{\exp(-E e^{-r})-\exp(-E e^r)}{2 E\sinh r}
\le \frac{\exp(-E e^{-r})}{2 E\sinh r} .
$$

The first inequality uses monotonicity in $|k|$, with equality at $|k|=E$. The limiting expression at zero is understood before the last bound. Split off $E<1$, which has finite measure and integrand at most one. Write $t=e^{-r}$. For the rest, Tonelli gives

```math
\int_{E\ge1}\frac{e^{-tE}}{E}\,d\mu
=\int_t^\infty\int_{E\ge1}e^{-u E}\,d\mu\,du
=o(t^{-3}).
```

Indeed the integral from any positive lower endpoint is finite, and below a sufficiently small endpoint (1) bounds the inner integral by an arbitrarily small constant times $u^{-4}$. Multiplication by $1/(2\sinh r)=O(t)$ gives

$$
Z(x_s)=o(e^{2|s|})\qquad(s\to\pm\infty).
$$

But $Z(x_s)$ is a finite Laurent polynomial with only **even** exponents. Looking at both ends leaves only the constant. This is the restrictive step. The angular integral and the even exponents together yield the fourth-power threshold.

## 5 · Extending the constant

For $a\ge1$ and every real transverse $y$,

$$
\left| Z(a x_s+i y)\right|\le Z(a x_s)\le Z(x_s)=Z(v).
$$

Each corresponding Laurent polynomial, which can now include odd powers, is bounded at both ends and hence constant. Thus $D_i Z=0$ on a uniqueness slice and consequently everywhere in the tube. Repeat for the six generators. The connected group fixes $Z$, and uniqueness of the Laplace transform as in [Triangle](Triangle.md) proves invariance of $\mu$. There was no need for different fields to have the same masses.

## 6 · The threshold cannot be weakened to a big-oh bound

Take a free massless scalar in four dimensions and its time derivative in one fixed frame. This Hermitian field is local in every spacelike direction and its spectrum is the ordinary invariant positive null measure multiplied by $E^2$. The derivative is a directional label, so it fails the scalar covariance conclusion. With the normalization $d^3k/(2|k|)$ one has

```math
Z(te)=2\pi\int_0^\infty E^3e^{-tE}\,dE=12\pi t^{-4}.
```

Along a unit boost orbit of the label $e$ the ratio to the rest value is $(4\cosh^2 s-1)/3$ by differentiating $2\pi/G(x,x)$ twice in the fixed time direction. Its leading growth is exactly $e^{2|s|}$. For the undifferentiated field the growth is $2\pi t^{-2}$ and the ratio is one. At the same fourth-power boundary there are also invariant measures, such as Lebesgue measure on the future cone. The condition is sufficient, with a sharp cutoff for this uniform inference.

A measured growth exponent of a particular probe need not characterize the physical theory. Derivatives and composite probes can raise it. Even for probes below the threshold, the wedge and spectral assumptions are strong. [Checks](Checks.md) distinguishes the written analysis from the calculations. No historical priority is claimed.

## 7 · The two-wedge refinement

In §2 the argument in [Finite](Finite.md) first smears the imaginary transverse variable. To obtain the displayed pointwise formula there, take unit-integral approximate identities centered at the desired $y$, even at $y=0$. Exponential damping in the full future cone gives convergence at every real rapidity. The fixed finite-dimensional Laurent space is closed under these pointwise limits by interpolation at distinct positive arguments. [Growth.lean](Growth.lean) checks the two-end elimination for even powers and bounded general Laurent sums used in §§4–5.

The six generators in §3 can in fact be replaced by **any finite set of boost generators generating the Lie algebra by brackets**, including [two skew planes](Skew.md). This requires care since a commutator of locally finite operators need not be locally finite by itself.

Let $\mathcal M$ be the span of all words of arbitrary Lie derivatives on $Z$. Each tested derivative $D$ acts locally finitely on this space. Indeed for a word $A$ of length $m$,

```math
D^j A Z=\sum_{k=0}^j {j\choose k}(\mathrm{ad}\,D)^k(A)\,D^{j-k} Z.
```

The commutators remain in the finite span of words of length at most $m$ in six basis derivatives. The last factors lie in a fixed finite span by (2). This proves local finiteness on each vector, and thus invariance of $\mathcal M$ under actual one-parameter substitutions by solving the orbit ODE on the finite cyclic space of that vector. Inverse substitutions are covered too.

Conjugation by any product of the tested transformations now gives another locally finite derivative on $\mathcal M$. Their linear span is the whole Lie algebra. Indeed that span is invariant under the tested adjoint groups, hence under their differentiated brackets. Choose a basis among the conjugates. Sorting words by length as in §3 shows that ordered monomials in these basis derivatives span on $Z$. Applying arbitrary powers of the rightmost derivative to $Z$ gives a finite span by local finiteness. Applying powers of the next derivative to a finite basis of that span gives a finite span again. After six steps $\mathcal M$ is finite dimensional.

The angular argument therefore works unchanged for the originally tested planes. Each tested boost then fixes $Z$, and together they give all the symmetries. This conclusion uses a future cone already identified by other means, such as [the two-pair contact calculation](Contacts.md).

For comparison, under full spacelike locality there is an established account of polynomial mass-shell weights in [Gaier and Yngvason, §2](https://arxiv.org/pdf/math-ph/9910032#page=3). The argument here tracks what can be inferred from fewer directional commutations and a specific growth bound.
