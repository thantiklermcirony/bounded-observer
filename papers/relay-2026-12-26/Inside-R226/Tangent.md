# From a response at each event to a spacetime

**Daniel John Murray · The Bounded Observer · R226 · Analytical draft for independent review**

[Guide](README.md) · [R225 sign theorem](Signs.md) · [Continuous spectrum](Spectrum.md) · [Measuring scale](Scale.md)

A single plane wave across the universe would require a way to compare distant coordinates. Here the starting measurements can be local. A response near an event is magnified until only the behaviour at small separations remains. The first issue is whether neighbouring observers even infer compatible geometries.

## 1 · Data on events

Give a smooth event manifold $M$ of dimension $n\ge3$. No metric or connection is specified. The smooth structure, the ability to shrink neighbourhoods and the scalar or fixed-component nature of the measured distribution are inputs. We do not reconstruct the manifold topology here.

Take a two-event distribution $C$. For coordinates about $x$ inspect, distributionally in $(u,v)$,

```math
 C_{x,\epsilon}(u,v)=a_\epsilon\, C(x+\epsilon u,x+\epsilon v).
```

Here addition is in the chosen chart and the distribution is pulled back as a scalar, paired against test densities. Only each fixed compact test for sufficiently small $\epsilon$ is required at first. Suppose a sequence of positive scales tending to zero gives a nonzero limit $F_x(u-v)$ with $F_x$ tempered on the tangent space. An overall nonzero factor is immaterial for signs. A smooth nonvanishing gain applied at each endpoint contributes its product at $x$. The response can be a commutator. An uncorrected retarded kernel with the opposite order omitted may have a very different frequency support.

Why a **difference**? If the same normalizations and sequence give local uniform convergence in the centre $x$ to a continuous family of two-variable distributions, then translation of both arguments by $b$ is the same as replacing $x$ by $x+\epsilon b$. The limit is invariant under simultaneous translations. In difference and centre variables the derivative in every centre direction is zero, so it is a distribution in the difference alone. Without such uniformity the difference property must be checked. A singularity pinned to one event can violate it.

A smooth coordinate change at $x$ induces rescaled maps on each argument converging with all derivatives on compact sets to its tangent linear map. Indeed the constant term cancels before division by $\epsilon$. The corresponding test densities converge with all derivatives and have common compact support for small scales. Distributional convergence and uniform boundedness on that compact test space give convergence of the paired values. Thus the limit is intrinsic under the tangent map, with the Fourier labels transforming by the inverse transpose. Overall renormalization by a scalar changes neither support.

## 2 · The shape at a point

For $`X_x=\mathrm{supp}\,F_x`$ and $`Y_x=\mathrm{supp}\,\widehat F_x`$, require that the two supports span their spaces and that

$$
 p(u)p(v)q(u)q(v)\ge0\qquad
 (u,v\in X_x,\ p,q\in Y_x). \tag{1}
$$

This is the R225 universal sign test. By [Signs](Signs.md), [Wedge](Wedge.md) and [Shape](Shape.md), included in this edition, the supports determine a unique conformal Lorentz form $[h_x]$ of signature $(1,n-1)$, with both supports invariant under its connected Lorentz group. Amplitudes need not be invariant. The result is conditional on the analytical R225 argument.

Different magnification sequences or different probes might have different tangent limits. Impose the mixed version of (1) with displacements from one and frequencies from another. It forces the first displacement cone into the second up to reversal. Indeed, at a first displacement spacelike for the second, some nonzero frequency orbit of the second crosses its annihilating plane. In Lorentz coordinates move the displacement to a spatial axis. Both a full timelike mass sheet and a nonzero null sheet have points with that axial component zero and nearby points of opposite signs. At the chosen point some other first displacement has nonzero pairing by spanning, a sign retained by both nearby frequencies. This violates (1). A connected nonzero first orbit then lies in one orientation of the second cone and generates the first cone by closure of positive convex combinations. A return path of mixed tests gives equality.

In particular, if all limits meet the mixed test in both directions, the geometry is independent of subsequence, even when the responses differ. A nonzero multiple of a given limit obviously gives the same geometry. Neither independence of subsequence nor agreement of different probes follows from separate sign tests alone. For a single stationary free-field example with two inequivalent speeds, choosing a different unmixed component selects a different cone.

## 3 · Continuity does not require smooth fronts

Assume one local branch varies continuously in tempered distributions in a tangent trivialization. Both the position and Fourier supports are then lower semicontinuous in the following sense. Every open set meeting a support at $x$ contains a test pairing nontrivially there, hence meets the corresponding support at all sufficiently nearby events.

Choose coordinates at $x$ with the cone standard. For any small angular tolerance choose finite lists of actual nonzero support points on both sides which, after sign and positive scaling, approximate all future null directions on the respective time-one sections. This is possible by the orbit conclusion, also when a massive orbit approaches null directions only at infinity. Take the two lists without any mutually annihilating pair by slightly changing the directions within the orbits. All cross pairings are then strictly positive. Nearby supports have representatives arbitrarily close to the finite lists. Their signs can be folded into compatible futures, since all these pairings remain strict. A fixed pair can be retained throughout to choose one local orientation.

The closed convex hull of the first normalized list contains every fixed smaller concentric ball once the tolerance is sufficiently small. This follows by testing all supporting linear functionals against a finite net of the unit sphere. The second list bounds the first cone from outside because all its pairings must be nonnegative. Its convex hull similarly contains a smaller ball, bounding the radius of the first section by the reciprocal of that smaller radius. In particular the nearby sections use the same positive time chart. Taking the tolerances to zero squeezes the cones to the original cone.

Normalize the symmetric matrices representing $[h_x]$ to unit coefficient norm in this chart. Every subsequential limit of nearby normalized forms is nonnegative on timelike directions here and nonpositive on spacelike directions by the two inclusions. It therefore vanishes on every null direction. Evaluation on $(1,\pm u)$ for unit spatial $u$ forces it to be a positive multiple of the original form, and the normalization fixes the multiple. This proves continuity even though nondegeneracy of the limiting matrix was not assumed.


## 4 · A local differential equation can fix the principal part

Suppose a scalar differential operator of order $m>0$, with smooth coefficients and nonvanishing leading polynomial $P_m$ at the event, kills $C$ in its first argument near the diagonal. This is a homogeneous equation including coincidence. A Green kernel with a point source does not meet it. Magnify as in section 1, multiply the equation by $\epsilon^m$ and take the limit. All lower orders disappear and smooth coefficients converge with all derivatives to constants. Fourier transformation gives

$$
 P_m(x,p)\widehat F_x(p)=0 .
$$

Write $Q(p)=h_x^{-1}(p,p)$. A nonzero timelike frequency would bring its entire mass sheet by section 2. Homogeneity would make $P_m$ zero on an open cone, which is impossible. Thus all nonzero frequencies are null and at least a full nonzero null sheet occurs.

Any real polynomial vanishing on that sheet is divisible by $Q$. In standard coordinates divide by $E^2-|k|^2$ in the time variable. A remainder $A(k)E+B(k)$ requires $B^2=|k|^2A^2$. The sum of at least two real coordinate squares of full spatial rank is irreducible over the reals, since a real linear factor would give a hyperplane of zeros. Unique factorization gives $A=B=0$. The same division applies separately to real and imaginary parts.

In particular a second-order law must have the scalar wave principal part up to multiplication. More generally suppose the homogeneous polynomial is hyperbolic in a direction $e$ and every nonzero real characteristic direction occurs in the observed support up to nonzero rescaling. Here $P_m(e)\ne0$ and the roots along every line parallel to $e$ are real. The factor $Q$ requires $e$ timelike. Remove all factors $Q$. A positive-degree remainder is still hyperbolic and has a nonzero real zero over every nonzero spatial momentum in the rest frame of $e$. Each must be null. Even if just one sign occurs at each momentum, squaring the remainder after division as above still gives the polynomial identity forcing another factor. Hence $P_m$ is a multiple of $Q^{m/2}$ with $m$ even. Simple roots at nonzero spatial momentum force $m=2$. Without the visibility assumption multiplying a wave operator by an unrelated operator can add characteristics that the measured solution never sees.

## 5 · From distributions to differentiable geometry

Assume the family is weakly $C^k$ in tempered distributions, and away from zero frequency each spectrum is a measure, possibly signed or complex. Under section 4 the map

$$
 S\longmapsto S(p)\widehat F_x(p)\quad(p\ne0)
$$

from quadratic forms has kernel exactly the line spanned by $Q$. The measure property gives inclusion. Division gives uniqueness. At a chosen event select $n(n+1)/2-1$ independent real rows by pairing against compact tests off zero and using real and imaginary parts. Such rows exist by finite-dimensional duality. Their nonzero minor stays nonzero locally. Solving this linear system with one coefficient fixed gives a $C^k$ generator. Choose the sign and invert the matrix to obtain a $C^k$ representative on tangent vectors.

This works also for higher normal derivatives of measures provided the least positive integer $r$ with $Q^r\widehat F_x=0$ off zero is locally constant. A finite such order follows from tempered order and support on a smooth hypersurface off zero, by Taylor expansion normal to the sheet. In detail, multiply a compact test containing the factor $Q^r$ by a cutoff equal to one within distance $\delta$ of the sheet and zero outside twice that distance. All derivatives through the order of the distribution tend to zero for $r$ greater than that order. The pairing has not changed.

Every nonzero $Q^j\widehat F_x$ off zero has support invariant under boosts. Indeed the polynomial differential identities of [Wedge](Wedge.md) hold for each standard boost using the two opposite null directions in its plane and their dual contacts. The boost generator commutes with $Q$. The same finite orbit argument applies on the punctured space. If a polynomial kills the spectrum, it must be divisible by $Q$ by the sheet argument. Its quotient kills $Q\widehat F_x$. Repeat through $r$ to obtain kernel exactly $\mathbb R Q^r$ in degree $2r$. Recover this line by the minor argument. At a fixed locally timelike covector normalize the polynomial to one and take its positive $`r`$th root nearby in the covector argument. Half its fibre Hessian gives the normalized quadratic form with $C^k$ coefficients. No constancy of this derivative order follows just from the signs.

Positive multiples of the local metric representatives can be combined with a partition of unity on a paracompact manifold to give a global representative. This does not choose an absolute scale or guarantee a global time orientation.

## 6 · A reason to check subsequences

In four flat dimensions take two distinct constant signal speeds and the corresponding massless commutator measures $F_1,F_2$ on the two double cones. Each is homogeneous of degree $-2$. Near coincidence form the signed measure in the difference $z$

$$
 a(|z|)F_1+(1-a(|z|))F_2,\qquad
 a(r)=\tfrac12(1+\sin(\log\log(1/r))) .
$$

Use any fixed coordinate norm here to construct the example. The measures give no mass to zero and are locally finite. Along sequences with $a(\epsilon)$ tending to zero or one, $a(\epsilon r)-a(\epsilon)$ tends to zero for each fixed $r>0$. Dominated convergence after multiplying the magnified response by $\epsilon^2$ gives the two pure tangents. Both pass individual sign tests. They fail the two-way mixed test and the intermediate mixtures need not pass. This illustrates the cost of choosing only favourable magnifications.

For a different path from measured amplitudes to smooth geometry without assuming a finite differential operator, see [Spectrum](Spectrum.md).
