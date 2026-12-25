# Every pair agrees. Three clocks settle it.

**Daniel John Murray · Bounded Observer · R181 · A finite test for an interaction**

[Guide](README.md) · [Clock law](Clocks.md) · [Exact inequalities](echo.py) · [Recorded checks](echo.txt)

Two candidate worlds agree on every experiment using any two of three clocks. An observer could map all pairs without error and still miss the interaction. One comparison involving the three together separates the models with a calculated probability above 0.64% for an event forbidden in the first at exactly zero starting momentum. The normalized packet version gives a small, nonzero error allowance. Fewer than a thousand repetitions suffice for a small error under the ideal assumptions below.

This is a finite model calculation. The choices of coupling, timing, control and state are part of the specification. There is no experimental result or claim that nature contains this interaction.

## 1. A channel that every pair misses

Use three canonical oscillators at the same laboratory, in units $\hbar=1$, each with $N_i=(P_i^2+Q_i^2-1)/2$. Write $\Omega$ for their common rest vacuum. Let $\Pi_i=1-|0_i\rangle\langle0_i|$ be the projection onto any excitation at site $i$. Set $\Pi=\Pi_1\Pi_2\Pi_3$. Compare two rest generators

$$
 H_{\rm free}=\sum_i N_i,\qquad H_{\rm joint}=H_{\rm free}+\lambda\Pi,\qquad \lambda=1/1000.
$$

Both are positive and gapped with the same unique vacuum. The second term costs energy only when every oscillator is excited. This is an explicit additional Hamiltonian term. It is neither a consequence of bounded observation nor an assumed instantaneous interaction between distant labs.

Each oscillator is coupled to its own clock. For each clock momentum $p_i$ add to either Hamiltonian the same independent term

$$
 D_{p_i}(P_i)=\max_v\left[p_i v-v^2/2-\frac{b v^2}{2(1+bv^2)}P_i^2\right],
 \qquad b=10^{-4}.
$$

In the regular band $|p_i|\sqrt b<2$ this is the unambiguous kinetic term of [the clock law](Clocks.md) at bare inertia one. We specify the extra interaction directly in canonical variables.

If one clock is kept exactly at rest and its oscillator starts in the vacuum, that oscillator stays there. The additional term vanishes identically on this invariant subspace. Time-dependent controls, joint operations on the other two visible clocks, registers and feedback cannot change the result. The same is true whichever clock is omitted. **Any sequence of fresh experiments each using at most two sites agrees in the two models.** Passing a prepared hidden state from one pair to the next can activate all three and is outside that statement. The absent clock can be disconnected, or kept in the zero-momentum sector. A narrow packet in a connected idle clock gives an approximation.

## 2. Two coherent histories

Set $p=100\sqrt3$, so $p\sqrt b=\sqrt3<2$. With an equal coherent register compare

* **Early.** Give all three clocks momentum $p$ together for duration $\tau=\pi$, undo the impulses and wait $\Delta=1000\pi$.
* **Late.** Wait $\Delta$, then apply exactly that same pulse and undo it.

Use matched register phases, ideal reversible impulses, and initially the joint vacuum. The arms can be controlled in one laboratory. Denote the normalized hidden state after the pulse by $\psi$ in each model. The early and late states are $e^{-iH\Delta}\psi$ and $\psi$. The probability of the minus output is one quarter of the squared norm of their difference.

The free number spectrum is integral, so $e^{-iH_{\rm free}\Delta}=I$. Also $\lambda\Delta=\pi$, and $\Pi$ commutes with $H_{\rm free}$. Hence

```math
 \boxed{P_-^{\rm free}=0,\qquad P_-^{\rm joint}=\|\Pi\psi\|^2 .}
```

The register detects the additional phase. Neither the existence nor the number of excited quanta needs to be measured directly. We must still prove that the exact pulse excites all three with appreciable probability.

## 3. A controlled change of oscillator frequency

Evaluate the maximum at the bare velocity $v=p$. The function $h(v)=bv^2/(1+bv^2)$ has derivative of absolute value at most $\sqrt b$, since $2|x|\le 1+x^2$. The gain from optimizing away from $p$ is bounded by maximizing $`-(v-p)^2/2+\sqrt b\,P^2 |v-p|/2`$. In momentum space this gives the pointwise estimate

$$
 0\le D_p-\left(p^2/2-\tfrac38 P^2\right)\le bP^4/8.                 \tag{1}
$$

After ignoring the common phase, the trial Hamiltonian during the pulse on each oscillator is $(P^2/4+Q^2-1)/2$. The Heisenberg solution is

$$
 Q(t)=Q\cos(t/2)+\tfrac12 P\sin(t/2),\qquad
 P(t)=P\cos(t/2)-2Q\sin(t/2).
$$

At $\pi$ the original vacuum becomes a centered Gaussian of position width half the original, with no position-momentum covariance. This follows also by transporting the vacuum annihilation equation. The squared overlap of normalized Gaussians of width ratio $r$ is $2r/(1+r^2)$ by direct integration. At $r=1/2$ it is $4/5$. The product trial state $\phi$ thus has $`\|\Pi\phi\|^2=1/125`$.

Throughout the trial trajectory the momentum variance is at most 2. The Gaussian eighth moment therefore gives $`\|P^4\phi(t)\|\le4\sqrt{105}<42`$ on each factor. Compare the exact joint evolution to the product trial evolution by integrating the generator difference applied to the trial state. These Gaussians lie in the required operator domains, and the true perturbation $D_p$ is bounded. Equation (1) and $`\|\lambda\Pi\|=\lambda`$ give

```math
 \|\psi-\phi\|\le\pi(3\cdot42\, b/8+\lambda)<0.0081
```

with common phases aligned. Thus $`\|\Pi\psi\|>0.0894-0.0081=0.0813`$. The gain from this construction is a substantial change of oscillator width in a regular momentum band. The high, finite momentum and the long dwell time are real resources in these units.

## 4. Normalized packets and a decision

Let every initial momentum lie within $\sigma=10^{-7}$ of zero in a normalized joint packet, factored from the hidden vacuum. Compare to the central history leaving the packet untouched. Each pulse changes the generator relative to the central comparison by at most $3(p+\sigma)\sigma$ since every maximizing velocity is bounded by the applied absolute momentum. The waiting generator changes by at most $3\sigma^2/2$. Thus the final state error on each arm, and also on their normalized controlled superposition, is bounded by

$$
 \eta=3\pi(p+\sigma)\sigma+3\Delta\sigma^2/2<0.00017.
$$

Projection on the minus port changes its amplitude norm by at most $\eta$. This proves

$$
 P_-^{\rm free}<0.00017^2,\qquad P_-^{\rm joint}>0.08^2=0.0064 .
$$

Using **900 independent fresh preparations**, call the result joint if the minus port fires at least once. Under free the false positive rate is below $900(0.00017)^2<0.000027$. Under joint the miss probability is below $e^{-900(0.0064)}<0.0032$. No losses, phase drift, timing errors, detector background or reset errors are included. The exact arithmetic in [echo.py](echo.py) also gives a simple allowance for an additional bounded state error. A common phase cancels. An unknown differential phase does not.

## 5. What can this test exclude?

In the ideal two-alternative problem the calculations above suffice. There is a stronger conditional statement if all individual weak responses have already been identified exactly. In any real quadratic vacuum system of [Clocks](Clocks.md), suppose each contact's recovered frequency distribution is supported at 1. Then each contact vector lies entirely in the frequency-one space. Their span and its orthogonal complement reduce the free dynamics. Every pulse acts on the first factor alone, even when other frequencies exist in the complement. Free evolution on that factor is the identity at $\Delta=1000\pi$. Therefore an ideal central minus event rules out **every** such quadratic completion, including ones with extra invisible modes.

Exact support is a strong assumption. A tiny frequency error accumulated over $1000\pi$ can spoil a revival. The finite binary discrimination bound does not automatically exclude all nearby uncontrolled apparatuses. The interaction we chose is one explanation of a failed revival. It is not uniquely selected by a minus event. The general lesson survives with $r$ sites and the product of $r$ excited projections. An effect can first appear in experiments using all $r$ sites, however precisely all smaller subsets are tested.
