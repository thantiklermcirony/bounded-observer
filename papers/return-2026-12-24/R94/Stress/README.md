# A local gravitational measurement that could distinguish A and B

[Map](../README.md) · [Six photons](../Witness/README.md) · [Lean](Stress.lean) · [Log](Lean-log.txt) · [Calculations](check.py) · [Output](results.txt)

**The two isotropic sources have the same mean stress. The variance of their directional stress differs by 0.0653% in the specified cell experiment.** Under the classical Einstein equation that difference has a local curvature counterpart. Nothing here asserts that a telescope can resolve it.

## Keep the direction until after squaring

Take one event from [the three-row table](../Witness/README.md), in the parent rest frame with $M=1$, $m=1/4$. Use classical random draws of on-shell products. In a locally inertial cell shortly after emission, include both photons and the daughter. Neglect curvature variation, expansion during measurement, self-interaction and boundary losses. Use a common orthonormal frame over the cell to leading order. Treat the products as localized kinetic packets. The volume integral of the spatial stress for one event and its traceless part are

```math
T=\sum_{i=1}^3\frac{\boldsymbol p_i\boldsymbol p_i^\top}{E_i},
\qquad V=T-\frac{\mathrm{tr}\,T}{3}\,\mathbf1 .
```

For photon energies $x,y$, put $z=1-x-y$, $t=x+y-15/32$. The squared cross product of the two photon momenta is

$$
A=(xy)^2-(xy-t)^2=t(2xy-t).
$$

This is also the squared cross product of each other pair, since the three vectors sum to zero. Squaring $T$ by contraction gives

```math
(\mathrm{tr}\,T)^2-\mathrm{tr}(T^2)
=2A\left(\frac1{xy}+\frac1{yz}+\frac1{zx}\right).
```

The trace is $1-m^2/z$. Hence

```math
\boxed{\|V\|_F^2=\tfrac23(1-m^2/z)^2-\frac{2A}{xyz}.}
```

The second term depends on the energy split at fixed sum. For the equal-probability rows of each law this gives

| Law | Mean squared directional stress per event in $M^2$ units |
|---|---:|
| A | $188094847/1264564224 \simeq 0.148742819$ |
| B | $21080379739/141631193088 \simeq 0.148839950$ |

The exact difference is $416875/4291854336$. Lean checks the area identity, contraction after specifying the three equal squared cross products, and the two rational averages. The replay independently builds the three momenta and tensors.

## What could gravitate

Orient each event independently and isotropically. Then $\mathbb E V=0$ since the only isotropic second-rank tensor is a multiple of the identity and the trace is zero. For $N$ such events in a cell of proper volume $\mathcal V$, cross terms vanish in expectation. The average squared norm of the traceless stress density is

```math
\frac{N}{\mathcal V^2}\mathbb E\|V\|_F^2.
```

If the count fluctuates independently of the draws, replace $N$ by its mean. At fixed number density this signal decreases inversely with the volume. The numerical rotation check uses the 24 proper cube rotations, sufficient to cancel the mean, and all two-event combinations. It is a check on the trace variance. Full statistical isotropy is stronger.

Assume the Einstein equation with $c=1$ for **each classical realization**. In a common local frame the trace-free spatial part of the Ricci tensor is $8\pi G_N$ times the trace-free spatial stress. The scalar curvature and cosmological terms drop out of this projection. Subtract any independently known sources. Integrate the local spatial projection over the cell, divide by volume, and only then square. To the same local accuracy the expectation above is multiplied by $(8\pi G_N)^2$. Using smooth packets and integrating first avoids squaring a point-source delta distribution. This order of operations also explains why fitting only a spatially homogeneous stress loses the difference.

The variance changes by about **0.0653% of A's tiny component**, or 0.0326% in root mean square. These percentages do not apply to the total curvature of our universe. Neither vacuum tidal fields nor a gravitational-wave strain measurement are equivalent to this local Ricci observable.

## Where the inference stops

An equation sourced only by an ensemble expectation would give zero traceless mean for both sources. Fluctuations of a classical random ensemble and quantum stress fluctuations require distinct models. The calculation assumes random resolved emissions, a known population and frames, independent orientations, short times and complete containment. A spatial or temporal measurement with different weighting can alter the prediction. It is a counterexample to the assertion that agreement of homogeneous backgrounds entails gravitational indistinguishability. It gives no estimate of an achievable sensitivity or evidence that these emitters exist.
