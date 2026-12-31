# An account for the value of a late answer

**Daniel John Murray · R499 · Written proof · [Guide](README.md) · [Scalar checks](Kernels.md)**

## What can be charged to the answer?

Use the [four-site source](../Draft-R493/Qubit.md) and [feedback timing](../Draft-R495/Labels.md). Each sign $X$ is independent and fair. One qubit with a fixed gap persists together with an invariant classical history. Each guess is locked and every other quantum system discarded before a classical message arrives about the current sign. Conditional on the sign and records so far, the message is sampled independently of the qubit. Allow the channel to depend on the history and the current recorded outcome. Finite alphabets suffice here. No message reveals a future sign.

Let $D$ be expected total contrast, the sum of expected products of sign and guess. Write $u(\rho)=(2\Re\rho_{01},2\Im\rho_{01})$ for a normalized conditional qubit in its energy basis, $`C=\|u\|^2\le1`$. Just after the instrument and before feedback, let $u_b$ be this vector conditioned on the history and current result $b$. Let $u_{bz}$ be the refinement when report $z$ is included. Put

```math
 G_j=\mathbb E\|u_{bz}-u_b\|^2
```

for the turn, averaging over histories too. For the three useful reference gaps, the price inequality is
$$
 D^2 \le 2N\left(C_0-\mathbb E C_N+\sum_{j=1}^N G_j\right).
$$
Here $C_0$ is the initial mean, and the last reference is evaluated just after the final report. Any later controls before the next read can be included in the next instrument. With $K$ expected requests for exact answers and otherwise silent feedback, requested using only the record before the answer, $D^2\le2N(1+K)$. This allows adaptive requests. A label that is sent only when the hidden sign has a particular value is a different channel. Silence itself then carries information.

## The squared cost of reading

Condition on a history. Write $s=\rho_{00}$ and $w=2|\rho_{01}|$. It suffices to consider the three useful gaps $1,\sqrt5-1,1+\sqrt5$ in the [matching table](../Draft-R493/Qubit.md). For every other gap $D=0$ and the stated bound with final potential removed is immediate. The price inequality with the final term is asserted only for the three useful gaps. At an unused gap the source itself could supply a new mode.

For the sign-averaged signal, the only nonzero frequencies besides zero are $\pm\sqrt5$. None equal a useful gap or twice that gap. Therefore all contributions to outcome probabilities and output qubit entries use only diagonal signal weights. This follows by matching input and output energy differences for each invariantly flagged map. With a fixed input reference energy, record the joint probabilities of outcome $b$ and output reference energy as follows, already averaged over these signal weights.

| Input | Return 0 | Return 1 |
|---|---:|---:|
| 0 | $a_b$ | $e_b$ |
| 1 | $f_b$ | $b_b$ |

Drop the subscripts inside a branch. Its probability is $P=s(a+e)+(1-s)(b+f)$. Set $Q=(1-s)(a+e)+s(b+f)$, so both lists sum to one. For the output off-diagonal element only the two unflipped paths contribute. Applying Cauchy–Schwarz to their residual vectors, summed with square roots of the diagonal signal probabilities, gives

```math
 P^2\|u_b\|^2\le w^2 ab.
```

For the signed contrast $d$ of the conditional turn we must instead use the cross terms between matched signal energies. Signal amplitudes have moduli equal to square roots of the same diagonal weights. For each output energy one reference input must flip and the other stay. The matched pairs share no signal level. Cauchy–Schwarz over pairs and residual vectors bounds the absolute cross sum for returned level zero by $\sqrt{af}$ and for level one by $\sqrt{eb}$. The conjugate term and input off-diagonal entry give the factor $2|\rho_{01}|=w$. Hence
$$
 |d|\le w\sum_b(\sqrt{af}+\sqrt{eb}).
$$
This use of the same four probabilities for both estimates is essential. For $`0<s<1`$ ignore zero-probability branches, whose four entries vanish. The two endpoint inputs have $w=0$ and give zero contrast and zero sign-averaged coherence directly. The identity
$$
 PQ-ab=eb+af+ef+s(1-s)(a+e-b-f)^2
$$
then gives, by weighted Cauchy–Schwarz with weights $P$,

```math
 d^2\le 2w^2\sum_b (af+eb)/P
 \le 2w^2(1-\sum_b ab/P)
 \le 2(C-\sum_bP\|u_b\|^2).
```

After the report, conditional expectation of $u_{bz}$ is $u_b$. The gain of mean squared norm is exactly the variance $G_j$. Average the last inequality over histories and sum. Finally $D^2\le N\sum_j\mathbb E d_j^2$. This proves the account. Since an exact answer increases the squared norm by at most one in expectation, it proves the request bound too.

## A channel read at the wrong prior

For any particular binary-input channel $K$ put
$$
 \pi_z=\tfrac12(K(z|+)+K(z|-)),\quad
 t_z=\frac{K(z|+)-K(z|-)}{2\pi_z},\qquad
 \tau(K)=\sum_z\pi_z t_z^2
$$
omitting null terms. This is the variance of the posterior mean sign under a fair prior. After $b$ the prior may have mean $r$ instead. The new probability is $\pi_z(1+r t_z)$, and the posterior mean is $(r+t_z)/(1+r t_z)$. The change of the qubit vector is half the difference between its two sign-conditioned vectors times the change in mean sign. That half difference has length at most one. For $|r|<1$ the conditional gain is therefore bounded by
$$
 \sum_z\pi_z t_z^2\frac{(1-r^2)^2}{1+r t_z}
 \le (1-|r|)(1+|r|)^2\tau(K)\le\frac{32}{27}\tau(K).
$$
At either deterministic prior the gain vanishes. The last constant follows by factoring the cubic as in [Posterior](Posterior.lean). It cannot be replaced by one in this variance comparison. The [exact grid](channels.txt) gives a ratio $304/261$. In the limit take $r=1/3$, a rare output of fair probability $\epsilon$ with $t=-1$ and the remaining output with $t=\epsilon/(1-\epsilon)$. The rare output dominates both variances and their ratio tends to $32/27$. This sharpness concerns posterior variance. It does not establish sharpness of the entire instrument bound.

For a fixed channel used every turn the mean contrast is consequently bounded by $\sqrt{2/N+64\tau/27}$. The question left by this upper bound is whether one physical rule can realize its order for every channel, including a very rare perfect report and an almost useless report on every trial.
