[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R107/Reader/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Three readings without a marker for the turn

[R107](../README.md) · [Apparatus](Device.md) · [Including its energy](Gravity.md) · [Exact bounds](../../../../papers/observation-2026-12-24/Inside-R107/Reader/check.py) · [Results](../../../../papers/observation-2026-12-24/Inside-R107/Reader/results.txt)

**One instrument, one history, three samples.** A passing observer need not know when a proposed cosmic minimum occurred, how strong the initial field was, or which value of a background scalar to use as a clock. The construction asks whether three inferred volumes lie on a straight line when indexed by the reader's own proper time. Its calibrated response is a physical assumption. The tests can distinguish two entire families of metric histories even on some intervals of pure expansion. They cannot distinguish all possible gravitational theories.

## 1. What is measured

Use units $6\pi G_{\rm N}=c=\hbar=1$. In a spatially flat homogeneous geometry let $R>0$ be spatial scale relative to a comoving chart. Proper time $\tau$ is measured by apparatus at rest. Free Maxwell evolution with constant comoving displacement $d>0$ has a proper electric component $d/R^2$ in the aligned local frame. Indeed, in conformal coordinates the four-dimensional Maxwell action is unchanged by the overall conformal factor. Each conversion of a two-form index to an orthonormal frame supplies $1/R$. We read **one** component. Two additional orthogonal fields with equal flux balance the background stress. Isotropy of the localized equipment itself is not assumed.

Let $t$ be elapsed proper time in units of $A$, with the first sample labelled 0. Observe at $t=0,1,2$. For dimensionless signal $m=b/R^2$ with a fixed unknown $b>0$ set
$$
z=m^{-3/2}=b^{-3/2} R^3,\qquad Q=\frac{(z_0+z_2)^2}{4z_1^2}.
$$
A common multiplicative gain has no effect on $Q$. Equal proper intervals matter. A distorted clock, drifting gain or interfering charges can spoil the interpretation.

Take these template families. The subscripts label an expanding Einstein history E and a proposed turning history B in which the turning variable really is physical volume. Put $Y(t)=w+v(t-1)$.
$$
R_E(t)^3=1+ut,\qquad
R_B(t)^3=\sqrt{\frac{1+Y(t)^2}{1+(w-v)^2}} .
$$
Use $1\le u\le4$, $2\le v\le3$, $|w|\le3$ and $-1/16\le t\le3$. The parameter $w$ describes the unknown location of the turn relative to the **middle** sample. For example $w=3,v=2$ puts it before all three samples. We choose a band of curvature time scales to match the reader. We do not assume the observer has to know the exact values. Section 3 derives these forms, and [Gravity](Gravity.md) controls their change when the reader and its fields are included.

## 2. A uniform decision gap

In E, $z$ is affine and $Q=1$. In B put $s=1+w^2$ and $p=Q-1$. The function $\sqrt{1+y^2}$ is strictly convex, so $p>0$. Squaring the endpoint sum gives
$$
2sp+s-v^2=\sqrt{(s-v^2)^2+4v^2},\qquad
sp(sp+s-v^2)=v^2.
$$
If $p\le0.06$, then $sp\le0.6$ and $sp+s-v^2\le6.6$, so the product is at most 3.96, below 4. Thus **$Q>1.06$** everywhere in B. In fact the smallest $p$ occurs at $s=10,v=2$ by monotonicity of the positive root in each argument.

Suppose each reported field value is within relative error $e=0.003$ of the corresponding ideal template. By positivity the multiplicative error on $Q$ lies between $1/F$ and $F$ with $F=((1+e)/(1-e))^3$. Consequently
$$
Q_E^{\rm read}\le F<1.019,\qquad Q_B^{\rm read}>1.06/F>1.041 .
$$
Record B if the measured $Q$ exceeds $1.03$, otherwise E. This rule can act on rational bins without numerical roots. Given positive readings, form $r_i=(m_1/m_i)^3$ for $i=0,2$ and $D=4.12-r_0-r_2$. Return B if $D<0$ or $4r_0r_2>D^2$. All other triples are assigned E. A zero reading is assigned E by convention and included in the error budget.

This is a finite accuracy result. If no bound is put on $|w|$ or $v$ is allowed to vanish, strictly convex volumes can approach a straight line arbitrarily well. Equal readings at one spacing also admit non-affine interpolations. For example $1+ut+\epsilon\sin(2\pi t)$ has the same three values and, on a compact interval of positivity, remains increasing for sufficiently small $\epsilon$.

## 3. Solving backwards from a record

Now allow continuous ideal measurements and a known type of matter. To isolate the inverse problem, neglect the test field load. Use volume $V$ with conjugate momentum $p_V$, homogeneous constraint
$$
\mathcal C=-Vg(p_V)+D/V=0,\quad D>0 .
$$
The last term is an unloaded homogeneous massless scalar in the chosen units. Proper Hamilton equations are $\dot p_V=2g$ and $\dot V=-Vg'$. If $g=p_V^2$ with $p_V<0$, the solution has $\dot V=2\sqrt D$. If $g=\sin^2(\lambda p_V)/\lambda^2$, $-\pi<\lambda p_V<0$, set $Y=-\cot(\lambda p_V)$. Then $\dot Y=2/\lambda$ and $V=\lambda\sqrt D\sqrt{1+Y^2}$. This gives the templates with $v=2A/\lambda$. The model B is a specified homogeneous alternative. A canonical rewriting with a compensating change of the matter laws leaves the original E reading unchanged.

For a complete trace $Z=m^{-3}$ there is a positive constant $k$ such that $V^2=k Z$. Set $`d_*=D/k`$. Without differentiating the data one obtains the parametric inversion

```math
p_V(\tau)=p_*+2d_*\int_{\tau_*}^\tau \frac{ds}{Z(s)},\qquad
g(p_V(\tau))=\frac{d_*}{Z(\tau)} .
```

Thus a proper clock and a field history determine this gravity function on the probed interval **up to a momentum origin and one normalization**, given the scalar law. Fractional errors $|\widehat Z/Z-1|\le r<1$ give relative error at most $r/(1-r)$ in the reconstructed $g$ at corresponding times and in positive momentum increments with the same normalization. This is stability of the parametrized curve. A bound at fixed momentum would additionally need regularity of the graph.

Two exact special cases are useful.

* If the three-point affine test on $\sqrt Z$ vanishes at every centre and all sufficiently small spacings, continuity and the midpoint identity give a locally affine positive $\sqrt Z$. On a connected interval the slope is common. For nonzero slope the above integral forces a shifted square for $g$. Zero slope gives a constant $g$ on the probed interval.
* If every sufficiently small third finite difference of a smooth $Z$ vanishes, $Z'''=0$. Write $`Z=a(\tau-\tau_*)^2+b_*`$ with $`a,b_*>0`$. Integration gives $`p_V=p_0+2d_*\arctan((\tau-\tau_*)\sqrt{a/b_*})/\sqrt{ab_*}`$ and $`g=(d_*/b_*)\cos^2((p_V-p_0)\sqrt{ab_*}/(2d_*))`$. This reconstructs the trigonometric form. Both the shape and the sign of the minimum matter.

A small value of $Q-1$ can be tested without a cosmic reference epoch. Deriving $g$ from it still requires a matter law. [The counterexample](Matter.md) makes the ambiguity explicit.
