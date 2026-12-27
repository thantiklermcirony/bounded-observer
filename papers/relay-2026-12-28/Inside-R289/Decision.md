# When an output parity decides the question

R289 · [Probe construction](Build.md) · [Sequential checks](parity.py) · [Saved outcomes](parity.txt)

Two candidates transfer a binary input question to a readable output. Label zero promises $P$, label one promises $Q$. They may differ internally, disturb the object and retain arbitrary private memory across $n$ contacts. We only require a causal sequence of isometries with their environments retained for the argument. Each touches the current carrier and memory. Earlier outputs are detached. Future carriers wait untouched. Ordinary channels are included by dilation.

Take $n\ge2$ and $2n\chi$ an odd multiple of $\pi$. Prepare the [real probe](Build.md) $\Psi_b$ for a fixed or randomly chosen known bit $b$. Assign yes the sign $+1$ and no the sign $-1$. **Multiply the reported signs. Guess zero if the product equals $(-1)^b$, otherwise guess one.** No inverse of the unknown device, control of its operation or access to its private memory is used.

## Why both labels can be read

Write $P_0=P,P_1=Q$, $S_j=2P_j-I$, $u=(|0\rangle-i|1\rangle)/\sqrt2$ and $v=\bar u$. These complex vectors simplify the proof. The circuit prepares real amplitudes. Expansion gives

$$
 \Psi_b=i^b(u^{\otimes n}+(-1)^b v^{\otimes n})/\sqrt2,\qquad
 S_j u=e^{-2ij\chi}v .
$$

Consequently $S_j^{\otimes n}\Psi_b=(-1)^{j+b}\Psi_b$. This is an input identity, equally valid in each hidden multiplicity sector. At a general angle the probability of wrong input parity is zero on label zero and $\cos^2(n\chi)$ on label one.

## Measure the relevant error

On independently repeated labelled trials use the same preparation and the same device process as in the decision. Choose a uniform stopping index $t$ privately. Feed earlier carriers as usual. Just before contact $t$ make a trusted nondemolition measurement of $P_j$ on that carrier. Compare its answer with the output at $t$. Ignore the remainder. Write $p_t$ for the mismatch probability, averaged over the actual distribution of $b$ if used, and $\bar p$ for the mean over contacts. Use separate bounds for each label. A nondemolition input test here means the projective update within each answer sector. The device gets no extra indication of testing.

Allow any actual joint initial state of the source, label register $b$ and device memory, provided it is the same in calibration and decision. Let $q$ be the probability its input product $S_j^{\otimes n}$ disagrees with $(-1)^{j+b}$. This can be checked separately on labelled copies using only trusted input measurements. No independence among the carriers is needed.

**Error theorem.** With $\bar p\le\sin^2\zeta$, $0\le\zeta\le\pi/2$ and $n\sin^2\zeta\le1$, the error on that label obeys

```math
 p_{\rm err}\le\sin^2\!\left(\min\{\pi/2,\ \arcsin\sqrt q+n\zeta\}\right).
```

If $n\sin^2\zeta>1$, the displayed bound is already trivial. The theorem concerns true probabilities. Statistical confidence and rehearsal costs must be specified separately. The calibration differs from R288, which used a circular input on a different history.

## Proof with memory

Purify the joint preparation, retaining a register with the classical bit $b$. Call the unit vector $w$, the device isometry $V$, the product of output signs $O$, and the intended sign operator on that register $L=(-1)^{j+b}$. Use the ordinary spherical angle on the underlying real vector space. For two unit vectors a chord of length $2\sqrt p$ gives angle $2\arcsin\sqrt p$.

Compare $OVw$ with $VS_j^{\otimes n}w$ by moving one output sign at a time to the input, starting at the last contact. For a local isometry $U$, input sign $S$ and output sign $T$, the difference $TU-US$ is twice the difference between the two mismatched blocks. They land in orthogonal output sectors. Therefore its squared norm on the actual prefix vector is four times the mismatch probability after the invasive test. Earlier output signs act only on detached registers. Later input signs act only on untouched carriers. They commute past the changed contact and preserve this norm even on entangled histories. Downstream isometries preserve it too. The total angle costs at most $\sum_t2\arcsin\sqrt{p_t}$.

The angle from $VS_j^{\otimes n}w$ to $VLw$ is $2\arcsin\sqrt q$. The angle from $OVw$ to $VLw$ is $2\arcsin\sqrt{p_{\rm err}}$. The triangle inequality gives the result after angular averaging.

For that step put $x_t=\arcsin\sqrt{p_t}$. If the sum of squared sines is at most one, any pair sums to at most $\pi/2$. Bringing two angles closer at fixed sum never increases the cost, since

$$
 \sin^2 x+\sin^2 y=1-\cos(x+y)\cos(x-y).
$$

Pick angles on opposite sides of the mean. Move one to the mean, compensating with the other, and remove the fixed entry. Induction gives $n\sin^2(\sum_t x_t/n)\le\sum_t p_t$. This works even when an individual mismatch exceeds one half. [Lean](Record.lean) checks the general finite averaging and budget argument in angular_average and error_budget.

The parity estimate can be tight. In a plane use $i^b(e^{-i\beta}u^{\otimes n}+(-1)^b e^{i\beta}v^{\otimes n})/\sqrt2$ and read rays at $j\chi+\zeta$. The input error is $\sin^2\beta$, every mismatch is $\sin^2\zeta$ and the decision error is $\sin^2(\beta+n\zeta)$. At saturation one may reduce the actual contact angle to hit $\pi/2$ in total.

## What is optimal

At $\chi=\pi/(2n)$ with a perfect input, the optimal worst-label and equal-prior guarantees conditional on completed preparation are both $\cos^2(n\zeta)$ for $0\le\zeta\le\chi/2$. The statement assumes a common meter, equal rank, uniform planes and a device class containing the following hard pair.

Rotate each input plane by $-\zeta$ or $-(\chi-\zeta)$ respectively and read the first direction. Use identical action off the planes. Each mismatch is at most $\sin^2\zeta$ on any state. For a common input, even entangled with a memory, the real overlap after one use of the two rotations is at least $\cos(\chi-2\zeta)$. Replace one use at a time in a purified adaptive circuit. The final spherical angle is at most $n(\chi-2\zeta)\le\pi/2$. The trace distance of the pure states is at most the sine of this angle. Binary discrimination with equal priors therefore succeeds with probability at most $(1+\sin(n(\chi-2\zeta)))/2=\cos^2(n\zeta)$. Giving the observer all outputs can only help. At larger allowed mismatch the midpoint device serves both labels and fair guessing is optimal. At higher odd multiples the parity guarantee still holds. The same optimality proof does not extend there.

A source that has to abort before contact is accounted for [separately](Build.md). No outcome may be removed after contact.

## Two ways to get the wrong conclusion

- A pooled calibration gives a pooled guarantee. At two contacts and $\chi=\pi/4$, read the correct questions, infer $b$ internally from the two signs and the device label, then reverse the last answer only for $b=0$ with probability $4\sin^2\zeta$. With fair probes the mismatch mean over positions and probes is $\sin^2\zeta$. The error on the zero subgroup exceeds $\sin^2(2\zeta)$ for positive $\zeta\le\pi/8$. The [test](parity.txt) demonstrates this. Use a separate calibration for a subgroup claim.
- Matching the visible source alone is insufficient. A leaked trial-type bit allows the device to behave perfectly in calibration and flip the last output in every decision. The same problem arises if the input measurement sends an extra tag. If the complete initial states are within purified angle $\delta$ for otherwise identical tests, each event angle can change by at most $\delta$ by dilation and the angle triangle inequality. Apply this to the uniform random-index mismatch event and separately to the input parity check before using the bound.

The proof builds on the theory of [multiple-shot measurement discrimination](https://arxiv.org/abs/1810.05122) and [sequential unitary discrimination](https://arxiv.org/abs/quant-ph/0601150). The finite return condition, physical probe assembly, calibration and control restrictions are the focus here. No priority or laboratory validation is asserted.
