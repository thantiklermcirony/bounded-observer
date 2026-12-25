# What a clock can hide about the body carrying it

**R173 · Composite signals** · [Guide](README.md) · [Measured interval](Phases.md) · [Lean](Beats.lean) · [Replay](beats.py) · [Numbers](beats.txt)

A clock reads a difference of phases. This leaves a precise blind spot. A whole collection of clocks built from the same family of matter can agree while their shared mechanical law is wrong.

## 1. A balance that fixes a reference signal

There are two complementary ways into this problem.

* [Closed phase routes](Phases.md) constrain the wave law through first-order comparisons at each frequency and two second-order transverse returns.
* [Bulk balance](Bulk.md) gives a route in a class of interacting scalar fields. Its density is initially unknown. Translating one packet in a compensated pair shows that its integral is conserved. Independent variations force the spatial stiffness to be quadratic up to a divergence. Sufficient coupling in field space forces one wave form. Even the curvature of a two-dimensional hyperbolic field metric can supply this coupling.

Use $K$ for the resulting map from momentum covectors to velocities times energy. It is called $G^{ij}$ in Bulk. At a homogeneous stationary vacuum with a positive field metric, diagonalize the potential Hessian relative to that metric. Each small oscillation has $\omega^2=p(Kp)+\mu_j$. For example, the coupled potential $(x^2+3y^2+x^2y^2)/2$ with unit kinetic metric gives $\mu_1=1,\mu_2=3$ at the origin. The finite-amplitude coupling matters to the bulk argument even though the two linearized modes decouple. Both propagate above $\omega=\sqrt3$, giving different transverse speeds. The test requires actual coupling to both signals.

With this independently established reference, the two-leg equation of [Relay.transfer](Relay.lean) extends the dispersion to other waves that can form compensated routes with the reference. Agreement of two normalized round-trip phases at finite velocity then fixes $r(w)=\sqrt{1-G(w,w)}$, $G=K^{-1}$. A discrepancy between the bulk calibration and clock calibration is an observable failure. Do not identify them just because they use the same notation.

## 2. A moving beat and the missing term

Suppose an isolated composite has stable branches $E_i(p)$ and rest values $m_i$. For a given common transport velocity $w$ suppose $p_i(w)$ is differentiable and $dE_i=w$ there. Each packet accumulates, on the moving trajectory, a phase rate up to sign

$$
 F_i(w)=E_i(p_i(w))-\langle p_i(w),w\rangle.
$$

The brackets denote evaluation of a covector on a velocity. A localized coherent comparison must account for the different momenta, preparation phase, momentum taken by the receiver, recoil and spreading. This is a stationary-phase model. It does not equate raw laboratory energy gaps at equal momentum with these moving beats.

Require, on every available comparison edge $ij$,

$$
 F_j(w)-F_i(w)=r(w)(m_j-m_i).
$$

Then on each connected component

$$
 F_i(w)=m_i r(w)+B(w).
$$

The function $B$ is common there. It can differ between components. At rest $B(0)=0$. Even exact knowledge of all the differences does not fix it. One independent branch with the established dispersion and known positive rest energy fixes $B=0$ throughout its component. Indeed for that branch $p=E G w$ and $E^2-p(Kp)=m^2$ give $F=mr$.

## 3. A second route through paired matter

Suppose a state and its opposite charge can be tested together. Set $x=F_i$, $y=F_{\bar i}$, $a=m_i$, $b=m_{\bar i}$. An independently calibrated neutral pair comparison bounds $|(x+y)-(a+b)r|$ by $s$. An independent comparison of the two shifts bounds $|(x-y)-(a-b)r|$ by $t$. Then both individual discrepancies are at most $(s+t)/2$. The factor is sharp. A pair measurement alone is blind to opposite offsets, and a difference measurement alone misses equal offsets.

One possible test would compare an almost unbound pair against a calibrated neutral phase reference along the same trajectory, then compare the two charge responses independently. This requires removing binding, external fields, detector response, residual relative velocity and reaction phases. A charge superselection restriction can prevent some coherent comparisons. Charge conjugation symmetry is not assumed for free. We give the algebra of the experiment, without claiming that all these measurements are available. More generally, linear reaction tests constrain the vector of component offsets only outside the kernel of their measured stoichiometric matrix.

## 4. How one reference fixes the translational law

On an open velocity range differentiate along an arbitrary increment $u$. Stationarity cancels the momentum derivative, giving

```math
 dF_i[u]=-p_i(u),\quad r\,dr[u]=-G(w,u).
```

If $B=0$, this implies $r p_i=m_iG w$, $r E_i=m_i$ and

$$
 E_i^2-p_i(Kp_i)=m_i^2 .
$$

This works for discrete internal levels. No derivative in a fictitious continuous mass label is required. [Beats.lean](Beats.lean) checks the propagation of an anchor along a finite path, the differentiated phase identity, the time-rate and mass algebra, and the two error bounds. The result concerns the external motion of a stable composite. Many different interactions can produce the same spectrum.

Finite error needs extra care. A uniform error in a phase rate alone gives no bound on its derivative. If the error is bounded by $b$ and its second directional derivative by $M$ on a two-sided interval of radius $h$, a symmetric difference gives a momentum error at the center of at most $b/h+Mh/2$ in that direction. A smoothness budget must be independently earned.

## 5. Exact failure at every clock setting

In one dimension take $r=\sqrt{1-w^2}$ and $F=m r-\kappa w^2/2$. Set

$$
 p=-F'=mw/r+\kappa w,\qquad E=F+pw=m/r+\kappa w^2/2 .
$$

For $`|\kappa|<m`$, $p'(w)>0$ and $dE/dp=w$, so this gives regular mechanical branches. Every internal beat with the same $\kappa$ passes exactly. Yet

$$
 E^2-p^2-m^2=-m\kappa w^2/r+\kappa^2(w^4/4-w^2).
$$

At $m=2$, $w=0.5$ and $\kappa=0.13$, the shell discrepancy is about $-0.0790$. Comparing two levels sees no error. A pair with equal offsets exposes it immediately. A pair with opposite offsets defeats the sum but fails the difference. The [example](beats.txt) records both tests.

## 6. What happens to the force?

A common dispersion of free bodies still leaves interactions open. The [smooth three-body study](Smooth.md) shows how an otherwise restored compound can drift under an uncorrected pair force. Two independent internal cycles, tested for no translation at zero momentum, fix the leading moving-pair correction in a specified family. [Relay.movingPair](Relay.lean) verifies the final two-equation inference. The orbit existence, perturbative expansion and uniqueness for a larger response class are written arguments. The resulting term agrees with the spin-independent one-dimensional specialization of [Forest and colleagues, equation 2](https://arxiv.org/pdf/nucl-th/9410013#page=3). Nothing here fixes the original rest potential, its coupling or the complete many-body dynamics.
