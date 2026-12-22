[All studies](../../ORDER.md) · [Original source](../../collection/Initial-Data/Mixed.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can energy flow information rescue a nonlinear gravity law?

[Guide](README.md) · [Original family](../Inside-Experiment/Selection.md) · [Transverse observers](../Inside-Experiment/Sideways.md) · [Exact checks](../../collection/Initial-Data/mixed.py)

**What is kept.** Let a moving observer retain the full curvature restricted to their three spatial directions **and** every curvature component with one time index in that observer's frame. These are the projections entering the Gauss and Codazzi relations on a hypersurface. Supply no material labels, preferred frame or speed. Ask whether these numbers determine the energy density $T(w,w)$ seen by that observer. This is still a physical sufficiency condition. The components with two time indices, independent matter measurements, higher derivatives and history are excluded. In particular the record contains geometric information associated with momentum, without a separate measurement of the matter momentum.

Two distinct tests give useful answers in the plane family.

* **Exact ambiguity.** For $m(x)=x+\alpha x^2$ and every $\alpha>0$ there are two admissible local solutions giving exactly the same retained tensors and different densities. Even a discontinuous rule fails. This happens on a special set missed by division by one of the mixed readings.
* **Near a vacuum.** For a regular root $m(x_0)=0$ a smooth density rule excludes every finite Taylor departure of the mass law from its tangent line there. Arbitrarily small open speed ranges suffice. With a real analytic mass law this selects the Einstein branch on the connected interval. This proof requires no general assumption about trials outside the solution family.

Both tests use only a subset of the physical solutions. A failure on the subset rules out a rule that would work everywhere. Neither test establishes that nature has to furnish the proposed readout.

## 1. The complete restricted record

Follow [the transverse comparison](../Inside-Experiment/Sideways.md). At the event take equal positive counterpropagating beams of total density $Q$ and positive dust $B$, with zero net longitudinal flux in that frame. Put
$$
 h=\frac{1}{2m'},\quad f=3hm-x,\quad
 y=h(B+Q)-f,\quad c=x+f,\quad d=y+f,\quad
 k=1+2\frac{m''}{m'}(y-x),\quad t=c+hQ .
$$
The mass response is regular with $m'>0$. The physical matter inequalities are $d>0$ and $`c<t<c+d`$. The timelike sectional curvatures are $G,A,A$, with $A=x-t$ and $y-G=2d-kt$. The spatial ones are $x,y,y$ on planes $23,12,13$. The curvature bilinear form is diagonal on bivectors and the timelike entries have the opposite sign to the signed sectional curvatures. At any such point the initial constraints are local ordinary equations along the spatial line, as in [§2 of the previous derivation](../Inside-Experiment/Sideways.md#2-generate-records-on-solutions). Thus the pointwise choices below admit local solutions under the regularity assumptions there.

Move transversely along direction 2 at speed $q$ in units of light speed, $`0<q<1`$. Let $s=q^2/(1-q^2)$. The observer's orthonormal basis uses $w=(e_0+qe_2)/\sqrt{1-q^2}$ and $e_{2'}=(e_2+qe_0)/\sqrt{1-q^2}$. The whole spatial matrix stays diagonal with entries
$$
 u=x+st,\qquad v=y+s(2d-kt),\qquad y
$$
on planes $2'3,12',13$. The only possibly nonzero mixed entries up to curvature symmetries are
$$
 M=R(w,3,2',3)=\frac{q}{1-q^2}t,\qquad
 N=R(w,1,2',1)=\frac{q}{1-q^2}(2d-kt).
$$
Indeed a time-containing basis bivector shares an original diagonal component with a spatial one only for these two pairings. In particular $u-x=qM$ and $v-y=qN$. The target is

```math
 \begin{aligned}
 E&=(1+s)(B+Q)\\
  &=3m(x)+m'(x)(u+v+y-3x)+2m''(x)(y-x)(u-x). \tag{1}
 \end{aligned}
```

This follows by substituting the two boosted spatial entries and $B+Q=d/h$. When $N\ne0$ the previous formula $x=u-(v-y)M/N$ recovers the missing curvature in the aligned frame. The following trials stay on $N=0$. They match in their displayed bases, so they also agree after all axis labels are discarded.

## 2. An exact pair, with no regularity required of the decoder

Set $G=y$ by choosing $t=2d/k$. Then $N=0,\ v=y$ and
$$
 M^2=(u-x)(u-x+t).
$$
For $m=x+x^2$ one has $B+Q=2(1+2x)y+x(1-x)$ and $t=(B+Q)/(1+4y-2x)$. Choose
$$
 y=1,\qquad u=6605/432,\qquad M=\sqrt{10854619/46656}.
$$

| $x$ | $B$ | $Q$ | $s$ | $E$ |
|---:|---:|---:|---:|---:|
| $7/8$ | $27/26$ | $3803/832$ | $80951/9693$ | $22661/432$ |
| $15/16$ | $57/100$ | $33527/6400$ | $310000/40149$ | $350149/6912$ |

The entire record $(u,y,y,M,0)$ is common. Every rule incurs worst absolute error at least $12427/13824$ on this pair, half the density contrast. For $m=x+\alpha x^2$ with $\alpha>0$ divide all curvatures, matter densities and the error bound by $\alpha$, keeping the speeds fixed. The dimensionless products $\alpha x$ here are sizable. This example does not claim such a regime is observed or accessible experimentally.

[The independent calculation](../../collection/Initial-Data/mixed.py) transforms the rank-four tensor directly. It compares all 189 components with zero or one time index including permutations and zeros. Products of the two boost factors are compared via their signed squares to keep the arithmetic rational. The excluded component $R(w,2',w,2')=-A$ differs between the two cases. A larger record really can distinguish this pair.

### When a pair exists more generally

Suppose at some point of the regular branch $m>0$ and

```math
                   3m\,m''>(m')^2. \tag{2}
```

Take $y$ slightly greater than that $x$ and keep $y$ fixed. For $t=2d/k$, at $y=x$ one has $d=c>0,\ k=1,\ t=2c$ and

```math
 \left.\partial_x t\right|_{y\ \mathrm{fixed},\,y=x}
       =1+\frac{3m\,m''}{(m')^2}>2 .
```

The strict inequality $`t<c+d`$ for small positive $y-x$ follows from
$$
 k(c+d)-2d=(y-x)\left[2(m''/m')(c+d)-1\right].
$$
The other bound $`c<t`$ holds by continuity. Thus for a sufficiently small open range of $x$ at this same $y$, the matter is positive, $t>0$ and $t'>2$.

Pick $`x_1<x_2`$ there. At $u=x_2$ the first value of $M^2$ exceeds the second. Their difference is affine in $u$ with slope $2(x_2-x_1)+t_1-t_2<0$. They agree at some $u>x_2$ and both $M$ are positive for the chosen boosts $s_i=(u-x_i)/t_i$. Differentiation of (1) at fixed $u,v=y,y$ gives
$$
 \partial_x E=(u-x)\left[-m''(x)+2m'''(x)(y-x)\right]<0
$$
in a sufficiently small neighborhood for a $C^3$ mass law. The two densities therefore differ. This criterion is sufficient. Failure of (2) gives no converse. For the positive quadratic it applies when $\alpha x>(\sqrt{3}-1)/2$ on the positive branch.

## 3. A small-amplitude obstruction at a regular vacuum

This argument avoids large boosts and large field strengths. It adds a condition on the behavior of the rule at a vacuum.

Let $m(x_0)=0$ and $a=m'(x_0)>0$. At zero source and $x=x_0$ the spacetime curvature is constant at the event, with the record $(x_0,x_0,x_0,0,0)$. Assume that an energy readout on the retained tensors has a Taylor expansion through order $p\ge2$ at this vacuum, in the sense of a polynomial in the record offsets plus a remainder $`o(\|\mathrm{offsets}\|^p)`$ on attainable data. Smoothness on an ambient neighborhood suffices. The readout may otherwise be arbitrary. Suppose the first nonlinear term in the mass law occurs at order $p$,
$$
 m(x_0+\xi)=a\xi+b\xi^p+o(\xi^p),\qquad b\ne0 .
$$
Take $m$ sufficiently smooth for the field equations and for this expansion and its differentiated versions through order two.

### A family of exact straight lines in the space of records

Fix an open interval of speeds inside $(0,1)$. We construct physical data with exactly
$$
 u=x_0+\epsilon U,\quad y=v=x_0+\epsilon Y,\quad
 M=\epsilon,\quad N=0,\qquad \epsilon>0 . \tag{3}
$$
Here $U$ is a fixed number specifying a direction in record space, unrelated to the time derivative of the radius in the field equations. Vary $Y$ in an open interval. Set $x=x_0+\epsilon(U-q)$ and solve

```math
 q\,\frac{2d}{\epsilon k}=1-q^2 . \tag{4}
```

At $\epsilon=0$ its left side minus right side extends to $q(U+2Y)-1$, since $c/\epsilon\to3(U-q)/2$, $d/\epsilon\to Y+(U-q)/2$ and $k\to1$. Thus for $W=U+2Y>0$ a root $q(\epsilon)$ tends to $q_0=1/W$ by the simple sign change, or by the implicit function theorem with smooth coefficients. Then $t=2d/k$ gives (3) exactly.

To ensure positive dust and beams put $X=U-q_0$. The limiting inequalities after division by $\epsilon$ are $X>0$ and $`X/4<Y<X`$. Indeed the limiting $t/\epsilon$ is $2Y+X$ while the bounds are $3X/2$ and $2X+Y$. For any desired interior speed $`q_*`$ choose $`X_*=(1/q_*-q_*)/2`$, $`Y_*=X_*/2`$ and $`U=q_*+X_*`$. These give $`q_0=q_*`$ and satisfy the strict bounds. Keeping $U$ fixed, all nearby $Y$ still work. This uses actual local solutions on one side of the root. For a branch ending there the selected side has to be available.

### The incompatible coefficient

On (3), the coefficient of $\epsilon^p$ in any such readout must be a polynomial in $Y$ of degree at most $p$ since the offsets are exactly linear in $\epsilon$ and affine in $Y$. The affine part of (1) is exactly $a\epsilon W$, independently of $q(\epsilon)$. Its first correction from (1) is $b\epsilon^p$ times
$$
 F_p(Y)=3X^p+pX^{p-1}(W-3X)
              +2p(p-1)X^{p-2}(Y-X)(U-X),
 \qquad X=U-\frac1{W}. \tag{5}
$$
All omitted terms are $o(\epsilon^p)$, since $q(\epsilon)\to q_0$ and the curvature differences multiplying derivatives in (1) have the indicated powers of $\epsilon$. Now $W^p F_p$ is polynomial in $W$ after $Y=(W-U)/2$. Its constant coefficient is
$$
                    (-1)^p(p-1)(2p-3)\ne0 .
$$
By contrast $W^p$ times a polynomial in $Y$ has zero constant coefficient. Polynomials agreeing on an open interval coincide in every coefficient. This contradiction uses only the physical interval chosen above. No observation at $W=0$, no superluminal observer and no field extension to arbitrary trial metrics are needed.

Consequently a Taylor readout through order $p$ forces all mass derivatives of orders 2 through $p$ to vanish at the root, assuming the stated regularity. A smooth readout with a real analytic mass law gives $m(x)=a(x-x_0)$ everywhere on the connected analytic branch. This is the [Einstein member](../Inside-Experiment/Selection.md#5-one-additional-condition-that-selects-the-einstein-branch) with $\kappa=1/a$ and $\Lambda=3x_0$. Conversely the affine member gives a linear readout using the sum of spatial sectional curvatures and a constant, for every observer in the stated sector.

For merely smooth $m$, a deviation flat to all orders at this single root is not ruled out by the Taylor argument. A law without an accessible regular vacuum root or a rule with a singular or direction-dependent Taylor behavior there also evades this test. Existence of a finite observer alone does not give analyticity, a vacuum calibration, or the claimed information sufficiency.

## 4. Four finite directions suffice at second order

Take $U=1$ and $Y=1/10,2/10,3/10,4/10$. Then $q_0=5/6,5/7,5/8,5/9$, respectively. All four sets have strict matter margins. For $p=2$ the coefficient (5) is
$$
 F_2(Y)=(1+2Y)^{-2}-1+4Y .
$$
The weighted sum with weights $(-1,3,-3,1)$ kills every polynomial of degree at most two in $Y$. For these four values it gives $-6875/254016$. Hence for any rule with a second-order expansion the largest absolute error across the four trials divided by $\epsilon^2$ has lower limit at least $`|b|\,6875/(8\cdot254016)`$ if the quadratic mass coefficient is $b$. This conditional bound concerns a calibrated family approaching the vacuum. It is separate from the single exact ambiguity of §2.

For the numerical check take $m=x+x^2$ and $x_0=0$. Equation (4) reduces to
$$
 (1+2Y)q-1+\epsilon[q^3+(4Y-3)q+2-4Y]=0.
$$
At finite $\epsilon$ the quotient $(E-\epsilon W)/\epsilon^2$ is exactly $q(\epsilon)^2-1+4Y$. [The calculation](../../collection/Initial-Data/mixed.py) encloses each root by rational bisection, checks source positivity over the enclosure, and bounds the same weighted difference at $\epsilon=10^{-3},10^{-6},10^{-9}$. The [results](../../collection/Initial-Data/mixed.txt) approach the nonzero analytic value. These are normalized model calculations. They do not constitute experimental evidence.
