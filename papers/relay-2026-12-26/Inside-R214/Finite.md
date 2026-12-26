# How much evidence distinguishes a law from a fit?

**Daniel John Murray · The Bounded Observer · R214 · Analytical draft for review**

[Guide](README.md) · [Classification](Interaction.md) · [Reproduce the interpolation](mimic.py)

There is a sharp distinction between allowing every polynomial up to a stated degree and letting the degree grow after seeing the data. For one physical model the first choice gives a finite identification theorem. The second can fit any finite list of local fourth-order observations with essentially arbitrary propagation laws. Both calculations below use potentials and two fields.

## 1 · A finite theorem with the interaction unknown

Use the coordinates, observations and constant kinetic assumptions of [Interaction](Interaction.md). Fix the true law $A,B,V$, with polynomial $V$ of degree at most $D$, $V_{uv}$ a nonzero polynomial. For every site require $V_{uv}\ne0$ at the true field pair. The alternative law can choose both matrices, any real polynomial potential of degree at most $D$, and its own hidden initial conditions at every site. It can even have singular or decoupled branches. Put

$$
 s=\binom{D+2}{2},\qquad k=18+s-2.
$$

**Claim.** At $N>k$ generic distinct sites of a time slice the visible four-jets determine the law within this class up to the equivalences in [Interaction §§3–5](Interaction.md). For $D=4$ this gives **32 sites**. For the actual R213 quartic the equivalences reduce to hidden sign, hidden translation and an additive constant. The interaction may be any bivariate polynomial through degree four in the fit. In particular this comparison admits mass terms, linear mixing and self-interactions.

The word generic refers to the finite-dimensional list of freely variable initial values and derivatives of **both** fields at the sites. Outside a lower-dimensional semialgebraic set the claim holds. These records are of one and the same solution. They need not come from distinct experiments. They do require sufficient variation, and every record has 70 visible entries. This is a sufficient bound with exact derivatives, not an estimate of the amount of laboratory data needed.

## 2 · Proof

A free block $x$ of Cauchy derivatives has dimension 69, using orders $4,3,2,1$ in the spatial variables for $u,u_t,v,v_t$. It maps polynomially to the visible four-jet by differentiating the equations twice and solving for the successively higher time derivatives. At a regular point the local inverse in [Interaction §2](Interaction.md) recovers the hidden two-jet from the visible record. In particular the map is a local diffeomorphism onto a 69-dimensional hypersurface. Any finite list of the blocks at distinct points can be realized on one slice by disjoint smooth cutoffs of Taylor polynomials. Smooth local evolution suffices. No global existence theorem for an arbitrary polynomial potential is used.

Fix one inequivalent rival. Its singular blocks obey $\tilde V_{uz}=0$. If that polynomial is nonzero, their dimension is at most 68, so their visible image has dimension at most 68. If the rival is completely decoupled, its visible equation already restricts the second derivatives by one equation, whereas the true visible jet through third order varies freely. Either case cuts the true block space down to dimension at most 68 for those matches.

On a regular rival branch, both images are smooth hypersurfaces. If common records have dimension 69 they contain a relatively open common patch. More explicitly the regular domains can each be covered by countably many local graph charts using the free visible coordinates other than $u_{tttt}$. A 69-dimensional semialgebraic intersection contains an open set in some true chart. A countable union of closed nowhere dense pieces cannot contain such a set. Exhaust each rival chart by compact subcharts to apply this observation. Thus some regular pair agrees on an open patch. By the classification, agreement forces equivalence. The resulting affine force identities, quadratic exception or commuting-Hessian conditions on an open set extend as polynomial identities. This contradicts the choice of rival. Hence for every inequivalent rival the matching true blocks have dimension at most 68.

There are 18 kinetic parameters. The potential has $s$ coefficients and the constant is invisible. There is also a free translation of the hidden coordinate. To remove it for a coupled rival, choose a monomial $u^i z^j$ with $i,j\ge1$ and $j$ maximal at that $i$. Translation of $z$ can set the coefficient of $u^i z^{j-1}$ to zero because it changes linearly with nonzero slope. There are finitely many choices of chart, each with at most $k$ parameters. Decoupled potentials already omit at least one mixed monomial and obey the same dimension bound.

Matching is a semialgebraic relation. It is given by existence of rival Cauchy blocks solving polynomial equalities. Equivalence is likewise a finite set of polynomial conditions with possible existential affine constants after denominators are cleared. Over each inequivalent rival, $N$ sites therefore allow sets of matching true blocks of dimension at most $68N$. The full incidence set has dimension at most $k+68N$, and its projection to true data cannot increase that. For $N>k$ this is strictly below $69N$. A lower-dimensional semialgebraic set also has lower-dimensional closure. This proves the claim.

The dimension steps use projection, dimension of products and finite semialgebraic trivialization applied to the projection onto rival parameters. See [Coste, An Introduction to Semialgebraic Geometry, §§3–4](https://perso.univ-rennes1.fr/michel.coste/polyens/SAG.pdf#page=63). For the more restricted quartic family [Kernel §4](Kernel.md) gives an independent polynomial sampling argument.

## 3 · Why the fourth order matters

For an arbitrary visible record only through order three choose **any** admissible $P',Q'$ and the positive definite potential

$$
 V'(u,z)=\tfrac12(u+z)^2+\tfrac12 z^2 .
$$

Set $z=-P'u-u$ and $dz=-d(P'u)-du$ at each site. The hidden equation constrains only second derivatives of $z$, which are still free. Choose them to satisfy it. The Cauchy construction realizes all the visible derivatives through third order at the prescribed sites. Thus no finite collection restricted to that order suffices for this unknown-potential problem. This statement concerns isolated derivative records. Knowledge of a smooth field on an open neighborhood permits taking further derivatives.

## 4 · If the degree is unrestricted

Take any finite list of visible four-jets. Fix arbitrary admissible $P',Q'$. For the simplest construction put $s_i=-P'u_i$, where the subscript denotes evaluation at site $i$. Suppose the pairs $(u_i,s_i)$ are distinct, as happens generically. Choose $a>0$ avoiding finitely many values so that $z_i=s_i-au_i$ are distinct. Use

```math
 V'(u,z)=\tfrac a2u^2+uz+\int_0^z g(r)\,dr .
```

This gives $z=-P'u-au$ through its second derivatives. Its hidden equation requires only

$$
 g(z_i)=P'Q'u_i+aQ'u_i-u_i .
$$

Fit those values by univariate interpolation. We can add a positive multiple of $z\prod_i(z-z_i)^2$ to $g$. This makes its integral coercive with even leading degree above two, while preserving every fitted value. Completing the square in $u$ proves that $V'$ is bounded below and grows to infinity. The mixed derivative is identically one. All the visible four-jets are reproduced. [An exact rational calculation](mimic.py) implements this and tests a held-out site.

Even repeated pairs can be fitted if one allows different local branches. Assign distinct hidden values $z_i$. Prescribe a polynomial potential with Taylor data through order three matching

$$
 s_i(u-u_i)+(u-u_i)(z-z_i)+b_i(z-z_i)
$$

at each $(u_i,z_i)$. Thus $`F'=V'_u`$ has value $s_i$, hidden derivative one and other first and second derivatives zero there. Take $`dz_i=-d(P'u)_i`$, $`D^2z_i=-D^2(P'u)_i`$ and $b_i=P'Q'u_i$. Both equations and required prolongations hold. The Taylor prescriptions are simultaneous by polynomial interpolation modulo the fourth powers of the distinct point ideals. Add a sufficiently high positive power of the product of the squared distances to these points to dominate the polynomial at infinity without changing the prescribed derivatives. This auxiliary use of coordinates on field values sets no spacetime geometry.

There is no conflict with §1. The degree here can grow with the sample size. Conversely for one fixed true polynomial and a countable list of distinct sites, each finite degree bound above the true degree needs only a finite prefix outside its own exceptional set. The countably many generic conditions can hold together. In the smooth compactly supported data space on a fixed closed ball with all sites in its interior, finite evaluation of these derivative lists is continuous and has a continuous linear right inverse by bump interpolation. Each required open dense finite-block condition therefore pulls back to an open dense set. Their intersection is residual by the Baire theorem in that complete smooth data space. This ideal limiting statement gives no finite rule to certify an unknown degree ceiling.

## 5 · What the result does and does not buy

A fixed degree ceiling and rich exact data allow a comparison across genuinely different interactions. No confidence level, instrument precision or optimal site count follows from the proof. It is a uniqueness argument and supplies no fast solver for a fully unknown potential. [The concrete inversion](Design.md) and [weak measurements](Weak.md) use the narrower quartic family.
