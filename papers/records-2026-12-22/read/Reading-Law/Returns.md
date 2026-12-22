[All studies](../../ORDER.md) · [Original source](../../collection/Reading-Law/Returns.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Predicting an expansion cost from four spatial loops

[Guide](README.md) · [Geometries](Examples.md) · [Ruler test](Contrast.md) · [Size and sensitivity](Scale.md) · [Computation](../../collection/Reading-Law/returns.py)

## 1. What the original observation law buys

The project's [one-law theorem](https://github.com/thantiklermcirony/bounded-observer/blob/c1534770d28ba86d7c1548304e273f5c6174a1be/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean) characterizes the return law on a monoid with reversal by finite-dimensional matrix traces. Apply the representation-to-law direction of **one_law_iff_quantum**. Use the path product ordered as composition, reversal as star, and complexify real orthogonal parallel transport. These matrices multiply on composition, and reversal gives the adjoint. Use the ordinary trace, with the trivial loop worth three.

This supplies admissible records for **every** oriented spatial metric considered here, including flat, unequal and equal negative curvature examples. Positivity of these records alone cannot distinguish them. Their actual values can. Using the intrinsic Levi-Civita connection of an equal-clock slice and knowing the calibration are extra physical inputs. This is an instance of the earlier theorem, with no derivation of Einstein evolution from positivity.

## 2. A finite measurement

At launch in [Examples](Examples.md) rescale coordinates so the metric is
$$
 dZ^2+e^{2\mu Z}dX^2+e^{2\nu Z}dY^2,\qquad
 \mu=up,\quad\nu=uq .
$$
Thus $Z=z/u$ and $X,Y$ are the transverse coordinates multiplied by $\sqrt{u/J}$. Use rectangles with the same base and lower width $W$, extending first up to height $L$, then across by coordinate width $W$, down and back. Keep the upper coordinate span by following the same two position labels. Repeat at $2L$ in each of the two vertical planes.

For either rate $r=\mu,\nu$, in the moving orthonormal frame parallel transport along vertical edges is identity. Along a horizontal edge the connection rotates the transported frame through $-re^{rZ}\Delta X$ or $-re^{rZ}\Delta Y$, directly from the Christoffel symbols. The third axis stays fixed. The net angle is $-\omega$ with
$$
 \omega(L)=Wr(e^{rL}-1)\ge0,\qquad
 \omega(2L)=\omega(L)(1+e^{rL}) .
$$
The plain return is $1+2\cos\omega$. Include known rotations by $\pm\pi/2$ in that plane as local operations before taking the trace. Their two readings are $T_\pm=1\pm2\sin\omega$. Thus the contrast is linear at small angle, whereas the plain trace changes quadratically. Four loops require eight such readings. With prior $|r|\le M$ and $WM(e^{2ML}-1)<\pi/2$,
$$
 \omega=\arcsin[(T_+-T_-)/4],\qquad
 r=L^{-1}\log(\omega(2L)/\omega(L)-1).
$$
An exactly zero first angle identifies $r=0$ directly. The ratio resolves the sign even though the leading small-loop term $WLr^2$ has lost it. Without a branch bound, large rotations can alias.

For density $\rho$ measured independently, the [Hamiltonian prediction](Examples.md) and its directional part are
$$
 H^2=\rho/3+(\mu+\nu)^2/4+(\mu-\nu)^2/12,\qquad
 \Delta H^2=(\mu-\nu)^2/12 .
$$
The comparison holds $\mu+\nu$ and density fixed. It is distinct from the gap to the unconstrained minimum. The sign of expansion requires an additional time reading.

## 3. What survives a finite error allowance

If each trace error is bounded by $\epsilon$, the inferred sine error is at most $\epsilon/2$. Intersect with $[0,1]$, take arcsines and use the interval endpoints in the ratio and logarithm when defined. An empty intersection rejects the input assumptions. When an angle interval includes zero, avoid division by zero and use the additional bound $\omega(L)\ge WL e^{-ML} r^2$ by the mean value theorem. If the two rate intervals are $I,J$, the smallest possible cost is $\mathrm{dist}(I,J)^2/12$, and the largest comes from the most widely separated endpoints.

[The numerical experiment](../../collection/Reading-Law/returns.txt) evolves transport in coordinates on all four legs, then inverts only the trace contrasts. For $M=1.5,\ W=L=0.4$, these are intervals centred on synthetic readings.

| True rates | Per-trace allowance | Interval for extra $H^2$ | Direct value |
|---|---:|---:|---:|
| 0.5, 0.5 | 0.0001 | 0 to 0.000019 | 0 |
| 0.51, 0.49 | 0.0001 | 0.000002 to 0.000102 | 0.0000333 |
| 0.51, 0.49 | 0.001 | 0 to 0.002394 | 0.0000333 |
| 0.75, 0.25 | 0.0001 | 0.017916 to 0.023982 | 0.0208333 |

Rounded values are illustrative. The program also tests all 256 endpoint sign combinations for each of ten cases. The interval reasoning covers interior errors under the assumptions. Floating-point computations supply no directed-rounding certificate. Those error budgets cover traces only. Misalignment, size errors and departures from the homogeneous family require separate treatment.

An ideal reconstruction from a spatial survey differs from a traveller taking a causal path through a changing spacetime. [Scale](Scale.md) prices two ways of receiving the data and explains this limitation.
