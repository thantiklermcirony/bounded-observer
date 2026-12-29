# When is it better to look at fewer clocks?

**Daniel John Murray · R394 · Main result for fixed hardware · 29 December 2026**

[Guide](README.md) · [Numerical checks](pairs.py) · [Log](pairs.txt) · [Supporting Lean](Pairs.lean) · [Analogous graph problem](Spread.md)

Suppose every clock comes with a single memory bit and only its own bit can touch it. Give the observer a fixed total interaction strength and a deadline. Should every clock be coupled equally? For short deadlines that strategy wastes most of the opportunity. There is an exact angle at which to stop spending time on one pair and start spending it on the next. Randomizing **which** pairs receive that much attention lets even a single local read enforce the optimal price against arbitrary alternative dynamics on the clocks.

The strongest conclusion here is conditional. The quantum law, the reference motion, the preparation, access to matched pairs and the ability to choose an inspection time are inputs. The theorem draws a precise boundary around what such an observer can learn.

## 1. Problem and result

Use thermal units and natural logs. A source of $n$ qubits starts tracial. Its reference generator is $A_0=-G\sum Z_{S_i}$ with $G>0$ and Pauli sign $Z$. Compare any Hermitian $A$ on the same source space. Its initial excess free energy is

```math
 C(A)=D(I/2^n\Vert e^{-A}/\mathrm{Tr}\,e^{-A}).
```

Give the reader $n$ qubits starting in a product independent of the source, each with Bloch length at most $p\in[0,1]$. Its free generator is $B=-G\sum Z_{R_i}$. The run has one fixed generator
$$
 A+B+\sum_i K_i,\qquad K_i\text{ supported on }(S_i,R_i),
 \qquad \sum_i\mathrm{osc}(K_i)/2\le\eta .
$$
Oscillation is largest minus smallest eigenvalue. Disjoint supports make this exactly the norm of the total addition after centering its spectrum. The constant $\eta>0$ is independent of $n$. There is no change of settings during a run. Choose a time $t\le T_n$ with $\log(1+T_n)=o(n)$ and let $\eta T_n/n\to a\in[0,\infty]$.

A sequence passes if its maximum final probability discrepancy from the reference tends to zero. Use identical designs for both installations. The theorem holds both for arbitrary joint final measurements and when one may only read **one matched pair** per launch. Randomized settings are independent of the source. The test compares probabilities, so estimating them can require repeated preparations.

Define $`\theta_*\in(\pi/4,\pi/2)`$ by $`\tan\theta_*=2\theta_*`$. Put

```math
 F(x)=\begin{cases}
 x\sin^2(\theta_*)/\theta_* & 0\le x\le\theta_* ,\\
 \sin^2 x & \theta_*<x<\pi/2 ,\\
 1 & x\ge\pi/2 ,
 \end{cases}
 \quad I(q)=\tfrac12[(1+q)\log(1+q)+(1-q)\log(1-q)].
```

Use $0\log0=0$ and $F(\infty)=1$. The angle is about $1.16556$ radians. Then

```math
 \boxed{\displaystyle
 \inf_{\rm passing}\liminf_{n\to\infty} C(A_n)/n
 = Gq_*-I(q_*),\qquad q_*=\min\{\tanh G,\ pF(a)\}.} \tag{1}
```

The right side is $R_G(I(pF(a)))$ in [R393](../Draft-R393/Inside.md). An explicit rival attains the limit. At $p=\tanh G$ the witnessing reader can be started in its own Gibbs state and the only bare preparation expense is the source's. The full interaction changes the initial joint price by at most $2\eta$. Preparation of the wiring, randomness between trials, the terminal clock and recording the answer are outside this price.

## 2. An upper limit on what any pairing can reach

Write $c_i=\mathrm{osc}(K_i)/2$ and $`g(x)=\sin^2(\min\{x,\pi/2\})`$. In the reference, the source magnetization at site $i$ has magnitude at most $p g(tc_i)$. To see this, split the reader bit into a mixture of a tracial bit and a pure state with weight its Bloch length. On the former component the pair stays tracial. On the latter, average over the two source signs. The expectation of $Z$ becomes the probability of switching from minus to plus minus the reverse probability. Each transition probability is bounded by $g(tc_i)$. In fact, starting in one sign sector, for probability $y$ in the opposite sector the Schrödinger equation gives $|\dot y|\le2c_i\sqrt{y(1-y)}$, since only the off-diagonal block transfers population. Integrate first away from the endpoints, then take limits, to bound $\arcsin\sqrt y$ by $tc_i$ until first saturation.

The ratio $\sin^2 x/x$ increases then decreases on $(0,\pi/2]$. Its derivative has the sign of $2x-\tan x$, which has exactly one interior zero since its derivative decreases from one to $-\infty$. The curve is concave after $\pi/4$, and the tangent at $`\theta_*`$ meets the origin. Thus $F$ is a concave majorant of $g$. Jensen bounds the absolute mean sign per site at every time by
$$
 u_n=p F(\eta T_n/n).
$$
The reference state stays product **across pairs**. Measuring the sign sum $S=\sum Z_{S_i}$ gives independent signs, so the weight of $|S|>n(u_n+\epsilon)$ is at most $2e^{-n\epsilon^2/2}$.

Put $H_n=\log(n+1)+\log(1+T_n)$ and $\epsilon_n=(H_n/n)^{1/4}$. Modify the reference to

```math
 A_{\rm cut}=-GS+G(|S|-n\min(1,u_n+\epsilon_n))_+.
```

On any purification the norm of the difference applied along the reference evolution is at most $`Gn\sqrt2\, e^{-n\epsilon_n^2/4}`$, or zero at the cap. Integrate the variation-of-constants identity to bound all final measurement discrepancies by this quantity times $T_n$, tending to zero. This proof allows the rival to produce entanglement between arbitrary pairs. Independence is used only on the **reference** trajectory.

Under the tracial input the correction has mean at most $G\sqrt n$. The fraction of words of sign density $x$ is between $e^{-nI(x)}/(n+1)$ and $e^{-nI(x)}$. Taking the largest term in the partition function up to a factor $n+1$ gives the limiting price

```math
 \max_{|x|\le1}\{Gx-G(|x|-pF(a))_+-I(x)\}=Gq_*-I(q_*).
```

This proves the upper direction without any test-specific fitting.

## 3. Reaching the boundary

Take reader bits $\omega_r=(I+rZ)/2$ with $`0<r\le p`$, $r<1$. On a uniformly chosen subset $X$ of size $k$ use
$$
 K_i=(\theta/t) O_i,\qquad O_i=(X_{S_i}X_{R_i}+Y_{S_i}Y_{R_i})/2 ,
$$
with Pauli matrices $X_i,Y_i$ and zero coupling elsewhere. Require $k\theta\le\eta t$. Each active word $01$ or $10$ exchanges with the other with probability $\sin^2\theta$, since the reference bare energy is constant in that subspace. Let $u=r\sin^2\theta$ and $q=ku/n$. At the reference stop the source bits on the chosen subset are $\omega_u$, the rest tracial. The mean reader sign has fallen from $r$ to $r-q$. The mean interaction remains zero.

At $t=T_n$ choose any $x_n\le\min(\eta T_n/n,\pi/2)$. Below the tangent use $`\theta=\theta_*`$ and $`k=\lfloor nx_n/\theta_*\rfloor`$. Otherwise use $k=n$ and $\theta=x_n$. This reaches $q=rF(x_n)+O(1/n)$. Choose $x_n$ so $`rF(x_n)=\min\{rF(\eta T_n/n),\tanh G\}`$ by continuity. When $p=1$ take fixed $r<1$ and approach one after the size limit. Zero time, zero polarization or zero limiting exposure only requires the nonnegative lower bound.

## 4. How a single local read can enforce a global price

Write $\sigma_X,\rho_X$ for final joint states of reference and rival at setting $X$. Use bars on their source reductions averaged over the random subset. Write $\Delta$ for rival expectation minus reference expectation, including this average. Let $U_{Xi}$ be the ideal local pair evolution and $L_{Xi}=U_{Xi}Z_{R_i}U_{Xi}^\dagger$. Put $`h_y=\mathrm{atanh}\,y`$. For a uniformly chosen pair, use the Hermitian observable
$$
 W_{Xi}=h_r L_{Xi}-G Z_{R_i}-h_q Z_{S_i}+K_i .
$$
Its norm is at most $M=h_r+G+h_q+\eta$. Return success with effect $(I+W_{Xi}/M)/2$. If the success probabilities are $P_A,P_0$, then for **every** rival
$$
 \boxed{\displaystyle C(A)/n\ \ge\
 Gq-I(q)+2M(P_A-P_0)-\ell/n.} \tag{2}
$$
One can use $\ell=\log(n+1)$, or $\ell=0$ for $k=0,n$. The reference probability follows from $\langle W\rangle_0=h_r r-G(r-q)-h_q q$. This is a test fixed independently of the rival. No feedback after seeing a result is required.

**Proof.** The two joint states for a given setting have equal entropy, by the common preparation and unitarity. The reference is a product over pairs with log density equal up to a scalar to $h_r\sum_i L_{Xi}$. Thus
$$
 \mathbb E_X D(\rho_X\Vert\sigma_X)=-h_r\Delta\langle\sum_i L_{Xi}\rangle .
$$
For the reference source average,
$$
 \bar\sigma_S\le e^\ell \omega_q^{\otimes n}.
$$
Indeed choose each pair independently with probability $k/n$. Its unconditional source output is the product on the right without the factor. The probability of exactly $k$ choices is at least $1/(n+1)$ because $k$ is a mode. Conditioning on that event yields precisely $\bar\sigma_S$. One can use minus the log of the actual event probability for $\ell$.

By monotonicity of the logarithm and [data processing of relative entropy](https://arxiv.org/abs/quant-ph/0604206) under forgetting both reader and classical setting,
$$
 D(\bar\rho_S\Vert\omega_q^{\otimes n})\le
 \ell+\mathbb E_X D(\rho_X\Vert\sigma_X).
$$
The log comparison here is between diagonal matrices. Expanding against the tracial state $U=I/2^n$ gives
$$
 D(\bar\rho_S\Vert U)
 \le nI(q)+h_q\Delta\langle\sum Z_{S_i}\rangle
     +\ell-h_r\Delta\langle\sum L_{Xi}\rangle .
$$
The **same** unknown $A$ must explain every choice of subset. Subtract the nonnegative $D(\bar\rho_S\Vert\tau_A)$ from $C(A)$. The resulting expression is the average source energy drop minus $D(\bar\rho_S\Vert U)$. Energy conservation gives the drop exactly as $Gnq+\Delta\langle B+\sum K_i\rangle$. Substitution gives (2). Including the interaction in the measurement removes any residual energy correction.

This use of the **averaged** final source is crucial. Charging the entropy separately at each setting would cost $kI(u)$ in the ideal final state. The leading cost after mixing is just $nI(ku/n)$, strictly smaller at interior fractions and $u>0$. The external random setting resources remain explicit. Passing all single-pair tests forces the discrepancy in (2) to vanish. The construction of section 3 proves (1).

## 5. Interpretation and limits

For any fixed threshold $q_0$ below $pF(a)$, even when the price has saturated, one can select $q>q_0$. For the rival $`-GS+G(|S|-n q_0)_+`$ the mean initial energy is at most $G\sqrt n$ and the minimum is $-Gnq_0$. Conservation bounds the energy deposited in $B+K$ by $G(nq_0+\sqrt n)$. The reference deposits $Gnq$. Measuring the bounded average of $-GZ_{R_i}+K_i$ therefore gives nonvanishing contrast. Above $pF(a)$ the proof of section 2 gives invisibility. [Spread, section 7](Spread.md) treats the fluctuation scale at equality for global readout at full transfer.

Two extensions have short proofs.

* At $p=1$ the upper bound permits arbitrary correlated reader states. For each pair the induced effects on its reader for either source sign are bounded by $(1+g(tc_i))I/2$ in operator order, since the bound holds for every pure reader input. Hence the moment-generating operator for either signed sum at parameter $v>0$ is bounded by $\prod_i(\cosh v+g(tc_i)\sinh v)I$. These are independent biased-sign bounds and yield exactly the same tail inequality. This argument does not replace the product hypothesis at intermediate $p$.
* If $\eta$ grows at most linearly with $n$, weight the inspected pairs proportionally to $`M_i=h_r+G+h_q+\|K_i\|`$, normalizing each effect by its own $M_i$. Then (2) uses $M=\sum M_i/n$, still bounded at fixed $r$. The same proof applies when $\eta T_n/n$ has a limit.

The setup allows a calibrated final pair measurement, including the source bit. The curve for a terminal measurement on the reader alone remains open here. The geometry is a list of matched pairs supplied in advance. A rival which changes with the setting, or a timing device with unknown errors, would need a new analysis.

For comparison, [Campaioli and collaborators](https://arxiv.org/abs/1612.04991) study interaction order and charging power. Here the quantity optimized is the cheapest law still observationally consistent with a specified reference. An even correction to a rare sign tail supplies the upper bound. A local observable certifies the lower bound even when the rival couples all signs. No historical priority is claimed.

## 6. A finite test with local Pauli measurements

Take $n=64$, $G=\eta=1$, $t=32$, $r=\tanh1$, $k=27$, $`\theta=\theta_*`$, and $j=\theta/t$. Each launch has 64 source qubits plus 64 reader qubits. Randomly select exactly 27 of the 64 pairs with equal subset probabilities. The total added half-width is $27j<1$. Use $s=\sin^2\theta$, $f=k/n$, $u=rs$, $q=fu$ and $`h_q=\mathrm{atanh}\,q`$. In the sign basis the active observable expands to
$$
 W=-Gs Z_R+(Gs-h_q) Z_S+
 \tfrac{G}{2}\sin(2\theta)(Y_S X_R-X_S Y_R)
 +\tfrac j2(X_S X_R+Y_S Y_R).
$$
An idle pair uses $-h_q Z_S$. This follows by conjugating $Z_R$ in the two-dimensional exchange subspace. For each subset, list the signed coefficients across all pairs. Choose **one** term with probability proportional to the absolute coefficient, measure its one or two Pauli factors and return success when their product times the coefficient's sign is positive. This realizes (2) with
$$
 M=f[Gs+|Gs-h_q|+G|\sin(2\theta)|+j]+(1-f)h_q .
$$

Use the smallest diagonal comparison factor in section 4. A word with $a$ plus signs has a ratio to its independent comparison probability that depends only on $a$, so
$$
 e^\ell=\max_{a=0,\ldots,n}
 \frac{\sum_{x=0}^k\binom ax\binom{n-a}{k-x}
     (1+u)^x(1-u)^{k-x}}
 {\binom nk(1+q)^a(1-q)^{n-a}} .
$$
Invalid binomial coefficients are zero. The maximum occurs at 40 plus signs and $\ell\approx0.0577801$. The numerical results are $M\approx1.07716$ and $q\approx0.27136$. This gives the following decision rule.

* The reference succeeds with probability about **0.59090**. By (2), any rival with $C(A)/n\le0.10$ succeeds with probability at most **0.52909**. For example the even correction $`G(|S|-4)_+`$ to $A_0$ gives price about $0.09600$ per site, within that class. The cut at eight gives $0.12059$ and lies outside.
* Allow up to **0.005 absolute probability error** on either side for all deviations from the model, including timing and measurement. In 8,192 independent launches require **at least 4,587 successes** to reject the low-price class. The two one-sided Hoeffding bounds using unrounded values are below $1.8\times10^{-5}$ each. Intermediate laws have no guarantee. The systematic error allowance and the independent resets need external justification.

The [script](pairs.py) checks the Pauli identity, the 65 ratios, the reference probability, the decision rule and four cut prices. Small full-matrix checks through four pairs test the entropy comparison and the certificate for 225 setting and generator combinations. The 128-qubit proposal uses analytic reductions. No 128-qubit matrix was evolved. There are no experimental results. Passing this test would support a conditional lower bound on the preparation price, leaving many physical models possible.
