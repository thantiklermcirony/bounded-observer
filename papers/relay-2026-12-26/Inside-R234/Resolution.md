# Which local energy laws survive finite spatial resolution?

**Daniel John Murray · The Bounded Observer · R234 · Mathematical research draft**

[Guide](README.md) · [Oscillation tests](Ripples.md) · [Interactive comparison](index.html) · [Proof scope](Checks.md)

## Abstract

Suppose a gravitational law prescribes a scalar material energy density to each oriented clock from the local metric. Suppose the geometry and its first derivatives, given to sufficiently good but finite accuracy on a tube, suffice to estimate the integrated energy on a spatial cut to any requested tolerance, simultaneously for every smooth window of bounded height and slope. In a smooth natural metric rule of arbitrary finite differential order, defined on **all** trial geometries, this requirement is equivalent to the Einstein normal projection plus a constant. The rule need not start as a quadratic form in the clock velocity. A second version replaces finite differential order by a local first variation and a linear error bound. Neither version invokes a gravitational action, stress conservation, pressure control, a vacuum equation or a chosen dimension above one spatial dimension.

The physical bet is the sufficiency of the first derivatives for this task, even across counterfactual metrics containing ever finer structure. A finite observer need not be able to do this. The result concerns the form of one equation if that bet holds.

## 1 · Exactly what must a record preserve?

Fix any spacetime dimension $d+1$ with $d\ge1$, a smooth time-oriented Lorentzian metric of signature $(+,-,\ldots,-)$ and a future unit timelike vector $u$ at an event $p$. Allow changes of coordinates including spatial reflections. The same scalar rule $E(g,p,u)$ must commute with local pullback by diffeomorphisms, transporting the time orientation. It may use universal constants. Its only inputs are the metric near the event, the event and this single vector. It receives no extension of the vector, preferred slicing, other fields, past state or background. In particular an independent gravitational field could take a theory outside this question.

The intended reading is the material energy per proper volume required by the geometry, including the measuring apparatus in the material inventory. The rule is defined even on metrics that no available matter can produce. This last freedom is called **off shell**. It will be used in the proof.

Take any small coordinate tube with a spacelike slice $t=0$. Work on nested compact subpatches with room for smooth cutoffs, using the larger closed tube for input errors. Use $h$ for the positive induced spatial metric and $n_g$ for the future unit normal. Define

```math
 F_g(x)=\sqrt{\det h(x)}\, E(g,(0,x),n_g(x)),\qquad
 I_g(w)=\int w(x) F_g(x)\,d^d x.
```

A window is a smooth real function supported inside the smaller spatial patch, $0\le w\le1$, $|\partial_x w|\le1$. Put $`\|I_g-I_f\|_{\mathcal W}=\sup_w |I_g(w)-I_f(w)|`$. The unit bounds fix scales. Changing to any other two fixed positive bounds changes the comparison by at most constant factors. Over a compact patch different fixed smooth charts for the same cut have equivalent derivative estimates. The condition is imposed at every cut. The norm of the input is the sup of coordinate differences of the metric components and their first spacetime derivatives on the tube, denoted $C^1$. The norms in this definition are ways to bound errors. They supply no preferred physical frame.

**Resolution requirement R.** For every smooth trial $g$ and every such cut,

```math
 g_j\longrightarrow g\ \text{in }C^1
 \quad\Longrightarrow\quad
 \|I_{g_j}-I_g\|_{\mathcal W}\longrightarrow 0
```

for smooth trials $g_j$. The windows may change with $j$. They can have fine structure only at decreasing contrast. In particular we bound the first spatial derivative, with no bound on the second. A hard minimum wavelength is a different premise.

### A finite communication interpretation

Equivalently, on each prior of smooth trials compact in the $C^1$ metric, for every output tolerance $\epsilon>0$ there is a finite list of possible messages and a positive error radius. Assign a message to each true input. Its decoded answers for **all** windows must be good to within $\epsilon$ for that input and every input in the prior within that radius. This protects against input error. The decoder can use the requested window after receiving the message.

Indeed continuity is uniform on the compact prior. Choose a radius so twice the radius costs less than $\epsilon$ in output, take a finite radius net and send a nearest centre. Decode by the centre's response. One can even store a finite step approximation of each smooth centre density accurate in integral absolute error using half the tolerance. Conversely any convergent sequence together with its limit is a compact prior. Use the message at the limit and the triangle inequality to bound the tail differences by $2\epsilon$. Arbitrary tolerance gives R. A single universal finite alphabet at all accuracies is never required.

This is an existence result for compression given the indicated input error guarantee. It gives neither an efficient encoder nor a method to verify that guarantee by finitely many point samples of unrestricted metrics. On a known compact prior even the input can be approximated by finite samples, since the components and first derivatives have a common modulus of continuity there. The prior can also contain very rough sequences at small amplitude. Requiring the claim on **every** such prior has real force.

## 2 · Classification

**Theorem A.** Suppose the natural scalar is a smooth function of the metric jet of some finite order $m$ and the clock vector everywhere on the trial domain. A jet is the list of partial derivatives through that order in a chart. There is no prescribed value of $m$. Then R holds exactly for

```math
 E(g,p,u)=a\,G_g(u,u)+b,\qquad G=\mathrm{Ric}-\tfrac12 R_g g
```

with universal real constants for that dimension. For $d=1$ only $b$ is visible. The letter $R_g$ denotes spacetime scalar curvature throughout.

**Theorem B.** The same conclusion holds without a common finite order if the rule is local in the metric germ, smooth on smooth finite-parameter families, has a continuous linear first variation of the density from smooth metric perturbations to smooth functions on the cut in their usual smooth topologies, and satisfies the stronger estimate

```math
 \|I_f-I_g\|_{\mathcal W}\le L_g \|f-g\|_{C^1}
```

for all sufficiently close smooth trials at each base on each patch. The constants need only be local. The converse satisfies this estimate too.

### What turns an energy law into a gravitational equation?

Take a physical history in which a specified symmetric material tensor $T$ obeys $T(u,u)=E(g,p,u)$ for an open set of future unit vectors at every event. The difference $T-aG-bg$ vanishes quadratically on the corresponding open timelike cone by homogeneity. A quadratic polynomial zero on an open set has zero coefficients. Thus

$$
 T_{ab}=aG_{ab}+bg_{ab}.
$$

The material tensor and the agreement for those observers are extra physical inputs. The classification itself uses neither. A constant rule survives. In $d\ge2$, different required densities somewhere in the same theory exclude $a=0$. Its sign, magnitude, the value of $b$, the inventory, dimension, initial data and realization of the clocks are independent questions. Lorentzian geometry is an input.

## 3 · First step of A. Oscillations force a polynomial

At a fixed coordinate slice let $\lambda$ collect all derivatives of order strictly below $m$ and write $Z$ for the array of partial derivatives of exact order $m$ of all metric components. Suppose $m\ge2$. The density is a smooth function $F(\lambda,Z)$, since the unit normal and volume depend on metric values. All choices of derivatives over an admissible value occur by using a Taylor polynomial on a sufficiently small patch. In particular the top fibre has no boundary.

Choose a symmetric component matrix $A$, a covector $p=(p_0,\mathbf p)$ with $\mathbf p\ne0$, and put $X=A\otimes p^{\otimes m}$. Use a smooth cutoff $\chi$ equal to one over a neighborhood of the window support. Perturb the metric by

```math
 v_N=sN^{-m}\chi(t,x)A\, f(N(p_0t+\mathbf p\cdot x)),\qquad
 f^{(m)}(\theta)=\cos\theta
```

with $f$ periodic. For each fixed $s$ the inputs converge in $C^1$ and keep their signatures for large $N$. On the support, lower derivatives of the perturbation tend uniformly to zero and the top array changes by $sX\cos(N\mathbf p\cdot x)$.

Apply R with an arbitrary fixed window. Spatial integration takes the periodic mean in the limit. To see this, uniformly approximate the continuous integrand on its compact position and phase domain by finite sums of continuous position coefficients times trigonometric polynomials. Every nonconstant frequency vanishes after integration by the Riemann–Lebesgue lemma. Window scaling allows any compactly supported smooth nonnegative test. Hence, by continuity at each point,

```math
 \frac{1}{2\pi}\int_0^{2\pi} F(\lambda,Z+sX\cos\theta)\,d\theta=F(\lambda,Z).
```

Two derivatives at $s=0$ give $\tfrac12 D_Z^2F[X,X]=0$. This holds at every jet and extends to $\mathbf p=0$ by continuity. Along every line in direction $X$ the function is affine. These directions span the whole top fibre. A linear functional vanishing on them would be a zero homogeneous polynomial in $p$ for each component, hence have every coefficient zero.

Select a basis from those directions. Interpolating successively in each coordinate using the values at 0 and 1 expresses $F$ as a polynomial, of degree at most one in each basis coordinate. Its coefficients are smooth in $\lambda$ by the same finite formula. Products of different coordinates may still occur. This distinction matters for curvature products.

The line test is related to the classical oscillation arguments for [null Lagrangians of arbitrary order, Ball, Currie and Olver (1981)](https://www.sciencedirect.com/science/article/pii/0022123681900859). No classification of such polynomials is needed here.

## 4 · Second step of A. A shrinking window contrast removes every higher term

Let $r\ge1$ be the largest nonzero total degree of the polynomial in $Z$ across all lower jets, and $F_r$ its degree $r$ homogeneous part. Choose an input at which $`F_r(\lambda,Z_*)\ne0`$ for some $`Z_*`$. We rule out every pair except $(m,r)=(2,1)$.

Construct a bounded smooth periodic array $V(\tau,y)$ in the spatial variables, compactly supported in scaled time, with

```math
 D^m V(0,y)=Z_*
```

on a small open box in one period. Multiply the degree $m$ Taylor polynomial for $`Z_*`$ in all variables by a smooth bump equal to one near the box at $\tau=0$, zero near the spatial cell boundary, and repeat in space. Take a smooth nonnegative periodic $W$ supported there in each cell, with strictly positive mean. Let $\psi$ be a nonzero smooth nonnegative window in a sufficiently small base patch and $\chi$ equal one near its support. Choose

$$
 v_N=\alpha N^{-m+1/r}\chi(t,x)V(Nt,Nx),\qquad
 w_N=cN^{-1}\psi(x)W(Nx).
$$

A fixed $c>0$ small enough makes every $w_N$ admissible. The term from differentiating $W$ has a factor $N$ exactly paid for by the contrast. For fixed small $\alpha>0$ the $C^1$ cost is $O(\alpha N^{1-m+1/r})$, tending to zero precisely in the cases to be ruled out. All perturbations of lower jets are bounded by $O(\alpha N^{-1+1/r})$. Even when $r=1$ this is uniformly small by choice of $\alpha$. By shrinking the patch and fixing $\alpha$ small, $`F_r(\lambda_N,Z_*)`$ keeps its sign and stays bounded away from zero. Here $\lambda_N$ denotes the perturbed lower jets.

On the window support $`Z_N=Z_g+\alpha N^{1/r}Z_*`$ exactly. Uniformly there,

```math
 F_{g+v_N}-F_g=\alpha^r N F_r(\lambda_N,Z_*) + O(N^{1-1/r}).
```

All lower coefficients are bounded on a compact jet neighborhood. The error after integration against the window tends to zero. The main term has fixed sign and its absolute integral has positive lower limit because $\int\psi W(Nx)$ tends to the positive mean of $W$ times $\int\psi$. This contradicts R.

Consequently orders above two drop out one by one. At order two only an affine dependence remains. The argument also covers mixed time and space derivatives. The window selects a subregion where **all** prescribed top components hold together. No independence of the derivatives of a single plane wave is being assumed.

## 5 · Third step of A. What the clock can see

Choose spacetime normal coordinates with $u=e_0$ at the event. The first derivatives vanish. The quadratic normal-coordinate term is linear in the Riemann tensor, by the normal-coordinate expansion $g_{ab}=\eta_{ab}-R_{acbd}x^cx^d/3+O(|x|^3)$, with the quadratic coefficient understood symmetrically. Thus the scalar is constant plus a linear functional of curvature. Use $`R^a{}_{bcd}=\partial_c\Gamma^a_{db}-\partial_d\Gamma^a_{cb}+\cdots`$. Reflections force each spatial label to occur an even number of times. Curvature antisymmetries and spatial permutations leave only

```math
 b+A\sum_i R_{0i0i}+B\sum_{i<j} R_{ijij}.
```

The same conclusion holds for an original order zero or one with both coefficients zero. Naturality makes the coefficients independent of the event and metric. These are curvatures in an orthonormal frame, with all indices lowered.

Now hold the metric and its first derivatives exactly fixed everywhere on the slice. Add a spatial tensor perturbation $`\epsilon^2 f(t/\epsilon)P_{ij}(x)\,dx^i dx^j`$ with smooth compact support, $f(0)=f'(0)=0$ and $f''(0)=1$. Its $C^1$ cost tends to zero. In Gaussian time only the electric curvature block changes on the slice, by $-P_{ij}/2$. Any trace can be obtained on a patch. A fixed window there forces $A=0$. In an orthonormal frame

```math
 \mathrm{Ric}_{00}=-\sum_i R_{0i0i},\qquad
 R_g=-2\sum_i R_{0i0i}+2\sum_{i<j}R_{ijij},
 \qquad G_{00}=-\sum_{i<j}R_{ijij}.
```

This gives the asserted form with $a=-B$. Every unit timelike vector is normal to some local cut.

## 6 · Sufficiency and a stronger bound

The contracted Gauss identity, with the positive spatial metric and $K=\frac12\mathcal L_n h$ on the slice, gives

```math
 2G(n,n)={}^{(d)}R_h+(\mathrm{tr}_h K)^2-|K|_h^2 .
```

Here $K$ uses at most first derivatives, also for nonzero shift. In a fixed chart the weighted spatial curvature density is a sum of terms $w A(h)\partial_i\partial_j h_{kl}$ and $w Q(h,\partial h)$ with smooth coefficients for positive $h$. Integrating each second derivative once by parts gives

```math
 -\int \big((\partial_iw)A(h)+w\,DA(h)[\partial_i h]\big)\partial_j h_{kl}\,d^d x .
```

The remaining terms, including the volume term, are smooth in the first jet on compact sets staying inside the metric and slice domain. Bounded heights and slopes therefore give a local Lipschitz bound in $C^1$ uniformly over all windows. This also shows why spatial second derivatives may survive while pure normal second derivatives cannot. Only the former can be transferred to the detector by spatial integration.

## 7 · A version without prescribed finite order

For Theorem B, linearize the density at any smooth base. Write $L[v]=D F_g[v]$, a smooth function along the slice. Its input is a spacetime tensor perturbation. Differentiating the gain inequality with the window fixed gives

```math
 \left|\int wL[v]\right|\le L_g\|v\|_{C^1}
```

for every such perturbation and window. The constant is independent of both. Smooth dependence along a family justifies differentiating the integral.

Here are details of the local order argument. Continuity of the linear map in the smooth topology bounds its output sup on a smaller closed patch by a constant times a finite seminorm of the input, involving derivatives through some $M$ on a compact tube. One can work with input cutoffs in a fixed larger patch by locality. At a point where the $M$-jet of $v$ vanishes, multiply $v$ by a bump supported in radius $\epsilon$ and equal to one near that point. Taylor's theorem gives $o(\epsilon^{M-k})$ for each derivative of order $k\le M$ in the ball. The derivatives of the bump cost the matching inverse powers. The seminorm tends to zero while locality keeps the output at the point unchanged. Thus $L$ is a finite linear differential operator along the patch, including possible time derivatives. Its coefficients are smooth by applying it to cut-off coordinate monomials and translating the monomials to each point. This is the elementary linear locality argument related to [Peetre's theorem](https://arxiv.org/abs/1411.7499).

If the highest nonzero order is $m>2$, choose $A,p$ as in section 3 with top symbol $S(x)$ nonzero at some point. Such choices detect the whole symbol by polynomial spanning. Shrink to fixed sign. Take $v_N=\chi A f(N(p_0t+\mathbf p\cdot x))$ with $f^{(m)}=\cos$. On the support,

$$
 L[v_N]=N^m S(x)\cos(N\mathbf p\cdot x)+O(N^{m-1}).
$$

Use $w_N=c\psi(x)(1+\cos(N\mathbf p\cdot x))/N$. Dividing the left integral by $N^{m-1}$ gives a nonzero signed limit $c\int\psi S/2$ before absolute value. The right side grows only as $O(N)$. This contradiction gives order at most two at every base.

Two metric germs agreeing to second order at the point can be joined by the straight segment on a sufficiently small tube, since their values there approach the same admissible metric. Along the segment the direction has zero second jet at the event. The density's derivative there vanishes throughout, so it is constant. Hence the density factors through the second jet everywhere. Smoothness of that function follows by testing local polynomial families representing nearby jets. Use a cut normal to any requested vector and divide by the volume density. Theorem A now applies. This proof does not infer a global order bound from the nonlinear locality theorem alone.

## 8 · What this changes in the programme

The classical [Lovelock classification in the second-order setting](https://arxiv.org/abs/1005.2386) concerns natural divergence-free tensors. The present starting point is a natural scalar read by one clock, with a restriction on what survives uncertain metric data. The spatial gate condition can exclude even curvature products in higher dimensions. This is a comparison of hypotheses, with no claim of priority for a new theorem. The curvature decomposition uses standard [hypersurface geometry](https://arxiv.org/abs/gr-qc/0703035).

| Route | What is available | What carries the burden |
|---|---|---|
| R233 | Local slice energy and momentum in four dimensions on actual histories | Repeated changes of pressure at fixed spatial data |
| [Scalar slice route](Energy.md) | Only local slice energy on actual histories | Rich pressure profiles plus conservation or a fixed-momentum subfamily |
| A here | One scalar on all trial metrics, any fixed dimension | Local finite order, universality and robust finite communication for the first jet |
| B here | A smooth local response on trials | Linear gain for the same communication task and a regular first variation |
| [Finite comparison](Stability.md) | A finite list of energy and curvature readings | Availability of the comparison records and explicit errors |

No count of convergent arguments is a probability that nature chose their premises. All use a metric and a specified material energy. A central unresolved question is whether the first-derivative record is physically sufficient after all apparatus and possible gravitational memory have been accounted for. The [two-clock model](Mode.md) shows exactly how an extra degree of freedom can defeat that hope. The [ripple examples](Ripples.md) isolate which parts of the measurement requirement matter.
