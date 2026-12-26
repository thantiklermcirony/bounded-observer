# How finely must the observer read the counters?

**Daniel John Murray · The Bounded Observer · R230 · Conditional error bounds**

[Overview](README.md) · [Rational calculation](record.py) · [Replay](record.txt)

Even when the wave equations identify the metric uniquely from continuous histories, recovering a fourth derivative of that metric can be expensive. **With seven bounded derivatives of the phase rate, the worst-case uncertainty in a particular gravitational response scales as the eighth root of the phase error.** The upper bound uses a finite, one-sided sampling grid. An explicit pair of wave histories gives the matching exponent even with arbitrarily many samples and full rank for the wave inverse.

This is a statement about inferring the geometry and its response columns **before** imposing the gravity equation. The example does not produce two competing solutions of the complete matter and gravity system. Additional dynamical restrictions can improve the rate. A separate test below bounds the coefficients of an admissible law once a stack of responses is sufficiently well conditioned.

## 1 · From the recorded phase to all required derivatives

Use fixed dimensionless material coordinates $(t,y^1,y^2,y^3)$ and a known phase branch. One channel has $f=\partial_t\theta=r^2$ with $r$ a nonzero wave ratio. Assume an absolute error at most $\epsilon$ at each phase endpoint, with arbitrary correlation. Coordinates and channel registration are exact. On the positive simplex of coordinate sum at most $7h$, assume $f$ is $C^7$ and every partial derivative of total order seven has magnitude at most $B>0$. This is an external smoothness bound. Finite samples alone cannot verify it. Coordinate steps are spacings of labels and counters. They prescribe no spacetime distances.

For all nonnegative integer four-tuples $n$ with $|n|=\sum n_i\le6$, record

```math
 y_n=\frac{\theta(hn+he_t)-\theta(hn)}{h}
     =\int_0^1 f(hn+she_t)\,ds,\qquad e_t=(1,0,0,0).
```

There are 210 windows or 294 distinct endpoint locations per channel. Thirteen channels on this grid give 3,822 phase values per marked neighbourhood, or 15,288 over four disjoint grids. The error in $y_n$ is at most $2\epsilon/h$.

Let $\Delta_i$ take a forward difference of the window array in coordinate $i$. For $|\beta|\le6$, form the following polynomial in the differences, discarding terms above total degree six **after** the indicated formal division.

```math
 P_\beta=
 \left[
  \frac{(\log(1+\Delta_t))^{\beta_t+1}}{\Delta_t}
  \prod_{i=1}^3(\log(1+\Delta_i))^{\beta_i}
 \right]_{\le6}
 =\sum_\gamma a_{\beta\gamma}\Delta^\gamma .
```

Here each power applies to the value of the logarithm. The estimate of $D^\beta f(0)$ is $`h^{-|\beta|}(P_\beta y)_0`$. On polynomials of total degree through six, a forward shift is $\exp(h\partial_i)$ and a window average is the power series $(\exp(h\partial_t)-1)/(h\partial_t)$. Thus the logarithms recover the derivatives and the extra time factor cancels the average exactly. The rational calculation tests all 44,100 pairs of derivative and input monomial.

Write $w_{\beta n}$ for the coefficient of $y_n$ after expanding the differences. With $m=|\beta|$,

```math
 |\widehat{D^\beta f}-D^\beta f|
 \le C_\beta\,\frac{2\epsilon}{h^{m+1}}
       +D_\beta B h^{7-m},\qquad
 C_\beta=\sum_n |w_{\beta n}|.
```

For the remainder constant use independent uniforms on $[0,1]$ as integration variables only. Write $S_j$ for their sum over $j$ terms. Then

```math
 D_\beta=\sum_\gamma |a_{\beta\gamma}|
 \frac{\mathbb E S_{|\gamma|+1}^{\,7-|\gamma|}}{(7-|\gamma|)!}.
```

Indeed, the fundamental theorem of calculus turns the order $k=|\gamma|$ difference of exact averages into $h^k$ times an average of $D^\gamma f$ at displacements with coordinate sum $h S_{k+1}$. Taylor expand along each displacement through degree $6-k$. The retained terms are the result for the degree-six Taylor polynomial of $f$. The remainder uses the seventh derivative bound, giving the stated constant. The noise bound follows by the triangle inequality without any probabilistic premise.

| Derivative order | Largest $C_\beta$ | Largest $D_\beta$ |
| ---: | ---: | ---: |
| 0 | 2416/105 | 44773/20160 |
| 1 | 4312/45 | 2047/210 |
| 2 | 3416/15 | 5473/240 |
| 3 | 1064/3 | 7913/240 |
| 4 | 1088/3 | 355/12 |
| 5 | 224 | 61/4 |
| 6 | 64 | 7/2 |

Every sixth derivative uses just $\Delta^\beta$. For $\epsilon>0$ choose $h=2(\epsilon/B)^{1/8}$ if the patch permits. Every sixth derivative error is then bounded by

$$
 128\epsilon/h^7+7Bh/2=8B^{7/8}\epsilon^{1/8}.
$$

For example, with $B=1$ this particular sufficient bound reaches $0.01$ at a phase error of approximately $5.96\times10^{-24}$ in the chosen units. That severe worst-case number is for one derivative. It gives neither an experimental precision target nor a lower bound for a test between two specified laws.

## 2 · Why these derivatives suffice

With a common wave potential, material velocity along $\partial_t$ and calibrated counter rate, the ratio equations are

$$
 M^{ab}\partial_a\partial_b r_i+b^a\partial_a r_i=0,\qquad
 b^a=\partial_c M^{ca},\qquad
 M=\frac{\sqrt{|\det g|}}{\sqrt{g_{tt}}}g^{-1}.
$$

Recover the derivatives of each positive square root $r_i=\sqrt{f_i}$ through order six by differentiating $r_i^2=f_i$. Local sign choices do not affect the outcome. Assume the thirteen rows have rank thirteen, $M^{tt}>0$ and calibrated $g_{tt}(0)$ in common units. Normalize $N=M/m_0$ and $v=b/m_0$ with $m_0=M^{tt}$. These normalized entries follow by solving the thirteen linear equations with $N^{tt}=1$. Differentiate the linear solve through order four. It uses the derivatives just bounded. Now

```math
 \partial\log m_0=N^{-1}(v-\mathrm{div}\,N),\qquad
 D=N^{-1},\qquad
 g=m_0^2\frac{D_{tt}D}{|\det D|}.
```

The calibrated value fixes $m_0(0)$ by the last equation. Differentiating the first equation through order three supplies all the remaining derivatives of $m_0$ through order four. Mixed derivatives agree for an admissible realization. One may use any fixed ordering to enclose them. This recovers the metric through order four and the wave gradients from $\psi_i=r_i g_{tt}^{-1/4}$, including $r_0=1$, in the adopted normalization.

All these steps admit outward interval evaluation. Enclose the data derivatives by section 1, replace products and quotients by their interval enclosures, and use a fixed nonsingular pivot order for every solve. Project away $g$ and $U^\flat\otimes U^\flat$ by eliminating two linearly independent components, or pass to a local orthonormal frame aligned with the flow. The latter is an algebraic operation at the event after computing tensor derivatives in the material chart. An interval containing a forbidden denominator or square-root argument gives an inconclusive test.

On a fixed regular neighbourhood with rates, calibration and pivots separated from zero, the map from the derivative array to any response component is smooth. The displayed bounds give local error $O(\epsilon^{1/8})$ for fixed $B$ as $\epsilon\to0$. Its multiplier depends on the inverse and can be large. This argument supplies a procedure for obtaining enclosures. It does not assign a numerical noise tolerance to the full gravity experiment.

## 3 · An ambiguity that survives the wave equations

Can better sampling remove the eighth root entirely? Consider a family with full wave rank in which a particular coefficient of the gravitational response can change by that amount. We work within the common-potential wave and recorder assumptions, allowing arbitrary smooth potential. The stress and gravitational field equations have yet to be imposed.

Take $r_0=1$, $r_1=1+t$ and six pairs

```math
 A_k(t)\,(\cos(k\cdot y+\pi/4),\sin(k\cdot y+\pi/4))
```

for the three coordinate covectors and their three distinct pairwise sums. Initially $A_k=1$. Initial derivatives are zero for the coordinate covectors and one for the sums. In the base history $A_k''=-|k|^2 A_k$ in these coordinates. In a sufficiently small fixed patch all ratios are positive.

For any nearby amplitudes define $C(t)$ to be the unique symmetric three-by-three matrix with

$$
 k^T C k=-A_k''/A_k .
$$

The three axes fix its diagonal and the three sums fix its off-diagonal entries. The base has $C=I$. For positive definite $C$ put

$$
 M=\mathrm{diag}(1,-C),\qquad
 g=(\det C)\mathrm{diag}(1,-C^{-1}).
$$

Direct substitution gives the required $M$ and all thirteen divergence equations. With $\Phi_0=g_{tt}^{-1/4}$, $\Phi_i=\Phi_0 r_i$, unit counter coupling and $\mathcal V=-\Box_g\Phi_0/\Phi_0$, the fourteen fields satisfy the common wave equation and the counter relation. At the origin rotate each pair to radial and tangent rows. Omit the time-time column. The homogeneous slope fixes the time column, radial rows span the six spatial Hessians and tangent rows span the spatial and mixed derivatives by their two distinct initial slopes. The absolute minor is 2 with mixed second derivatives entered once and the corresponding unknowns doubled.

Now let $\sigma=\pm1$ and vary only the amplitude for $k=e_1$. Take the positive root of

$$
 A_{e_1,\sigma}^2=\cos^2 t+\sigma a\ell^7 H(t/\ell),\qquad
 H(z)=-7\cos z+14\cos(2z)-9\cos(3z)+2\cos(4z)
$$

with fixed $a>0$ and sufficiently small $\ell>0$. All derivatives of $H$ through order five vanish at zero and $H^{(6)}(0)=-2520$. Thus the initial wave rank is unchanged. The changes in the amplitude through order two are $O(a\ell^5)$ uniformly, so $C$ stays positive on the chosen small patch. The derivatives of each rate through order seven are uniformly bounded as $\ell$ decreases. In particular $\sup |H^{(7)}|\le54250$. A uniform bound need only be fixed large enough to contain these histories.

Initialize the phases to zero on the initial slice. Each phase differs from its unperturbed history by at most $(35/2)a\ell^8$ throughout the patch, since an antiderivative of $H$ vanishing at zero is bounded by $7+7+3+1/2$. Both histories therefore admit the **same reported values at every point** with endpoint errors $\epsilon=(35/2)a\ell^8$. For a noiseless regular time grid $t=nh$, choosing $\ell=h/\pi$ instead makes the phase differences exactly zero on every grid slice.

Yet the two geometries differ in their fourth derivatives at the origin. Write $q=-A_{e_1,\sigma}''/A_{e_1,\sigma}$. Then $C=I+(q-1)E$ with

```math
 E=\begin{pmatrix}
 1&-1/2&-1/2\\
 -1/2&0&0\\
 -1/2&0&0
 \end{pmatrix}.
```

At the origin $q=1$, its next three derivatives vanish and $q^{(4)}=\sigma1260a\ell$. Indeed the change of $A_{e_1}^{(6)}$ is half the change of its square's sixth derivative, since the lower derivatives match and the initial amplitude is one. Thus both metrics have the same derivatives through order three and

```math
 \partial_t^4 g_{tt}=q^{(4)},\qquad
 \partial_t^4 g_{ij}=q^{(4)}(E-I)_{ij}
```

for spatial indices $i,j$. Their curvature values and first derivatives agree. Their scalar curvature second derivatives are $\partial_t^2 R=-2q^{(4)}$.

In particular, consider the metric response $\mathcal E(Q)$ of $`Q=\mathrm{Ric}_{ab}\mathrm{Ric}^{ab}`$. At this event the algebraic curvature terms vanish. In spatial component 12 the trace term and terms with a spatial derivative vanish as well. What remains is

```math
 \mathcal E(Q)_{12}
 =\partial_t^2\mathrm{Ric}_{12}
 =-\tfrac12\partial_t^4 g_{12}
 =\sigma315a\ell .
```

It survives removing the isotropic and flow stresses. This sign and coefficient are checked against the response routine in [record.py](record.py).

Any estimator given the common report must err on one history by at least

$$
 315a\left(\frac{2\epsilon}{35a}\right)^{1/8}.
$$

Thus the exponent in section 2 is sharp for this nonparametric **wave-to-response** problem at fixed regularity. The argument is deterministic and works even for adaptive sampling of phase values. Repeated readings with an independent stochastic error model are a different problem. The noiseless grid example also shows a worst-case error at least $315ah/\pi$ at that spacing.

**Why smoothness needs a number.** Change the perturbation amplitude from $a\ell^7$ to $a\ell^6$. The same construction gives phase errors at most $(35/2)a\ell^7$ tending to zero with an ambiguity of at least $315a$ in the response. Derivatives of the rates through order six stay uniformly bounded. Every individual history is real analytic on the patch. Without a shared bound on finer variation, even analyticity of each history gives no uniform recovery as phase errors decrease.

The example has full rank for recovering geometry, but spatial homogeneity and zero central curvature make it unsuitable for determining a general action. It gives no lower bound for estimation after constraining histories to a particular dynamical family with full action rank.

## 4 · Imperfect matching between marked points

In the action test the measured invariant vectors $`x_j=(R,P,G,Q)_j`$ may differ even when all preparations targeted $`x_*`$. An error bound on the response matrix alone would omit this effect. Let $z(x)$ contain the two first derivatives $F_R,F_Q$, ten second derivatives and twenty third derivatives in fixed units. Use the projected equations

$$
 M_j z(x_j)=b_j
$$

where $M_j$ now denotes a response block and $b_j$ the projected kinetic source. Assume $z$ is Lipschitz with known constant $L$ on the small convex region in question in the maximum norm. A bound on the maximum row sum of its Jacobian, involving derivatives through order four of the action, suffices. A specific candidate can supply its own bound.

Stack the blocks vertically. Suppose section 2 encloses all admissible realizations by

```math
 \|M-\widehat M\|_\infty\le d_M,\quad
 \|b-\widehat b\|_\infty\le d_b,\quad
 \max_j\|x_j-x_*\|_\infty\le d_x .
```

For matrices the norm is the largest absolute row sum. Use a fixed left inverse $T\widehat M=I$, for example by selecting independent rows, and put $\widehat z=T\widehat b$. If $`\|T\|_\infty d_M<1`$, then any fit satisfies

```math
 \boxed{
 \|z(x_*)-\widehat z\|_\infty
 \le\frac{\|T\|_\infty\left[
 d_b+d_M\|\widehat z\|_\infty+
 (\|\widehat M\|_\infty+d_M)Ld_x\right]}
 {1-\|T\|_\infty d_M}.}
```

To see this, replace $z(x_j)$ by $`z(x_*)`$ in each block. The resulting residual has maximum magnitude at most $`\|M\|_\infty Ld_x`$. Apply $T$ to the stacked equation and use $`\|z(x_*)\|_\infty\le\|\widehat z\|_\infty+\|z(x_*)-\widehat z\|_\infty`$. Rearranging gives the claim.

This gives a finite rejection criterion for an action whose predicted derivative vector lies outside the box, under the common calibration, matter, regularity and measurement assumptions. Passing it is only necessary. More rows, consistency of the derivatives and the complete matter evolution may still exclude a candidate. In particular, this bound does not exclude arbitrarily small corrections or corrections supported away from the sampled region. Without a common modulus of continuity for $z$, finite near-matches at the marked points need not imply near-matches of the fitted derivatives.

## 5 · Moving to exact matches removes the bound on the action

The four independent spacetime derivatives of the invariants give a more powerful option. One can certify that each actual neighbourhood contains a point with **exactly** the target curvature vector, even when its centre is imperfectly known. This transfers the regularity requirement from the unknown law to the observable rates.

Use a material coordinate displacement $p$ from each centre and a closed cube $`\|p\|_\infty\le r_j`$ inside the admissible patch. Assume the same rate regularity and bound $B$ throughout these cubes as on the sampling simplices. This requires access to an interior region of the solution, including a two-sided time neighbourhood for a cube centred at preparation. One-sided sampling alone does not establish this premise.

For every rate derivative of order $m\le6$, take its Taylor expansion around zero through degree $6-m$, using the interval derivatives from section 1. Enlarge by

$$
 B(4r_j)^{7-m}/(7-m)!
$$

on either side, by the directional Taylor remainder. Apply section 2 to the resulting enclosures. The metric scale is calibrated only at the centre. Enclose $`\|\partial\log m_0\|_\infty`$ by a number $H_j$ on the cube using the normalized solve. Integration along the straight coordinate segment gives

$$
 e^{-4r_j H_j}m_0(0)\le m_0(p)\le e^{4r_j H_j}m_0(0).
$$

This supplies the missing scale throughout the cube. Now enclose $M_j,b_j$ there and also the invariant map $x_j(p)$ and its Jacobian $D x_j(p)$. This Jacobian needs only three metric derivatives. Choose a fixed invertible $Y_j$, for example the inverse of the estimated central Jacobian. Verify

```math
 a_j=\sup\|Y_j(x_j(0)-x_*)\|_\infty,\qquad
 c_j=\sup\|I-Y_j D x_j(p)\|_\infty,\qquad
 c_j<1,\qquad a_j+c_j r_j\le r_j ,
```

where upper bounds on both suprema suffice and must cover all admissible histories. The second supremum includes all points in the cube. The map $`p\mapsto p-Y_j(x_j(p)-x_*)`$ contracts the cube into itself. Its fixed point satisfies $`x_j(p_j)=x_*`$. Each history can have a different matching point, and no sampling precisely at that point is required.

Use the section 4 matrix and source enclosures **over the cubes**, evaluated in a common calibration with the local frame chosen by the same smooth convention. Apply the bound there with $d_x=0$, omitting the entire term containing $L$. The proof now uses the equations at the matched points. It requires the derivatives appearing in the field equation but no uniform bound on fourth derivatives of $F$. The same certificate works on a target box if the first supremum includes every target in it.

For fixed regular data with coincident central invariant vectors, nonsingular invariant Jacobians and full stacked rank, this criterion eventually succeeds as $\epsilon$ decreases. With the spacing in section 1 the derivative intervals of order $m$ have width $O(\epsilon^{(7-m)/8})$. The central invariants use rates through order four, giving $a_j=O(\epsilon^{3/8})$ for the true common target or an estimate from the first centre. A sufficiently large fixed multiple of $\epsilon^{3/8}$ therefore suffices for the cube radius. The Jacobian enclosures converge, so $c_j\to0$ using inverse central estimates. The response enclosures shrink as $O(\epsilon^{1/8})$ and retain rank for sufficiently small error. This proves conditional convergence, with no estimate of how small the error must be in the constructed four-mark example.

The calculation in **python -B record.py** checks the sampling weights, remainder constants, central wave minor, harmonic cancellations and central curvature responses. The interval propagation, perturbation bound and matching criterion are analytical results here. No noisy data or measurement resources have been certified for the full inverse.
