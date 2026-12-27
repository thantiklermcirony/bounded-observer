# From a phase derivative to a readable record

**R266 · Extension of the two-clock theorem**

[Guide](README.md) · [Transferable clock](Three.md) · [Two-clock proof](Contact.md) · [Finite counterexample](implementation.py) · [Replay](implementation.txt)

Do the rates in the spectral test actually reach the receiver? The answer is positive for the weak controls studied here, with a distinction between finite deadlines and the whole lifetime. The exact finite parity argument remains specific to particular implementations.

## 1 · Equality of two implementations

Fix the same two unperturbed walks, the same point launch, and the same detector as in [Contact](Contact.md). Keep the same direction bases, clock labels, fresh output registers and frozen storage. Compare two implementations with the following properties.

1. Each perturbed one-body step in momentum space is unitary for real momentum and differentiable at control zero uniformly in momentum. The Hermitian generator in the convention of [Three](Three.md) is real analytic around the circle.
2. The **signed** first derivatives of the individual band phases agree between the two implementations at every momentum and on both bands, in a common calibration. The eigenprojectors may have different derivatives.
3. The two clock controls are $\epsilon_i h_i/(2L)$, with strengths fixed as $L$ grows. All measured separations and output coordinates have the same definitions in the two implementations.

**Claim.** At any deadline $T\le D L$ for fixed finite $D$, the two complete first-hit amplitude vectors, including all times, sites, directions and coherent control labels, have norm difference tending to zero. This applies to the vertex detector and the wide detector separately. If the steps are analytic in a fixed complex momentum strip and converge uniformly there on closed narrower strips to the unperturbed steps as control tends to zero, the result extends to the full lifetime. In particular a fixed finite range with differentiable coefficients suffices for the latter case.

By Cauchy–Schwarz the sum of absolute probability differences in any orthogonal readout is at most twice this norm difference. This controls even resolved probabilities **between the matched implementations**. Comparing a clock with the completely unperturbed walk generally fails premise 2. The statement does not identify their fine probabilities with the scaled integral.

## 2 · Proof

First impose the strip condition. Apply [Contact §§3–5](Contact.md) to one fixed pair of control signs in each implementation. Three details are worth making explicit.

* **Cutoffs.** For a Laurent monomial in free evolution and centre translation, the shifted-series argument of §4 is exact at sufficiently large separation for steps with a fixed finite range. Without that range, use a fixed number $j$ of steps and compare the preparatory segment with its zero-control counterpart. The latter misses the detector exactly for large $L$. Norm continuity and telescoping for $|j|$ steps give an error tending to zero for the free and monitored segments alike. For positive $j$ the early hit vector has norm tending to zero and the remaining input differs from the freely advanced one by a vanishing amount. For negative $j$ start at the freely backed-up input and propagate $|j|$ steps forward. The same estimate returns the original input up to vanishing error with negligible early hits. The subsequent time sequence is a contraction. The spectral domination estimate therefore holds in the limit. It controls the two implementations separately.
* **Regular patches.** The contour in §5 is chosen using the unperturbed finite Laurent symbol. On its compact strip away from the simple roots the determinant stays bounded away from zero for small controls. Each simple root continues uniquely, with no additional poles in the strip, by uniform analytic convergence and the argument principle on small disjoint circles. The momentum derivatives converge there by Cauchy estimates. At real frequency the continued simple roots are real by unitarity and the nonzero group-velocity difference. The radial boundary prescription still selects precisely the inward ones. Both return compressions have the same limit, with inverse norm at most two.
* **Long phase.** Each real inbound root at fixed total momentum and frequency has the expansion
$$
k_L=k_0-\frac{\epsilon_1 h_1 r_1+\epsilon_2 h_2 r_2}{2L(u-v)}
+o(1/L).
$$
Here $r_i$ are the signed band derivatives at the particular unperturbed lift. This follows by the first-order phase expansion at $k_0$ and the mean value theorem using convergence of the derivatives in momentum. The estimates are uniform on compact regular patches. The phases of the two implementations in $e^{iL(p-2k_L)}$ consequently differ by $o(1)$. Their projectors, Jacobians and gap factors converge to identical limits. This comparison applies separately at **each** lift. No parity symmetry is required of the perturbed steps.

The free traces and inverses now give a uniformly vanishing difference of first-hit transforms on the cutoffs. Their complementary parts are arbitrarily small in mean square by the first estimate. Parseval gives the norm claim on the full time sequence. Combining the four controls is a finite linear operation.

For the general deadline case replace each step by $e^{i\lambda G(k)}U_0(k)$. The replacement has the strip property by real analyticity and compactness, and exactly the same first derivative. The uniform one-step error is $o(1/L)$ on the real circle. Products for the two species preserve this order. Each monitored update, retaining the entire earlier record, is an isometry. Telescoping through at most $DL$ such updates makes the total error $o(1)$. Apply the strip result to the two replacements and use the triangle inequality. This proves the claim. It gives no uniform lifetime estimate for unrestricted remainder terms.

## 3 · Consequence for the transported clock

In the nonconstant case of [Three §3](Three.md) the signed derivative is $\sigma s/D_0$ up to one common sign, exactly that of [Stay](Stay.md). Exchange the labels of the controls if needed. Therefore the asymptotic two-clock record law in [Contact](Contact.md) holds for this whole class at scaled deadlines. With the strip condition the lifetime statement also transfers. In the constant case the signed scalar update gives a spectator clock instead. No hypothesis here identifies the material clock used by a real observer.

## 4 · Why the first tick can disagree completely

Keep the second walker unmodified. Compare the first stay step with

$$
\widetilde U_\lambda=B_\lambda U_\lambda B_\lambda^\dagger,\qquad
B_\lambda=\mathrm{diag}(e^{i\lambda},e^{-i\lambda}).
$$

Every eigenvalue agrees for every control. The physical preparation and readout are held fixed. For launch at $-1,+1$ with directions $LL$, a coincidence on tick one requires $RL$. The first carrier changes direction and gains an extra factor $e^{2i\lambda}$ in the conjugated apparatus. The X-negative probability on that hit changes from zero to $\sin^2(2\lambda)$ with arms $\pm\lambda$. At $\lambda=\pi/4$ the two predictions are opposite with the same positive hit rate.

Here $B_\lambda$ is onsite, so it commutes with all detection projections. In each branch only a launch and an output rotation remain. Their combined norm cost is at most $4|\sin(\lambda/2)|$ uniformly in time. The [finite test](implementation.txt) checks this cancellation and the first-tick example. This example tests sufficiency of matched signed derivatives for the limit. It does not require that the conjugation supply the same matrix generator on all three carriers.
