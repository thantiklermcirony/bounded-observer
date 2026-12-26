# What survives imperfect silence?

**Daniel John Murray · The Bounded Observer · R225 · Analytical draft for independent review**

[Guide](README.md) · [Numerical checks](resolution.py)

Suppose a local detector is never quite silent. How much does the decay of the signal outside a proposed front tell us about the geometry?

**At low frequencies there is a sharp power test for any cone in dimension at least three.** If the spectral weight within radius $r$ of zero is at least $c r^q$ along a sequence shrinking to zero, leakage decaying strictly faster than inverse distance to power $q$ forces Lorentz geometry. Decay of exactly that order can occur on any cone. This part uses the [double-support theorem](Shape.md) on a limit of actual responses.

With a gap one has to ask a different question. Suppose leakage becomes exponentially small with distance in every angular region strictly clear of the front. Does this leave room for the product energy of R223?

**A complete product mass surface still fails, even if it is arbitrarily weak and surrounded by a positive continuum.** Moreover, no choice of positive weights confined to a bounded range of product masses works, even on incomplete patches. But a different positive spectrum with a product mass gap can have exponential tails outside exactly the same proposed front. And a single complete product surface can attain every fixed stretched exponential exponent strictly below one.

The distinction is between the presence of a whole particle surface, a bound on the masses that participate, and a gap alone. In this model exponential accuracy has a sharp consequence for the first two. Outside the low-frequency criterion it need not give the full exact-support conclusion of this edition. No change of observer, collision table or covariance of the weights enters the argument.

## 1 · What the detector measures

Use the dual pairing $y\cdot x$ of frequencies and displacements. Let $K$ be a closed pointed solid convex cone and $D=K^\vee$. Supply a positive tempered measure $\mu$ in $K$ and the response

```math
 F(x)=\int(e^{iy\cdot x}-e^{-iy\cdot x})\,d\mu(y).
```

An atom at zero drops out and is removed throughout. This is a two-point test with positive forward spectral weights. The signed cross-responses of a general network need not have this property. For sections 2–5 we assume

* for each compact smooth detector smearing $\phi$, the function $`F*\phi`$ decays exponentially in every closed angular region disjoint from $D\cup(-D)$ on the unit sphere.

The multiplicative constant and positive exponent can depend on both the region and the smearing. A polynomial prefactor can be absorbed by lowering the exponent. A fixed finite enlargement of an exactly silent cone is covered. A threshold below which a detector stops reporting is a different assumption.

It suffices to have this bound for **one** smearing with a strictly positive rapidly decreasing frequency multiplier. Such a compact smooth smearing exists. Average autocorrelations of a real smooth compact bump of nonzero integral over dilations from one to two. The multiplier is the integral of $|\widehat\psi(sy)|^2$ over $1\le s\le2$. It cannot vanish since the Fourier transform on this line is entire in $s$ and nonzero at zero. Thus smearing makes the measure finite without losing any spectral support. From now on write $\mu$ for that finite measure normalised to mass one, and $F$ for its response. The finite inequalities below refer to this normalization. A detector with zeros in its multiplier can conceal spectral weight.

In the product case the dimension is $n\ge3$ and $K,D$ are each the closed nonnegative orthant in paired coordinates. Put

$$
 M(y)=\Big(\prod_{i=1}^{n} y_i\Big)^{1/n}.
$$

For $n=4$, $y_i=E+u_i\cdot p$ in the tetrahedral chart of R223. A complete particle of mass $m>0$ here means that every point of $M(y)=m$ with positive coordinates lies in the spectral support. No lower bound on its intensity per patch is assumed.

### A sharp power law when there is weight near zero

For this result alone **replace** exponential decay by the following weaker requirement. Work in dimension $n\ge3$, and choose any $q>0$. Assume

```math
 \limsup_{r\downarrow0}\frac{\mu(\{|y|\le r\})}{r^q}>0,
 \qquad F(x)=o(|x|^{-q})
```

uniformly in each closed angular region disjoint from $D\cup(-D)$. The norm may be any auxiliary Euclidean coordinate norm. The conclusion is that $D$ is Lorentzian up to a linear change of coordinates. This includes any fixed detector thickness under the same low-frequency hypothesis. The measure can be arbitrarily irregular, and we do not assume its dilations converge. A smearing multiplier continuous and positive at zero preserves the lower-weight condition.

Choose $`v_0\in\mathrm{int}\,D`$ and weight the measure by $Y=y\cdot v_0$. On $K$ this lies between two positive constants times $|y|$. This step makes the two frequency orientations **add** when differentiating the response. Otherwise a sequence concentrating at zero might cancel after reflection. For

```math
 A(r)=\int_{|y|\le r}Y\,d\mu
```

we have $\limsup A(r)/r^{q+1}>0$. Indeed if the latter ratio tended to zero, summing $\mu$ over annuli $2^{-j-1}r<|y|\le2^{-j}r$ would give $o(r^q)$ by the convergent geometric sum $\sum_j2^{-jq}$.

Take $r_j\downarrow0$ for which $A(r_j)\ge c r_j^{q+1}$ and

$$
 A(Rr_j)/A(r_j)\le C R^{q+1}\qquad(R\ge1)
$$

with fixed positive $c,C$. If $A(r)/r^{q+1}$ is bounded, use any sequence realising a positive lower bound. Otherwise choose near maxima of this ratio over $r\ge\delta_j$ with $\delta_j\downarrow0$, within a factor two of the supremum. These approach zero along a subsequence since $A(r)\le C' r$ by finiteness of $\mu$.

Divide $`Y\,d\mu`$ by $A(r_j)$ and push forward by $y\mapsto y/r_j$ to obtain $\nu_j$. The growth estimate gives a subsequential positive limit $\nu$ in tempered distributions. For instance take a diagonal weak limit on compactly supported continuous tests and bound Schwartz tails by the uniform polynomial growth. The limit is nonzero, since a nonnegative cutoff equal to one on the unit ball has integral at least one. Its support is in $K$.

The response with frequency measure $\nu_j+\nu_j^-$, where the superscript denotes reflection, is

```math
 \frac{r_j}{i A(r_j)}\,\partial_{v_0,x}\big[F(x/r_j)\big].
```

On any compact test disjoint from $D\cup(-D)$ move the derivative to the test. The displayed pairing is bounded by a constant times $r_j o(r_j^q)/A(r_j)$, tending to zero. The limit response therefore has exact displacement support in $D\cup(-D)$ and nonzero frequency measure $\nu+\nu^-$ in $K\cup(-K)$. [Shape](Shape.md) applies and gives the conclusion. Its support-invariance statement concerns **this limit**. It does not establish invariant intensities or entire mass sheets of the unscaled instrument.

**The strict improvement in power is necessary.** On any proposed cone take

```math
 d\mu(y)=|y|^{q-n}e^{-|y|}\,\chi(y/|y|)\,dy
```

with a nonzero nonnegative smooth angular bump supported inside $K$. The low-frequency weight is asymptotic to a positive constant times $r^q$. Its transform is $O(|x|^{-q})$ in every direction. To see this, split radii below one by a smooth dyadic partition. After rescaling a piece of radius $s$ to a fixed annulus its smooth density and derivatives have integrated bounds $O(s^q)$. Repeated integration by parts gives $C_Ns^q(1+s|x|)^{-N}$. Split the sum at $s=1/|x|$ with $N>q$. The outer smooth tail decreases faster than any power. The reflected difference is nonzero by disjointness away from zero. One may use an angular weight positive on the entire orthant interior by taking $\prod_i\exp(-1/\theta_i)$ there and zero elsewhere on the sphere. Thus a non-Lorentzian front can pass a big-$`O`$ test even when all interior frequency directions occur.

In particular, if the cone is not Lorentzian and the exterior decreases faster than every inverse power, the spectral mass near zero must decrease faster than every positive power. This leaves both a genuine mass gap and sufficiently rapid suppression without an exact gap.

## 2 · Two front directions cannot both have arbitrarily small cost

Take distinct rays $v_1,v_2\in D$ with the same positive value under some fixed interior functional of $K$. Choose $`v_0\in\mathrm{int}\,D`$. Write

$$
 \omega=y\cdot(v_1+v_2),\qquad k=y\cdot(v_1-v_2),\qquad Y=y\cdot v_0 .
$$

The spectrum obeys $\omega\ge|k|$. The two directions of $v_1-v_2$ lie strictly outside both displacement cones. Hence there are constants $a,b>0$, $C\ge1$ such that

$$
 |F(t(v_1+v_2)+r(v_1-v_2)+u v_0)|\le C e^{-a|r|},
 \qquad |t|,|u|\le b |r|.
 \tag{1}
$$

This follows by choosing $b$ small and using compactness of the two normalized patches. Use fixed coordinate units throughout. Define

$$
 d=\frac{2\arctan b}{\pi}\min(1,a,b^2/4),
 \qquad h=d/100000 .
$$

**Two-direction bound.** Every point of the spectral support satisfies

$$
 \boxed{\omega\ \ge\ (h/32)\min(1,Y).} \tag{2}
$$

The numerical constant is deliberately conservative. If one frequency annihilates two distinct forward directions it cannot be present, and the result also excludes sequences whose two costs vanish at unbounded $Y$. The two directions must be held fixed along the sequence. On a smooth strictly convex front a null frequency can annihilate a single ray without violating this test.

**Finite version.** Fix a frequency window centre $Y_0>0$ and set $s=\min(1,Y_0)$, $L=sT$ for a positive parameter $T$. Let

```math
 B=\left\{ y:
 \frac{\omega}{s h}+
 \frac{(Y-Y_0)^2}{s^2h}+
 \frac{k^2}{s^2h^2}\le\frac1{16}\right\}.
```

If (1) holds throughout $|r|\le128T$ and $hL\ge8\log16$, then

```math
 \boxed{\mu(B)\le
 (1+8\sqrt2\,(C+3))\,e^{-hL/32}.}
 \tag{3}
```

This compares an upper bound on exterior leakage over a finite region to a lower bound on a spectral fraction. The extent needed can be enormous. There is no universal detection threshold without normalisation and weight information. The finite hypothesis still concerns a region. If the normalised measure has known first moment bound $`M_1=\int |y|\,d\mu`$, a mesh of covering radius $\Delta$ in displacement coordinates gives an upper envelope by adding $2M_1\Delta$ and the measurement uncertainty to the nearest measured magnitude. One must check the exponential envelope at the whole cell, including its farthest $|r|$.

To obtain (2), put $Y_0=Y$ at a prospective nonzero support point. If $\omega\le sh/32$, then $|k|\le\omega$ puts this point strictly inside $B$. Sending $T$ to infinity in (3) contradicts its support. The zero point itself satisfies (2).

## 3 · Proof by two frequency filters

### An interpolation estimate

Suppose $G$ is holomorphic on a neighbourhood of $|z|\le16h$ with $h>0$. Suppose its magnitude is at most $A e^{\beta L/8}$ there and at most $e^{-\beta L}$ on $[h,2h]$, where $A\ge1$ and $\beta L\ge4\log16$. Then

$$
 \sup_{|z|\le h/2}|G(z)|\le(1+8A)e^{-\beta L/8}.
 \tag{4}
$$

Use $m=\lfloor\beta L/(2\log16)\rfloor$ equally spaced interpolation nodes in $[h,2h]$. The sum of absolute cardinal factors is at most $16^m$. Indeed the numerators are at most $(5h/2)^{m-1}$, and the denominators are $(h/(m-1))^{m-1}j!(m-1-j)!$. Use the binomial sum and $q!\ge(q/e)^q$. The interpolation remainder by the Cauchy integral on the circle of radius $16h$ is at most $2 A e^{\beta L/8}4^{-m}$. Each ratio of a distance to a node in the numerator to that on the circle is at most $(5/2)/14<1/4$. These two bounds give (4).

### Select the forward part using the third displacement

Define the positive-frequency transform

```math
 W(t,r)=\int \exp\!\left(i\omega t+ikr-\frac T s(Y-Y_0)^2\right)\,d\mu .
```

It is bounded by one and holomorphic for $\Im t>0$, continuous on the real boundary. On the real boundary, average the response in (1) against

```math
 \sqrt{\frac{s}{4\pi T}}\,e^{-s u^2/(4T)} e^{-iY_0u}\,du.
```

The forward term gives $W$. The reflected term costs at most $e^{-TY_0^2/s}\le e^{-L}$. Outside the allowed $u$ interval the response is bounded by two, and the Gaussian tail costs at most $2e^{-sb^2r^2/(4T)}$ using $\mathrm{erfc}(x)\le e^{-x^2}$ for $x\ge0$. Thus for $|t|\le b|r|$ and $|r|\le128T$, putting $w=|r|/T$,

$$
 |W(t,r)|\le (C+3)\exp[-L\min(1,a,b^2/4)\min(w^2,1)] .
$$

At $t=iT$ the harmonic weight of the interval $[-b|r|,b|r|]$ is $2\arctan(bw)/\pi$, at least $(2\arctan b/\pi)\min(w,1)$. Bounding the subharmonic logarithm by the Poisson average of its boundary bounds gives

$$
 |W(iT,r)|\le (C+3)e^{-dL\min(w^3,1)} .
 \tag{5}
$$

For example, map the upper half-plane to the unit disk sending $iT$ to zero, apply the circle mean inequality to the logarithm truncated below at $-M$, then take the boundary limit followed by $M\to\infty$. The map gives the stated Poisson weight. Outside $128T$ use the bound one.

### Test the central momentum

The second filter is entire in $z$,

```math
 G(z)=\int\exp\!\left[-T\left(\omega+\frac{(Y-Y_0)^2}{s}
                  +\frac{(k-sz)^2}{s h}\right)\right]d\mu .
```

For real $h\le z\le2h$, $\omega\ge |k|$ implies the exponent is at most $-L(z-h/4)\le-3hL/4$ by completing the square. On the disk $|z|\le16h$ write

```math
 G(z)=\sqrt{\frac{s h}{4\pi T}}
 \int e^{-s h r^2/(4T)-isz r}W(iT,r)\,dr .
```

Keep half the Gaussian for integration, giving a factor $\sqrt2$. For $0\le w\le128$ the remaining exponent divided by $L$ is at most

$$
 16h w-h w^2/8-d\min(w^3,1).
$$

For $w\le1$ the maximum is at most $2(16h)^{3/2}/(3\sqrt{3d})<3h/32$. For $1\le w\le128$ use $512h-d<0$. For $w\ge128$ the first two terms already sum to a nonpositive number. Hence (4) applies with $\beta=3h/4$, $A=\sqrt2(C+3)$. At zero, positivity gives $G(0)\ge e^{-hL/16}\mu(B)$. This proves (3). Cancellation by additional positive spectral components cannot defeat this last step.

## 4 · Which product spectra are ruled out?

Apply (2) to the axes $v_1=e_i,v_2=e_j$ with $v_0=(1,\ldots,1)$. There are finitely many pairs. Thus for some $c>0$ the support obeys

$$
 y_i+y_j\ge c\min(1,\textstyle\sum_\ell y_\ell),\qquad i\ne j.
 \tag{6}
$$

On any complete positive product surface take $y_1=y_2=\varepsilon$ and the other $n-2$ entries equal to $(m^n/\varepsilon^2)^{1/(n-2)}$. The first two costs tend to zero while the total grows. Thus a complete surface is excluded, even inside a much broader positive spectrum. The same proof only needs support approaching this type of limit.

There is a stronger exclusion if the entire spectrum has an upper bound on product mass. A detector might appear to see only a patch of the shell. The next argument shows why weight confined to such patches cannot work either.

### A projection fact about exterior decay

Let $\nu$ be a finite complex frequency measure with coordinates $(k,\eta)$. Suppose its inverse transform in variables $(r,u)$ decays exponentially in every closed cone of directions where $r\ne0$. Then its closed support is a cylinder in the $k$ direction. We give the proof because the exponent is allowed to deteriorate as the directions approach $r=0$.

First, no open ball disjoint from the support can be tangent to it with a normal having nonzero $k$ component. If such a ball existed, translate the tangency to zero and rotate to coordinates $(p,q)$ in which the centre is $(R,0)$ and the radius $R>0$. The two directions dual to $\pm p$ lie in the allowed decay region. Thus the inverse transform $H(t,x)$ in these coordinates obeys $|H(t,x)|\le C e^{-a|t|}$ for $|x|\le b|t|$, for some $a,b>0$. Globally it is bounded.

For $L\ge1$ and any real centre $q_0$, weight the measure by $e^{-L|q-q_0|^2}$ and project onto $p$. Its inverse transform is a Gaussian average of $H(t,x)$ with phase $e^{-iq_0\cdot x}$. Splitting at $|x|=b|t|$ bounds it by

$$
 C_1\big(e^{-a|t|}+e^{-c_1 t^2/L}\big).
$$

For the second term keep half the Gaussian to integrate over $x$. Thus the projected measure has a density $G_L(p)$ holomorphic in $`|\Im p|<a`$. For $|\Im p|\le a/2$ and on the real axis respectively,

```math
 |G_L(p)|\le C_2\sqrt L\,e^{C_3 L|\Im p|^2},\qquad
 |G_L'(p)|\le C_4 L .
```

All constants are independent of $q_0$. These bounds follow by Fourier inversion, completing the square and integrating one extra factor of $|t|$ for the derivative.

Choose $`0<h<R/4`$ so small that $`16h<a/2`$. On $h\le p\le2h$ the missing ball requires $|q|^2\ge2Rp-p^2\ge Rh$. For $|q_0|\le\sqrt{Rh}/2$ we therefore have

```math
 \int_h^{2h}|G_L(p)|\,dp\le \|\nu\|_{\rm TV}\,e^{-LRh/4}.
```

The derivative bound gives $\sup_{[h,2h]}|G_L|\le e^{-LRh/16}$ for all sufficiently large $L$. For example average on a one-sided interval of length $e^{-LRh/8}$ inside the interval and use the derivative for the error. Now make $h$ smaller if necessary so $`C_3(16h)^2<Rh/128`$. The strict inequality absorbs $\sqrt L$ for large $L$. Equation (4) with $\beta=Rh/16$ makes $G_L$ exponentially small near zero, uniformly for these $q_0$. Multiply by $(L/\pi)^{\dim q/2}$ and integrate against any compact smooth test in $`|p|<h/2`$, $|q_0|<\sqrt{Rh}/2$. The Gaussian approximate identity gives zero measure there, contradicting tangency.

Finally take any line parallel to $k$ and consider the distance to the closed support along it. At every exterior point a nearest support point exists. All such minimizing segments have zero $k$ component by the missing-ball result. Moving distance $t$ on the line can therefore increase squared distance by at most $t^2$. This bound also holds starting on the support. Subdividing a fixed segment into arbitrarily many equal parts and then reversing it makes the distance constant. This proves the projection fact, with the empty support case immediate.

### No bounded product mass range

Restrict $F$ to $x_i=r$, $x_j=-r$, allowing the remaining coordinates $u$ to vary. Finiteness makes this restriction an ordinary function. It is the inverse transform of the projection of $\mu-\mu^-$ onto

```math
 (k,\eta)=(y_i-y_j,(y_\ell)_{\ell\ne i,j}),
```

where $\mu^-$ is the reflected measure. Every direction with $r\ne0$ is mixed in sign. Thus the projection fact applies. At $\eta$ strictly positive there is no cancellation with the negative spectrum. The projected support over these points is the closure of the positive projected support. In particular if a support point has these spectator coordinates, then **every** $k$ at these same spectator coordinates can be approached by projections of positive support points.

Suppose $\prod y_i\le B_0<\infty$ throughout the support. Over strictly positive spectator coordinates the projection is then locally proper on this support. Bounded difference $y_i-y_j$ and bounded product $y_i y_j$ bound both entries. Therefore each of the projected values just described is actually attained.

Start with any nonzero support point. By (6) it has at most one zero entry. Relabel to make entries $3,\ldots,n$ strictly positive. Vary the first difference $y_1-y_2$ to arbitrarily large positive values, keeping all the other entries from $3$ on fixed. This gives arbitrarily large $y_1$. Now use the pair $2,3$ instead, with the new $y_1$ and the old entries $4,\ldots,n$ as positive spectators. Set $y_2-y_3=0$. Necessarily

$$
 y_2=y_3\le\sqrt{\frac{B_0}{y_1\prod_{\ell\ge4}y_\ell}}\longrightarrow0 .
$$

This contradicts (6). The empty product is one when $n=3$. Thus **even an arbitrary bounded range of product masses, with no lower gap required, cannot carry a nonzero response under angular exponential decay**. Positivity and the absence of extra spectral weight outside that range are essential to the stated proof.

## 5 · Two ways to evade stronger claims

### A gap alone allows exponential decay

For every unordered pair $i,j$ take a positive spectral measure assigning frequencies $(s,m^2/s)$ on that pair, with $s>0$, $m>0$, and weight $e^{-s-m^2/s}ds/s$. Add the frequencies from all pairs independently. The resulting finite positive convolution measure is in the orthant. Its forward transform is the product of

```math
 W_{ij}(x_i,x_j)=
 \int_0^\infty \exp\big[-(1-i x_i)s-(1-i x_j)m^2/s\big]\,ds/s .
```

For every pair the final coordinates obey $y_i y_j\ge m^2$ since that pair already supplied the two components. In particular $M(y)\ge m$. The product masses are unbounded for $n\ge3$, as is seen by varying a single pair while keeping all others fixed.

If $x_i\ge R$ and $x_j\le-R$ with $R\ge0$, rotate the integration ray to $s=e^{i\pi/4}t$. The real parts of both damping coefficients are at least $(1+R)/\sqrt2$. The arcs at zero and infinity vanish by the same positive damping along intermediate angles. Hence $|W_{ij}|\le C_m e^{-\sqrt2 m R}$ using $t+m^2/t\ge2m$. Reverse the rotation for the opposite signs. Other pair factors are bounded by their total masses. For mixed signs choose the largest positive and most negative coordinates. The smaller of their magnitudes is the sup-norm distance to the two orthants. Therefore the response, the product minus its reflection, decays exponentially even in **distance** to the cones. Compact smearings preserve the bound.

The response is nonzero since its two reflected frequency measures are disjoint. Exact finite-thickness silence is impossible by the R224 line argument. This example explains why an exponential version of the network inclusion does not automatically prove Lorentz geometry for a single sector.

### Every smaller stretched exponent allows a complete sharp particle

On the exact shell $\prod y_i=1$ take ordinary volume in the first $n-1$ log coordinates with $`\log y_n=-\sum_{i<n}\log y_i`$. Multiply by

```math
 \exp\!\left[-\sum_i(y_i^p+y_i^{-p})\right],\qquad p=1,2,\ldots .
```

This gives a finite positive measure with full shell support. At mixed signs choose $x_i\ge R$ and $x_j\le-R$ as above. Keeping the other log variables real, shift $\log y_i$ by $i\theta$ and $\log y_j$ by $-i\theta$, where $\theta=\pi/(4p)$ and $i$ in $i\theta$ is the imaginary unit. Equivalently fix the spectator coordinates, use $y_i=s$ and $y_j=\text{constant}/s$, and rotate the $s$ ray. This choice of reference index has unit log-volume Jacobian. The real damping on both coordinates retains the factor $\cos(p\theta)>0$ throughout the deformation. The oscillation adds damping at least $R\sin\theta(y_i+y_j)$ in the original positive variables.

Keep half the initial damping after rotation for absolute integrability. Optimising the remaining bound uses

```math
 \inf_{s>0}\{a s^{-p}+bRs\}
 =(p+1)a^{1/(p+1)}(bR/p)^{p/(p+1)}
```

for $a,b>0$, with the limiting interpretation at $R=0$. Thus the signal is bounded by $C_p e^{-c_p R^{p/(p+1)}}$. Any fixed exponent below one is covered by choosing $p$ large enough. Compact detection size again preserves such a bound. These spectra break invariance of the amplitudes under product-preserving rescalings. There was no assumption of that invariance.

## 6 · What a finite reading can establish

For a numerical illustration take four coordinates, $v_1=e_1$, $v_2=e_2$, $v_0=(1,1,1,1)$ and the hypothesised envelope (1) with $a=C=1$, $b=1/4$. The whole patch at $r\ne0$ then has mixed signs. Choose $Y_0$ as the total frequency of the unit product point

$$
 y=(h/100,h/100,100/h,100/h).
$$

This puts the point strictly inside $B$. The [script](resolution.py) gives $h\simeq2.437\times10^{-8}$, $Y_0\simeq8.207\times10^9$. Checking the envelope through $|r|=1.587\times10^{12}$ in these units would give $\mu(B)<0.00368$ by (3). A verified one per cent spectral fraction in $B$ would conflict with that envelope regardless of the rest of the spectrum. The scale illustrates the cost of a conservative bound. It supplies no forecast of experimental feasibility.

The script also checks the power-law example, evaluates a normalized two-coordinate factor by two independent integrals, and checks the stretched-exponential deformation at fixed spectator coordinates. These are numerical examples without physical data. A null at one separation cannot establish the required envelope. A sharp peak seen over a small momentum window may have additional unseen spectral weight at arbitrarily high product masses. Without further information that situation is outside the bounded-mass conclusion.
