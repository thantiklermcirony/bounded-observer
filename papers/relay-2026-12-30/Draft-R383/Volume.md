# How much of the field must a reader touch?

**Daniel John Murray · Bounded Observer · R383 · 29 December 2026**

[Field](Waves.md) · [Matching construction](Parity.md) · [Finite checks](volume.py) · [Output](volume.txt) · [Formal steps](Volume.lean) · [Reports](Volume-log.txt)

**Answer for the specified port.** For fixed contrast on the wave time, under the same per-site strength scaling as the coherent parity test, any controller needs access to order $L^3$ sites of an $L^3$ field on time average. The parity test attains this order. The lower bound allows entangled controls, changing which sites are contacted, memory and adaptive decisions. It is conditional on the coupling, product launch and strength budget stated below. The reader need not touch every site and no optimal prefactor is claimed.

There are two versions. On the original weakly pinned field the volume bound holds for patterns with zero mean, including the parity experiment. On a second, more strongly oriented background it holds for all patterns. For unbalanced contact on the original field [Turn](Turn.md) attains the second exponent derived below.

## 1. A common observation port

The medium is either the fast or slow system in Parity, initially in its stated ground preparation, independent of the controller. The controller starts in the same state under both hypotheses and can include all clocks, batteries and ancillary systems. It sees the medium only through

$$
 V(t)=\sum_i C_i\otimes B_i(t).
$$

Here $C_i=\eta_i X_i$ on the fast field, or $\gamma Z_i/\sqrt{2c_N}$ on the slow field. The Hermitian $B_i$ are arbitrary common controller operators. Give the controller arbitrary common free dynamics, including coherent feedback and common instantaneous gates on its own registers. Include all outcome registers and allow final processing of them, but no separate measurement of the medium or preloaded information about its identity. Conditional contacts are priced by the operator norms on the controller space. A coherent superposition of locations can count as many contacts. All drive or timing instructions must be the same under the alternatives.

Define $`b(t)^2=\sum_i\|B_i(t)\|^2`$. Write $\Omega$ for the purified preparation of the medium, $\alpha(t)$ for the purified free controller state and $G_{ij}=\langle C_i\Omega,C_j\Omega\rangle$. The $C_i$ commute with each other in each field, so this is real symmetric. Their means vanish. In a balanced experiment $\sum_i B_i(t)\alpha(t)=0$ along the free trajectory. It is enough that the sum annihilate this trajectory even if it acts on other states. For Parity the $Z_i^{\rm ctl}$ all act identically on the two-word subspace and $\sum f_i=0$.

Suppose $`G\le V_*I`$ on all site vectors, or on zero-mean vectors in the balanced experiment. Then

```math
 \|V(t)(\Omega\otimes\alpha(t))\|^2
 =\sum_{ij}G_{ij}\langle B_i(t)\alpha(t),B_j(t)\alpha(t)\rangle
 \le V_* b(t)^2 .
```

Use the scalar quadratic bound on each controller coordinate, splitting real and imaginary parts. No joint eigenbasis for the controller operators is needed. Duhamel comparison with the uncoupled evolution bounds the vector error by $`\sqrt{V_*}\int b(t)dt`$. Only the **free** trajectory enters this inequality. The medium's free phase or its purifying reference can be removed separately in each model.

For any event in the controller records, denote its probabilities by $P_F,P_S$. The uncoupled probability is common. Apply the square root of the event's positive operator to each vector before using the triangle inequality. This gives

```math
 \left|\sqrt{P_F}-\sqrt{P_S}\right|\le
 (\sqrt{V_F}+\sqrt{V_S})\int_0^T b(t)\,dt. \tag{1}
```

The same bound holds for events defined from all outcomes including failures. It need not hold for a probability divided by the chance of a rare postselection. Measurements during the run can be included as common dilations. Any interaction with the medium must still be charged.

## 2. Two choices of background

On the slow field $G$ is $\gamma^2/2$ times projection off the constant vector, so $V_S=1/2$ suffices. On the fast field let $a=512\cdot513$. From (1)–(3) in Waves, in the ground limit the variance of **any** normalized zero-mean pattern is bounded by

```math
 V_\perp=\tfrac12\sqrt{13a\,L^2/16}=\sqrt{13a}\,L/8 .
```

The Laplacian inverse on this subspace has norm at most $L^2/16$. The double commutator for a general unit vector is bounded by $12a+hS\le13a$. These arguments do not require a Fourier basis for the controller. Translation symmetry of the two-point function separates the constant subspace, since translation combined with a spin rotation preserves the prepared field.

For the normalized constant mode use the transverse susceptibility $m/h\le S/h$, giving $V_0\le\sqrt{13aS/h}/2$. The original field $h=2S/L^{11/2}$ therefore has $`V_0\le\sqrt{13a}\,L^{11/4}/(2\sqrt2)`$. It is unsafe to price this mode as if it were one of the others.

For the **second version** choose

$$
 h'=S/(64L^2) .
$$

All numerical bounds on the pinned response in Waves sections 1–5 and the pinned parity result remain valid. Indeed $\sqrt{2S/h'}/L^3=\sqrt{128}/L^2\le1/\sqrt2$, $12a+h'S\le13a$, and $h'S/(a\min(p,q))\le1/1024$. Those are the three bounds on pinning used in those proofs. Now $`V_0\le4\sqrt{13a}\,L=32 V_\perp`$. The price is important. The selecting field per site vanishes with size but the total norm of the bias grows as $S^2L/64$. The previous argument for removing it after preparation does not apply.

## 3. Matching orders at the parity experiment's budget

Let $M(t)$ count the sites with nonzero contact and $\bar M$ its time average. Impose the common bounds

```math
 \|B_i(t)\|\le \kappa/L^3,\qquad T\le \tau L,\qquad
 \kappa=0.1\sqrt2\,(2\pi)^{3/2}(12a)^{1/4},\qquad
 \tau=2.62/(4\sqrt{10a}).
```

The parity reader obeys both. Use $`\|f\|_\infty=\sqrt{2/L^3}`$, $16/L^2\le p\le(2\pi/L)^2$ and $10\le q\le12$. By Cauchy-Schwarz, $\int b(t)dt\le\kappa\tau\sqrt{\bar M}/L^2$. Substitute in (1), using $L\ge4$. The square-root contrast is at most

```math
 \begin{cases}
 0.59\sqrt{\bar M/L^3} & \text{balanced, either background},\\
 3.28\sqrt{\bar M/L^3} & \text{unrestricted, second background}.
 \end{cases} \tag{2}
```

For the negative parity event the contrast is larger than $\sqrt{0.00225}-\sqrt{0.000031}>0.0418$. Thus to match even that guaranteed contrast, a balanced controller requires $\bar M/L^3>0.005$, and an unrestricted controller on the second background requires $\bar M/L^3>0.00016$. The specific coefficients are loose. What matches is the growth with volume. The parity experiment uses at most $L^3$ simultaneous sites and a linear waiting time. A fixed number of independent repetitions changes constants, not the order. The result remains conditional on the specified per-site envelope.

For unrestricted contacts on the **original** background, separate the constant component in the vector comparison. At each time its amplitude costs at most $`\sqrt{V_0/L^3}\,\|\sum B_i(t)\alpha(t)\|`$. The extra contribution to (2)'s first line is at most

$$
 \kappa\tau\left(\frac{\sqrt{13a}}{2\sqrt2}\right)^{1/2}\bar M/L^{17/8}.
$$

Thus at least order $L^{17/8}$ contacts on average are necessary there. [Turn](Turn.md) attains this exponent by detecting a collective rotation, which a balanced test excludes. In all three cases the site count measures where a controller can directly perturb or listen through the charged port. Internal information processing and communicating the answer are additional tasks.

## 4. A local source is a different experiment

The one-site perturbation in Waves has strength $g_L=1/(256L^2)$, a different budget. Its unnormalized spatial mean can stay finite. That does not imply a fixed single-shot change in probability. On one medium the distance between the driven and undriven pure-state dilations is at most $g_L S t=O(L^{-1})$ by unitary comparison on the wave time. An extensive reading has growing range and can have growing noise. Even a collective measurement on $m$ independently prepared copies has trace distance at most $`\sqrt m\,g_LSt`$ by the product overlap bound. Hence at least order $L^2$ independent preparations are needed for a fixed success advantage in **that drive-on versus drive-off test**. This last statement is about copies at the end of the drive, without coherent multiplication of the exposure time.

A small reader with stronger couplings, direct access to other observables or knowledge encoded in the initial state falls outside (2). The result identifies which resource a claimed shortcut must change.

[Volume.lean](Volume.lean) checks coordinate lifting, contrast from a common blank, scalar scaling, the balanced fraction and one pin inequality. [volume.py](volume.py) checks 96 evolution intervals with matrix-valued couplings, 24 contrasting events and the alternative field inequalities at 301 sizes. The general operator estimates are written work. The numerical examples do not test a physical field.
