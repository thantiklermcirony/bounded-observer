# Four clock settings made from the matter already present

**R174 · Supplement to [Gravity](Gravity.md)** · [Lean](Material.lean) · [Calculations](readings.py) · [Output](readings.txt)

The gravity theorem asks for four ways of advancing a slice. Do we have to add four independent clock fields with unmeasured stress? Here is an alternative **inside its analytic model**. Use the same matter already in the constraint. At a chosen point four readings can agree in value and first derivative with respect to the fields, yet impose different gradients of the local rate. This is enough to test the full current.

## 1. A finite family of readings

Use the notation of [Gravity §§1–3](Gravity.md) and set the shift to zero. On the initial data Hamilton's equations give $\dot\phi=Nv$ with $v=f_q$. At one marked preparation require $v\ne0$ and three independent spatial gradients among the scalar fields. No clocks need be at rest in these coordinates.

Choose a linear form $T$ on the field values with $b=T(v)>0$. Choose three linear forms $r_i$ such that the spatial gradients of $`X_i=r_i(\phi-\phi_*)`$ are independent and $r_i(v)\ne0$. Here $`\phi_*`$ is the fixed value of the fields at the mark in the chosen preparation. Such a triple exists. Start with any three independent gradients and perturb each label slightly by $T$ to avoid zero response, retaining independence by continuity.

Fix the following four functions **once** in calibrated local units, allowing a nonzero coefficient $\lambda_i$ to match the units of each correction.

$$
 T_0=T(\phi),\qquad T_i=T_0+\tfrac12\lambda_i X_i^2,\qquad 1\le i\le3 .
$$

Choose the local rule that the selected reading advances by one unit of that reading per coordinate time, starting from its actual value at each point. This prescribes a rate, without requiring simultaneous equality of the initial clock values throughout the patch. For the four separate choices it demands

$$
 N_0 b=1,\qquad N_i(b+X_i R_i)=1,\qquad R_i=\lambda_i r_i(v).
$$

All four rates exist as functions near the marked point. A lapse depending on the initial data can be frozen in computing the first variation there. Equivalently its own variation multiplies the vanishing constraint.

Since $X_i=0$ at the original mark, the readings and rates agree there. The differences of their gradients obey

```math
 d\log |N_i/N_0|=-\frac{R_i}{b}\,dX_i .
```

Every derivative of the unknown response $v$ cancels. These covectors span by construction, irrespective of the values of those derivatives. Independence persists on a neighborhood of the data by continuity. The coefficients and the reference value $`\phi_*`$ stay fixed throughout.

## 2. What the controller must be allowed to do

Suppose the initial data admit first-order preservation under **each of these four unit-rate choices**, on an open set containing the marked preparation with its independently varying allowed derivatives. This is the replacement for the free lapse premise. The comparison now uses only four specific rules depending on material readings. The proof still requires pointwise preservation for each rule. Being able to calculate the four numbers afterward gives only one evolution, which supplies just one equation.

By (2) of the gravity proof the local equations are $`2\,dN_i(J)+N_i\,\mathrm{div}J=0`$. Subtract at the mark to get $dX_i(J)=0$ for all three labels. Hence $J=0$. [Material.four](Material.lean) proves this deduction by taking derivatives along a curve with tangent $J$, including all products in the four unit-rate equations. In its notation $z$ represents the common divergence. At nearby points the log differences remain independent, so [Slice.rates](Slice.lean) applies without requiring $X_i=0$ again.

One open set suffices for an exact analytic implication. In the conformal data construction the derivatives of $u$ fixed by divergence can be eliminated linearly. With $h=I$ and $dh=0$ at the mark, each component of $J$ is analytic in the remaining free variables on that chart. Vanishing on a nonempty open set extends to the connected analytic domain. Indeed the subset where every derivative vanishes is closed by continuity and open by the convergent Taylor expansion. This continues the identity in the free variables, without continuing physical clock operations. It does **not** allow stable extrapolation from finitely many noisy measurements.

## 3. Controls

The [replay](readings.txt) uses 500 rational examples with independent gradient rows and nonzero responses. It differentiates the reciprocal rates including separate nonzero derivatives of $b$ and $R_i$. For the identity gradient matrix, $b=2$, $R=(2,3,4)$, the determinant of the three log differences is $-3$. Setting the last response to zero or repeating the first label in place of the third leaves a current in direction three invisible.

**Limits.** The construction needs sufficiently many fields with free gradients and at least one running material variable. A homogeneous vacuum does not itself supply these readings. This is a local timing prescription with the material stress included in $f$. Switching the prescription may require additional controls with their own stress. We have no proof that a bounded laboratory can execute all four choices on the same admissible data. A concrete obstruction would be a matter model that can be evolved consistently only in one preferred slicing. That is a target for the next calculation.
