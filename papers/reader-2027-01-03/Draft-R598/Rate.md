# The price of keeping the whole phase record

**R598 · Matching inverse-size bounds for recovery in the projected model**

[Construction](Many.md) · [Numerical bounds](charge.txt) · [Supporting Lean](Charge.lean) · [Sparse implementation](Sparse.md)

An observer asking which of six labels occurred has a different task from an observer keeping a record that can still interfere in a later experiment. Here the latter task has a provable rate. The homogeneous material couples to the very total that carries the signal. Even an arbitrarily complicated arrangement of that total cannot conceal its value from the uniform motion. Distributing it coherently across many arrangements controls the additional loss from the spatial waves.

## 1. The operational requirement

Use the [R595 register](../Draft-R595/Spectrum.md) with centered levels $x$ and nominal probabilities $p_x$. There are $N=10^6r$ slices. Let $X|x\rangle=x|x\rangle$ and let $Y$ be the sum of the centered cell levels. Require an isometric encoder $V$ to reproduce the response to a spatially uniform phase of any strength near zero, with the same calibration,
$$
 e^{-iuY}V=V e^{-iuX}.
$$
Differentiating at zero gives $YV=VX$. Taking a matrix element shows that every word supporting $V|x\rangle$ must have total exactly $x$. Conversely this total condition gives the equation at every $u$. If only rays are compared there can be a common offset. We fix the zero as part of the calibration. Agreement at a finite list of phases alone would not impose this condition.

Each classical gas preparation $j$ writes the ideal uniform phase $U_j=\exp(-i\Omega S_j X)$. Use the [R596 homogeneous quantum evolution](../Draft-R596/Limit.md) composed with the [R597 spatial channel](../Draft-R597/Band.md) on $[4,32]$, with or without $[2,2.001)$. Use the independent isotropic launch. The spatial channel preserves the level strings. The homogeneous interaction on any entire encoded level $x$ has the **same environmental packet** $\phi_{j,N}(x)$, after removing its ideal phase. No monitoring of these packets or controls during writing are allowed. Pure ancillary registers unaffected by the write may be included.

Test the record against a reference kept outside the channel, with input $\sum_x\sqrt{p_x}|x\rangle_R |x\rangle$. The score $F_{e,j}$ is the final probability of the projector onto its ideally phase-shifted version after recovery. The reference is a mathematical test of interference. The receiver has no access to it. Denote the infimum of $\max_j(1-F_{e,j})$ over all such encoders and all common trace-preserving quantum recoveries by $L_N$.

**Theorem.** Under the assumptions above, including the nonlinear homogeneous ordering and its packet expansion in R596,
$$
 \boxed{\quad 0.6039 < \liminf_{N\to\infty} N L_N
 \ \le\ \limsup_{N\to\infty} N L_N \ \le 5500000 .\quad}
$$
The power of $N$ is fixed. There is a large unresolved gap between the constants. This theorem is about preserving a calibrated phase record, including reference correlations. It does not give a positive lower bound on the cost of just reporting a gas label.

For context, covariant codes and approximate correction have a substantial literature, including [Faist et al.](https://arxiv.org/abs/1902.07714) and [Liu and Zhou](https://arxiv.org/abs/2111.06360). Here both sides use the same material generator and projected dynamics. We make no claim to priority for the scaling law.

## 2. An inaccessible packet limits every recovery

Fix one label and omit $j$. The spatial channel and any recovery can be dilated by an isometry. For each $x$ the joint output, stripping off the ideal phase, has form
$$
 |\phi_N(x)\rangle\otimes |\psi_x\rangle ,
$$
with the first factor inaccessible and the second including the decoder's registers and other discarded degrees of freedom. This factorization follows from the uniform total condition and independence of the initial factors. It allows arbitrary superpositions inside a fixed-total subspace. Project the decoded part of $|\psi_x\rangle$ onto $|x\rangle$, leaving a vector $w_x$ of norm at most one. Taking the ideal reference projection exactly gives

```math
 F_e=\left\|\sum_x p_x\phi_N(x)\otimes w_x\right\|^2
 \le\sum_{x,x'}p_xp_{x'}|\langle\phi_N(x'),\phi_N(x)\rangle|.
```

No restriction to diagonal corrections is involved. Even a recovery told the gas label satisfies the bound. The argument applies to any inaccessible factor controlled solely by the total. [Sparse](Sparse.md) uses a nonzero spatial frequency in the same role.

For the tangent homogeneous packet the modulus is exactly $e^{-C(x-x')^2/N}$. For any upper bound $L$ on $C(x-x')^2$, the loss is at least

```math
 \frac{2 C\,\mathrm{Var}_p X}{N+L}.
```

Use $1-e^{-a/N}\ge a/(N+a)$ and sum over two independent levels. [Lean](Charge.lean) checks the resulting finite inequality from a supplied entrywise bound. This finite tangent estimate alone does not transfer to the uncut model.

## 3. Why the lower rate survives nonlinear homogeneous motion

Take $h=1/(\Omega N)$ and $`d_x=\sqrt{\Omega/N}\,x`$. Unlike a fluctuating sum of many independent levels, here $d_x$ is uniformly $O(N^{-1/2})$. Use [R596 section 3](../Draft-R596/Limit.md#3-why-the-leading-error-survives-the-full-square-root). Its residual estimate before averaging is $O(h)$ uniformly on this bounded set, with $\Phi_3$ and its derivative bounded. Thus in the same moving frame

```math
 \phi_N(x)=\Phi_2(0)+N^{-1/2}\left[\sqrt{\Omega}\,x\Phi_2'(0)
 +\Omega^{-1/2}\Phi_3(0)\right]+O(N^{-1}).
```

The reference vector $v=\Phi_2(0)$ is normalized. The quadratic displacement formula gives $\langle v,\Phi_2'(0)\rangle=0$ by centering, and $`\|\Phi_2'(0)\|^2=\ell^T R\ell/2=2C/\Omega`$ for covariance $R/2$ in scaled coordinates. This includes a fixed Gaussian purification when needed. The correction involving $\Phi_3(0)$ is common to every $x$.

For two normalized vectors $a,b$, $`1-|\langle a,b\rangle|^2=\|(I-|a\rangle\langle a|)(b-a)\|^2`$. Use the expansion in the difference. Replacing the projector by that at $v$ changes the projected difference by $O(N^{-1})$. Divide by $1+|\langle a,b\rangle|$ to obtain
$$
 1-|\langle\phi_N(x'),\phi_N(x)\rangle|
 = C(x-x')^2/N+O(N^{-3/2}).
$$
The small remainder is independent of the encoder because each packet depends only on the fixed finite list of totals. The preceding projection bound gives $`\liminf N(1-F_{e,j})\ge2 C_j\mathrm{Var}_p X`$ for every sequence of encoders and recoveries. The [certificates](../Draft-R596/bounds.txt) give $C_j>501$ for every isotropic input and $`\mathrm{Var}_p X>0.0006027`$.

Even if a different **fixed common** Gaussian covariance is used for the homogeneous motion, the two extreme response rows have absolute symplectic pairing above 10.33. Their two variances obey $C_+ C_-\ge(10.33)^2$ by the covariance uncertainty inequality in R596. Thus the worst limiting loss coefficient is above 0.0124. We have not established this for a sequence of increasingly squeezed packets, a covariance chosen separately by label or an initial packet correlated with the register.

## 4. Achievability

Use the four-slice blocks and common decoder in [Many](Many.md). The encoder preserves the total exactly. For $N\ge4\cdot10^8$, $M=N/4$ and $\mathbb E n^2<20200000$, the spatial contribution to the root of the failure is at most $.26\sqrt{\mathbb E n^2/M}$. Here $`x=h_*n`$ with $`h_*=17.56406/3200000`$. The homogeneous packet can be included in the reference during the spatial comparison. The decoder uses neither the packet nor the value of the signal.

For the purified homogeneous tangent test use $1-e^{-a}\cos b\le a+b^2/2$ with $a=C_j(x-x')^2/N$, $b=\Lambda_j(x^2-x'^2)/N$. For $x_{\max}=17.56406/320$ the resulting upper bound on the **combined** root failure is

```math
 .26\sqrt{\mathbb E n^2/M}+
 \sqrt{1008\,\mathrm{Var}_p X/N+x_{\max}^4(51041/N)^2}+4.2/\sqrt N .
```

Indeed the distance between the spatially corrected joint state and the desired one with a common discarded factor obeys the first term by the adjacent-sector proof. The last term is the [finite nonlinear norm estimate](../Draft-R597/Local.md#3-tightening-the-finite-nonlinear-comparison), applicable since the net shift is $x/N$ regardless of the number of strings. Orthogonality of the encoded alternatives gives the required moment bounds even with a reference. For an unreferenced ideal waveform use the same inequality. For a nominal six-label decision also add the calibration amplitude $3\cdot10^{-12}$.

The [rational check](charge.py) bounds the squared expression by $5500000/N$. For instance $N=224000000000$ suffices for a nominal decision bound below 25 per million. The asymptotic order refers to entanglement infidelity without the added calibration tolerance. No claim about practical performance at this size follows.

## 5. What is really doing the work?

The lower rate uses total-dependent environmental motion and the ability to compare relative phases. The upper rate additionally uses a finite alphabet, unlimited coherent control on the register, the calculated spatial bounds and the assumed separation of the two channels. The argument does not derive these premises from finite memory alone. A device that measures the discarded motion, a different source law or a code required to preserve only six classical alternatives need not obey this optimization problem.
