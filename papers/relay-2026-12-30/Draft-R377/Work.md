# What does a better prediction cost?

**R377 · Work on a reusable memory in a two-state example · Written proof for review**

[Deterministic checks](workprice.py) · [Output](workprice.txt)

A clock shows a sign at each ring. It repeats the sign 80% of the time. A memory copies the present sign with 90% accuracy. Using that copy to predict the next sign reduces the expected quadratic loss from 0.5 to 0.3848. How little work could a memory use to do this job repeatedly?

Under the controls specified below, the limiting cost is **0.368064** in units of $k_BT$ per cycle. Let the reset mechanism see the next sign after the forecast, and the cost falls to **0.247974**. The prediction is identical. Which correlations the apparatus can use when restoring the memory makes the difference.

## 1. The source and the score

Start a symmetric two-state process in its uniform stationary law. The sign flips at rate $a\ge0$. An independent Poisson clock rings at rate $r>0$ and reports the sign without changing it. In the classical diagonal version of the R377 prediction model, the unmarked generator on a function $v$ is $Dv(x)=a[v(-x)-v(x)]$. The marked maps are $J_i v(x)=r\mathbf1_{x=i}v(x)$. Each jump preserves its own stationary incoming flux and so satisfies separate balance. The total intensity is $r$.

Let $`X,Y\in\{-1,1\}`$ be the current and next signs. Given a delay $t$, the conditional mean of $Y$ is $Xe^{-2at}$. Averaging over the independent delay gives

$$
 E[Y\mid X]=\lambda X,\qquad
 \lambda=\frac{r}{r+2a},\qquad p=\Pr(Y=X)=\frac{1+\lambda}{2}.
$$

Earlier observations add nothing once $X$ is given. No information about the next delay enters the forecast. At $a=0$ the uniform law is an ensemble of two frozen paths.

Write a finite classical memory $M$ using only $X$ and fresh randomness. The forecaster sees only $M$, with $t_m=E[X\mid M=m]$. Then $\Pr(Y=1\mid m)=(1+\lambda t_m)/2$. Score probabilities by the sum of squared errors over **both** signs, twice the one-coordinate binary Brier loss. The optimal mean improvement over the constant fair forecast is

$$
 g=\frac{\lambda^2}{2}E[t_M^2],\qquad 0\le g\le\frac{\lambda^2}{2}.
$$

This follows by conditioning the squared loss on $M$. Any other forecast from the same memory achieves at most this improvement. Here the exact maximum is smaller than the general R377 bound $p-1/2=\lambda/2$ when $0<\lambda<1$.

## 2. What is charged

The memory starts each trial independent of the source, at a fixed Hamiltonian with full-support Gibbs law $\pi$ and temperature $T>0$. The write ends at that same Hamiltonian, with conditional law $d_x=P(M\mid X=x)$. Hold the memory isolated until the forecast is scored. The reset returns it to $\pi$, independent of the records. Work is positive when supplied to the memory. Count all changes of its energy levels in both stages.

* The write protocol may depend on $X$. Its controls retain no usable copy of $X$ for reset.
* A **local reset** uses only the memory and its known marginal distribution. A **reset with the outcome** may also select a protocol by $Y$ after scoring. Neither has a separate record of the forecast, a correlated bath, or a work store that sends information between stages.
* Controls consist of changes of energy levels at fixed state and thermal steps at fixed levels. Each thermal step is a stochastic map preserving the instantaneous Gibbs law, with zero work. Full thermalization is available. Within each allowed control branch the protocol is fixed in advance. There is no additional feedback from a free measurement of the memory.
* The source, delivery of the allowed control labels, timing, isolation and scoring are supplied externally. Work on these components is outside the account. Ideal reversible limits allow arbitrarily long processing. One implementation of this comparison uses recorded pairs, revealing only $X$ until the forecast is fixed. The infimum does not guarantee completion before the next live Poisson ring.

These are additional physical premises. Balance of the source alone says nothing about the work bill.

## 3. Exact cycle cost for a given encoder

Use natural logarithms and $\beta=1/(k_BT)$. For state $d$ and energy levels $E$, the dimensionless free energy is $\beta\sum_m d_m E_m-H(d)$. At fixed levels its excess over equilibrium is $D(d\Vert\pi_E)$, relative entropy to the Gibbs law. A thermal step cannot increase this excess by the log-sum inequality. A level change alters free energy by the supplied work times $\beta$. Summing proves the work lower bound for each allowed control branch.

For the write, average over $X$. For reset let $S$ be constant or $Y$, and average over the allowed branches $S=s$. The input distribution for that branch is $d_s=P(M\mid S=s)$. The protocol cannot condition on any remaining hidden label. Thus

$$
 \beta W_{\rm write}\ge E_X D(d_X\Vert\pi),\qquad
 \beta W_{\rm reset}\ge -E_S D(d_S\Vert\pi).
$$

Here and below $W$ denotes mean work. For either conditioning variable $V$, expanding the logarithm yields $E_V D(d_V\Vert\pi)=I(M;V)+D(P_M\Vert\pi)$. The marginal terms cancel. For any encoder with strictly positive probabilities the lower bound is tight in the limit,

$$
 \inf\beta W_{\rm cycle}= I(M;X)-I(M;S).
$$

For $S=Y$ this difference equals $I(M;X\mid Y)$ since $M$ and $Y$ are conditionally independent given $X$.

**Achievability.** Choose the energy origin so that $\beta E_m=-\log\pi_m$. For any strictly positive desired law $d$, slowly move the levels to $-\log d_m$ in these units, staying at equilibrium. The partition function stays one. More explicitly, subdivide the straight path of distributions from $\pi$ to $d$ into $n$ steps. At each step $u\to v$ change the levels from $-\log u$ to $-\log v$, then fully thermalize. The work is $D(u\Vert v)$ per step in thermal units. Its sum tends to zero because all entries stay bounded away from zero and $D(u\Vert v)\le\sum_m(u_m-v_m)^2/v_m$. Finally restore the original levels instantly at fixed state $d$, paying $D(d\Vert\pi)$.

For reset start with the opposite instantaneous change, extracting $D(d_s\Vert\pi)$ in branch $s$. Fully thermalize at those levels to remove residual correlations, then follow the slow path back. This proves both infima. Zero probabilities require limits of positive distributions or ideal infinite levels. Endpoint values below refer to that closure of the achievable region. The slow paths remove excess work within the permitted control branches. Discarding correlations with inaccessible labels can still produce entropy across the full system.

## 4. Minimize over all finite memories

Let $h$ be binary entropy in nats and define

```math
 f(u)=\log 2-h\!\left(\frac{1+\sqrt u}{2}\right)
 =\sum_{n=1}^\infty\frac{u^n}{2n(2n-1)},\qquad 0\le u\le1.
```

The series follows by integrating the power series for the inverse hyperbolic tangent and taking the endpoint by continuity. The fair signs give $I(M;X)=E f(t_M^2)$ and $I(M;Y)=E f(\lambda^2t_M^2)$. Both $f(u)$ and $f(u)-f(\lambda^2u)$ are increasing in the weak sense and convex, by their nonnegative coefficients. Applying Jensen to each **whole** function gives the sharp curves at required gain $g$,

```math
 \boxed{\begin{aligned}
 \inf\beta W_{\rm local}&= f(2g/\lambda^2),\\
 \inf\beta W_{\rm with\ outcome}&= f(2g/\lambda^2)-f(2g).
 \end{aligned}}
```

A binary memory copying $X$ with probability $(1+\sqrt{2g}/\lambda)/2$ has $t_M^2=2g/\lambda^2$ on both branches, attaining equality in Jensen. A requirement of *at least* $g$ has the same infimum by monotonicity. At $\lambda=1$, the outcome allows complete recovery of the ideal writing work. Access to $X$ at reset would permit this recovery for every $\lambda$. A persistent memory reused across correlated trials also changes the accounting. There is no universal positive fee per prediction.

## 5. What if a present record is already available?

Suppose a finite baseline record $Z$ is supplied throughout. Write a fresh memory using an additional past variable $A$ and $Z$. The target $Y$ is independent of $M$ given $(A,Z)$. For local reset given $Z$, applying Section 3 in each branch gives

$$
 \beta W_{\rm cycle}\ge I(M;A\mid Z)\ge I(M;Y\mid Z)\ge g_{\rm add},
$$

where $`g_{\rm add}=E\|P(Y\mid Z,M)-P(Y\mid Z)\|_2^2`$ is the gain over the optimal baseline. The middle inequality is data processing. The last uses $`D(u\Vert v)\ge\|u-v\|_1^2/2\ge\|u-v\|_2^2`$. The first step follows by grouping the positive and negative differences, then using binary relative entropy's second derivative of at least four in its first argument. The second uses the equal total masses of those differences. If reset also sees $Y$, subtract $I(M;Y\mid Z)$ from the first information cost. The same lower bound by gain need no longer hold.

For binary $Y=\pm1$ there is a stronger bound $I(M;Y\mid Z)\ge f(2g_{\rm add})$. Put $U=E[Y\mid Z,M]$, $V=E[Y\mid Z]$. Then $I(M;Y\mid Z)=E[f(U^2)-f(V^2)]$. For each $n\ge1$,

$$
 E[U^{2n}\mid Z]-V^{2n}
 \ge (V^2+\mathrm{Var}(U\mid Z))^n-V^{2n}
 \ge \mathrm{Var}(U\mid Z)^n .
$$

Sum the series and apply Jensen over $Z$, using $E\mathrm{Var}(U\mid Z)=2g_{\rm add}$. This covers biased conditional signs too.

In the general R377 balanced model let $Z$ be the present label, $P$ the adjacent-pair matrix, $q$ the common marginal with zero entries omitted, and $C=P-qq^T$. For an admissible combined record, subtracting the present label's own optimal gain from the R377 ceiling gives

```math
 g_{\rm add}\le p-\sum_i q_i^2-
 \mathrm{tr}\!\left(C^T\mathrm{diag}(q)^{-1}C\right).
```

Indeed the row $C_{i,\cdot}/q_i$ is exactly the conditional probability shift on seeing $i$. The two nested gains add by conditional least squares. In Section 1, if $Z=X$ is already supplied, the actual extra gain from earlier signs is zero. The work curves in Section 4 price retaining $X$ when the forecaster would otherwise have only the base rate.

## 6. Position and checks

The earlier project note *What an old bit can buy* compares scalar prediction gain with a supplied loss cost. R167 accounts for correlations and the resource used to prepare records. R221 prices learning and holding a decision in an autonomous thermal model. R359 bounds prepared excess free energy for a reader. The present calculation asks a narrower operating question under explicit external controls.

Measurement and reset have a substantial prior literature. See [Sagawa and Ueda, Eq. 4](https://arxiv.org/pdf/0809.4098), [Still et al., Eq. 14](https://arxiv.org/pdf/1203.3271) on information about the past that does not predict the future, and [Still on partially observed information engines](https://arxiv.org/abs/1705.00612). Their physical protocols differ. The calculation here optimizes a specified quadratic score under two choices of reset access. No priority claim is made.

Run [workprice.py](workprice.py) with Python 3 and compare [workprice.txt](workprice.txt). The script enumerates finite encoders and conditional posterior pairs, computes Brier losses from joint laws, and sums level-change work for increasingly fine protocols. These are numerical checks of a written argument. A finite-rate autonomous implementation and a physical test remain open.
