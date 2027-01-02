# Hidden directions in a gas that looks isotropic

**R593 · An inverse problem with a gravitating probe**

[Model and conventions](Seven.md) · [Exact Taylor test and interval check](moments.py) · [Results](moments.txt) · [What a retained record costs](Return.md)

Imagine a room full of particles. Their velocities are arranged so that pressure is the same in every direction. Watching the room expand, even perfectly, can leave their arrangement invisible. In this model, giving the light used to inspect the room a known gravitational effect makes progressively finer features of the distribution observable.

**Result.** On a homogeneous background with the matter and initial conditions specified below, the Taylor coefficients of directional frequency ratios from repeated, calibrated beam preparations determine the entire even part of a single-speed angular distribution. When the initial momentum vanishes, the odd part beyond that constraint is invisible to these metric and light measurements. A finite direction and derivative bound suffices for finitely many unoriented lines. The reconstruction can become extremely ill-conditioned.

## 1. The passive experiment

Use the Einstein stream evolution in [Seven](Seven.md). Set $h(0)=I$, $B(0)=HI$. The moving matter consists of identical massive particles on one known sphere of comoving spatial momenta $|p|=P>0$, with energy $E=\sqrt{m^2+P^2}$. Let $\mu$ be their positive, finite comoving measure and

```math
 M_j=\int p^{\otimes j}\,d\mu(p),\qquad
 M_1=0,\qquad M_2=M_0 P^2 I/3 .
```

The normalization, rest stream, coupling $\kappa>0$ and initial expansion appropriate to each beam strength are known. Each trial starts with the same gas. The paired null streams have opposite unit covectors $\pm n$ in the initial spatial basis, equal weights and total initial density $b$. The geometry is compared in the same initial frame. Smooth finite sums suffice for the proof. For a general finite measure the moment integrals are analytic functions of the inverse metric near the identity by the uniformly convergent binomial expansion on compact momentum support. The resulting ordinary differential equation is locally analytic.

With $b=0$ the isotropic ansatz $h=a^2 I$ solves the full equations. All the moving particles have the same energy at each time, and the pressure matrix stays proportional to the second moment. Local uniqueness makes the geometry identical for **every** angular distribution satisfying these constraints, over the common regular solution. Test rays give $1/a$ in every direction. Even exact, indefinitely detailed records of that geometry cannot distinguish a tetrahedron of velocities from an isotropic shell of the same total weight.

## 2. Switch on the light

Fix $b>0$. Suppose two such preparations have identical even moments through $M_{2r}$ with $r\ge1$. Keep the same beam in the two preparations. Write brackets for ordinary Taylor coefficients at zero, already divided by factorials. Let $\Delta$ mean first preparation minus second. Then all lower coefficients of the difference in the normalized observed frequency vanish and

```math
 \boxed{
 [t^{2r+2}]\Delta\omega_n=
 -\frac{\kappa(\kappa b)^r}{(2r+1)(2r+2)E^{2r+1}}
 \frac{\binom{2r}{r}}{4^r}\,
 \Delta M_{2r+2}[n^{\otimes(2r+2)}] .}
```

The contraction on the right is the difference of integrals of $(p\cdot n)^{2r+2}$, using the initial spatial component pairing. It may vanish for a particular direction. The first possible order need not be the first nonzero one on every axis.

**Proof.** Put $L=h^{-1}$. Initial isotropy of the massive second moment and the isotropic initial expansion give

```math
 L(t)=(1-2Ht+c t^2)I-\kappa b\,nn^T t^2+O(t^3)
```

with a common scalar $c$. Indeed $\dot L=-2BL$ and the nonscalar part of $\dot B(0)$ is supplied by the beam. For a common trial metric path write $L=lI+Z$ with the scalar polynomial above as $l$. Then $Z$ starts at order two. With $A=m^2+lP^2$, expand
$$
 (m^2+p^T L p)^{-1/2}
 =\sum_{j\ge0}(-1)^j\frac{\binom{2j}j}{4^j}
             A^{-j-1/2}(p^T Z p)^j.
$$
In the pressure term $`DL\int pp^T(m^2+p^TLp)^{-1/2}\,d\mu`$ a summand of index $j$ uses a moment of degree $2j+2$ and starts no earlier than $2j$. The scalar trace correction in the $B$ equation has no external $pp^T$ and uses only degree $2j$. Thus through order $2r-1$ the direct difference of the two forcing terms is zero. At order $2r$ the only new contribution to the pressure is

```math
 \frac{\binom{2r}r}{4^r}\frac{(\kappa b)^r}{E^{2r+1}}
       \int pp^T(p\cdot n)^{2r}\,d(\Delta\mu).
```

Comparing the Taylor recurrences of the two actual solutions justifies using a common metric to this order. Their $B$ coefficients agree through degree $2r$ by induction from the equal lower forcing terms, since the right side through degree $j$ uses only the state through $j$. The equations for $L,h,D$ give agreement through degree $2r+1$. The displayed forcing difference therefore gives the first possible $B$ difference at order $2r+1$, multiplied by $\kappa/(2r+1)$. Integrating $\dot L=-2BL$ adds $-2/(2r+2)$. The square root in $\omega_n=\sqrt{n^TLn}$ contributes $1/2$. This gives the formula. The leading difference for the usual redshift $1/\omega_n-1$ has the opposite sign.

## 3. How much can be reconstructed?

At each step all lower terms are known and can be calculated from the evolution. More explicitly, use the equations as a formal recurrence with the previously determined tensors. For degree $d=2r+2$ assign any tensor with the required trace $P^2 M_{d-2}$ as a temporary value. No physical preparation of that temporary tensor is needed. Subtract the computed coefficient from the measured one. The formula gives the directional values of the remaining trace-free symmetric tensor. Directional values on all unit vectors determine a homogeneous polynomial and hence its tensor by polarization.

* A symmetric degree-$`d`$ tensor in three components has $\binom{d+2}{2}$ coefficients. The trace has rank $\binom{d}{2}$ since its transpose is, up to the basis weights, multiplication by the nonzero squared radius polynomial. This leaves $2d+1=4r+5$ components. As evaluation separates them, that many generic beam axes suffice. For several degrees a common list works by intersecting finitely many dense open rank conditions. The [exact test](moments.txt) provides a nested list of 9, 13, 17 and 21 integer directions, with full evaluation and trace ranks in degrees 4, 6, 8 and 10. Normalize the directions for measurements.
* For any finite measure, all even moments determine its symmetrization $(\mu+\mu^-)/2$ under $p\mapsto-p$. Polynomials approximate continuous functions on a compact sphere, and averaging with the antipodal map gives the even polynomials. Conversely the metric equations use only even integrands once net momentum is fixed. They cannot distinguish any two such measures with the same symmetrization. An extra probe sensitive to a signed current could change the problem.
* If the true symmetrization occupies at most $s$ unoriented lines with distinct unit directions $u_i$, moments through degree $2s$ suffice even against unrestricted positive competitors. The nonnegative polynomial
$$
 \prod_{i=1}^s \left(1-(u_i\cdot p)^2/P^2\right)
$$
has zero integral and vanishes exactly at the allowed directions and their opposites. Use only the actual factors when fewer lines occur. Products omitting a single factor then determine the mass on that line. This proves uniqueness. To locate the lines without knowing them, form the matrix of integrals of products of polynomials through degree $s$. Its nullspace consists of polynomials vanishing on the support. For any other point, choose for each line a linear form vanishing on that line and nonzero at the point. Their product is in the nullspace and excludes the point. The common zeros on the sphere are exactly the support.

## 4. A particularly short experiment

Setting 4 has four unit-weight momenta with components $\pm1$ and fixed product of signs. Here $P^2=3$, $E=2$, $M_2=4I$. Its fourth directional moment is
$$
 M_4[n^4]=4\big(3-2\sum_i n_i^4\big).
$$
Two orthogonal unit directions with calibrated fourth moments both equal to four suffice for a special conclusion. The integral of $(p_x^2-1)^2$ and the corresponding $y$ integral then vanish. Thus $p_x^2=p_y^2=1$ almost everywhere. The shell fixes $p_z^2=1$. Isotropic second moment forces equal total weight on the four antipodal lines, since the three independent off-diagonal signs and the total give an invertible four-row sign matrix. There is still a common sign bias left. With zero net momentum the differences of the opposite weights must be proportional to the single linear dependence among the four tetrahedral representatives. A tetrahedron, its inverse, and their mixtures yield identical gravitational data for every paired beam here.

For the oblique axis $(4,2,1)/\sqrt{21}$ versus a coordinate axis, the difference in fourth moment is $64/21$. One may hold the actual beam axis fixed and rotate the homogeneous gas relative to it. This keeps the initial geometry, total stress and curvature the same in the comparison frame. With $\kappa=1/3$ and $b=1$ the first frequency difference is
$$
 -t^4/567+O(t^5).
$$
At $t=1/8$ the [sixth-order interval comparison](moments.txt) puts the axial frequency **above** the oblique one by between $2.110648358\times10^{-7}$ and $2.150009396\times10^{-7}$. This resolves the difference in the model at finite time without using the leading term as an error estimate. Absolute readout errors below $10^{-7}$ suffice for those two calibrated alternatives, ignoring all other model errors.

## 5. How hard is it to see the higher orders?

The [independent series implementation](moments.py) calculates $1/E_i$ by equating coefficients in $E_i^2 u_i^2=1$, and integrates the coupled polynomial coefficients with rational arithmetic. It constructs positive pairs of distributions by perturbing weights in an equatorial belt with alternating binomial coefficients. At index $r$ the nodes are proportional to $(1,j,0)$ for $0\le j\le2r+1$. Multiply the alternating weights by $(1+j^2)^r$. The difference of order $2r+1$ of every polynomial of degree at most $2r$ is zero. Consequently all even tensors through degree $2r$ match. Identical perpendicular and polar populations make the common second moment isotropic. Each line is shared equally between its two signs. With a separate calibration $b=7$, $H=4/3$, the exact frequency coefficients first differ at orders 4, 6, 8 and 10, respectively. This checks four explicit instances. The all-orders argument is on paper.

For a fixed matched pair and direction with nonzero contraction, the leading effect scales as $b^r t^{2r+2}$ for fixed other parameters near zero time. Thus weaker probes and shorter measurements rapidly hide high moments. Reconstruction presumes repeated preparation, known beam strength, common calibration, one known speed shell, spatial homogeneity, no collisions during the interval and a gravitational equation. A single sky, one noisy frequency or a gas with unknown speed distribution does not supply these data. This calculation concerns an inverse problem in a specified model. It is no evidence that every observer must have this access.

## 6. A reconstruction from the readings only

The [inverse test](recover.py) compares a tetrahedral gas with an orthogonal image of it. The forward code computes nine pairs of coupled frequency series in rational arithmetic. The inverse receives the axes and the nine fourth-order frequency differences. It is told the calibration $E=2$, $b=7$, $\kappa=1/3$ and equality of the second moments. It receives neither angular distribution. Six zero-trace equations and the nine directional equations recover all fifteen fourth moment differences exactly, including $\Delta M_{400}=5888/2187$. [The transcript](recover.txt) also checks five different odd biases with exactly the same even distribution and zero net momentum. The numerical series, inverse algorithm and interval calculations are separate from the [Lean checks of selected coefficient, sign and counting identities](Angular.lean).
