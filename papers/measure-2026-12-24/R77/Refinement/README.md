# The same feedback rule changes the clock when a step is resolved

**R77 · Daniel John Murray · Bounded Observer programme**  
[Guide](../README.md) · [Proofs](Refinement.lean) · [Compiler](Lean-log.txt) · [Calculation](check.py) · [Results](results.txt)

Should a law applied to a visible step give the answer obtained by applying it to the parts of that step and hiding them? The [R76 feedback proposal](../../R76/Meter/README.md) fails this test. The failure is measurable in the model even though almost the same fraction of finished clocks show a flipped probe.

## 1. The exact obstruction

Take the [R76 relay](../../R76/Relay/README.md) without a probe. Its last part has signs $-,-,+,+$ along $L,a,b,R$. The three forward hops are $\sqrt{g\Delta},\Delta,-\sqrt{g\Delta}$. Eliminating $a,b$ at zero energy gives $g$ from $L$ to $R$. We now do a different experiment from R76. Apply the feedback rule to **each of the three marked hops**. R76 used a linear interaction on the middle hop alone.

In a probe eigenstate $m\in(-1,1)$, use $s=\lambda m$, with real phase gain $\lambda$. For each marked exchange $Y$ the input is

```math
Y_*=Y_0+\{M,J_Z^\lambda(Y_*/2)\},\qquad
J_Z^\lambda(H)=\tfrac12\{Z,H\}-\tfrac{i\lambda}2[Z,H].
```

The left idle, active and right idle multipliers respectively are
$$
l=1/(1+m),\qquad k=1/(1+is),\qquad r=1/(1-m).
$$
A direct hop would get $k$. In the relay the hidden matrix has upper-right entry $\Delta\bar k$. Its inverse has lower-left entry $1/(\Delta\bar k)$. The effective forward hop and ratio to the direct answer are therefore

```math
g\,\frac{lr}{\bar k}=g\,\frac{1-is}{1-m^2},\qquad
\frac{lr}{|k|^2}=\frac{1+s^2}{1-m^2}.
```

The phase agrees exactly at zero energy. The magnitude agrees **only for $m=0$**, even at zero gain. The error starts at second order, so agreement of infinitesimal laws cannot settle the finite question. The two marked Hamiltonians are physically different interventions. This result rules out imposing their equality as an extra requirement on the same rule. It does not rule out a physical interaction that singles out just one microscopic description.

## 2. An alternative and a remaining choice

For positive idle gains the condition in this example is exactly $|k|^2=lr$. One way to retain both idle gains and the old phase is
$$
k_{\rm matched}=\exp[-i\arctan(\lambda m)]/\sqrt{1-m^2}.
$$
In fact a diagonal congruence $H\mapsto B^\dagger H B$ with endpoint amplitudes $\sqrt l,\sqrt r$ and the required relative phase commutes with zero-energy elimination. For aligned visible and hidden blocks the two factors of $B$ on the hidden inverse cancel the adjoining factors. This construction also transforms the diagonal when applied to the full matrix. In the marked path calculation only the selected hoppings are changed. [Covariance](../Covariance/README.md) explains why mixing the sign labels can invalidate the argument.

Remove the common multiplier $\sqrt{lr}$. The idle gains become $e^{-u},e^u$ with $`u=\mathrm{atanh}\,m`$, and the active factor has unit modulus. Requiring two successive normalized operations to equal one at the sum of rapidities would further force a continuous phase character $e^{-i\beta u}$. This is an additional serial composition rule. It does not follow from the one-path test. It also takes a physical assumption to identify successive rotations with the two-probe experiment.

For example, under the paired-state decomposition of [Bridge](../../R76/Bridge/README.md), adding two equal phase angles gives contrast $2z^2-1$ where $z=1-2f$ and $f$ is the single flip probability. Adding two strengths before taking the angle gives $(5z-3)/(5-3z)$ instead. Subtracting after multiplication by $5-3z$ gives $-2(z-1)^2(3z+1)$. At $f=1/5$ the alternatives predict **−0.28 and 0**. Testing this distinction requires specifying the actual joint operation.

## 3. Does the static discrepancy survive flight through the clock?

Keep the R76 ring, packets, fluxes, 36 slopes and two local flags. Set $g=10^{-8}$, $\gamma=g/18$, $\Delta=10^{-4}$, $\nu=10^{-13}$ and $T=9\pi/g$. Use $m=\pm1/2$, $\lambda=0$ or $1$. The marked exchange norm is at most $1.5\Delta+2\sqrt{g\Delta}$ including the matched alternative. This fits the central reserve $C=1/2048-21/100000-5\nu/4$. The [same flag and half-share accounting](../../R76/Relay/README.md) applies. We alter only the central path. The tilt is zero there for the selected flux patterns.

In blocks write $H=[A,W^\dagger;W,D]$, $E=D^{-1}$, $`A_*=A-W^\dagger E W`$. For the relay $`\|W\|\le2\sqrt{g\Delta}`$ and $`\|E\|\le\sqrt{5/4}/\Delta`$. The R76 lift gives

```math
J=\binom I{-EW-E^2WA_*},\qquad HJ-JA_*=\binom{-W^\dagger E^2WA_*}{E^2WA_*^2}.
```

For the launch word $u$ the lower lift vanishes, $`\|A_*u\|=g`$ and $`\|A_*^2u\|<2g^2`$. These norms persist under $`A_*`$ evolution. Integrate the residual from 0 to $T$ between the two unitaries and project onto the unflagged space. The two terms are bounded by $5g^2/\Delta$ and $5(g^2/\Delta)\sqrt{g/\Delta}$. A conservative amplitude error including the tilt is
$$
e\le 9\pi(5g/\Delta)(1+4\sqrt{g/\Delta})+4\nu T<0.0159.
$$
For a direct bond only the tilt contributes, below $0.00114$. These are bounds on the projected state.

The ideal 325-rank tridiagonal chain has weights $\sqrt{(j+1)(324-j)}$ in units of $\gamma$ with the final weight scaled by the magnitude under test. The largest unmodified row sum is below 325 by the arithmetic mean bound on each square root, with strictness at the maximum. Modified rows involve only the last two bonds and remain below 325 even at multiplier 2. [The calculation](check.py) uses the [integer walk recursion](../../R76/Meter/README.md) and 1250-bit Arb arithmetic. The unitary Taylor remainder at degree 1680 is bounded by $(325\pi/2)^{1681}/1681!<10^{-45}$. Given ideal probability $p$, square $\sqrt p\pm e$ and intersect with $[0,1]$. The intervals below round outwards.

| Interaction | Squared final factor | Ideal readiness | Full readiness interval |
|---|---:|---:|---:|
| Direct feedback, unit gain | 4/5 | 0.977623 | 0.9753–0.9799 |
| Three marked hops, unit gain | 20/9 | 0.670242 | 0.6445–0.6965 |
| Three marked hops, zero gain | 16/9 | 0.824098 | 0.7956–0.8531 |
| Matched, unit gain | 4/3 | 0.956846 | 0.9261–0.9881 |
| Unprobed relay | 1 | 1 | 0.9685–1 |

The bounds apply to each sector, hence also their mixture. A separate floating-point diagonalization retaining both temporary states gives readiness **0.670432630** for the unit-gain feedback relay without tilt. Its conditional flip fraction is **0.200000004** versus **0.2** on the direct path. Unequal outer bond magnitudes in the two probe sectors prevent a claim of exact equality at finite time. The sharp difference concerns completion rates, so keep failed launches in the denominator.

[Lean](Refinement.lean) checks the scalar feedback factors, elimination obstruction, matching criterion and paired contrast algebra. The lift, rank reduction, norms and time bounds are written arguments with interval calculations. The comparison tests the physical placement of a specified coupling. It does not identify the microscopic placement in nature.
