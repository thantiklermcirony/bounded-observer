# Can one field realize all those variations?

**R170 · An equivalence for spatially compatible disturbances** · [Guide](README.md) · [Classification](Fields.md) · [Exact example](compatible.py) · [Output](compatible.txt)

A test can conserve every mean and still be physically inadmissible. The gradient of one scalar cannot point arbitrarily in each cell. The following calculation both removes a spurious instability and gives a way to compare states without spending energy on an external momentum sink.

## 1. An idealized comparison with no residual momentum

Freeze coefficients and undifferentiated fields. Work with a periodic cell in three spatial dimensions, real scalar fields with affine background plus periodic fluctuations, and source-free Abelian gauge increments. Permit all constant backgrounds as prescribed mean fluxes. Coordinates of the test cell may be chosen along any direction under consideration. Our variables are

$$
 q_A=\bar q_A+\delta q_A,\qquad k^A=\bar k^A+\nabla f^A,\qquad V^a=\bar V^a+v^a,\quad \nabla\cdot v^a=0,
$$

where $V^a$ ranges over each electric and magnetic vector. All fluctuations have zero mean. Smooth fields suffice. The scalar momenta can vary freely. These are frozen-coefficient initial data. A literal scalar with nonconstant potential or an interacting charged field can require additional work or constraints.

Make two copies, each with its own fixed means. For a direction $n$, take a single sinusoidal wave with active amplitude $h u$ in the first cell. This is admissible since the scalar gradient amplitudes are parallel to $n$ and gauge amplitudes transverse. Its change in mean momentum is along $n$. Linear terms integrate to zero, and the quadratic change is $h^2 Q_n(u)n/4$ from the mean square of the cosine. Rotate a duplicate of the **whole** preparation and disturbance by a proper half turn sending $n$ to $-n$. The other change cancels the first exactly. If total initial momentum zero is desired, choose the rotation axis perpendicular to both $n$ and the initial momentum. Such an axis always exists.

**Comparison premise.** At every background, the combined uniform preparations cannot lower their total mean energy by these small paired waves, with the two mean lists fixed and total momentum conserved. Preparation, coupling and boundary work capable of altering the quadratic term are excluded. It is a condition on accessible rearrangements of excited states. Uniformity of each mean does not say the two bodies have the same flow.

Rotational invariance makes the energy changes equal. For one cell the change is $h^2 u^TP_nu/4+o(h^2)$. Hence each active Hessian is positive semidefinite. The [core argument](Flow.md) starts at its inequality (2) with price zero, yielding the exact slice law. In fact convexity along active lines then gives (1) of that paper with no cost for every finite split. The two-copy construction removes the separate buffer from the mathematics. It retains a strong physical demand on the joint state.

## 2. The converse works at every amplitude and with many wave directions

Under the regularity, full load domain, rotation and flux assumptions in [Fields](Fields.md), the conclusion there says in normalized variables that $H=H_0+|Y|^2/2$ with $Y=(q',k,V')$. Let angle brackets denote the cell mean and let $z=(q,k,V)$. Then

$$
 \langle Y(z)\rangle=Y(\bar z),\qquad
 \boxed{\langle H(z)\rangle-H(\bar z)=\tfrac12\langle |Y(z)-Y(\bar z)|^2\rangle.}
$$

To prove the first identity, expand the shifts in [Fields](Fields.md).

* A dot product of a gradient with a divergence-free vector averages to the dot product of their means by periodic integration by parts.
* A cross product of two scalar gradients is divergence-free. Its mean is the cross product of their means since the product of the two fluctuations is the curl of $f\nabla g$.
* A scalar triple product is a gradient dotted with such a cross product. Apply the first two facts. This covers the half correction as well as the four-form.

These cancellations also hold after the constant vacuum normalization. All primed means are now fixed. Expanding the squares proves the formula. Equality forces a constant field of the primed variables and thus constant original loads by invertibility. This controls arbitrary compatible mixtures, even if an individual disturbance transfers momentum to another body.

Within this restricted model three conditions are therefore equivalent under the other stated hypotheses.

1. Every oppositely oriented pair passes the infinitesimal standing spatial comparison above.
2. The matter energy belongs to the family in [Fields](Fields.md).
3. At fixed means, every compatible periodic disturbance has nonnegative energy excess in each cell, at every amplitude.

The nontrivial direction from 1 to 2 uses the global flux argument. The converse from 2 to 3 uses spatial compatibility. Condition 3 implies 1 by addition. This is a form of constrained quasiconvexity. It places no restriction on the value of a potential at other undifferentiated fields.

## 3. Exact replay and a failed inference

[compatible.py](compatible.py) performs rational convolution of finite Fourier series for four scalars and one gauge pair with two different mixed couplings and a four-form. It tests all 22 means, including nonzero half corrections. Momentum changes by $(3/2,0,0)$. The mean energy excess and half the sum of variances both give $9215/288$.

A longitudinal magnetic wave breaks a primed mean by $-1/2$. In another control, gradients assigned transverse to their own Fourier direction conserve total momentum yet give an apparent energy drop of $7/16$ when the variance expression would give a rise of $9/16$. The data cannot arise from the presumed scalar fields. This illustrates the distinction from joint convexity in [Mixed](Mixed.md).

No proof here makes apparatus work negligible, forces an excited pair to be stable, or constructs exact solutions of the gravitational constraints for finite periodic cells. A pair of counterflows can carry available energy at zero total momentum. Testing whether the comparison follows for any physically distinguished preparation class remains essential.
