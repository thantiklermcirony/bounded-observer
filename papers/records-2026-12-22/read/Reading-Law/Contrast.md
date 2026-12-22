[All studies](../../ORDER.md) · [Original source](../../collection/Reading-Law/Contrast.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Test a spatial return against what the rulers do next

[Guide](README.md) · [Spatial inference](Returns.md) · [Equations](Dynamics.md) · [Numerical experiment](../../collection/Reading-Law/contrast.py) · [Output](../../collection/Reading-Law/contrast.txt)

## 1. A clock dependence that can be removed

The clock observable $D=-w^2\partial_T^2\log\mathcal J$ in [Dynamics](Dynamics.md) assumes a free clock. Consider a control with the same metric coupling and a positive or zero potential $V(T)=V_0+\eta\sin T$, $|\eta|\le V_0$, in dimensionless field units. At launch $T=0$. This changes the original model. Compare clocks with fixed $V_0$ and different $\eta$. They have identical initial stress and readings. The potential adds $V$ to the density, subtracts it from each pressure, adds $V$ to each trace-reversed spatial rate equation, and changes the clock equation to $\dot c=-\theta c-V'(T)$. Its principal wave operator is unchanged.

With the notation of Dynamics, $\Xi=U^2-J/U-b_0^2$, $P=p+q$ and $S=\log(\mathcal J/J)$. At launch $\dot S=-3H$ and $\ddot S=P^2\Xi-\dot\theta$. Applying the chain rule,

```math
 D=-\ddot S+\dot S\,\dot c/w
 =6H^2-w^2-b_0^2/2+V_0-P^2\Xi+3H\eta/w .
```

Thus even perfect knowledge of the initial energy and all spatial returns does not determine this raw second clock derivative without the clock force.

## 2. Use the observer's own changing records

Measure $A=\log(m/l)$ where $l,m$ are the transverse stretches with directions fixed by the labelled fields. No sorting by magnitude is allowed. At the two launches of [Dynamics](Dynamics.md), the position velocity vanishes, the transverse stretches agree, and the three expansion rates equal $H\ne0$. Consequently $\dot A=0$. Subtract the two transverse rate equations. Their common potential contribution cancels, giving
$$
 \ddot A=(q-p)P\Xi+P(p-q)U^2=P(p-q)(J/U+b_0^2).
$$
Because $\dot S=-3H\ne0$, $S$ itself is a local parameter. With $\mu=Up,\nu=Uq$ this gives

```math
 \boxed{\left.\frac{d^2 A}{dS^2}\right|_0
       =\frac{(\mu^2-\nu^2)(J/U+b_0^2)}{9U^2H^2}},
 \qquad H^2=\rho/3+(\mu+\nu)^2/4+(\mu-\nu)^2/12 .
```

This compares a signed acceleration of **two measured rulers against their own density** with a prediction from the four [spatial returns](Returns.md), density and launch calibrations. Any smooth local change of the time coordinate with nonvanishing derivative leaves the relation intact. Measurements must be evaluated on the same physical slices. Changing the foliation or adding anisotropic matter forces need not preserve the identity.

Within this family $P>0$ and $J/U+b_0^2>0$, so the left side vanishes exactly at $p=q$. Swapping the two labels reverses the sign. Near equality the signed signal is linear in directional imbalance, whereas the expansion price is quadratic. In fact for $`Y=d^2A/dS^2|_0`$,
$$
 \Delta H^2=\frac1{12}
 \left(\frac{9U^2H^2 Y}{(\mu+\nu)(J/U+b_0^2)}\right)^2 .
$$
This identifies the directional expense only. The other two costs in [Examples](Examples.md) can remain positive.

## 3. A numerical attempt to break it

[contrast.py](../../collection/Reading-Law/contrast.py) performs spatial parallel transport in coordinates and inverts its traces. Separately it integrates a stretch-based evolution without projecting onto the constraints and fits derivatives to 21 consecutive records at two time windows. These simulations share the presumed field equations. They test consistency and detect implementation errors. They provide no evidence that these fields exist in nature.

For $J=w=g=U=1$, $p=0.75,q=0.25,V_0=0.4$, the prediction is $Y=80/891$ since $H^2=99/80$.

| Force parameter $\eta$ | Raw clock derivative $D$ | Predicted $Y$ | Measured from simulated rulers |
|---:|---:|---:|---:|
| −0.4 | 5.990084 | 0.0897868 | 0.0897868 |
| 0 | 7.325000 | 0.0897868 | 0.0897868 |
| 0.4 | 8.659916 | 0.0897868 | 0.0897868 |

For the free clock at the same rates $Y=0.1006289$. Swapping the rates gives $-0.1006289$. Across nine inputs, the smaller-window estimates agreed with the predicted values to better than $10^{-7}$. Second derivatives can be unstable with noisy data. No measurement-error claim for this time-series test follows from the trace intervals alone.
