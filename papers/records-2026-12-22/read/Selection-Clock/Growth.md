[All studies](../../ORDER.md) · [Original source](../../collection/Selection-Clock/Growth.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can a contest select the most predictive channel?

[The 450-site peak](../Locality/Peak.md) · [Clock choices](../Locality/Rates.md) · [Calculation](../../collection/Selection-Clock/growth.py) · [Output](../../collection/Selection-Clock/growth.txt)

**Yes for a choice of what to observe, under a specific resource rule.** Put several channels in the same world. Let a reader consult just one current channel before it must allocate a resource. Reward only the allocations that match what happens next. Reinvest what survives. The winning channel can be the one with the most predictive information even when nobody measures information, computes its gradient or knows which channel has which coupling.

The same mechanism need not tune the world's dynamics. An observer able to read one part of a world has different options from an observer able to change the laws it experiences. A second construction below reverses the preference when each device receives rewards from its own channel alone.

## 1. A contest with a common outcome

Take $d$ independent stationary sources, each the count process of the [synchronous model](../Locality/Peak.md). For source $j$ the present count is $X_j$, the following count is $Y_j$, the stationary count law is $\pi_j$, and the transition is $P_j(y\mid x)$. Every count has positive probability at every finite coupling. All channels advance once per contest. Write $H_j=H(Y_j)$ and $I_j=I(X_j;Y_j)$ in bits.

Give each contender a positive share of one resource pool. Its fixed table sees only $X_i$ on its chosen channel $i$. It splits its share among mutually exclusive outcomes $y=(y_1,\ldots,y_d)$ in proportions $q_i(y\mid X_i)>0$ summing to one. Only the allocation matching the realized tuple passes. Return the common pool in proportion to what passed. If $w_i$ denotes one contender's share, the physical selection rule is

$$
w_i'=\frac{w_i q_i(Y\mid X_i)}{\sum_a w_a q_a(Y\mid X_a)} .
$$

The index $a$ sums over all contenders, including several tables that might read the same channel. Only a retained fraction and a common normalization enter. Total share remains one. The pool is replenished or redistributed each round. Without that condition every amount can shrink even when one share wins. This is a model of **relative** persistence. It offers no free source of matter or energy.

The log ratio of two shares changes by the difference of the log fractions that passed. Long-run averages converge to their stationary expectations for the finite positive Markov chain. This follows also for consecutive pairs because the empirical transition frequencies converge. The normalized population does not control any source. Tables have no extra input from their own changing shares, the other channels or records of past payouts.

The true law with access to $X_i$ is $R_i(y\mid x)=P_i(y_i\mid x)\prod_{j\ne i}\pi_j(y_j)$. Adding and subtracting $\log_2 R_i$ gives the exact score per round

$$
G_i(q_i)=E\log_2 q_i(Y\mid X_i)
=-\sum_j H_j+I_i-
 E_{X_i}D_2(R_i(\cdot\mid X_i)\Vert q_i(\cdot\mid X_i)).
$$

The divergence term is nonnegative and vanishes exactly at the true table. A constant table with no present input can attain $-\sum_j H_j$ by splitting according to the marginal laws. With equally accurate tables and equal costs the differential growth of two readers is therefore $I_i-I_j$. This is a channel-selection application of [Kelly's multiplicative growth result](https://doi.org/10.1002/j.1538-7305.1956.tb03809.x). More general causal information and resource allocation have been studied by [Permuter, Kim and Weissman](https://arxiv.org/abs/0912.4872). Here the restricted present inputs and the common list of targets are essential.

If a reader can choose a location anywhere along a continuum of channels, the formal optimum with calibrated tables is the [previously derived peak](../Locality/Peak.md). For a finite menu of sources with the same assumptions, the best available channel wins against every strictly worse one. A common cost per reader cancels. A loss factor $2^{-c_i}$ depending on the instrument subtracts $c_i$ from its rate.

**An implementation with fewer outputs.** Have each contender submit a separate split for each of the $d$ targets. After commitment, select one target uniformly and independently, then use its split alone. The expected log advantage becomes $I_i/d$ with calibrated tables. Only one actual count is rewarded. A contender cannot use the challenge index to change which signal it consults. The numerical budgets below concern the full-tuple version.

## 2. Selection without knowing the assignment

Suppose the allowed couplings form a known finite list of size $M$. Which channel has which strength is hidden. For each choice of access $i$ give equal starting fractions to every assignment of these parameters to channels, including assignments with repeated parameters. Each fixed contender uses its assigned conditional table on $i$ and its assigned marginal tables elsewhere. No contender evaluates an information score or updates its own table.

Sum the surviving weights for each choice of access. A finite sum of positive products has asymptotic log growth equal to the largest component rate. Indeed its size lies between the largest equally weighted term and $M^d$ times that term. The true assignment is among the contenders, so every access group attains its optimum in the limit. With a unique best channel its aggregate share tends to one almost surely. If the family is misspecified the winner maximizes $I_i$ **minus** the smallest available average divergence in that group.

There is a shorter way to compute the shares. For the sequence on channel $j$, form

$$
B_j(T)=\frac1M\sum_a\prod_{t=1}^T\pi_a(y_{jt}),
\qquad
C_j(T)=\frac1M\sum_a\prod_{t=1}^T P_a(y_{jt}\mid x_{jt}).
$$

The unnormalized access weight is $C_i\prod_{j\ne i}B_j$. With equal initial access shares the exact ratio of two groups is $(C_i/B_i)/(C_j/B_j)$. Factoring saves storage in a centralized calculation. Realizing this saving in hardware needs all the corresponding conditional records. The original separate tables have limited individual access and potentially enormous collective storage. Their changing proportions carry memory. An ideal positive real share can also become arbitrarily small. Finite resolution, minimum stakes, switching losses and extinction change this argument. At a finite horizon a fixed initial precision budget has to be checked separately.

## 3. Reversing the ranking with a simpler reader

Use just three outcome classes for each channel. Call the mean below $-1/4$ left, above $1/4$ right and the remainder middle. On the attended channel allocate 90% to the current class and 5% to each other class. On unattended channels split according to the stationary class frequencies. The thresholds and fractions are illustrative choices made after the model was known. They are not fitted optima.

If $V$ is the next class and $s$ is the probability it matches the current one, the gain over a calibrated constant table is

$$
H(V)+s\log_2(0.9)+(1-s)\log_2(0.05).
$$

| Strength | Gain with the full count table | Three-class agreement | Gain with 90/5/5 |
|---|---:|---:|---:|
| 0.85 | 0.90465 | 99.50% | −0.13396 |
| 1.00 | 2.05894 | 90.94% | 0.49387 |
| 1.043122863 | **2.42339** | 91.32% | 1.07076 |
| 1.05 | 2.41014 | 92.46% | **1.10444** |
| 1.1025 | 1.90288 | 99.54% | 0.88883 |

The full and simplified contests have different outcome alphabets. Compare channels within each column. At 0.85 a constant guess already captures the frequent middle class. The controller can enjoy over 99% agreement while losing resources relative to a reader without current input. At 1.05 even the fixed 90/5/5 split gains more than one bit per comparison. No reader having only a binary present message and the same targets can gain more than one bit over the calibrated constant table, since mutual information cannot exceed the entropy of the message. This example prices only the three-way split. A physical device still has to count enough signs to identify the class.

## 4. Why a growth rule need not select a coupling

Now let each contender face only its **own** source. It can alter $A$, and no other target enters the comparison. Give a payoff multiplier $1/b(y)$ to the fraction assigned correctly to count $y$, where $b(y)=2^{-N}\binom Ny$ is the fair-reference probability of this count. The multiplier schedule is fixed across strengths. Even for a perfect conditional reader, growth now includes a benefit from how far the outcomes depart from the reference.

$$
E\log_2\frac{P_A(Y\mid X)}{b(Y)}
= I_A+D_2(\pi_A\Vert b)
=\frac{N}{\log 2} E_{\pi_A} J(\tanh(AX)).
$$

In the last expression $X$ denotes the signed mean corresponding to the count and $J$ is the binary entropy deficit in nats. At fixed nonzero $|X|$ the integrand grows strictly with positive $A$. The change in $\pi_A$ reinforces this effect. For $A_2>A_1\ge0$ the weight ratio $[\cosh(A_2 X)/\cosh(A_1 X)]^N$ increases with $|X|$ by differentiation. Reweighting toward larger absolute means increases any nondecreasing function of that magnitude, by the nonnegative covariance of two increasing functions. Therefore this growth criterion **increases strictly toward $N$ bits** as $A$ increases without bound. At 450 sites the rates at 1.05 and 1.1025 are about 38.62 and 84.15 bits. Large multipliers can be converted to survival fractions by multiplying all by $2^{-N}$. The ordering stays the same and absolute growth figures shift by a common constant.

For general positive reference probabilities $r(y)$, the calibrated growth is $I_A+D_2(\pi_A\Vert r)$. Pricing according to each channel's own stationary law cancels the second term. That cancellation requires a price mechanism or a comparison against a calibrated constant reader exposed to the identical outcomes. In the common-target contest of §1 the cancellation follows from sharing the environment.

## 5. How long before a winner is visible?

At 450 sites the gap between 1.043122863 and 1.05 is just 0.01325 bits per round. A long-run advantage does not ensure a detectable difference during the life of an instrument.

**Unknown assignment, independent restarts.** Take independent stationary pairs each round, restarting the sources. Let $\ell_i=\log_2(P_i(Y_i\mid X_i)/\pi_i(Y_i))$, let $\Delta=I_i-I_j>0$, and let $v$ be the sum of the two single-round variances. Use the mixture groups of §2. For each true conditioned or marginal product the corresponding mixture is at least $1/M$ times that product. For the two mixtures that enter the denominator of the ratio of group weights, each mixture divided by the true product has expectation one. For the conditioned case, condition on the entire input sequence of independent pairs. Markov's inequality makes both ratios at most $2/\epsilon$ except with probability $\epsilon$. Thus with equal starting shares and $D=2\log_2 M+2\log_2(2/\epsilon)$, the log ratio is at least the accumulated true advantage minus $D$, outside that exceptional set. For $T\Delta>D$, the one-sided variance bound gives

$$
\Pr(w_i(T)\le w_j(T))\le \epsilon+
\frac{Tv}{Tv+(T\Delta-D)^2}.
$$

The independent-restarter proof needs a source of fresh stationary states. It cannot be applied directly to a path of successive readings. For example, the product of blind marginal probabilities is generally a poor description of a correlated path.

**Calibrated tables, consecutive ticks.** Use the stationary Markov chain without restarting. The pair score $\ell(x,y)$ is symmetric by detailed balance. With $g(x)=E[\ell(x,Y)\mid x]-I$, the covariance of two such scores $k\ge1$ transitions apart is $\langle g,P^{k-1}g\rangle_\pi$ by conditioning on the facing endpoints. The transition operator has nonnegative eigenvalues. Indeed the symmetrized joint weight is a positive diagonal rescaling of $e^{NAxy}$, a sum of positive outer products by its exponential series. All nonconstant eigenvalues are below one because the chain is positive. Thus the variance of the sum over $T$ ticks is bounded by $T$ times

$$
v_\infty=\mathrm{Var}(\ell)+2\langle g,(I_{\rm op}-P)^{-1}g\rangle_\pi ,
$$

where the inverse acts on mean-zero functions. Take independent channels, sum their two variance rates and use the one-sided variance bound again. The sufficient count is $\lceil19(v_{\infty,i}+v_{\infty,j})/\Delta^2\rceil$ for a 5% comparison error. The script solves on the reflection-even subspace because the score is invariant under joint sign reversal. It checks the covariance formula against full short trajectories of a four-site system.

| Rival to 1.043122863 | Adaptive bank, independent restarts | Calibrated tables, successive ticks |
|---|---:|---:|
| 0.85 | 53 | 95 |
| 1.00 | 609 | 2,315 |
| 1.05 | 386,163 | 1,850,945 |
| 1.1025 | 339 | 1,385 |

These are conservative sufficient budgets from numerical evaluation of the bounds, with $M=5$ and $\epsilon=0.01$ for the first column. They cover one comparison at a fixed time, without optional stopping or a simultaneous guarantee across rivals. They are not estimates of the minimum sample size. The methods differ in both calibration and dependence. Neither column measures the cost per unit of physical time.

The [calculation](../../collection/Selection-Clock/growth.py) and [transcript](../../collection/Selection-Clock/growth.txt) use count sums and matrix solves. No empirical observations enter. In this model multiplicative competition can direct scarce access toward the most informative source without issuing an information-maximizing instruction. The distinction still matters. Choosing which signal to read is weaker than showing that the underlying world must generate that signal or move itself to its optimum.
