# A clock can miss curvature completely

**Daniel John Murray · The Bounded Observer · R232 · Exact counterexample and conditional repair**

[Overview](README.md) · [Four readings](Four.md) · [Numerical witness](blind.txt) · [Paired averages](paired.txt)

## 1 · Identical expansion with a different law

Keep the exact clock calibration, the gravitational normalization and the same recorder source as in [Four](Four.md). Demand **the entire function** $y(x)=Y(x)$ on the full crossing. Every clock in [Readout](Readout.md) then has exactly the same state in the two models, for every choice of window and gap setting.

Let the competitor have $K=1/256$, $u=x^{2/3}/256$ and any $0<|\beta|\le10^{-11}$. A small coupling is intentional. This is a counterexample to extending the conclusion to all coefficients. Work in energy units $`m n_*`$. The precise extra density needed in the time equation is

```math
 \begin{aligned}
 C(x)&=\tfrac{27}2 x^2(1-4Y/576),\\
 \rho_h&=u+\beta B,\qquad B=C+12uY-6u^2,\\
 p_h&=x\rho_h'-\rho_h=-u/3+\beta(xB'-B).
 \end{aligned}
```

The pressure gives conservation. With $H>0$, isotropy, source conservation and the metric divergence identity imply the remaining spatial equation from the time equation. In detail, if the residual energy vanishes then its conservation law is $3H$ times the residual pressure equal to zero. Thus the construction gives a full homogeneous solution.

**Energy check.** Write $D=576$. Then $xC'-C=(27/2)x^2(1-8x/D-12x^2/D^2)$. Throughout the crossing $x<2063$, $x/D<4$, $x/u<256\cdot13$, $Y<10^4$, $u<1$. Consequently

```math
 \frac{|B|+|xB'-B|}{u}
 \le \frac{27}{2}\,2063(2+12\cdot4+16\cdot4^2)\,256\cdot13
 +32\cdot10^4+8 <31\cdot10^9 .
```

The two corrections together cost at most $0.31u$. In particular $\rho_h>|p_h|$. For a standard homogeneous scalar realization, restore units, set $\dot\phi=\sqrt{\rho_h+p_h}$ and $V(\phi(\tau))=(\rho_h-p_h)/2$. Strict monotonicity defines a smooth positive potential on the traversed interval. Differentiating the scalar energy and using conservation gives $\ddot\phi+3H\dot\phi+V'(\phi)=0$. The potential is chosen for each competitor. We have made no claim about matching perturbations or a universal microphysical potential.

The [calculation](blind.py) verifies the coefficient bound exactly and separately substitutes the constructed sources into the unsimplified time equation at 258 rational sample cases. No averaging or observational error creates the degeneracy.

## 2 · What a light ray adds

Assume photons follow null geodesics, with a separately calibrated transverse ruler. Compare emission at $x=1000$ and reception at $x=1$. The common dimensionless radial comoving distance is

```math
 \chi=\int_1^{1000}\frac{dx}{3x^{2/3}\sqrt{Y(x)}}
 =\int_1^{\sqrt{10}}\frac{2\,dt}{t^2\sqrt{1+t^6/576}} .
```

The transverse comoving distance is $\chi$ in the flat case and $16\sin(\chi/16)$ in the curved case, in units of $`H_*^{-1}`$. This follows from the radial constant-curvature metric with angular radius $S$ solving $S''+K S=0$, $S(0)=0$, $S'(0)=1$. The common emission scale factor gives the same ratio for angular diameter distances. Using distance and expansion together has an established precedent in [Clarkson, Bassett and Lu](https://arxiv.org/abs/0712.3457).

Bounding the last square root by its endpoint values gives $0.82<\chi<2$. For $q=\chi/16$, the alternating series bound $1-\sin q/q\ge q^2/6-q^4/120$ gives a fractional deficit **greater than 1/2400**. [Quadrature](blind.txt) gives about **0.00108884**, or **0.109%**. This number belongs to this model pair. It distinguishes their geometries. A pair of curved models with the same $K,y$ and different hidden fields can still agree in optics.

The point of the counterexample is practical. Using the flat relation between radial and transverse distance would erase precisely the distinction the observer needs to measure. Treating spatial flatness as a testable hypothesis preserves it. This does not make Euclidean coordinates erroneous.

## 3 · A test down to arbitrarily small coefficients with stronger readings

Now suppose $K=0$ is independently established, the recorder calibration is exact and the trial source is at least $Y$. The inequality in [Four](Four.md) becomes

$$
 72\beta x^2 z''\le (y-Y)y^{-5/4}=Y^{-1/4}\sqrt{t}(1-t^2),
 \qquad t=\sqrt{Y/y}.
$$

For every $t>0$, $\sqrt{t}(1-t^2)\le 2(1-t)$. With $s=\sqrt t$ the gap factors as $(s-1)^2(s+1)(s^2+s+2)$. Let $W$ be nonnegative and twice continuously differentiable, supported in a density window with $W=W'=0$ at its ends and normalized by $`\int W x^{-2}Y^{-1/4}\,dx=1`$. Measure

```math
 M=\int W x^{-2}Y^{-1/4} t\,dx,\qquad
 A=\int W'' z\,dx .
```

Multiplying by $W/x^2$ and integrating twice by parts gives

$$
 72\beta A\le 2(1-M).
$$

The first reading uses a normalized timing weight. The second is a signed average of $`(H/H_*)^{3/2}`$ against a known function of density. It requires **separate access to expansion**. No derivative of recorded expansion is required. The 75 tags alone do not supply this quantity.

Take windows $[1,2]$ and $[500,1000]$, with $W$ proportional to $v^3(1-v)^3$ inside each, where $v$ runs linearly from zero to one. In the reference $M=1$ for each. By the sign of $(Y^{3/4})''$ the first $A$ is negative and the second positive. The magnitude of each exceeds $0.09$ by bounding $(3/16)x^2|4Y/576-1|/Y$ from below on its window. This expression is the absolute reference integrand after dividing by the timing weight. [Direct and integrated computations](paired.py) agree.

An exact match to these four numbers forces **$\beta=0$** without a prior upper or lower cutoff. More generally, if calibrated error bounds imply $M_i\ge 1-\epsilon$, $A_{\rm low}\le-m$, $A_{\rm high}\ge m>0$ for every admissible fit, then

$$
 |\beta|\le \epsilon/(36m).
$$

If curvature or the source floor is uncertain, one must include the extra terms of (1) before integrating. The counterexample shows why treating those terms as zero without measuring or bounding them is unsafe. The next problem is to build and price an independent expansion and distance measurement with the same material model.

## 4 · Carry curvature uncertainty into the bound

A uniform source and curvature allowance can be propagated without a minimum expansion rate. Denote the dimensionless total source by $S$. In each window take known constants $P\ge1$, $`0<Q\le1`$ such that

$$
 1+12\beta u\le P,\qquad S-u+6\beta u^2\ge QY.
$$

For example, if $|\beta|\le B$, $|u|\le U$ and $S\ge (1-\eta)Y$, one may use $P=1+12BU$ and $Q=1-\eta-(U+6BU^2)/\min Y$ whenever positive. Keep $U$ local to the window. Then the right side before weighting is bounded by $(Py-QY)y^{-5/4}$. Apply the same elementary inequality to $`\sqrt{Q/P}\,t`$ to obtain

```math
 72\beta A\le 2 P^{5/4}Q^{-1/4}(1-\sqrt{Q/P}\,M).
```

Thus the previous bound remains valid with $\epsilon$ replaced by the larger of the two values of $P^{5/4}Q^{-1/4}[1-\sqrt{Q/P}(1-\epsilon)]$. Reducing clock error alone cannot drive this certificate to zero at fixed nonzero allowances. This is a bound on what the test certifies. Section 1 separately exhibits an actual failure of identification.
