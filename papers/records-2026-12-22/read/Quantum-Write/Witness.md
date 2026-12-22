[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Write/Witness.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can the observer do the comparison inside the experiment?

[Guide](README.md) · [Alternatives and timing](Selection.md) · [Rational checks](../../collection/Quantum-Write/marks.py) · [Coupled numerical tests](../../collection/Quantum-Write/witness.py) · [Propagation](Write.md)

**One clock crossing can replace the two outside time readings.** Equip each of the rival four-field models with the same detector. No fifth field is needed. The observer gets three distinct readings in the existing storage field $q$. This is a new, instrumented trial. It adds a calibrated interaction to the action and starts the clock in motion. We do not assume the earlier fixed-action error budget applies to this modification.

## 1. A clock and a storage field

Use the [Selection](Selection.md) plateau, initial data of §4 and the profiles of §6, including the unaltered coefficient. Make one change to the data, $\chi_s=0.1$ instead of zero. Let $f$ rise smoothly from 0 to 1 between $\chi=3.527$ and $3.5275$, with flat ends. Take $B(W)$ to be the sum of two smooth steps, each rising from zero to one in its stated interval. The first rises on $[0.28,0.285]$ and the second on $[0.76,0.80]$.

In the original metric replace the square $`(dq+l\,dX)^2`$ by

```math
 (dq+l\,dX-B(W) f'(\chi)d\chi)^2. \tag{1}
```

The modification has support strictly in the flat part of the original target where $l=h=0$, inside the plateau $j=1$ of the alternative coefficient. The metric stays positive since this is a triangular coframe change with determinant one. Its connection term cannot everywhere be removed by shifting $q$ by a function of $W,\chi$ because $B'f'$ need not vanish. The same rule is used with every law.

On the plateau the homogeneous geodesic Lagrangian per unit length is
$$
 2\mathcal L=K\chi_s^2+(1+F(W)/K)X_s^2+W_s^2+
     (q_s-B(W) f'(\chi)\chi_s)^2 .
$$
The momentum $p=q_s-B f'\chi_s$ is conserved and is zero initially. All variations of the last square in the other equations are proportional to $p$ or its derivative. They vanish on this solution. More explicitly the additional force in the $W$ equation is $-p B'f'\chi_s$ and the clock equation becomes $K\chi_{ss}=p B'f' W_s$. Thus the vanishing of the reaction here is a consequence of a prepared momentum, valid on this trajectory. No one-way force has been imposed. Nonzero momentum is a real perturbation.

It follows that $\chi=3.5+0.1s$, with no departure from the plateau through $s=2$. The same $W$ solution as in Selection applies, whatever the profile. The gravitational constraints give the identical rate $\sigma_s=0.01/4+1/(4K)$ in each model. The clock now contributes $0.01K$ to the squared field speed. The extra motion of $q$ contributes through the full square in (1), zero on the ideal solution. The cost of building and initializing the device is unspecified.

## 2. Why a single gate suffices

The gate acts only for $`0.270<s<0.275`$. For all the alternatives with $400\le g\le500$, the common final time satisfies $`0.384<T<0.417`$. Here is a rational enclosure, independent of the numerical geodesic integration. On $[0,1.57]$ take 256 equal intervals. For the first harmonic the true time density is decreasing. In its right sum use the upper sine bound $x-x^3/6+x^5/120$ and strength 500 for a lower bound. In its left sum use $x-x^3/6$ and effective strength 399 for an upper bound since $g/(1+g\sin^4(x)/K)>399$. Add $0.001$ to the upper sum for the missing interval to $\pi/2$. [The calculation](../../collection/Quantum-Write/marks.py) rounds all roots outwards with integer arithmetic. Reflection gives the same total for every harmonic.

By [Selection §§6–7](Selection.md), $M_1>T-0.079>0.305$, while $M_n\le0.60T<0.251$ for $n>1$. In all cases $W_s\ge1$. The following bounds hold throughout the gate.

| Law before the common detector is installed | Field during the gate | $B(W)$ |
|---|---|---:|
| Unaltered | $W=s\le0.275$ | 0 |
| First harmonic | $`0.288<W<0.76`$ | 1 |
| Any higher harmonic | $W>0.80$ | 2 |

For the first harmonic the upper bound follows from $W\le\pi/4-(0.305-0.275)<0.76$. For the lower bound, from $s=0.20$ to $0.27$ the field stays between $0.20$ and $\pi/4$. Hence $W_s\ge\sqrt{1+399(0.20-0.20^3/6)^4}>1.26$ there, giving $W(0.27)>0.288$. For higher harmonics $W\ge\pi/4+(0.27-0.251)>0.80$.

Since $p=0$, integrating $`dq=B(W)\,df`$ from the ready value $q=0$ now gives
$$
 \boxed{q=0,\ 1,\ \text{or }2\quad\text{respectively, for every }0.275\le s\le2.}
$$
Any absolute read error below $1/2$ preserves the answer by rounding. The operator of the experiment need not time two events, compute a ratio, or know the coupling strength. The calibration is built into the clock origin, gate and output thresholds. The signal resides in the change of $q$ from its prepared reference. Access to this calibrated field is an assumption. The later reader of the earlier experiment only distinguishes two signs and is not automatically a three-level reader.

## 3. Stress test

[The numerical check](../../collection/Quantum-Write/witness.py) evolves the clock, pointer and output with conserved input momentum for the undeformed coefficient and harmonics 1, 2, 3, 5 at three strengths. It checks the conserved speed after subtracting the large constant terms. In a separate control take the unaltered coefficient, start $W$ at 0.01 instead of zero, and compare $p=0$ with $p=0.0001$. The gate then samples the transition in the first step of $B$. For the latter preparation $K(\chi_s-0.1)$ reaches approximately 0.35941 at the end and $W_s$ falls by about 0.03661. These are numerical checks of the instrumented equations in model units. The control violates the preparation hypotheses intentionally.

## 4. Stability and scope

At each fixed harmonic the coefficients are smooth on the experiment, the metric is uniformly positive, and the conserved energy bounds velocities. Ordinary continuous dependence of the geodesic flow on compact time intervals implies an open set of initial errors for which rounding still succeeds on $[0.3,2]$. For any fixed finite list of harmonics one can choose a common neighbourhood by compactness in $400\le g\le500$ and taking the smallest radius. No uniform claim over arbitrarily high frequencies is needed.

There is also a homogeneous small-commutator consequence. Use the one-cell divergence ordering of [Write](Write.md), $b=\pi$, with Gaussian position and momentum variances $\eta/2,\eta/(2\pi^2)$ per canonical component as in its §6. Use the actual new metric and classical data. On this fixed cell there is no spatial residual. For clarity, let $m>0$ bound the inverse metric below, and $D$ bound it and its first three derivatives above in canonical coordinates. These constants exist for every fixed harmonic and finite gate width. In Write (3) the site remainder is at least
$$
 m V^2/4-(D^2/m+D/4)Z^2Y^2
$$
by the product bound. Add $(1+D^2/m+D/4)Z^2$ times the position error to the relative energy. This controls both errors, and its derivative is bounded by a finite constant times itself by the same Taylor and velocity estimates of Write §§4–5 with $D$ in place of the derivative bound. The initial energy is $O(\eta)$, so $\sup_{s\le2}\mathbb E|q-q^c|^2\le C\eta$. At any one inspection in $[0.3,2]$ the probability of incorrect rounding is at most $4C\eta$. The constant can be large. This argument gives no numerical guarantee at $\eta=1$ or for unrestricted repeated inspections. A sharp classical zero momentum was not imposed on the quantum state.

This example solves internal recording of a **restricted classification** for a finite interval. It assumes a specified family, a working clock, an additional coupling, a ready pointer and a way to read the pointer. The probe and the homogeneous trial are designed. It is not a model of the origin of those resources or an observation of our universe.
