# From a finite clock Lagrangian to a controlled Hamiltonian

**R179 · Ordinary Legendre transform, a global choice and the vacuum mass**  
[Guide](README.md) · [Arithmetic checks](legendre.py) · [Recorded run](legendre.txt)

A clock whose speed sets a hidden inertia has a reciprocal effect. Its **momentum** includes a contribution from the hidden velocities. Substituting momentum divided by bare mass for speed in the visible program therefore needs a bound.

For the finite model below there is an exact regular transform on a large clock-momentum interval, uniformly over *every* hidden momentum. Outside it, even the preferred velocity can become ambiguous. A specified global energy function stays positive, has a sharp finite-mass comparison with the simpler quadratic model, and predicts a strictly positive effective clock mass in a fixed vacuum calculation.

## 1. Model and ordinary transform

Let $T$ be a real clock coordinate, $X$ a visible coordinate, and $Q_i$ finitely many real standing-mode coordinates. Write $v=\dot T$, $w_i=\dot Q_i$. Take

$$
 \mathcal L=\frac M2 v^2+\frac12\sum_i(1+b_i v^2)w_i^2
  +\frac{M_X}{2}\dot X^2-U,\qquad
 U=V(T-X)+\frac12\sum_i k_i^2 Q_i^2,
$$

with $M,M_X>0$, $b_i\ge0$ and $k_i>0$. The $X,V$ terms can be omitted. This retains the homogeneous derivative coupling of R177 in a fixed mode normalization. The masses, truncation of spatial modes, fixed background and visible interaction are model inputs. The kinetic calculation permits any position potential. Statements concerning a lower energy bound assume $U$ bounded below.

For momenta $p=\Pi_T$, $P_i=\Pi_{Q_i}$, $p_X=\Pi_X$, the equations are
$$
 p=v\left(M+\sum_i b_iw_i^2\right),\qquad
 P_i=(1+b_i v^2)w_i,\qquad p_X=M_X\dot X .
$$
Eliminate $w_i=P_i/(1+b_i v^2)$ exactly. Define

```math
 \begin{aligned}
 g(v)&=\frac12\sum_i\frac{P_i^2}{1+b_i v^2},\\
 f(v)&=Mv-g'(v)=v\left(M+\sum_i\frac{b_iP_i^2}{(1+b_i v^2)^2}\right),\\
 J(v)&=pv-\frac{M v^2}{2}+g(v).
 \end{aligned}
```

A stationary root obeys $f(v)=p$. At any regular root continuing smoothly in the momenta the ordinary Hamiltonian is

$$
 H=J(v)+\frac{p_X^2}{2M_X}+U .
$$

Indeed $J'(v)=0$ there, so $\partial_p H=v$ and $\partial_{P_i}H=w_i$. Also $\dot p=-V'(T-X)$, $\dot p_X=V'(T-X)$, $\dot P_i=-k_i^2Q_i$. The visible exchange conserves $p+p_X$. The clock and hidden kinetic contribution to the conserved energy in velocity variables is

$$
 E_{\rm kin}=\frac{M v^2}{2}+\frac12\sum_i w_i^2+
                     \frac32 v^2\sum_i b_i w_i^2 \ge0.
$$

Positivity of this expression does not imply a unique velocity for given momenta.

## 2. Where is the velocity forced?

The hidden block of the velocity Hessian is $\mathrm{diag}(1+b_i v^2)$. Eliminating that positive block gives the remaining Schur complement

$$
 f'(v)=M+\sum_i b_iP_i^2\frac{1-3b_i v^2}{(1+b_i v^2)^3}.              \tag{1}
$$

This follows also from the mixed Hessian entries $2b_i v w_i$. The Hessian is positive definite for $f'>0$, singular at zero, and has one negative direction for $f'<0$. A negative value still allows a local inverse but loses convexity and makes $J$ locally minimal in $v$.

Put $B=\sum_i b_iP_i^2$, $`b_*=\max_i b_i`$ and $v_0=p/M$. The function $(1-3x)/(1+x)^3$ has minimum $-1/4$ at $x=1$ for $x\ge0$. Thus $f'\ge M-B/4$. Since $f(v)$ tends to opposite infinities at the two ends, $B<4M$ ensures a unique positive-Hessian root for **all** $p$.

A different interval gives a result uniform over all hidden momenta.

```math
 \boxed{\quad |p|\sqrt{b_*}<2M\quad\Longrightarrow\quad
             \text{one regular root for every }(P_i).\quad}           \tag{2}
```

To prove this, all roots have the sign of $p$ and $|v|\le|v_0|$. For $p=0$ the sole root is 0. Otherwise set $`x=b_*v^2`$. The quantity $(1-3z)/(1+z)$ is decreasing on $z\ge0$. Use the root equation to get

$$
 \frac{f'(v)}M\ge
 1+\left(\frac{|v_0|}{|v|}-1\right)\frac{1-3x}{1+x}.
$$

When $x\le1/3$ the right side is at least one. For $x>1/3$ it is positive provided

```math
 |v_0|\sqrt{b_*}<\frac{4x^{3/2}}{3x-1}.
```

The right side has minimum 2 at $x=1$. Hence under (2) every crossing of $f(v)-p=0$ is upward with nonzero slope. There is exactly one. If all couplings vanish the free formula holds everywhere.

**Sharpness.** Excite momenta only in one mode with $`b=b_*>0`$. Let $`x=\sqrt b\,v`$, $y=p\sqrt b/M$, $C=bP^2/M$. Here $x$ denotes scaled speed, in place of the squared variable in the preceding argument. On the line $C=y^2$ one has the identity

$$
 \frac bM J(v)=yx-\frac{x^2}{2}+\frac{y^2}{2(1+x^2)}
 =\frac{y^2+1}{2}-\frac{(x^2-yx+1)^2}{2(1+x^2)}.                   \tag{3}
$$

For $y=2$ the maximum at $x=1$ is quartically flat and $f'=0$. For every $y>2$ the two different speeds $x=(y\pm\sqrt{y^2-4})/2$ both maximize $J$ globally. The negative case follows by symmetry. At $M=b=1$, $p=P=5/2$, the velocity pairs $(v,w)=(1/2,2)$ and $(2,1/2)$ have the same momenta and the same energy $29/8$. Initial velocities can distinguish these histories even though the momenta and energy agree.

## 3. Specifying a global kinetic energy

One choice beyond the regular regime is the Legendre–Fenchel transform

```math
 K_F(p,P)=\sup_{v,w}\left\{pv+\sum_i P_i w_i-
             \frac{M v^2}2-\frac12\sum_i(1+b_i v^2)w_i^2\right\}
          =\max_{v\in\mathbb R}J(v).
```

The maximum exists by the negative quadratic at infinity. This is a convex continuous function of the momenta. On either uniqueness region in §2 it gives exactly the ordinary Hamiltonian's kinetic term. At the double maximum in (3) it has no single derivative in $p$. The two active affine functions have different slopes. Taking the dual again gives the convex lower envelope of the original kinetic Lagrangian, losing its nonconvex branch. Choosing this particular global continuation is a physical modeling decision. Neither the classical local equations nor energy positivity require nature to make it.

Set $K_{\rm free}=p^2/(2M)+\sum_i P_i^2/2$. Testing $v=0$ and $v=v_0$ separately and then using $g(v)\le g(0)$ gives
$$
 \frac12 K_{\rm free}\le
 \max\left(\frac{p^2}{2M},\frac12\sum_iP_i^2\right)\le K_F\le K_{\rm free}.
                                                                    \tag{4}
$$

For the approximation and two useful sizes put
$$
 K_0=\frac{p^2}{2M}+g(v_0),\qquad
 S=\sum_i\sqrt{b_i}P_i^2,\qquad L=\frac{3\sqrt3}{16} S .
$$
Then the following bound is global in all momenta.

$$
 \boxed{\quad 0\le K_F-K_0\le
  \min\left(g(0)-g(v_0),\frac{27}{512M}S^2\right).\quad}              \tag{5}
$$

Indeed $\sup |g'|\le L$ since $\max_{z\ge0}z/(1+z^2)^2=3\sqrt3/16$. Complete the square,
$$
 J(v_0+d)-K_0=g(v_0+d)-g(v_0)-Md^2/2\le L|d|-Md^2/2.
$$
The maximum of the last expression is $L^2/(2M)$. The other upper bound uses $g(0)$, and $d=0$ gives the lower bound. For **any** stationary root one still has
$$
 |J(v)-K_0|\le L^2/(2M).
$$
In fact the upper bound is unchanged, and $M|v-v_0|=|g'(v)|\le L$ while $g(v)\ge g(v_0)$. The branch remains free under this weaker two-sided bound. A stationary value can lie below $K_0$. For example take $M=b=1$, $P=10$, $p=26$, $v=1$. This is a root with $f'=-24$ and $`J=101/2<K_0`$.

### Leading correction and a sharper local estimate

Equation (1) implies $-B\le g''\le B/4$. Quadratic Taylor bounds on $J$ give
$$
 \frac{g'(v_0)^2}{2(M+B)}\le K_F-K_0,\qquad
 K_F-K_0\le\frac{g'(v_0)^2}{2(M-B/4)}\quad(B<4M).
$$
The lower inequality holds for all $B$. At fixed $P$ and $v_0$ the coefficient $27/512$ in (5) is optimal as a universal constant. Take one coupled mode with $`\sqrt b\,|v_0|=1/\sqrt3`$ and let $M$ increase. The two estimates squeeze $M(K_F-K_0)$ to $L^2/2$.

There is also a global remainder, with no smallness restriction on $B/M$,
$$
 \left|K_F-K_0-\frac{g'(v_0)^2}{2M}\right|
 \le\frac{B L^2}{2M^2}=\frac{27 B S^2}{512M^2}.                     \tag{6}
$$
The Taylor error in $g$ is at most $Bd^2/2$. Both the true maximizing displacement and the maximizer $g'(v_0)/M$ of the linearized problem have magnitude at most $L/M$. Use one for the upper estimate and the other for the lower. These statements are weighted bounds. Increasing $M$ alone provides no uniform small operator error on arbitrarily energetic hidden states.

## 4. Quantum use and stability

On a flat canonical configuration space take $p,P_i$ as commuting momentum operators. Define both kinetic operators by multiplication in their joint Fourier representation. No ordering between $p$ and $P_i$ is left to choose in these two functions. With
$$
 H_j=K_j+p_X^2/(2M_X)+U,\qquad j=F,0 ,
$$
use the same potential form on both sides. A locally bounded, lower-bounded $U$ gives the semibounded form sums on their natural domains. This follows by shifting the potential to be nonnegative and intersecting the two form domains with the sum norm. Equation (4) makes the $K_F$ kinetic form equivalent to the ordinary free kinetic form. The corresponding self-adjoint Hamiltonian gives an autonomous unitary evolution even where its classical momentum symbol is not differentiable.

For vectors with the indicated finite moments, joint spectral calculus gives

```math
 0\le\langle H_F-H_0\rangle\le\frac{27}{512M}\|S\psi\|^2,\qquad
 \|(K_F-K_0)\psi\|\le\frac{27}{512M}\|S^2\psi\| .                   \tag{7}
```

Here the first comparison concerns the forms on their common domain, the second the kinetic multipliers. The common position interaction need not commute with the kinetic energy. The second inequality uses pointwise absolute values in momentum space. It would be unsafe to square an arbitrary inequality of noncommuting operators.

For example, if a differentiable comparison vector $\psi_0(t)$ belongs to both Hamiltonian operator domains, the differential expressions agree there with their form sums, and the right side is integrable, Duhamel gives

```math
 \left\|e^{-itH_F/\hbar}\psi_0(0)-\psi_0(t)\right\|
 \le \frac1\hbar\int_0^t
 \left(\|(i\hbar\partial_r-H_0)\psi_0(r)\|
       +\frac{27}{512M}\|S^2\psi_0(r)\|\right)\,dr                 \tag{8}
```

for positive $t$. A trial packet in the domain of the separate kinetic and potential operators suffices. This permits a changing visible expectation of $p$, including exchange through $V(T-X)$. It does not assume $p$ constant during the drive. If $K_0$ is used as a full operator at very large momenta, it has weaker joint coercivity than $K_F$. No equality of all operator domains is needed.

An oscillator cutoff imposed **after** taking the kinetic functions gives the same form upper bound by restriction. For a projected trial vector the norm of a projected residual is bounded by the full norm in (7). Projecting the canonical momenta first and then forming powers or rational functions defines a different finite model and needs its own justification.

### How much can branch ambiguity change a prepared evolution?

Consider a second measurable kinetic multiplier $\widetilde K$ obtained by choosing a stationary root at each momentum. The all-root estimate in §3 and the two uniqueness conditions in §2 give

```math
 |K_F-\widetilde K|\le\frac{27S^2}{256M}
 \mathbf1_{\{B\ge4M\}}\mathbf1_{\{|p|\sqrt{b_*}\ge2M\}} .
```

Consequently a momentum packet whose support stays inside either regular region has no such ambiguity. A bound on its **mean** clock momentum alone does not ensure this support property. Even without a support cutoff the right side is at most $27BS^2/(1024M^2)$ by the first indicator.

For a normalized trial state with hidden momentum distribution admitting the following moment at $\lambda>0$,

```math
 \|(K_F-\widetilde K)\psi\|
 \le \frac{27}{256M}\,e^{-2\lambda M}
      \sqrt{\mathbb E_\psi[S^4 e^{\lambda B}]} .
```

This follows by squaring the pointwise bound and using $`\mathbf1_{\{B\ge4M\}}\le e^{\lambda(B-4M)}`$. For independent centered Gaussian momenta of variances $d_i$, the moment is finite whenever $2\lambda b_i d_i<1$ for all $i$. A uniform moment estimate throughout a flight gives a corresponding integrated comparison by (8) under the same domain hypotheses. This bounds the effect of choosing different roots of the given kinetic law. An arbitrary change of that law at large momenta need not obey the bound.

### Fixed clock momentum and preparation

For the next two results omit $X,V$ and work at one fixed value of $p$ in the translation-invariant problem. This is a momentum fiber. A moving normalizable packet requires a superposition of fibers. The lower bound (4) and the confining mode potentials give a discrete fiber spectrum, by comparison with a harmonic oscillator form with compact form-domain embedding. No normalizable ground state of the full free clock coordinate is asserted.

At fixed $p$ the approximate fiber has product Gaussian ground state $\Omega_{0,p}$, ground energy $E_0(p)$ and excitation gap $\Delta_p$ given by
$$
 m_i=1+b_i v_0^2,\qquad
 E_0(p)=\frac{p^2}{2M}+\sum_i\frac{\hbar k_i}{2\sqrt{m_i}},\qquad
 \Delta_p=\min_i\frac{\hbar k_i}{\sqrt{m_i}} .
$$
Let $E_F(p)$ be the exact ground energy for the chosen global transform. Write $d_i=\langle P_i^2\rangle_{\Omega_{0,p}}=\hbar k_i\sqrt{m_i}/2$. Using the independent Gaussian fourth moments in (7) gives

```math
 0\le E_F(p)-E_0(p)
 \le D_p=\frac{27}{512M}
 \left[\left(\sum_i\sqrt{b_i}\,d_i\right)^2+2\sum_i b_i d_i^2\right].
```

For any normalized exact ground vector $\Omega_{F,p}$ the gap of the approximate Hamiltonian implies
$$
 1-|\langle\Omega_{F,p},\Omega_{0,p}\rangle|^2\le D_p/\Delta_p .
$$
This can bound an initial-state discrepancy when the right side is small. A separate preparation or transport argument is needed when a potential changes $p$.

## 5. Which vacuum carries the clock mass?

There is a second uniform estimate, now around small clock momentum. It answers a possible stability objection to using the approximation. For every $p,P$,

```math
 0\le K_F-g(0)-\frac{p^2}{2(M+B)}
 \le\frac{b_*p^4}{8M^3}.                                           \tag{9}
```

Indeed $g(v)\ge g(0)-Bv^2/2$ gives the lower bound by maximizing the resulting quadratic. For the upper bound use $|v|\le |v_0|$ at the maximizing speed and write $`r=b_*v_0^2`$. Then
$$
 g(v)=g(0)-\frac{v^2}{2}\sum_i\frac{b_i P_i^2}{1+b_i v^2}
       \le g(0)-\frac{Bv^2}{2(1+r)}.
$$
Maximizing this upper parabola after including $pv-Mv^2/2$ gives an excess at most $p^2/[2(M+B/(1+r))]$. The difference of the two reciprocal inertias is $rB/[(M+B)(M(1+r)+B)]\le r/(4M)$.

At $p=0$ the oscillator vacuum $\Omega$ is exact, since $K_F=g(0)$. At any nonzero $p$ the exact ground energy is strictly higher than $E_F(0)$. Apply the strictly positive lower correction in (9) to a normalized minimizing eigenvector. There is an explicit low-momentum curvature. With $\Delta=\min_i\hbar k_i$, $w=p^2/(2M)<\Delta$, define the inverse effective mass by
$$
 \frac1{M_{\rm eff}}=\left\langle\Omega,\frac{1}{M+B}\Omega\right\rangle .
$$
Then

```math
 -\frac{w^2}{\Delta-w}
 \le E_F(p)-E_F(0)-\frac{p^2}{2M_{\rm eff}}
 \le\frac{b_*p^4}{8M^3}.                                         \tag{10}
```

For the upper estimate use $\Omega$ as a trial state. For the lower put $W=K_F-g(0)$, so $0\le W\le wI$ by (4) and $g(v)\le g(0)$. Write a unit vector as $\alpha\Omega+\chi$ with $\chi\perp\Omega$. Its energy is at least

```math
 E_F(0)+\langle\Omega,W\Omega\rangle+
         (\Delta-w)\|\chi\|^2-2w\|\chi\| .
```

Minimize the last quadratic and apply (9). In particular, by convexity of the reciprocal,
$$
 M\le M_{\rm eff}\le M+\tfrac12\sum_i \hbar b_i k_i.
$$
Both inequalities are strict if any coupling is positive. For small $p$ this result is on the ordinary regular branch (2), independently of the continuation choice at high clock momenta.

The exact curvature remains positive even in a regime where the approximate $E_0(p)$ would have negative curvature at the origin. In fact $E_0''(0)=1/M-\sum_i\hbar b_i k_i/(2M^2)$. For $M=\hbar=k_1=1$, $b_1=3$ the approximation predicts $-1/2$, while the exact inverse mass is between $2/5$ and 1. Truncating the reciprocal inertia too early can therefore create an apparent instability.

## 6. Can different clock masses reveal the hidden spectrum?

Equation (10) also supplies a response comparison independent of switching excitations. This comparison requires an additional calibration. Consider different known bare masses $M>0$ with **the same** $b_i,k_i,\hbar$, no external potential on $T$, and access to the exact curvature of the ground energy in each momentum fiber. A family of clocks whose construction also changes the hidden parameters is outside this test.

For $\gamma_i=\hbar b_i k_i$, let
$$
 D(t)=\prod_{\gamma_i>0}(1+\gamma_i t),\qquad
 F(M)=1/M_{\rm eff}.
$$
The identity $1/(M+B)=\int_0^\infty e^{-(M+B)t}dt$ and the independent vacuum momenta of variances $\hbar k_i/2$ give

```math
 \boxed{\quad F(M)=\int_0^\infty \frac{e^{-Mt}}{\sqrt{D(t)}}\,dt .\quad}       \tag{11}
```

Indeed the expectation of $e^{-t b_iP_i^2}$ is $(1+\gamma_i t)^{-1/2}$ by Gaussian integration. All terms are positive.

**Finite mass comparison.** Suppose a candidate has $m$ active modes with $r$ distinct positive products $\gamma_i$. Its values of $F$ at **any $\min(m,2r)+1$ distinct positive bare masses** uniquely determine its multiset of positive products against every finite competitor, even of unknown size. These are exact dispersion curvatures, one per mass. For a single common wave number this gives the active couplings and counts. In general the products alone need not determine which species or wave number supplied each factor. A zero coupling is invisible.

**Proof.** Let $D_1$ be the candidate, $D_2$ a different competitor, and put $G=D_1^{-1/2}-D_2^{-1/2}$. Two bounds on its number of distinct positive zeros suffice.

1. The polynomial $D_2-D_1$ vanishes at zero and has the same positive zeros as $G$. If the competitor has degree at most $m$, the bound is immediate. Otherwise the derivative of order $m+1$ is strictly positive on the positive half-line. Rolle's theorem starting with the zero at the origin gives at most $m$ positive zeros.
2. Write $x=1/\gamma$ for a distinct inverse product in the union, $d_x$ for the competitor multiplicity minus the candidate multiplicity, and $S_1$ for the $r$ candidate locations. The log ratio vanishes at the origin and
$$
 \frac{d}{dt}\log(D_2/D_1)=\sum_x\frac{d_x}{t+x}.
$$
If $G$ has at least $2r+1$ positive zeros then by Rolle the derivative has at least $2r+1$ distinct positive zeros $t_j$. Expand the proper rational function
$$
 \frac{\prod_{a\in S_1}(x-a)^2}{\prod_{j=1}^{2r+1}(x+t_j)}
    =\sum_{j=1}^{2r+1}\frac{c_j}{x+t_j}
$$
by partial fractions. Sum with weights $d_x$ over the locations. The right side is zero, while the left side is strictly positive if any new location occurs. Thus all locations lie in $S_1$. The log derivative now has at most $r$ poles and has too many zeros to be nonzero. Its residues all vanish, a contradiction. For the empty candidate, the first bound alone suffices.

Suppose the responses agree at the stated masses. Let $q\le\min(m,2r)$ count the sign changes of $G$ on the positive half-line. Select $q+1$ of those masses. A nontrivial linear combination of the $q+1$ functions $e^{-M_j t}$ can be made zero at the $q$ change points by solving $q$ homogeneous equations. Every nontrivial combination of $n$ distinct real exponentials has at most $n-1$ zeros counting multiplicity. For induction, divide by a participating exponential and differentiate, then apply Rolle's theorem with multiplicity to the remaining $n-1$ terms. A single nonzero exponential starts the induction. Thus the constructed combination changes sign exactly where $G$ does. Adjust its overall sign so its product with $G$ is nonnegative and positive somewhere. Its integral must be positive, contradicting (11) at the chosen masses. This proves the comparison.

One mass cannot in general suffice even for $m=1$. At fixed $M$ a competitor with two equal products $\eta>0$ has response $`\int_0^\infty e^{-Mt}/(1+\eta t)\,dt`$. As $\eta$ increases it decreases continuously from $1/M$ to zero, so it matches any single positive-product candidate at that mass. The theorem excludes agreement at a second distinct mass. No optimality for all $m,r$ is asserted.

**Finite accuracy.** By (10), for $p\ne0$ and $w<\Delta$ the measured secant $2[E_F(p)-E_F(0)]/p^2$ differs from (11) by at most

```math
 \max\left(\frac{p^2}{2M^2(\Delta-w)},\frac{b_*p^2}{4M^3}\right)
```

before measurement errors. An absolute energy error $\varepsilon$ in each of the two readings adds at most $4\varepsilon/p^2$. The exact uniqueness theorem is sensitive to very weak species. Adding any finite set of products $\eta_j$ changes $F(M)$ by at most $\sum_j\eta_j/(2M^2)$ because $1-\prod_j(1+\eta_j t)^{-1/2}\le t\sum_j\eta_j/2$. A nonzero tolerance alone places no upper bound on the hidden count.

### A certified value for the example in §5

For $M=\hbar=k_1=1$, $b_1=3$, the exact inverse mass satisfies
$$
 0.5915700706 < F(1) < 0.5915700712 .
$$
Here is an enclosure without numerical quadrature. In the even endpoint basis $|2j\rangle$, $A=1+3P^2$ has diagonal $a_j=1+3(4j+1)/2$ and adjacent entries of squared magnitude $c_j^2=9(2j+1)(2j+2)/4$. Solve the compression to $j=0,\ldots,L$ for $A_L z=|0\rangle$, extend $z$ by zero, and set $e=|0\rangle-Az$. The only residual is at $L+1$ and is orthogonal to $z$. Consequently

```math
 F(1)=z_0+\langle e,A^{-1}e\rangle,\qquad
 0\le F(1)-z_0\le\|e\|^2
```

since $A\ge I$. Backward elimination gives $d_L=a_L$, $d_j=a_j-c_j^2/d_{j+1}$, $z_0=1/d_0$ and $`\|e\|^2=\prod_{j=0}^L c_j^2/d_j^2`$. The [exact replay](legendre.py) uses $L=128$ with rational arithmetic. The residual encloses the untruncated answer for this one mode.

**Scope.** The bare clock parameter and the mass inferred from vacuum dispersion can differ. A single low-momentum measurement can absorb the correction into clock calibration. Varying a separately known bare mass while retaining the same couplings is an additional physical hypothesis. The estimates use a finite list of spatial modes. Additional modes can increase the mass and the error bounds, and no regulator-independent continuum inference follows here. The calculation also supplies no mechanism for choosing between the two velocities at (3).
