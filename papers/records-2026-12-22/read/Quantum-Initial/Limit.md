[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Initial/Limit.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When a mean geometry predicts more information than went in

[Guide](README.md) · [Source and clock](Model.md) · [Joint alternative](Radial.md) · [Interval proof](Checks.md)

## 1. The preparation test

Use the [six-mode model](Model.md), $\epsilon=1$, $N=100$ groups, $z=1/20$ and $r=\sqrt{1+z^2}$. One of the two signs is chosen with equal probability. All 600 modes are supplied in that sign's state. The 100 clocks, geometry and detector references initially agree across signs. No ancillary system correlated with the preparation label is supplied. Take the input to be the specified quantum systems, with any common apparatus. Ask whether a single quantum channel on that input can produce the proposed output statistics.

For two pure inputs with squared overlap $F$, their trace distance is $\sqrt{1-F}$. With equal priors their maximum guessing probability is $(1+\sqrt{1-F})/2$, by the Holevo–Helstrom theorem. This follows by diagonalizing the difference of the two projectors on their two-dimensional span and using its positive spectral subspace for the decision. A fixed channel followed by any detector is itself an input measurement. See [Watrous, Chapter 3](https://johnwatrous.com/wp-content/uploads/TQI.pdf) for general statements.

Here $F=(400/401)^{300}$. The best possible guess has probability **0.863039645 or less**. We will exhibit two tests of the deterministic mean prescription. Either alone exceeds this limit. They use separate trials.

## 2. Two counting tests

**Field.** At proper time $t=8$ measure the identical quadrature $Q=q+p/100$ on each oscillator, in a common fixed canonical calibration. Count one if $|Q|\le 14/125$. Choose plus at 410 or more ones. Under the mean prescription the 600 outputs are independent conditional on the sign. The variance is
$$
 V=C_{11}+C_{12}/50+C_{22}/10000 .
$$
The plus case has $V\simeq0.011065886$, the minus case $0.014122074$. Each bit probability is $2\Phi((14/125)/\sqrt V)-1$, with $\Phi$ the standard normal cumulative distribution function. The fields are compared at a common proper time. This assumes the same device can access the comoving canonical modes and their phase reference, without extra preparation information.

**Clock.** Send the test flash to a comoving mirror at $D=1107/800$ so it returns at path parameter $s=1107/400$. At that return read all 100 clocks with the same equatorial qubit test of probability
$$
                         p(T)=[1+\sin(2(T-8))]/2 .
$$
This is a fixed phase setting. The proper return times computed in [counts.py](../../collection/Quantum-Initial/counts.py) are about 8.069481538 and 7.937211441. Choose plus at 51 or more ones. The test presumes the same physical trigger in both cases, with no externally supplied branch time. In particular these are ideal operations on a homogeneous model. The finite clock energy entered (1) of [Model](Model.md) throughout.

For either experiment the predicted success is
$$
 \tfrac12[1+\Pr(\mathrm{Bin}(n,p_+)\ge k)
             -\Pr(\mathrm{Bin}(n,p_-)\ge k)] .
$$

| Readout | $p_+$ | $p_-$ | Mean-law success, outward bounds |
|---|---:|---:|---:|
| 600 fields | 0.712986 | 0.654049 | [0.9394140151, 0.9394140291] |
| 100 clocks | 0.569258 | 0.437376 | [0.9077851133, 0.9077851137] |

These are model consequences, not observed successes. Even the field comparison, which needs no reflected trigger, contradicts an exact ordinary-channel interpretation. A dynamical geometry with preparation-specific initial quantum correlations could violate the premise about common inputs. Then one must specify the additional distinguishability in that geometry.

## 3. How much fluctuation must be present?

The contradiction is quantitative even if a theory preserves only the **mean count** in each preparation. Let $Y$ be the count of $n$ yes answers in a common measurement, with means $\mu_\pm$ and variances $V_\pm$. Represent the measurement by an isometry followed by a projective readout, including all ancillary systems. The two enlarged vectors retain overlap magnitude $\sqrt F$. Insert $Y$ between them and subtract the two centered forms. Each centered vector is orthogonal to its own state. Cauchy–Schwarz on the opposite state's orthogonal component gives
$$
 |\mu_+-\mu_-|\sqrt F
 \le (\sqrt{V_+}+\sqrt{V_-})\sqrt{1-F}.
$$
One may construct the isometry by making a coherent copy of each POVM outcome into an orthogonal register with Kraus operators $\sqrt{E_i}$. If $\mu_\pm=n p_\pm$, at least one sign satisfies
$$
 \boxed{\frac{V_\pm}{n}\ \ge\ \frac{n(p_+-p_-)^2 F}{4(1-F)}.} \tag{1}
$$
This assumes neither independent readings nor identical bit marginals. Independent binary readings have $V/n\le1/4$. More generally write $\bar c$ for the average covariance over distinct unordered pairs within one sign. Then $V/n\le1/4+(n-1)\bar c$.

| Test | Required variance per bit in at least one sign | Required average covariance for that sign |
|---|---:|---:|
| Field | $\ge0.4672785380$ | $>0.0003627$ |
| Clock | $\ge0.3899664255$ | $>0.0014138$ |

The same sign need not saturate both tests. These are falsifiable statistical inequalities **conditional on the signal means and prepared overlap**. A falsification of independent sampling would not by itself show which mechanism supplies the correlations. Equation (1) is sharp for unrestricted real outputs. Give the optimal input decision the two real values centered on $(\mu_++\mu_-)/2$ with half-spacing $|\mu_+-\mu_-|/(2\sqrt{1-F})$. Both variances attain the floor. Integer counts may impose further restrictions.

## 4. A sharp two-state correction

The [computed field targets](../../collection/Quantum-Initial/counts.txt) at $t=8$ have trace distance $J\in[0.9943191283,0.9943191340]$. The input distance $D$ lies in $[0.7260792886,0.7260792887]$. Any common channel has worst trace distance from the two pure target states at least $(J-D)/2$, by contraction and the triangle inequality. In this case the bound is attainable.

Use Bloch coordinates on the two input and two output spans. Their pure vectors have coordinates $(\pm D,0,s)$ and $(\pm J,0,t)$, with $s=\sqrt{1-D^2}$ and $t=\sqrt{1-J^2}$. Map the first span isometrically to the second using the corresponding axes, and apply a Pauli $X$ with probability $(1-t/s)/2$. This leaves the first coordinate invariant and sends the last coordinate to $t$. The resulting distance from each target is exactly $(J-D)/2$. Extend arbitrarily by a fixed preparation on the orthogonal complement after projecting onto the input span. Thus the least worst error is **between 0.1341199198 and 0.1341199227**. It is an optimization over channels for this known pair and time, with no locality, energy or temporal consistency constraint. The construction is not a physical theory of gravity.

## 5. The discrepancy can survive small relative fluctuations

Take $z=u/\sqrt N$ with fixed $u>0$. Keep $g$ and $\epsilon=1$ fixed as in [Model](Model.md). The total initial energy per coordinate volume has expectation $N(3r+1)$ and variance $N(3z^2+1)$. For a single squeezed oscillator Wick's rule for $(p^2+q^2)/4$ gives variance $(r^2-1)/2=z^2/2$. The independent qubit clock contributes one per group. Thus relative fluctuations of the total initial energy vanish. This is not a bound on every local stress fluctuation. It also does not mean that the two inputs have become perfectly distinguishable, since
$$
                 F_\text{in}=(1+u^2/N)^{-3N}\longrightarrow e^{-3u^2}.
$$
Let $C(z)$ be the single-mode canonical covariance at time eight. It depends smoothly on the signed parameter, with $r=\sqrt{1+z^2}$. Use
$$
 \det(C(z)+C(-z))=4-\det(C(z)-C(-z)),
$$
which holds because both determinants equal one. For $L=-\det C'(0)$, [validated integration](../../collection/Quantum-Initial/limit.txt) gives $6.01460911\le L\le6.01460912$. Equation (2) of Model gives
$$
                         F_\text{field}\to e^{-3Lu^2}.
$$
The output trace distance still exceeds the input distance. At $u=1/2$ the best worst field error tends to approximately 0.13405. This construction uses a growing collective measurement. It makes no claim that a fixed local observable has an order-one error in the same limit.

Independently choose the fixed path $`s_*`$ reached at proper time eight for $z=0$ (approximately 2.7675431). The proper return time is defined by $`s(T(z),z)=s_*`$. Put $R=T'(0)=-\partial_z s(8,0)/b(8,0)$. The same integration gives $1.32258890\le R\le1.32258891$. The predicted $N$-clock squared overlap is $\cos^{2N}(T(z)-T(-z))\to e^{-4R^2u^2}$, again smaller than the input overlap. Even the majority decision after the fixed phase test approaches success $\Phi(2Ru)$ by the central limit theorem. The finite experiment of §2 used a nearby rational path, independently enclosed.

At any fixed $N$ one can take the small-$`z`$ limit in (1) with $n=6N$ and the field threshold now calibrated to one standard deviation at zero. If $`D_V=\partial_z\log V|_0`$, the bit slope is $-fD_V$ with $f=e^{-1/2}/\sqrt{2\pi}$. Hence the lower limit of the larger count variance per bit is at least $2f^2D_V^2$. The calculation gives $`-2.45<D_V<-2.44`$. The variance floor exceeds 0.69. The [joint model](Radial.md) explains how fluctuations can change by this order even while the mean expansion agrees.
