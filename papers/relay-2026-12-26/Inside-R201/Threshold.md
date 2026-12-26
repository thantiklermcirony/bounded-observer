# When can one neutral threshold determine two charged laws?

**Daniel John Murray · The Bounded Observer · R201 · 26 December 2026**

[Guide](README.md) · [Calculation](threshold.py) · [Output](threshold.txt)

A particle and its partner may each lack a sharp spectral line. Can observing their joint onset still tell us which law each one follows? A potential obstacle is cancellation. A directional distortion on one side could hide the other.

**Result.** For the entire R200 preferred-direction family, one accessible open patch of an ordinary massive pair threshold forces both directional exponents to vanish. The directions, exponents, positive scales and offsets can all differ. The same argument works for any finite list of constituents. A positive angular average detects even opposite exponents. Outside this family exact cancellation is possible.

There are two separate steps. A field theory result identifies some spectral boundaries as ordinary mass shells. The calculation here separates the constituents of such a boundary. The second step is also usable with an independently determined boundary. Neither step needs a one-particle pole.

## 1 · Which boundary counts?

Use the signal cone in three spatial dimensions, normalized to speed one. Set $[X,Y]=X^0Y^0-\mathbf X\cdot\mathbf Y$. A sufficient setting is a translation-invariant vacuum with a local neutral Hermitian field, tempered two-point functions, vanishing commutator at spacelike separation and joint energy-momentum spectrum in the closed future cone. Vacuum energy and momentum are zero. The last condition means every excitation satisfies $E-v\cdot p\ge0$ for every $|v|<1$, by duality. It concerns the whole spectrum. Stability in the lab alone is weaker.

In this setting [Bros and Epstein, section 2, Property C and its interpretation](https://arxiv.org/pdf/hep-th/0204118#page=13) propagate open gaps in the commutator spectrum over equal invariant mass. At positive timelike momentum the negative-frequency contribution is absent. Consequently a smooth timelike boundary of an open gap in that field's spectral support lies on a mass hyperboloid. This result does not require boost covariance of the field. Both the causal cone and the matching spectral condition are substantial inputs. A bound on group velocities alone gives no such theorem.

Suppose this boundary coincides, on a nonempty open patch, with the onset

$$
 B(k)=\inf_{\sum p_i=k}\sum_i E_i(p_i)
$$

of separated constituents. For instance, the field must have weight arbitrarily close to the onset, with an open gap immediately below. The boundary can sit above lower isolated states if the gap survives. A zero amplitude exactly at threshold is harmless. This hypothesis requires more than access to separated packets, which gives only an upper bound on a sector minimum. Interactions, binding or selection rules might move the actual edge. Photons with total energy at least the magnitude of their total momentum cannot reduce this particular infimum, by the supporting inequality in section 2.

**The main physical obstacle.** A continuum of two unrestricted massless packets spans every future timelike four-momentum. For energy $E>|k|$, take opposite transverse momenta of length $\sqrt{E^2-|k|^2}/2$ added to $k/2$. If a neutral probe couples throughout that continuum, the massive pair onset can be buried inside the support. A change in rate or even a cusp there gives no open gap for this argument. Ideally an exact additional conserved label would exclude lighter channels from the local probe. Filtering final events by hand need not preserve locality. Applying the field theorem directly to a charged creator also needs care in the presence of Gauss's law, as discussed by [Morchio and Strocchi, section 4](https://arxiv.org/pdf/hep-th/0301111#page=14). No such exposed massive boundary has been established in the R199 single-charge model.

[A second route](Buried.md) uses an onset visible in the total spectral density even when the open gap is absent. It requires more information about the form of that density and the regularity of the other contributions. Either route can supply the ordinary boundary used below.

## 2 · What a threshold measures

For each species assume smooth strictly convex energy with positive Hessian and velocity $\nabla E_i$ covering the open unit ball. Use $U=\gamma(1,v)$, where $\gamma=(1-|v|^2)^{-1/2}$. Let $P_i(U)=(E_i(p_i),p_i)$ be the unique point of velocity $v$. At this point $E_i(p)-v\cdot p$ is minimized. Adding the supporting inequalities shows that $k=\sum p_i$ has threshold four-vector $\sum_i P_i(U)$. An extra packet of momentum $u$ and cost at least $|u|$ adds at least $|u|-v\cdot u\ge0$ to this comparison. The minimum may be approached in a continuum of energies above each floor.

Conversely each $E_i$ is coercive, since supporting planes with velocities along the six signed coordinate axes at half speed give a growing linear lower bound. Hence minimizing at fixed total momentum has a solution, and stationarity requires the same velocity for all. The derivative of $k$ with respect to $v$ is a sum of inverse Hessians and is positive definite. Thus an open momentum patch gives an open normal patch with $v=\nabla B(k)$. On a massive boundary $B(k)=\sqrt{M^2+|k|^2}$, the sum is $MU$. In particular

$$
 H(U)=[U,\sum_i P_i(U)]=M .
$$

This scalar has an operational interpretation. For each velocity take the minimum of total energy minus velocity times total momentum, then multiply by $\gamma$. This uses the actual threshold. It does not require resolving which constituent carries which momentum.

## 3 · The cancellation test

Take the conditional R200 classification from transitive isometries of velocity records preserving elastic incidence. Here use its explicit family as a hypothesis for each species. Let $A_i$ be arbitrary constant four-vectors, $N_i=(1,n_i)$ with $|n_i|=1$, $q_i=[N_i,U]$, $c_i>0$ and $`-1<b_i\le1`$. Suppressing the species index, the formulas are

```math
 P(U)=A+c\begin{cases}
 q^b(U+\frac{b}{1-b}N/q),&b<1,\\
 qU-\log(q)N,&b=1.
 \end{cases}
```

Consequently $[U,P(U)]=[U,A]+c h_b(q)$ where $h_b(q)=q^b/(1-b)$ below the endpoint and $h_1(q)=q(1-\log q)$.

Fix a rapidity $r>0$. Write $C=\cosh r$, $S=\sinh r$. Let $T$ average a function over all unit tangent directions at distance $r$ on the unit hyperboloid, re-centering the sphere at each application. This is an average on record velocity space, without assuming a physical rotation symmetry of the energies. It fixes constants and multiplies $[U,A]$ by $C$. For any null ray the ratio of the new $q$ to the old one is $C-Sz$, with $z$ uniform on $[-1,1]$ in three spatial dimensions. This follows by resolving the null vector into its component $qU$ and a tangent vector of length $q$. Hence

$$
 T q^b=\phi(b) q^b,\qquad
 \phi(b)=\frac12\int_{-1}^1(C-Sz)^b dz
         =\frac{\sinh((1+b)r)}{(1+b)S}.
$$

Use the combination $K=(CI-T)(T-I)^2$. It removes all constant and offset contributions. Direct substitution gives

$$
 K H(U)=\sum_i c_i q_i^{b_i} L_r(b_i),\qquad
 L_r(b)=\frac{C-\phi(b)}{1-b}\big(\phi(b)-1\big)^2.
$$

At $b=1$ take the continuous limit $\phi'(1)(C-1)^2$. Indeed $`q(1-\log q)=q-\partial_b q^b|_{b=1}`$ and the derivative passes under these bounded angular integrals. The function $\phi$ increases strictly for $b>-1$, with $\phi(0)=1$ and $\phi(1)=C$. **Every term is positive except at zero exponent.** Choose a center and $r$ so the ball of radius $3r$ is inside the open patch. There $H$ is constant, forcing every $b_i=0$. The original vector sum then gives $\sum A_i=0$ and $\sum c_i=M$ by varying $U$. This leaves the individual scales undetermined.

If every individual branch also obeys the future cone condition globally, each $A_i$ must itself lie in that cone. Pair $P_i=A_i+c_iU$ with any future null vector and send $U$ to infinite rapidity along that ray. The contribution from $c_iU$ tends to zero. Thus every $A_i$ has nonnegative pairing with every such ray. Since the offsets sum to zero all vanish. Cone positivity for the neutral pair alone cannot do this.

**Finite accuracy.** Power series give $\phi(b)=\frac rS\sum_{j\ge0}((1+b)r)^{2j}/(2j+1)!$. Each difference has terms of the same sign. Retaining $j=1$ gives

$$
 L_r(b)\ge \left(\frac{r^3}{6S}\right)^3(3+b)(2+b)^2 b^2
 \ge 2\left(\frac{r^3}{6S}\right)^3 b^2 .
$$

If $H$ differs uniformly by at most $\epsilon$ from a constant plus any offset form over this ball, the absolute coefficient sum of $K$ yields

$$
 2\left(\frac{r^3}{6S}\right)^3\sum_i c_i q_i^{b_i} b_i^2
 \le 4(C+1)\epsilon .
$$

This bound weakens rapidly for small patches or constituents of small weight. Finite samples require separate interpolation or quadrature error bounds. [Numerical replay](threshold.txt) checks the identity for mixed directions, offsets, unequal scales and the logarithmic endpoint.

## 4 · Removing the classification allows perfect concealment

For a purely kinematic example let $f_\pm(v)=\sqrt{1-|v|^2}\pm (1-|v|^2)v_1^3/40$ and define

```math
 E_\pm(p)=\max_{|v|\le1}\{v\cdot p+f_\pm(v)\}.
```

Both costs satisfy $E_\pm(p)\ge |p|$ by testing the boundary. The square root has Hessian bounded above by $-I$ inside. The perturbing polynomial before division by 40 has Hessian norm at most $6+12+2=20$ by the product rule. The maximum is interior because moving inward gains a square root against linear losses. Thus strict concavity gives a unique smooth maximizing velocity, positive energy Hessian and the whole velocity ball, with $p_\pm(v)=-\nabla f_\pm(v)$. The two momenta sum to $2\gamma v$, and the two energies to $2\gamma$. The joint boundary is perfectly ordinary although each support contains a nonaffine correction to the square root and cannot be a translated ordinary shell. The same cancellation persists with equal counts of both signs.

This example supplies no local field dynamics. It shows why measuring a neutral threshold by itself cannot determine two unrestricted laws. Within the R200 class the cancellation test removes this ambiguity, conditional on identifying the right threshold. [Average.lean](Average.lean) checks the algebra of the angular recurrences, the lower and upper bounds and the conclusion of exact vanishing. The integral, series comparisons, spectral theorem and physical identifications are external inputs.
