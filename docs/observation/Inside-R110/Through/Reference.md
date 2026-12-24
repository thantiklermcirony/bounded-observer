[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R110/Through/Reference.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# A clock that subtracts its own reference

[Experiment](README.md) · [Single reading](../Main/Bounds.md) · [Checks](../../../../papers/observation-2026-12-24/Inside-R110/Through/reference.py) · [Transcript](../../../../papers/observation-2026-12-24/Inside-R110/Through/reference.txt) · [Interactive comparison](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R110/index.html)

**Result.** In the stationary experiment the two durations are close to 1.493 and differ by about 0.000416. A clock with a poorly known gain can still tell them apart by first accumulating the opposite phase for a fixed reference. The same frequency scale multiplies the two contributions. This replaces sensitivity to the full duration with sensitivity to half the gap for a common gain error. It preserves sensitivity to a mismatch between operations.

## 1. Build the reference into the matter

Use [the original preparation](README.md), keeping the scalar part of its Hamiltonian. Denote the two quoted centres by $`a=j_-<b=j_+`$, the midpoint by $M=(a+b)/2$, the gap by $D=b-a$ and the enclosure radius by $r=7\cdot10^{-8}$. These are fixed design inputs determined from both candidate histories before a trial. The device has no access to the realised sign. Write $G$ for the gain of the signal and $F$ for that of the reference, with $|G-1|\le u\le0.2$ and $|G-F|\le v\le0.0002$. Gains are constant on the respective windows. Only the spin term changes, to

```math
\frac{\Omega}{2}\left[Gg(A)-Fh(A)\frac{L_0}{L}\right]\sigma_z,
\qquad h(A)=\frac{140M}{3}\,y^3(1-y)^3,\quad y=\frac{A-1}{3}
```

for $1\le A\le4$, with $h=0$ elsewhere. The later gate $g$ is unchanged. The reference and its first two derivatives vanish at each end. The state at 4 now has a common nonzero phase. It still contains no information about which sign was sent.

Before 4, $A=T$ and the lapse multiplying the proper Hamiltonian cancels $1/L$ pointwise, even during a passing front. Since $\int_0^1 y^3(1-y)^3dy=1/140$, the reference integral in units of $L_0$ is exactly $M$. At 5 the relative phase is therefore
$$
\theta=\frac{\pi}{D}[GJ_g-FM].
$$
This is an internal subtraction. Processing a single unreferenced output after the unknown multiplication would not give this expression. It is essential that the clock knows the relative scale on which to build the reference.

## 2. Include the clock in the geometry

The new term commutes with $\sigma_z$. Its expectation and those of its stretch derivatives vanish in the prepared equatorial state at all times. Hence the original mean stress, field history, interval proof and timing are unchanged. This argument requires the expectation source model.

For every spin state before 4 the energy scales as $1/L$ per element, so $p_x=\rho$. In units $nmL_0/(L^2A)$ the minimum density is at least $`1-2c_*`$. The absolute transverse pressure is at most $`4\cdot5c_*`$ since $|h|<2$, $|dh/dA|<5$ and $A\le4$. Here $`c_*=1.2002\,\Omega/(2m)`$. After 4 use section 4 of the experiment with $`c_*`$ instead of $c$. The resulting first-ramp transverse bound is below 0.877 in that section's units, with density above 0.9. The [rational check](../../../../papers/observation-2026-12-24/Inside-R110/Through/reference.py) includes these inequalities. This controls the pressure along the stated solution, without implying general stability of the material.

## 3. What the detector can now decide

At unit gain and the two centres, the phases are $-\pi/2,+\pi/2$. Read Pauli $Y$, taking positive to denote the plus seed. Write $J_g=x+e$ where $`x\in\{a,b\}`$ and $|e|\le r$. The deviation before conversion to phase is
$$
(G-1)(x-M)+Ge+(G-F)M .
$$
Thus a bound on its absolute value and the resulting conditional error are
$$
R=uD/2+(1+u)r+vM,\qquad
P_{\rm err}\le\min\left(1,\left[\frac{\pi R}{2D}\right]^2\right).
$$
The first bound is attained over the interval model by taking the upper centre, positive error, maximum signal gain and $G-F=v$. Among all constant references, $M$ minimises the maximum common-gain coefficient because $\max(|a-h|,|b-h|)\ge D/2$, with equality at $h=M$. This minimises the worst unwrapped common-gain deviation for this design class. The [Lean file](../../../../papers/observation-2026-12-24/Inside-R110/Bridge.lean) checks these inequalities and a numeric one-spin corollary.

| Gain allowance $u$ | Mismatch $v$ | One spin, upper bound | Eleven spins, majority upper bound |
|---:|---:|---:|---:|
| 0 | 0 | $7.01\cdot10^{-8}$ | $5.45\cdot10^{-41}$ |
| 15% | 0 | 0.0141 | $4\cdot10^{-9}$ |
| 15% | 10 parts per million | 0.031 | $4\cdot10^{-7}$ |

For the last column, bundle eleven independently prepared spins per element, add their Hamiltonians and divide the element density by eleven. Total density and mean pressure stay fixed. Under ideal independent terminal measurements conditional on the same history and gains, any wrong majority contains a subset of six errors, so its probability is at most $\binom{11}6 P_{\rm err}^6$. The table uses unrounded bounds from the transcript. Shared decoherence, correlated measurement errors or new sources of gravity would need a new analysis. These are upper bounds in an ideal model, not measured failure rates.

## 4. Where the ambiguity returns

Since $G>0$, the unwrapped sign is guaranteed for every admissible duration at fixed gains exactly when
$$
\left|F/G-1\right|<\frac{D-2r}{2M}=0.00013916810594\ldots
$$
because the effective threshold $(F/G)M$ must lie strictly between $a+r$ and $b-r$. For all gains in the specified box the condition becomes $v<(1-u)(D/2-r)/M$. At equality choose $G=1-u$ and the two allowed reference gains $G\pm v$ with the respective inner duration endpoints. Both readings become zero. This is ambiguity across different admissible explanations. Phase periodicity also matters. In the sign-separated part of the interactive range the absolute unwrapped phase is below $\pi$ whenever the corresponding outer bound $[(1+u)(D/2+r)+vM]$ is below $D$. The display checks the latter condition separately.

The gain advantage follows from a second physical operation specified in advance. Relative drift, calibration of $L_0$ and of both gates, and knowing the two candidate centres remain real costs. A decisive next test is to obtain a reference from the same local history without supplying the midpoint and to test independent disturbances of the incoming fronts.
