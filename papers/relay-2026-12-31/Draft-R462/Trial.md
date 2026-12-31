# What the one-bell test costs

**Daniel John Murray · The Bounded Observer · R462 · Design, no observed data**

[Score and assumptions](Bell.md) · [Numerical experiment](bell.py) · [Output](bell.txt) · [Alternative using a reference](Wait.md)

## One trial

Choose a uniform permutation $P$. Expand
$$
 P+C=\sum_j a_j U_j,\qquad P-C=\sum_k b_k V_k,\qquad
 C=\frac{i}{\lambda}\sum_e J_e(S_eP-PS_e).
$$
Keep terms separate, including cancelling terms. Then the absolute weights in either list sum to $D=1+2\sum_e|J_e|/\lambda$. Sample $j,k$ independently proportional to their absolute weights. Each chosen word costs a permutation and at most one more swap.

Use a control qubit in equal superposition. In arm one apply $U_j$ before the wait. Let both arms undergo exactly the same system channel, independent of control. In arm two apply $V_k$ afterwards. Measure control interference in the phase setting for $\overline{a_j} b_k/|a_j b_k|$. Under these assumptions the mean binary sign $Z$ is

```math
 \mathrm{Re}\left(\frac{\overline{a_j} b_k}{|a_j b_k|}
    \mathrm{Tr}(\rho U_j^* R V_k)\right).
```

This follows directly by propagating the off-diagonal control block $`\rho U_j^*`$, then taking its trace against $V_k$. Unobserved environments must implement that same channel on the off-diagonal block. A channel that reads which control arm was chosen is outside this model.

The real score $Y=1-D^2 Z$ has mean $Q(J)$ and range length $2D^2$. Neither a time stamp, the inverse of the true law nor an independently synthesized trial Hamiltonian is required. The control phase, clock law, access to the labelled exchanges and repeatable state are real resources. The signs of the individual terms matter. Merely comparing ordinary permutation probabilities would lose the imaginary correlations.

## A fixed two-law test

Take four modes in the natural permutation representation with $\rho=I/4$, $\lambda=1$, and one specified swap $S$. Compare $H_+=S/2$ with $H_-=-S/2$. Use the score for $H_+$. This is a concrete four-dimensional model, with no assertion about physical realizability of the switching circuit.

For the positive law $Q=0$. Under the negative law the two frequencies are opposite on the components connecting the two swap eigenspaces. Their absolute gaps are one, so the contribution per unit of that weight is two. Its mean weight is $1/3$. Indeed $`\mathbb E_P\|[S,P]\|_\rho^2=2-2\mathbb E_P\mathrm{Tr}(S P^* S P)/4=4/3`$ by averaging over the six transpositions. Each off-diagonal component contributes its weight times four. Thus the negative law gives $Q=2/3$. Here $D=2$ and the chances of a negative control result are $3/8$ and $11/24$ respectively.

**Predeclare 1,500 independent trials. Choose the negative law for 625 or more negative control results.** This threshold corresponds to mean score at least $1/3$. With conditional mean bias at most $0.01$ in score units, either directional error is at most
$$
 \exp\left[-2(1500)(1/3-0.01)^2/8^2\right]<0.00745.
$$
The bound follows from the conditional Hoeffding argument in [R461](../Draft-R461/Test.md). Ideal binomial errors in the two directions are about 0.000507 and 0.000531. These statements cover only this two-law question. A third law may produce the same count. An inconclusive run due to missing records or calibration failure needs separate handling.

## A different question costs much more

Fix a candidate and a horizon $T$. Set $K=2[(\lambda T)^2+(2+\Omega T)^2]$. To certify that every exchange contraction has weighted error at most $\epsilon$ throughout the interval, it suffices that $Q(J)\le\epsilon^2/K$. After $m$ independent trials, with a known absolute mean-bias budget $\eta$, a one-sided upper confidence limit with error risk $\delta$ is
$$
 \widehat Q+\eta+D^2\sqrt{2\log(1/\delta)/m}.
$$
Certify only if this is at most the specified threshold. A larger value means the test did not certify it. A held-out sample is required when selecting the candidate from the data without uniform confidence bounds.

At $\lambda=T=\Omega=1$, $D=2$, $\epsilon=0.1$ and $\delta=0.01$, $K=20$. Even with zero bias and an observed mean score of zero this conservative margin alone takes **589,461,784 trials**. That count is a sufficient precision calculation at the given observed mean. It does not guarantee a high probability of obtaining a certificate. In contrast the [reference-based zero-event protocol](Sharp.md) reaches the same tolerance and risk in 11,051 trials when its extra operations are available. The presence of a second reference or the ability to implement the predicted exchange operation exactly can make a large operational difference. These are upper bounds for different protocols, without a claim that any trial count is optimal.

## Recovering an unknown graph

[Bell](Bell.md) shows that the mean score is quadratic in all $m_e=n(n-1)/2$ couplings. Exact expectations at zero, at both signs of the coordinate vectors, and at every sum of two different coordinate vectors determine it by interpolation. This takes $1+2m_e+\binom{m_e}2$ settings, each itself an average. In finite data an estimated Hessian can have spurious negative eigenvalues. Finite settings do not imply an exact fit from finite noisy data.

The [four-track calculation](bell.txt) evaluates the quadratic with the exact channel in floating point and checks its minimum against a direct evaluation. In the order $01,02,03,12,13,23$ the true couplings are $(0.9,0.1,0.2,0,0.7,0)$. The least-norm solution subtracts the same mean $1.9/6$ from every edge. Adding $0.35i[S_{01},S_{02}]$ to the generator leaves a best possible score about $0.10438$ in the pair family. A separate alternative adding depolarization at rate 0.3 leaves about $0.16406$. Multiplying the original generator by 600 changes its scale but keeps its score at the correct fit numerically zero. The clock rate in these fits is 1.3. Only synthetic matrices and exact sampling distributions were used.

## A smaller test for the direction alone

The general score test spends trials on learning a magnitude. If the only question is the **sign of one known interaction**, a single phase-sensitive comparison suffices as a setting. Here is a shorter design retaining the same initial state.

Use four modes labelled 1 to 4 and the single-excitation subspace of four qubits as one possible representation. Its basis has the excitation at one of the four positions. Physical swaps permute this basis. In each fresh trial choose the excitation position uniformly, using no record of that choice in the score. This realizes $I/4$. Let $S=(12)$ and $P=(13)(24)$, so $`P^* S P=(34)`$ is disjoint from $S$. During the wait the only allowed generators for this question are $\sigma\omega S/2$ up to a scalar, with $\sigma=\pm1$, $\omega>0$. Take $U_j=SP$ in the first arm, with the phase for $iSP$, and $V_k=P$ in the second. This uses two controlled permutation words and a qubit phase.

At a fixed time $t$, writing $c=\cos(\omega t/2)$ and $s=\sin(\omega t/2)$, we have
$$
 \alpha_t(P)=c^2P+s^2SPS+i\sigma cs[S,P].
$$
In the real part of $`\mathrm{Tr}((iSP)^*\alpha_t(P))/4`$ only the last term contributes. The normalized trace of $`P^*SPS`$ is zero, since the two disjoint transpositions have no fixed position together. Hence
$$
 \mathbb E[Z\mid t]=\frac{\sigma}{2}\sin(\omega t).
$$
An exponential wait gives $\mathbb E Z=\sigma x/[2(1+x^2)]$ with $x=\omega/\lambda$. The observer need not know $x$ precisely. Throughout $1/2\le x\le2$ the signed margin is at least $1/5$. More generally the same test works for any independently established wait law with $\mathbb E\sin(\omega W)\ge0.4$ over the allowed frequencies. Without such a timing condition a sign reversal or a zero signal is possible.

**Predeclare 256 trials.** A positive sum favours the positive interaction, a negative sum the negative interaction. Report a tie as inconclusive. Allow absolute bias up to 0.01 in the mean **sign**, distinct from the score units of the earlier test. Counting even a tie as a miss, the bound in either direction is $\exp[-256(0.19)^2/2]<0.00985$. The budget needs 256 preparations, 256 independent random waits and 256 control readouts, plus controlled routing and a stable phase reference. Mean wait time is $256/\lambda$ with no deterministic deadline. A finite controller storing the plus count exactly needs 257 possible values. Loss, leakage into another excitation sector and unknown simultaneous couplings require calibration or a more general test. This example separates two conventional quantum dynamics. It supplies no evidence that nature must select exchange dynamics.

[Direct unitary and tail checks](direction.py) · [Results](direction.txt)
