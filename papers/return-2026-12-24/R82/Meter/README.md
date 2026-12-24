# Two disjoint records from seven crossing lines

[Back to R82](../README.md) · [Simulation](check.py) · [Output](results.txt) · [Lean](Meter.lean) · [Proof log](Lean-log.txt)

Can the same rule that scatters the three central spins also write their correlation onto two other pairs? **Yes in this circuit.** The largest gain guaranteed simultaneously to both pairs in one fixed geometry is $16/81$ under the gap constraint below. The two readouts can be correlated, and the direct readout requires a joint measurement on each pair. A second method below uses local tests and a later comparison.

| Rule used at all seven encounters | Singlet 13 after the central triple | Near record | Far record | Both records positive |
|---|---:|---:|---:|---:|
| Coherent partial swap | $1/4$ | $1/4$ | $1/4$ | $1/16$ |
| Independent random swaps | $1493/3380$ | $973/3380$ | $973/3380$ | $1101/13520$ |

This table averages a fair choice of collision order with the source fixed, a fair source choice with order fixed, or two independent fair choices. Perfectly correlated fair coins need not give these numbers. The 13 column is predicted before the probes interact. The protocol never measures 13 in that run.

## Finite schedule

Use seven straight wires with $s=\theta/\pi$, position $X(t)=X(0)+t\tanh(\pi s)$ and unit light speed. Prepare them at $t=0$. Set $r=\sqrt{5}/2$.

| Slot | farL | nearL | 1 | 2 | 3 | nearR | farR |
|---|---:|---:|---:|---:|---:|---:|---:|
| $s$ | $-1$ | $-1.5+r$ | $1.5$ | $0$ | $-1.5$ | $1.5-r$ | $1$ |
| $X(0)$ | $-6$ | $-4$ | $-2$ | $\pm0.5$ | $2$ | $4$ | $6$ |

With middle intercept $-0.5$ the central encounters are 12, 13, 23. With $+0.5$ they are 23, 13, 12. They occur at times 1.500242, 2.000323 and 2.500404. On the left line 3 then meets nearL at 36.103339 and farL at 2243.071718. On the right line 1 meets nearR and farR at the same two times. Simultaneous encounters act on disjoint wires. The script enumerates every future intersection. Extending the wires into the past would introduce other encounters, so the finite initialization matters.

Label spins by their straight wires. At each encounter let $P$ swap the two spins, $d$ be the positive difference in $s$, and use one rule throughout

$$
U_d=(dI-iP)/(d-i),\qquad\text{or}\qquad
\mathcal E_d(\rho)=(d^2\rho+P\rho P)/(1+d^2).
$$

Initialize either 12 or 23 in a singlet and every other spin independently maximally mixed. The two final binary tests are $\Pi=(I-P)/2$ on (nearL, nearR) and (farL, farR). They commute. Each requires coherent joint access to separated spins, for instance storage and transport to a later common laboratory. These resources, singlet preparation, wire control and the final projectors are supplied. The crossing schedule alone does not implement them. These are ideal trajectory and sharp gate parameters. Simultaneously exact position and rapidity of a quantum particle are never required as a physical state.

## How much each record says

Let $\delta=\Pr(13\ \mathrm{singlet})-1/4$ after the triple. In the coherent case at equal gaps the transfer to 13 gives $\delta=0$ for either order and source. For example, with input 12 the [packet calculation](../Packet/README.md) gives $P_{13}=3/2-F-G$ because the three pair singlet projectors sum to $3I/2$ on the total spin-half subspace. Set $x=y=3/2$. The other source follows by reflection.

For the random rule, track the lone mixed spin. The remaining two spins carry the initial singlet. Write $p=4/13$ for either adjacent swap probability and $q=1/10$ for the outer swap. For source 12, the probability that the lone spin ends on 2 is $(1-q)p$ in order 12 first, or $p(1-p)(1+q)$ in order 23 first. Source 23 interchanges these answers. Multiply the mean by $3/4$ to obtain $\delta=162/845$.

On each arm a fresh mixed probe at gap $d$ takes the fraction $1/(1+d^2)$ of each incoming Pauli component under either rule. The original spin retains the complement. This follows by tracing out the mixed probe in the Heisenberg picture, where the commutator contribution vanishes for single-spin observables. Thus the near and far transfers are $4/9$ and $(1-4/9)(4/5)=4/9$. Since $\Pi=(I-\sum_i\sigma_i\otimes\sigma_i)/4$, each record has probability $1/4+g\delta$ with $g=(4/9)^2$.

**Fixed-setting optimum.** Allow different gaps on the two arms, all at least $1/2$, a fresh mixed probe at each encounter and no other operations. Let near transfers be $n,m$, and far transfers on the original signal be $u,v$. Then $u\le(4/5)(1-n)$ and $v\le(4/5)(1-m)$. If both products $nm,uv$ reach at least $16/81$, the arithmetic–geometric mean bound forces both sums to reach at least $8/9$. But $u+v\le(4/5)(2-n-m)\le8/9$. Equality throughout forces all four transfers to equal $4/9$, fixing both near gaps to $r$ and both far gaps to $1/2$.

## Correlations between the two records

For one arm denote its channel to the two probes by $T$. Tracing over the fresh far probe first and using $P=(I+\sum_i\sigma_i\otimes\sigma_i)/2$ at the near encounter gives

$$
T^\ast(\sigma_i^{N}\sigma_j^{F})=-b\sum_k\epsilon_{ijk}\sigma_k,\qquad
b=\frac45\frac{r}{1+r^2}
$$

for coherent encounters. The term comes from $ir[P,\sigma_i^N\sigma_j^{\rm signal}]$. For random swaps $b=0$ because at most one probe carries the signal in each permutation. Multiplying the two singlet effects and contracting the two Levi-Civita tensors gives

$$
P(\mathrm{both})=\frac1{16}+\frac{g-b^2}{2}\delta,\qquad
\mathrm{Cov}(N,F)=-\frac{b^2}{2}\delta-(g\delta)^2 .
$$

The coherent table row happens to have zero covariance. For random swaps the covariance is $-(32/845)^2$. A useful control bypasses the triple and supplies a known singlet 13 directly to the probes. Both rules then give **identical marginals** $43/108$ while the joint probabilities separate, $167/2160$ coherent versus $59/432$ random. Count the two bits together per trial.

## Sensitivity to imperfect tuning

At the stated intercepts, perturb each $s$ independently by at most 0.0005. The script bounds each meeting time using the endpoint velocities, with floating-point arithmetic. The same ordered sequence remains, allowing the two arms to shift independently. Each gap changes by at most 0.001.

Removing half the relative eigenphase as a common phase gives the coherent gate derivative norm $1/(1+d^2)\le1$. Thus replacing one gate changes any final event probability by at most the gap error, by the pure-state trace distance bound and convexity. For random swaps the corresponding probability derivative is bounded by $2d/(1+d^2)^2\le1$. Telescoping seven replacements gives **0.007 per record**, leaving a model separation above 0.0238 even with adverse errors in each model. This covers tuning uncertainty and mixtures of such runs. It assumes ideal timing, exchanges and readout apart from the stated errors. It supplies no wave-packet localization estimate.

## If the geometry may change between trials

Maximizing the smaller **average** gain is a different optimization. Keep this seven-wire ordering with no extra future encounters. The near probe must avoid line 2, so its gap is at most $3/2$ and $4/13\le n\le4/5$. On one arm,

$$
116 n^2+225u^2-80\le4(5n-4)(13n-4)\le0.
$$

Adding the two arm bounds and using $2nm\le n^2+m^2$ and similarly for $uv$ gives $116nm+225uv\le80$. Thus even after mixing settings independently of the signal, the weaker average gain is at most **$80/341$**. Use far gap $1/2$ and choose a common near gap $1/2$ with probability $175/682$, otherwise $3/2$. Both average gains attain the bound. These endpoints permit parallel, spatially labeled wires. With strictly distinct rapidities the bound is approached from the interior.

## Two local laboratories can read the result

The direct readout above brings two distant spins together. There is also a local alternative that needs no agreed spatial axis. Give each laboratory one of the two output spins and one half of a second independent pair. Each laboratory tests its own two spins for a singlet. Compare the two resulting bits later. Neither laboratory needs to transport a quantum state after readout.

Let $t$ be the output singlet probability. If the second pair is a known singlet in the same internal frame, the probability of two yes answers is exactly $t/4$ for **any** output state. Sandwiching the two local projectors between the ancillary singlet and its adjoint gives one quarter of the desired joint projector. The extra shared singlet and two local analyzers are physical resources. The two laboratories need stable pairing labels.

There is a second option. For rotation-invariant output pairs with singlet weights $t,u$, the joint yes probability is

$$
\Pr(11)=\frac1{16}+\frac{(t-1/4)(u-1/4)}{3}.
$$

Each local yes rate is always $1/4$. Take a second independent, identically prepared run instead of a known reference. Departures from one quarter become a **positive square**, so the null survives even though the sensitivity is lower. This requires stable frames across repetitions at each site. The near and far records of one launch are correlated and cannot serve as the two independent copies. For a general unequal-gap baseline, retain the known reference or model the full squared statistic.

[Exact four-spin matrices](local.py) verify both statements and the local marginals. [Coincidence rates](local.txt) are predicted probabilities.

## Reproduce

Run `python check.py` with NumPy 2.3.5. The full $128\times128$ density matrix propagates through all seven gates. The script checks both marginal probabilities and the joint prediction for all four source and order combinations, their mixtures and the singlet control. The displayed fractions reconstruct floating-point results. Run `lean -j3 -DwarningAsError=true Meter.lean` with Lean 4.37.0-rc2 and the project Mathlib environment. Lean checks the scalar optimality and rigidity arguments, randomized bound arithmetic and moment identities. The operator derivation and spacetime interpretation are given above. No experiment or microscopic detector model is claimed.
