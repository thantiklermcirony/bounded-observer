# How a nearly perfect reader can go blind

**R54 · A counterexample and a repair within the quadratic scalar model**  
[Try the imbalance](Bias/index.html) · [Original design](Device.md) · [Local regularity and pressure](Bias/Local.md) · [Spatial proof](Bias/Balance.lean) · [Wave certificate](Wave/fine.txt) · [Rational bounds](Bias/check.py)

A defect far too small to spoil the traveling wave can turn the original instrument's read axis by a quarter of a turn. Within this model there is a way to remove the cause. Make each station respond to a difference across space. Then its contribution to the spatial mean vanishes at **every time**, even when its local clock or pulse amplitude is wrong. The wave can still be read.

## 1. A failure that a check of the wave alone misses

Keep the original positive receiver profile with spatial mean one. Change the pulse from $f(s)$ to $`f(s)+\epsilon\,140s^3(1-s)^3`$ on the unit interval. This adds signed area $\epsilon$. The linear energy term $-\mathcal A\int v\langle R\rangle d\tau$ in the [action](Wave/README.md) gives opposite phases to the two logical signs. Their relative phase changes by

```math
 \lambda=-A_*\sqrt{\mathcal A}\,\epsilon .
```

The displacement changes too. But even with the new displacement, the off-diagonal has form $V'\exp[i(\lambda+td')]/2$. The sender is still a definite sign and the receiver's self terms are even. The observed mean of $Y$ is $-V'\sin(\lambda+td')$. For a fair input the best choice of labels for this fixed measurement succeeds with probability
$$
 \frac{1+V'|\cos\lambda\sin d'|}{2}.
$$

At $`A_*=1/6000`$, $\mathcal A=10^{44}$ and $`\epsilon=3\pi\,10^{-19}`$ the ideal $Y$ outcome has **identical distributions** under the two inputs. Its best success is exactly one half. The wave displacement moves by less than $4\times10^{-19}$ in norm by the [path bound](Replicas/README.md) multiplied by the change in absolute pulse area. The physical gate allowance can increase guessing success by at most $2\times10^{-7}$. The information is still present along a rotated axis. An independently calibrated reference could recover it.

The original polynomial satisfies $f=d[-(1-(2s-1)^2)^4/16]/ds$ on its window. Implementing an exact derivative in the true clock variable with equal endpoint values would protect its integral. A nominal zero on a controller is insufficient if the realized weight drifts. The original refinement with $\mathcal A_m\propto m^{14}$ needs area accuracy proportional to $m^{-7}$ near zero for a fixed angle tolerance. The many-reader family needs accuracy proportional to $M^{-1}$ per reader for that same tolerance.

## 2. Change the spatial profile

Keep the sender and all four control shapes. For the receiver alone take the [smoother partition](Bias/Local.md) $W_j$ with the same support and replace each station profile by
$$
 T_j=-r^2\Delta(S W_j).
$$
The derivative acts on the **product**. Each spatial integral is zero by integrating a second derivative along each axis. Boundary terms vanish. Hence $\langle\sum_j h_j(z)T_j\rangle=0$ for arbitrary coefficients $h_j(z)$, even on sign assignments outside the code. The [Lean file](Bias/Balance.lean) proves the line integral, the product-space step and the finite sum with arbitrary time coefficients under its stated regularity assumptions.

On synchronous code branches we have $\sum_j T_j=T=-r^2\Delta S$. For $u=|\mathbf x|/r$ around the receiver center and $C=S(0)$ in local coordinates,
$$
 T=12C(1-u^2)^4(3-13u^2)\quad(0\le u\le1)
$$
and zero outside. Its center and outer layer have opposite signs. In a Fourier basis each coefficient is $(kr)^2 S_k$. It rejects the spatial mean exactly, while retaining a response to variation across the ball. The coupling is a signed perturbation of positive material density. The [local estimate](Bias/local.txt) checks the pressure and density margins even with nonaligned signs. Spatially varying errors within a patch that spoil the derivative identity can bring the large phase back.

## 3. Recompute the signal, noise and gate cost

In the [wave sums](Wave/README.md) multiply the summands of $G_A$ by $(kr)^4$ and $D$ by $(kr)^2$. Keep $G_B$ unchanged. In the omitted-mode estimate replace the receiver's fourth moment by $\langle|\Delta T|^2\rangle=r^4\langle|\Delta^2 S|^2\rangle$. Acting twice on each power $u^{2j}$ gives factors $2j(2j+1)(2j-2)(2j-1)$ for $j\ge2$. There are no surface distributions. Cauchy–Schwarz gives a bound on the mixed remainder using the geometric mean of the two fourth-moment remainders in the original transfer bound. The [finer run](Wave/fine.txt) gives

```math
 37961000<G_T<37962000,\qquad -13369.60<D_T<-13369.53 .
```

The higher spatial frequencies cost substantially more in displacement per unit strength. Retune to $`A_*=1/200000`$, $`B_*=23.5`$, leaving $\mathcal A=10^{44}$. The ideal success exceeds 0.999525. The required sender visibility exponent increases by the factor $(23.5/(46/3))^2$ over the original demonstration. All claims here are for **one** complete receiver. The [many-reader calculation](Replicas/README.md) uses the original pulse.

Allow a common receiver pulse change $g$ supported in the original window with $`\int|g|\,dz\le10^{-6}`$. To keep the stated pressure bounds, require smooth joining as before and the total pulse and first two derivatives within the bounds $1,14,96$ used in the pressure check. This includes the small area defect from §1. The nominal path derivative bound with $D_{\rm path}=(\langle|\nabla T|^2\rangle\langle|\Delta T|^2\rangle)^{1/4}<7100000$ gives

```math
 \|\delta\alpha\|\le (59/4000)D_{\rm path}\,\|g\|_1/200000
 \le 5.23625\times10^{-7}.
```

The sender amplitude is below 1611 and the nominal receiver amplitude below 0.02179. The error in $d$ is therefore bounded by $`4\cdot1611\|\delta\alpha\|`$. The nominal angle is within 0.00014 radians of $-\pi/2$. The ideal loss is at most

```math
 (0.02179+\|\delta\alpha\|)^2+
 (0.00014+4\cdot1611\|\delta\alpha\|)^2/4 .
```

Using the [control calculation](Device.md) with incoming amplitude below 1612 bounds the four windows together by $1.89\times10^{-7}$. The [rational calculation](Bias/results.txt) gives **stored success above 99.952%** including this allowance.

For independent pulse errors $g_j$ the cancellation of the linear energy phase is still exact. A sufficient condition for the same displacement bound is $`\sum_j D_{{\rm path},j}\|g_j\|_1\le7.1`$ with the corresponding norms computed from $T_j$, by the triangle inequality. There is no claim of identical timing tolerance per station. Arbitrary clock errors can still change the traveling signal, bring the source windows into contact or prevent the return of a share.

## 4. What was removed

The original readout depended on the instrument's response to an almost invisible uniform offset. A detector built from spatial differences can be completely insensitive to that part of its coupling. Here the useful signal has structure across space. The flat spatial geometry was kept throughout. This result is about which part of a field an observer measures, and it depends on the explicit local material and control assumptions. It makes no claim that a zero-mean instrument is required in nature.
