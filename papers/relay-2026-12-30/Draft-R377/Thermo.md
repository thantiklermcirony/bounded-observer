# When does a good forecast witness dissipative dynamics?

**Classical companion to R377 · Written proof for review · 29 December 2026**

[Reproduce the examples](thermo.py) · [Recorded output](thermo.txt)

A stationary sequence can look exactly the same played backwards and still require positive entropy production in **every realization of a specified kind**. Change how the hidden physical states transform under reversal and the *same sequence* can be generated reversibly. A measurable forecast score distinguishes the two cases only when we have independent knowledge of the apparatus.

## 1. What two observed numbers buy

Watch a stationary sequence of counted events, including repeats. The physical reverse of a channel labelled $i$ must carry a known label $\theta i$, with $\theta^2=1$. A passive forecaster using the past assigns probabilities $a$ to the next label $j$. Write

```math
 p=\Pr(j=\theta i),\qquad L=\mathbb E\|a-e_j\|_2^2,\qquad A=1-p-L.
```

Here $i$ labels the current event and $e_j$ is the unit vector at $j$. This is unhalved multiclass Brier loss. The gain $A$ is measured against **half** the loss from always predicting the reversed current label with certainty. For even labels $p$ is simply the repeat rate.

Assume a stationary finite classical Markov jump mechanism, even hidden states under time reversal, a time-independent protocol, and a counting rule closed under reversal. Unmarked transitions can be present, irreversible and individually unknown. There is no assumption of balance for the separate labels or even for their sum. Let $\mathcal E$ denote the relative entropy rate of the fully resolved stationary jump path against its time reverse, divided by the counted event rate. For $A>0$,

```math
 \boxed{\quad \mathcal E \ \ge\ A\log\frac{2(1-p)-L}{L}
 =2A\,\mathrm{atanh}\,\frac{A}{1-p}
 \ \ge\ \frac{2A^2}{1-p}.\quad}
```

The floor is zero for $A\le0$ and infinite for $A>0,L=0$. Logs are natural. Section 4 gives another bound particularly useful at small $p$. Neither is asserted optimal.

An immediate control needs no learned predictor. With $N$ labels the uniform forecast has $L=1-1/N$. Thus $p<1/N$ alone certifies positive path asymmetry in this class. A forecast exploiting a longer past can give a positive witness even when that control fails.

With physically correct reversal, local detailed balance and resolved dissipative channels, $\mathcal E$ is entropy production per counted event in units of $k_B$. With a reversal-respecting projection of a physically resolved model it can instead give a lower bound by relative entropy contraction. Without that thermodynamic identification the result concerns path asymmetry. This prices the mechanism generating the events. It assigns no heat cost to a forecaster, computation, memory, or conscious experience. The proof below is classical and does not transfer this claim to the general noncommuting apparatus in R377.

## 2. A score identity with unmarked motion

Let $D$ be the generator of unmarked jumps on a finite state space. Nonnegative matrices $J_i(x,y)$ give rates for counted transitions, possibly including self events. Define $k_i=J_i\mathbf1$, $k=\sum_i k_i$, $R=\mathrm{diag}(k)-D$. The probability row $\pi>0$ is stationary for $\sum_iJ_i-R$, $b=\pi k>0$, and $R$ is invertible. The vector $f(x)$ of next-label probabilities conditional on the state at the start of a wait has coordinates $f_i=R^{-1}k_i$. This follows by conditioning on the first jump. In particular $\sum_i f_i=\mathbf1$.

At a typical counted event, normalized directed edge probabilities are

$$
 F(x,i,y)=\pi_xJ_i(x,y)/b,\quad
 \tau_i(x)=\sum_y F(x,i,y),\quad
 \sigma_i(x)=\sum_y F(y,i,x).
$$

Write $t=\sum_i\tau_i$ for the state law immediately before a counted event and $s=\sum_i\sigma_i$ immediately after. Then $\pi D=b(t-s)$, even if $D$ alone does not preserve $\pi$. Define

```math
 M=\mathbb E_s\|f\|^2,\qquad M_t=\mathbb E_t\|f\|^2,\qquad
 G=\frac1b\sum_{x\ne y}\pi_xD_{xy}\|f(y)-f(x)\|^2.
```

The unmarked contribution $G$ measures changes in the next-label distribution during the wait. It can be positive at thermodynamic equilibrium. For the actual post-event state $Y$, put $`Q=\mathbb E\|a-f(Y)\|^2`$. Given $Y$ the past must provide no extra future randomness, and forecasting must leave the dynamics unchanged. Conditional expansion gives $L=1-M+Q$ and $p=\sum_{x,i}\sigma_i(x)f_{\theta i}(x)$.

Set $c=\sum_{x,i}\tau_i(x)f_i(x)$. Applying $D$ to $`\|f\|^2`$ yields the pointwise identity

```math
 D\|f\|^2=2f\cdot Df+\sum_{y\ne x}D_{xy}\|f(y)-f(x)\|^2.
```

Average under $\pi/b$ and use $Df_i=k f_i-k_i$. This gives $M_t-M=2M_t-2c+G$, or $2c=M_t+M+G$.

Reverse a counted edge by $r(x,i,y)=(y,\theta i,x)$ and set $F^\dagger(e)=F(re)$. Use the bounded score $`z(x,i,y)=\|e_i-f(x)\|^2/2`$ in $[0,1]$. Its two means obey

$$
 u=\mathbb E_F z=(1-M-G)/2,\qquad
 v=\mathbb E_{F^\dagger}z=(1+M-2p)/2.
$$

Consequently

$$
 \boxed{\quad v-u=A+Q+G/2,\qquad v+u=1-p-G/2.\quad}
$$

Since $z$ uses just the initial state and label, $|v-u|\le\frac12\sum_{x,i}|\tau_i(x)-\sigma_{\theta i}(x)|$. Separate reversal-paired balance $\tau_i=\sigma_{\theta i}$ forces $L=1-p+Q+G/2$. Aggregate balance $s=t$ alone leaves this score gap unconstrained in sign. Even separate balance allows hidden edge currents. The implication runs from positive $A$ to failure of separate balance. A nonpositive $A$ cannot certify equilibrium.

## 3. From a score difference to a path bound

Write $D_{\rm KL}$ for relative entropy. A resolved stationary continuous-time trajectory has mean log forward-to-reverse likelihood ratio per counted event

```math
 \mathcal E=e_m+e_u,\qquad
 e_m=D_{\rm KL}(F\|F^\dagger),\qquad
 e_u=\frac1b\sum_{x\ne y}\pi_x D_{xy}
 \log\frac{\pi_xD_{xy}}{\pi_yD_{yx}}.
```

Holding factors cancel for even states. The endpoint ratio of stationary probabilities telescopes into jump ratios. Each term is nonnegative after summing over the corresponding reversal-closed set. A positive flux without a reverse gives infinity. If distinct unmarked channels were merged in $D$, the expression is a lower bound for the more resolved process by the log-sum inequality. Here and below $0\log 0$ terms are interpreted by continuity.

For any score $z\in[0,1]$ write $d(e)=z(re)-z(e)$, $\delta=v-u$ and $C=\mathbb E_F|d|$. From an edge emit a plus with probability $`[d]_+`$, a minus with probability $`[-d]_+`$ and a tie otherwise. The forward probabilities are $((C+\delta)/2,(C-\delta)/2,1-C)$ and reversal swaps plus and minus. For finite $e_m$ the relative entropy chain rule gives an **exact decomposition**

```math
 e_m=\delta\log\frac{C+\delta}{C-\delta}
 +\sum_w\Pr_F(w)D_{\rm KL}\big(F(\cdot\mid w)\|F^\dagger(\cdot\mid w)\big).
```

The same randomized map is used under each law. Take the first term as zero when $\delta=0$. The conditional terms quantify what the score discards. As $C\le u+v$, for $v>u$ this proves $e_m\ge(v-u)\log(v/u)$. Interchange $u,v$ if needed.

In Section 2, $v-u\ge A$, $u=(L-Q-G)/2\le L/2$. For $A>0$ the expression $(v-u)\log(1+(v-u)/u)$ grows with the positive difference and decreases with $u$. Substitution proves Section 1. Known $Q,G$ sharpen the bound directly. The estimate uses the tie probability, which a bare total variation estimate would lose.

## 4. A second observable constraint

Apply the same argument to the score $f_i(x)$ with forward mean $c$ and reverse mean $p$. With $N\ge2$ labels, Cauchy–Schwarz on the $N-1$ other coordinates and Jensen give

$$
 M_t\ge c^2+(1-c)^2/(N-1).
$$

Combining with $2c=M_t+M+G$ yields

$$
 c\ge 1-\sqrt{(N-1)(L-Q-G)/N}\ \ge\ c_0=1-\sqrt{(N-1)L/N}.
$$

If $s=t$, then $c=M+G/2\ge 1-L$, so increase $c_0$ to $\max(c_0,1-L)$. Whenever $c_0>p$, an additional bound is $\mathcal E\ge(c_0-p)\log(c_0/p)$. Take the larger of the two floors. They use the same marked edges and cannot simply be added. In fact, $p=0$ already forces infinite marked divergence for these finite jump models, even with a poor forecast. Every positive edge with a positive reverse has a positive chance of immediately reversing before any intervening jump.

## 5. What the observed time arrow can add

Take a stationary block of $m$ consecutive counted edges, with the complete $m-1$ intervening waiting paths. Include neither the wait preceding the first event nor the wait following the last. If $V_m$ is its full law, then

```math
 D_{\rm KL}(V_m\|V_m^\dagger)=m e_m+(m-1)e_u .
```

Indeed the initial density contributes $\pi_x/b$ times the first jump rate. Multiply by the remaining rates and the holding factors. Under reversal the holding factors cancel and the endpoint ratio telescopes. Each counted edge has law $F$. The mean time spent in each state per complete wait is the row $sR^{-1}=\pi/b$, since $\pi R=bs$. Thus each wait contributes exactly $e_u$ in expectation. Integration over all hidden states, jumps or delays yields for the visible block law $B_m$ the further floor

```math
 \mathcal E\ge D_{\rm KL}(B_m\|B_m^\dagger)/m.
```

Reverse label order, apply $\theta$ to each label and reverse the retained interval order. This test and Section 1 can detect different effects. A time-symmetric visible output can make this last floor zero for all $m$ even when the score floor is positive.

## 6. The physical assumptions matter

* **One visible sequence, two reversal laws.** Two states flip at total rate 10. From state 0 the two mark rates are $(9,1)$ and from state 1 they are $(1,9)$. Both marks are even. At stationarity the hidden phase is uniform. The calibrated forecast given only the last label assigns probability $0.82$ to switching. Thus $p=0.18$, $L=0.2952$, $A=0.5248$. With even states the score floor is $0.795779$ nats per event and the true value is $0.8\log9=1.757780$. Aggregate balance holds. With a physical reversal that exchanges the two hidden states each directed marked edge reverses to itself, the holding rates agree, and path divergence is zero. Both interpretations have exactly the same forward observations, including every wait. The second proves that the visible law is reversible. Which state reversal is physical must be settled independently.
* **Odd labels.** A two-state equilibrium chain jumps at rate one in both directions, marked right on one direction and left on the other. The labels alternate perfectly. Using raw repeats gives $p=0$ and a spurious infinite bound. Physical reversal swaps right and left, giving $p=1$ and zero floor.
* **When adjacent pairs look independent.** Four sites in cyclic order have signs $+,+,-,-$. Each step goes clockwise with probability $0.9$ at a constant total rate. In either direction two parallel physical channels carry even labels, with the channel matching the destination sign chosen with probability $0.9$. Assume each channel reverses with its own label. All four ordered label pairs are equally likely. A prediction based on the most recent sign alone gives $L=p=1/2$. But at lag two, the site is unchanged with probability $0.18$ and antipodal otherwise, so the correlation between reported signs is $(2\cdot0.18-1)(2\cdot0.9-1)^2=-0.4096$. Using only the penultimate sign gives $L=0.41611392$ and certifies at least $0.028416$ nats per event. The actual value is $1.2\log9$. Even the entire visible label sequence has reversal symmetry. Reflecting the sites by $x\mapsto1-x$ modulo four reverses the walk and preserves all site signs, and the independent reporting noise preserves that symmetry.
* **Lost reverse events.** For a reversible three-state line, label every jump by its destination. There are no repeats, yet no single reverse label for arrival at the middle site either. A detector that leaves the reverse jump uncounted has the same structural defect. Neither qualifies for Section 1.
* **Invisible currents.** On a three-state ring give each of two labels clockwise rate 3 and anticlockwise rate 1 at every site. Each label balances. The successive labels are fair and independent, $L=p=1/2$ for their optimal forecast, and $\mathcal E=(\log3)/2$.
* **Unmarked motion.** Add unmarked rates $1,2$ in opposite directions to the first, even-state system. Aggregate balance fails. The calculation gives a score floor $0.394902$, marked contribution $1.761563$, and unmarked contribution $0.026354$.

For a known hidden involution $\chi$ preserving $\pi$, physical edge reversal is $(x,i,y)\mapsto(\chi y,\theta i,\chi x)$. Replace the unmarked reverse flux likewise. Holding factors need not cancel path by path, but the mean correction vanishes by $\pi$ symmetry. The forward score mean $u$ survives, while its reverse mean becomes $v_\chi=\sum_{x,i}\sigma_i(x)z(\chi x,\theta i,\cdot)$. Section 3 then uses $v_\chi$ in place of $v$. It suffices for the original score bound that $f(\chi x)=f(x)$ everywhere. More generally a certified bound $|v_\chi-v|\le B$ gives $(A-B)\log(1+2(A-B)/L)$ when $A>B$. The first example shows why the label sequence alone cannot guarantee $`B<A`$. A nonsymmetric stationary law under $\chi$, time-dependent driving or external odd fields requiring protocol reversal need a separate derivation.

## 7. Audit and scope

For independent stationary trials with an advance choice of forecaster, the single-trial statistic $`\mathbf1_{\{j\ne\theta i\}}-\|a-e_j\|^2`$ lies in $[-2,1]$. [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830) gives the one-sided lower confidence limit $`a_*=\max(0,\widehat A-3\sqrt{\log(1/\alpha)/(2n)})`$ for $`[A]_+`$ at confidence $1-\alpha$. Since $1-p\le1$, $`a_*\log((1+a_*)/(1-a_*))`$ is a conservative lower limit for $\mathcal E$ under the apparatus assumptions. Overlapping pairs from a single trajectory do not supply independent trials. [The path comparison](Path.md) treats that setting and bounds a different quantity, the actual resolved log likelihood ratio.

Run `python -B thermo.py` with standard Python 3. The checks cover the displayed examples and 180 seeded systems with three forecasts each. Stationary laws, first-event probabilities, score identities and the randomized split use exact fractions. Entropy and square-root inequalities use floating point. For two-state examples the check integrates out the unmarked trajectory between two complete marked edges. Forward and reverse unmarked jump ratios then depend only on the endpoints, so this integration preserves the path divergence. These are consistency checks. There is no experimental or Lean verification in this note.

For background on stochastic jump entropy and local detailed balance see [Seifert, §§6.2–6.4](https://arxiv.org/abs/1205.4176). For observed-path relative entropy see [Roldán and Parrondo](https://arxiv.org/abs/1201.5613). For the role of odd variables see [Lee, Kwon and Park](https://arxiv.org/abs/1209.0543). The score identities, distinctions and bounds here are argued directly. Priority has not been assessed.
