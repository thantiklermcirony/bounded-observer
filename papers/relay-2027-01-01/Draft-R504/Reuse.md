# When is the returned reference fresh?

[R504 guide](README.md) · [Central argument](Keeper.md)

With one target and one reference of strength $3/5$, the laboratories can identify the hidden label with probability $0.68$ and return the reference in its original state, even conditional on their visible record. An auditor who learns the label and has a perfect comparison pair can still distinguish this return from a fresh one with success $0.596$ under equal priors. **Every protocol with that decision performance and the original reference marginal gives exactly the same audit advantage.**

## Setup

Let $`R=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)`$, $W=R\otimes R$ and $\rho_v=(I+vW)/4$. Given a fair hidden sign $H$, supply one independent reference $\rho_t$, $`0<t\le1`$, and $k\ge1$ independent targets $\rho_{Hs}$, $0\le s\le1$. Allow arbitrary real operations within each laboratory and classical messages, without further shared resources. Keep only the classical record $Y$ and one output pair $C$. All trials count. The label is unavailable to the instrument.

Write $T$ for half the trace norm of a difference of states, and define
$$
D=\mathrm{TV}(P_{Y|+},P_{Y|-})=2P_{\rm guess}(H\mid Y)-1,
\qquad
\Delta=T(\omega_{HYC},\omega_{HY}\otimes\rho_t).
$$
The fresh comparison keeps the actual label and record distribution. Distance $\Delta$ measures distinguishability when both registers can be read. It makes no assertion about discarded systems or a purification.

## Exact marginal return

**Theorem.** Even the single constraint $\mathrm{Tr}(W\omega_C)=t$ implies
$$
\omega_{YC}=\omega_Y\otimes\rho_t,\qquad
\boxed{\ \Delta=\frac{1-t^2}{2t}D\ } .
$$
For $`0<t<1`$ the return is fresh including the label exactly when the record carries no information about its sign.

**Proof.** Use the mixture of sectors $\rho_{\pm1}$ to denote the reference sign by $B$ and the target signs by $X_i$. Write $U=BH$ and $Z_i=BX_i$. Then $B$ has mean $t$ independent of $(U,Z)$, $U$ is fair, and conditional on $U$ the $Z_i$ are independent with mean $sU$.

At fixed $(b,z)$ the input is $\rho_b\otimes_i\rho_{b z_i}$. Partial transposition $\Gamma$ of the whole first laboratory replaces $b$ by $-b$ with $z$ fixed. Each branch is a sum of maps with real product Kraus matrices, so $\Gamma$ on the input commutes through each branch to $\Gamma$ on the output pair. Thus the subnormalized outputs $M_{b,z,y}$ satisfy
$$
M_{-b,z,y}=M_{b,z,y}^{\Gamma}.
$$
Their traces agree, and their $W$ expectations have opposite signs. For the purpose of a final $W$ measurement its outcome can therefore be represented as $BJ$, where the joint kernel for $(Y,J)$ depends on $Z$ alone. Since $B$ is independent of this kernel, the returned mean is $`t\,\mathbb E J`$. Equality forces $J=+1$ almost surely.

Consequently each $M=M_{b,z,y}$ of positive probability is supported on the $W=b$ sector, while $M^\Gamma$ is positive and supported on $W=-b$. For any real symmetric two-rebit matrix $M$,
$$
M-M^\Gamma=\mathrm{Tr}(WM)W/2,
$$
since $R$ spans the skew two-by-two matrices. Compressing this identity onto the $b$ sector yields $M=\mathrm{Tr}(M)\rho_b$. This establishes the full density claim without assuming a final randomization.

Write $P(Y=y\mid U=u)=a_y+u d_y$. Given $H=h$, the probability of $y$ and the unnormalized $W$ expectation in that branch are
$$
p_{hy}=a_y+htd_y,\qquad q_{hy}=t a_y+h d_y .
$$
The output block is $(p_{hy}I+q_{hy}W)/4$. Averaging over $h$ gives $a_y\rho_t$. Comparing each block with $p_{hy}\rho_t$ gives
$$
\Delta=\tfrac14\sum_{h,y}|q_{hy}-tp_{hy}|=\tfrac{1-t^2}2\sum_y|d_y|,\qquad
D=t\sum_y|d_y|.
$$

To attain the full interval $0\le D\le t S$, put $S=\mathrm{TV}(P_{Z|U=+},P_{Z|U=-})$. The upper endpoint follows by data processing. Both laboratories measure their commuting local $R_0 R_i$ signs, with index zero the reference. Multiplying the replies reveals $Z_i$ and commutation with $W$ on pair zero preserves its sign. Randomly erasing the record interpolates to zero. At $t=1$ there is no gap. At $t=0$ the mean constraint loses force and $D=0$ always. For example, direct comparison with the whole record retained then gives $\Delta=S/2$, while ignoring everything gives zero.

## What can reveal the difference?

* With $Y$ alone, the returned pair is exactly independent. With $H,Y$ but no extra pair, real local measurements still cannot distinguish the conditional $\rho_v$ states, since real product effects are orthogonal to $W$.
* With $H,Y$ and an independent calibrated $\rho_r$ pair, $0\le r\le1$, measuring the relative sign gives total variation $r\Delta$. No permitted test can improve this because the two sector signs up to simultaneous reversal are exhausted by their product. **A further target $\rho_{Hr}$ from the same task gives the same distance even without revealing $H$** since its factor $hr$ cancels the $h$ in $q_{hy}-tp_{hy}$. These probes are supplied only during the audit.
* For a vector of labels with a prior invariant under simultaneous reversal and targets with the corresponding signs, condition on each unordered pair $`\{h,-h\}`$. The mean on each such pair is at most $t$, so exact return forces equality separately. Hence $\Delta=(1-t^2)\mathbb E_h \mathrm{TV}(P_{Y|h},P_{Y|-h})/(2t)$. Information about relative labels can survive exact freshness. In two separate fair tasks using direct comparisons with the same reference, both guesses are wrong with probability $(1-2st+s^2)/4$. At $s=t=3/5$ this is $0.16$, versus $0.1024$ with independent references.

## Allowing a small change of the reference

Fix $D=tL$ with $0\le L\le S$. Write $\eta(z)=\mathbb E[U\mid Z=z]$, so $S=\mathbb E|\eta|$. Let $F(f)$ be the integral of $|\eta|$ over its largest $f$ probability mass, taking a fraction of a tied group as needed. Put $A=(1-t^2)L/2$. Under $T(\omega_C,\rho_t)\le\epsilon$ the minimum joint distance is

```math
\boxed{\ \Delta_{\min}=\max\{tf,A-F(f)\},\quad
f=\min\{\epsilon/t,f_*\},\quad t f_*+F(f_*)=A.\ }
```

The budget applies to the prior-averaged return. Only the declared record is tested, so the instrument can discard intermediate outcomes.

**Lower bound.** In the kernel above let $f=P(J=-1)$. Testing $W$ gives $\epsilon\ge tf$ and $\Delta\ge tf$. Let $G(Y)$ be an optimal binary guess with $\mathbb E[GH]=D$, hence $\mathbb E[GU]=L$. Testing $GHW$ gives

```math
2\Delta\ \ge\ \mathbb E[GUJ]-tD
=(1-t^2)L-2\mathbb E[GU\,1_{J=-1}]
\ \ge\ 2A-2F(f).
```

The final inequality follows by conditioning on $Z$. The two bounds cross at the unique $`f_*`$ since $t>0$ and $F(1)=S$. This proves the displayed minimum as a lower bound.

**Attainment.** Read $Z$. On the top mass $f$, chosen symmetrically under reversal, flip $B$ by a reflection on one reference half and report $`Y=\mathrm{sign}\,\eta`$. Else leave the reference alone and report that sign with probability $\alpha=(L-F(f))/(S-F(f))$, reporting a fair coin otherwise. Break ties fairly and set $\alpha=0$ for zero denominator. Since $F(f)\le A\le L\le S$, this is feasible. Keep only $Y$ and the returned pair. Then $\mathbb E[YU]=L$, $\mathbb E[YUJ]=L-2F(f)$ and $\mathbb E J=1-2f$. The state in each sector remains $\rho_{\pm1}$. Reversal symmetry gives

```math
q_{hy}-tp_{hy}=-tf+hy\,[A-F(f)].
```

Thus the joint distance is exactly the larger bound and the marginal distance is $tf$.

For one target $F(f)=sf$, so without a marginal constraint the minimum is $(1-t^2)D/[2(t+s)]$. At $s=t=3/5$ and full decision bias, the minimum falls from $0.192$ to $0.096$. A second target leaves decision success unchanged at $0.68$ but further lowers the unconstrained minimum to about $0.07771$.

## Checks and scope

[Code](reuse.py) and [transcript](reuse.txt) use dyadic matrix products for all 1,168 local readout branches at one through three targets, 540 exact rational checks of the construction, and 432 numerical comparisons to an independent linear program over report and flip kernels. Binary reports suffice for the optimum by compressing any record to a best guess. Run with Python, NumPy and SciPy. These are synthetic tests.

The local parity readout, sector conditioning and perfect-reference replication are precedents in [Douglas, Theorem 4.4 and Lemma 4.5](https://finite.works/papers/complexness/complexness-v1.0.4.pdf#page=7). The distinction between a catalyst's marginal and its correlations is established in other settings, including [Ding, Hu and Fan](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.103.022403). The proof above concerns this particular pair family and label register. No priority claim is made.
