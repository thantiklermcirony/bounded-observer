# What the two receivers can tell apart

**Daniel John Murray · The Bounded Observer · R217 · Calculated example**

[Guide](README.md) · [Interactive comparison](index.html) · [General result](Budget.md) · [Detector theorem](Channels.md) · [Python](reading.py) · [Output](reading.txt)

Take two independent complex free fields with unit mass and speeds $c_j$. One bit chooses the common sign of their initial profiles. Each reader must infer it from one field alone. The receiver knows the phase reference. Success means guessing the sign on a single equal-prior trial. Guessing blindly succeeds half the time.

## An exact finite preparation

Use dimensionless units. In the split example $c_1=1,\ c_2=2$, set $T=2$ and at the midpoint $t=0$ prepare

```math
 \phi_j=\pm f(|X|),\quad \partial_t\phi_j=\pm i f(|X|),\qquad
 f(r)=\begin{cases}1&r\le 5,\\6-r&5<r<6,\\0&r\ge 6.\end{cases}
```

Each diamond has endpoints $(\pm T/2,\pm b T e_1/2)$ with $0\le b<1$. At any point of the diamond of speed $c$, the sum of the distances to the two spatial endpoints is at most $cT$. Hence $|X|\le cT/2\le 2$. The data needed at time zero for any sampled field lie within another $2$ units. Finite propagation gives $\phi_j=\pm e^{it}$ throughout, even when the faster diamond is used for both samples. The cutoff is finite-energy and its corners can be smoothed outside the observation region.

The momentum is zero. With $`I=\int f^2r^2\,dr,\ K=\int |f'|^2r^2\,dr`$, the cost in [Budget §1](Budget.md) is $T F_b/(4\pi)=2(2I+5K/2)=5327/15$ for both fields together. The lab data are identical at every velocity up to the chosen sign. For the common-speed example take both speeds one and prepare the same trial in the rest coordinates of [Budget §3](Budget.md). Use the transformed fields at each $b$, with phase $s$ in place of $t$. In lab coordinates $T=2/\sqrt{1-b^2}$, yet $T F_b/(4\pi)=2(2I+K)=3962/15$. All three families fit a common cost ceiling. Their costs need not be equal.

## Geometry and readout

Write $D(c,b,T)$ for the four-volume of the diamond. Scale the spatial coordinates by $1/c$. In the resulting unit-speed chart the change of variables of [Budget §3](Budget.md) has unit Jacobian and takes the endpoints to rest with separation $\tau=T\sqrt{1-b^2/c^2}$. Integrating the two conical halves gives

```math
 D=c^3\,2\int_0^{\tau/2} \tfrac{4\pi}{3}r^3\,dr
 =\tfrac{\pi}{24}c^3T^4(1-b^2/c^2)^2.
```

The chart uses each allowed signal speed separately. In the split case these are two different transformations. The script also integrates the overlap of two balls at fixed lab time, splitting where the smaller ball enters or leaves full containment. Six-point Gaussian quadrature suffices for each polynomial piece. All 400 comparisons agree to relative error below $10^{-10}$.

The separation of the two templates is $\Delta^2=4D$ on the allowed diamond. Project onto the normalized template and use additive unit normal noise with fixed squared sensitivity $G=3/(2\pi)$ per reader. The two means are $\pm\sqrt{GD}$. The sharp success probability in [Channels §2](Channels.md) is

$$
 p=\Phi_{\rm N}\big(\sqrt{GD}\big).
$$

| Access rule | Reader 1 argument | Reader 2 argument | Success at $b=0.99$ |
|---|---|---|---|
| Each uses its own speed | $1-b^2$ | $\sqrt{8}(1-b^2/4)$ | 50.79% and 98.36% |
| A faster path is available for both | $\sqrt{8}(1-b^2/4)$ | $\sqrt{8}(1-b^2/4)$ | 98.36% and 98.36% |
| Common speed, transformed trial | $1$ | $1$ | 84.13% and 84.13% |

The percentages describe these preparations. The detector is optimal for the two specified templates under the stated gain constraint. Other preparations can do better. The universal statement in [Budget](Budget.md) concerns the limit over all shared velocities. The faster-path row grants a transfer mechanism. This free-field example does not build one.

[reading.py](reading.py) also runs two checks of the formulas in [Channels](Channels.md), each with 200,000 simulated reports. The first allocates the remaining sensitivity in response to a noisy reading. The second compares two quadrature pairs with an unknown phase. These checks cover different experiments from the calibrated templates above. No laboratory readings enter this calculation.
