# What a passive history can tell us

**Daniel John Murray · The Bounded Observer · R227 · Analytical draft for independent review**

[Guide](README.md) · [Clock response](Trace.md) · [A memory that writes](Write.md) · [Examples](rates.py)

A clock whose rate changes with density is a poor reference if that change is unknown. Several such rates, seen together, can be enough. The result below allows unknown exponents, a completely unknown constant mixing of the readings, and an arbitrary monotone time parameter on the observed segment. It needs neither an external time standard nor the scalar probe model of R226.

## 1 · Normalize by the count

Take the local data in [Trace](Trace.md), with spatial dimension $d$. Work in a space of observed generator entries. This could be the real space of traceless Hermitian matrices, a fixed collection of components of internal velocities at repeatable states, or an unknown invertible **constant** linear recoding of them. Assume
$$
 Y=\ell\sum_{j=1}^m n^{\alpha_j}A_j,\qquad
 0=\alpha_1<\alpha_2<\cdots<\alpha_m
$$
with the $A_j$ linearly independent. An internal energy proportional to the identity is invisible here. The first vector must actually be visible, so a common state-independent rest mass is insufficient. Require the same number of independent terms in a competing fit. On an open varying history this number is the dimension of the span of the normalized data by independence of distinct powers. Finitely many samples by themselves impose no upper bound on unobserved terms.

Let

```math
 x=n^{-1/d}=\ell r^{-1/d},\qquad
 P=\{p_j=1-d\alpha_j\},\qquad
 y=r^{-1/d}Y=\sum_{p\in P}A_p x^p .
```

Then $y$ is invariant under a change of conformal representative. A change of constant count units only changes the constants. Recovering $x$ up to a multiplier recovers $\ell$ up to the same freedom since $r$ is known. Along a curve with varying $x$, $y$ and the **direction** of its derivative are data. We need a common internal frame and enough distinct samples with nonzero derivatives, not an absolute rate along the curve. Use a connected interval of $x$ values in the continuum case.

## 2 · A finite tangent test

Put $M A_p=p A_p$. Then $`My=x\,dy/dx`$. For any alternative fit, its exponent matrix $B$ satisfies
$$
 \dot y\wedge By=0,\qquad By\ne0 \tag{1}
$$
at ordinary changing points. Here wedge zero means pairwise two-by-two determinants vanish. These are linear equations in the entries of $B$. There is always the zero matrix, which carries no information. A candidate exponent matrix has largest eigenvalue 1 with distinct real eigenvalues and no eigenvalue above 1.

**Sufficiency of a finite design for the linear identities.** At $m(m+1)/2$ distinct values of $x$ with nonzero time derivatives, (1) implies $My\wedge By=0$ identically on the entire positive $x$ axis. Indeed each entry is a sum of at most that many distinct powers $x^{p+q}$. A nonzero sum of $k$ real powers has at most $k-1$ distinct positive zeros. Divide by the lowest power, differentiate and use Rolle's theorem inductively. Repeated sums of exponents can improve this count. The observed maximum dimension $m$ is assumed here. Additional directions outside the observed span are excluded by the model, and $m$ distinct positive arguments already span the $m$-dimensional space.

## 3 · All surviving changes of ruler

In the true basis $By=f(x)My$ since $My\ne0$. Reading the component with exponent 1 gives $f$ as a finite sum of powers. For every nonzero $p\in P$ the product $f(x)x^p$ must belong to the original span of scalar powers. Thus for each exponent $b$ appearing in $f$ one must have
$$
 p+b\in P\qquad(p\in P,\ p\ne0). \tag{2}
$$
There is no cancellation between distinct shifts of a single power.

**Ordinary case.** If the smallest exponent is nonzero, the largest and smallest exponents force $b=0$. If the smallest is zero, then $b\le0$. A negative $b$ must send the smallest positive exponent $\delta$ to zero since there is no other entry between. Thus $b=-\delta$. Repeated subtraction shows that all positive entries are consecutive multiples of $\delta$ through 1. In particular a zero strictly inside a signed list gives no extra freedom.

Except for this equally spaced nonnegative list, $B=cM$ for a constant $c\ne0$. If $c>0$, the largest exponent forces $c=1$. If $c<0$, a negative exponent must occur and $c=1/p_{\min}$. The new length coordinate at a sampled event is a constant times the corresponding component of $y$ in the eigenbasis for eigenvalue 1. Hence the only possibilities are
$$
 \tilde x=C x,\qquad\text{or}\qquad
 \tilde x=C x^{p_{\min}}\quad(p_{\min}<0),\qquad C>0.
$$
In the second case the exponent set changes to $P/p_{\min}$ and the smallest power trades places with the largest. Substitution verifies the ambiguity when the rest of the model permits the transformed coefficients. A known exponent set, known direction of compression, calibrated sign of the density trend or independent equation of state can rule it out. With a fixed two-term list $`\{1,-1\}`$ even the exponent set is unchanged.

**Exceptional list.** If $`P=\{0,1/k,2/k,\ldots,1\}`$ for a positive integer $k$, put $u=x^{1/k}$. Then $f=c+b/u$ and the components of $By$ in the monomial basis are $(j/k)(c u^j+b u^{j-1})$. This triangular matrix has eigenvalues $cj/k$. Normalization forces $c=1$. The eigen-coordinate for exponent 1 is proportional to $(u+b)^k$, since $(u+b)\partial_u/k$ acting on it reproduces it. The coordinate for exponent $1/k$ fixes the sign on a connected interval. Thus the surviving change is
$$
 \tilde x^{1/k}=a x^{1/k}+b_0
$$
with nonzero slope and positive new coordinate. Conversely the binomial expansion makes the two sets of monomials invertible linear combinations of one another. Fit every vector and check its sign, normalization and physical admissibility. The matrix test is a restriction on what can agree. It cannot make arbitrary noisy data fit a chosen family.

These conclusions hold at the sampled points with values and tangents. A full history requires values everywhere or a dynamical continuation. The count is sufficient and no general claim of minimality is made.

## 4 · Two independent rates need only four values without slopes

For $`P=\{1,p\}`$ and alternative $`\{1,q\}`$ with $p,q<1$ write $\tilde x=a x+b x^p$ and $\tilde x^q=c x+e x^p$, $ae-bc\ne0$. At four different positive arguments the two quantities on the right must be positive. They stay positive between the extreme arguments because each divided by $x$ is linear in $z=x^{p-1}$. The function
$$
 q\log(a x+b x^p)-\log(c x+e x^p)
$$
has four zeros. Differentiating with respect to $\log x$ and clearing denominators gives
$$
 q(a+p b z)(c+e z)-(a+b z)(c+p e z).
$$
It has at least three zeros, hence is identically zero. Thus the power relation holds on the intervening interval and section 3 applies there. For $p\ne0$ this gives either $q=p$ with $\tilde x$ proportional to $x$ or $q=1/p$ with $\tilde x$ proportional to $x^p$ when allowed. For $p=0$ one has $q=0$ and an affine change.

Three values can fail even with a known exponent. Take $p=q=-2$, $t=x^3$, and
$$
 \tilde x=x+x^{-2},\qquad
 \tilde x^{-2}=(64x-7x^{-2})/225 .
$$
These equations are compatible at $t=1/4,1/2,7/8$. Indeed
$$
 (64t-7)(t+1)^2-225t^2=(4t-1)(2t-1)(8t-7).
$$
Both right sides are positive there and the matrix is invertible. It is neither a constant rescaling nor a permitted exchange for this exponent set. At $t=1$ the second expression predicts $57/225$ instead of $1/4$. This is an example about the rate data. No specific gravitational source is assigned to it.

## 5 · One compression can be enough for the entire list

The pressure response in [Trace](Trace.md) gives a particularly short way to finish the identification. At **one** of the events measure $L$ at fixed state. Then
$$
 \boxed{My=r^{-1/d}(Y-dL).} \tag{3}
$$
Indeed each power contributes the multiplier $1-d\alpha_j=p_j$. The competitor must give exactly the same vector there. Its otherwise arbitrary factor $f$ thus takes value 1 since $My$ has a nonzero first component. In the ordinary case this fixes the constant $c=1$. In the exceptional case $1+b/u=1$ forces $b=0$. In fact one measured scalar projection of (3) suffices whenever that projection of $My$ is nonzero. A nonzero projection of the observed tangent guarantees this at an ordinary changing point. Thus $B=M$ and only the common positive multiplier of the length coordinate remains.

This gives a reconstruction algorithm. Solve the linear tangent equations for a matrix with the same action on the single compressed reading, then enforce the real distinct eigenvalues, largest eigenvalue 1 and the full power law on the measured data. For an admissible matrix take a left eigenvector of eigenvalue 1 and apply it to $y$ at each event. This gives $x$ up to a constant, with sign chosen positive. Multiply by $r^{1/d}$ for the conversion to proper time. Compare additional readings against the predicted powers and slope. With two terms one can instead use the four-value argument before the one compression. Missing directions, unknown changing internal axes and near-dependent rates can make these inversions fail or be poorly conditioned.

Thus a whole field of density perturbations is unnecessary **under these finite-power hypotheses**. A single nonzero compression response experiment fixes the one remaining freedom in the passive generator history, even for a constant component. The exact right side of (3) is what matters, including a measured zero slope for some entries. The result needs no Einstein equation, no calibrated frequencies, no absolute number density and no predetermined exponents. The number of independent rates, the identification of a common internal frame and a response law built from density powers are substantive assumptions.

[The numerical checks](rates.py) construct the matrix constraints in a mixed basis. [Write](Write.md) exhibits the exceptional two-term list in four-dimensional gravity with a functioning memory. In that example an acoustic speed measurement also works without recovering the entire vector $L$.
