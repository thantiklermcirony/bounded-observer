# Which two readings can one effective region keep?

**An operational route to the square root**  
[Selection by susceptibility](README.md) · [What shear changes](../Shear/README.md) · [Exact examples](pool.py) · [Numbers](pool.txt) · [Lean](Pooling.lean) · [Compiler report](Pooling-log.txt)

Replace several small regions by one homogeneous region for the purpose of predicting two readings. Can the replacement keep both readings exactly for every mixture? The answer depends on **which clock is held fixed**.

This argument starts from a distribution of positive rates and a calibrated phase, without a length metric. It offers a different premise for the same law as the [separated-probe argument](README.md). The two arguments share the rate calibration. They are not independent confirmations.

## 1. The two readings

Use initial material volume as weight. Choose a reference infinitesimal update in which all patches are compared at equal increases of their local proper times. If $h_i=(d\log V_i/dt_i)/3$ is the local expansion rate, then

```math
 \frac{\sum_i dV_i}{3(\sum_i V_i)\,dt}=\sum_i w_i h_i=:A,\qquad
 w_i=V_i/\sum_j V_j,\quad dt_i=dt .
```

This comparison presupposes a synchronization protocol, no flux across the material boundaries in the update, and a convention for comparing the rates. No observer has to learn all the readings instantaneously.

For the second reading take an unwrapped additive phase generator per volume $F(E)$ for a common increment of log expansion. Its derivative for a small homogeneous energy increment is the local elapsed time per unit log expansion,
$$
 F'(E)=1/h(E)>0 .
$$
The weighted generator is $\sum_i w_i F(E_i)$. This is the instantaneous material contribution of the disjoint-patch argument. We assume its normalization and offset can be compared, for instance through a phase relative to a common reference, with small increments to resolve wrapping. An absolute phase of an isolated branch is not an observable.

The two readings are separately defined comparisons. **Replacement premise.** The same single homogeneous state $`E_*`$ must represent both, for any distribution within a density interval,

```math
 F(E_*)=\sum_i w_iF(E_i),\qquad h(E_*)=\sum_i w_i h(E_i).
```

$`E_*`$ is an effective parameter. Equating it to actual mean energy would impose an additional condition that fails in the nontrivial case.

## 2. The conditional uniqueness proof

On a compact interval $[L,R]$ the strictly increasing $F$ maps onto $[F(L),F(R)]$. Given any interior $E$, the mixture of the endpoints with weight
$$
 p=\frac{F(E)-F(L)}{F(R)-F(L)}
$$
on the right has effective phase $F(E)$. Its homogeneous state must be $E$. Hence
$$
 h(E)=h(L)+c[F(E)-F(L)],\qquad
 c=\frac{h(R)-h(L)}{F(R)-F(L)}.
$$
For continuous rates the same result follows if only equal-volume binary combinations are allowed but the replacement can be repeated, retaining the combined weight. Iterating the midpoint produces the relation on all dyadic weights. Differentiate the affine relation,
$$
 \boxed{(h^2)'=2h c F'=2c},\qquad
 h(E)^2=h(L)^2+2c(E-L).
$$
For constant $h$, $F$ is affine. Otherwise $F$ is affine in the positive square root of an affine energy. Conversely these functions satisfy the two requirements for all mixtures. Overlapping intervals with nonempty interior give the same slope. This proves the same functional form as the susceptibility argument with $\kappa=2c$, **without assuming a power law for the susceptibility**. It assumes the one-state replacement instead.

For $\kappa\ne0$, averaging the squared rate identity gives

```math
 E_*=\sum_iw_iE_i-\frac{\mathrm{Var}_w(h)}{\kappa}.
```

The exact variance correction is precisely the energy parameter adjustment needed if one homogeneous reading must preserve both phase and volume rate. Keeping track of true mean energy separately requires accounting for that difference. No actual energy has vanished.

## 3. A different choice gives an exponential law

Now wait until each patch has increased by the same amount in log scale. Average the elapsed times per unit change. The reading is $B=\sum_iw_i/h_i$. Demand the same replacement property for $F$ and $1/h$ instead. The same secant argument makes $1/h=a+cF$. Since $F'=1/h$, we obtain $F''=cF'$ and $h(E)=h(L)e^{-c(E-L)}$.

At $L=0$, the examples $h=\sqrt{1+E}$ and $h=\exp(E/2)$ have the same value and first derivative. Both give $F'(0)=1$ and $F''(0)=-1/2$. Even measuring the infinitesimal susceptibility there cannot tell them apart. The old square-root choice keeps the arithmetic rate. The exponential choice keeps the mean elapsed time. Other readouts can lead to other laws. Which comparison a device actually preserves is a physical premise.

## 4. One number cannot preserve all three readings

If the same homogeneous rate $r$ must also reproduce both $A$ and $B$, we need $AB=1$. In fact

```math
 AB-1=\sum_{i<j} w_iw_j\frac{(h_i-h_j)^2}{h_i h_j}.
```

Every term is nonnegative. Equality requires identical positive-weight rates. This obstruction holds before imposing any phase law. Even the best compromise has an exact cost,

```math
 \min_{r>0}\max\!\left\{\left|\frac rA-1\right|,
 \left|\frac1{rB}-1\right|\right\}
 =1-\frac1{\sqrt{AB}}.
```

The two ratios have fixed product $1/(AB)$. At least one is at most its square root. Set them equal at $r=\sqrt{A/B}$ to attain the bound. With equal volumes and rates one and two, $A=1.5$, $B=0.75$. No homogeneous rate describes both comparisons to within 5%. The exact minimum is about **5.72%**. This is a synthetic example, not a measurement of cosmic expansion.

For a finite phase-sensitive test, take two levels of material density and independently record their local phase slopes and rates. Vary the volume fraction. Compare the rate of a homogeneous sample matched in phase to the two predicted averages $A$ and $1/B$. The ratio $AB$ says when the two predictions can be separated from measurement error. This proposal requires the material samples, a calibration and an operational phase comparison. They have not been supplied by a general boundedness principle. If both comparisons matter, preserving only one average necessarily loses information.

[Arithmetic replay](pool.txt) · [Formal derivative core](Pooling.lean). The statement concerns instantaneous aggregation. It proves no patching theorem for cosmological solutions, and does not establish Einstein's tensor equations or a universal synchronization convention.
