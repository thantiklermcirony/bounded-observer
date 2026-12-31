# A test that survives imperfect returns

**Daniel John Murray · R501 · Mathematical bound and proposed comparison**

[Guide](README.md) · [Exact reconstruction](Forward.md) · [Model calculations](finite.py) · [Transcript](finite.txt)

Can a result be useful even when the exact rank test never stops? Yes. Use a choice of whether to read and forget one sign between two other reads. The comparison below needs no periodicity, inversion, coherent pulse or choice of three axes.

## A contrast in two batches

Each run returns two endpoint signs. Use their product as a score in $`\{-1,+1\}`$. Let $g$ be the mean for an uninterrupted run. Let $w$ be the mean for runs with a sharp middle sign $A$ read and its answer discarded. Define $K=g-w$.

Assume a fixed $d$-dimensional complex system, maximally mixed input, sharp Lüders reads, and two channels common to both batches, one before the middle time and one after. Assume the first state channel is trace preserving and unital, so it preserves the mixed input. The second need only be a quantum channel. The endpoint signs may differ. No assumption relates the two channels to one another. In the two conditions exactly the middle operation changes.

Propagate the first sign by the first state channel to $F$ and the last sign backwards by the second channel's Heisenberg adjoint to $B$. They are Hermitian contractions by positivity and unitality of these two maps. Propagating the signed sum of post-read states gives $F/d$ at the intermediate time. With normalized trace $\tau$ and $P(H)=(H+AHA)/2$,
$$
g=\tau(FB),\qquad w=\tau(FP(B)),\qquad
K=\langle F_\perp,B_\perp\rangle,\qquad H_\perp=H-P(H).
$$
Here $P$ is the orthogonal projection onto block-diagonal matrices in the sign splitting of $A$, and the inner product is $\tau(FB)$ on Hermitian matrices.

## Sharp capacity and approximate pair of signs

Write $p,q$ for the two multiplicities of $A$. Then
$$
|K|\le \frac{2\min(p,q)}d=1-|\tau(A)|.
$$
Indeed an off-diagonal Hermitian contraction has at most $2\min(p,q)$ nonzero singular values, each at most one. Apply Cauchy–Schwarz. The off-diagonal parts are contractions by their difference-of-conjugates formula. To attain either edge, swap matched opposite sign vectors and leave unmatched vectors diagonal. Use this involution at both endpoints with identity channels, reversing its swap signs at the second endpoint for the negative edge. This proves sharpness in the stated class. For odd $d$ the maximum is at most $1-1/d$.

There is a simultaneous stability statement. Put $G=\mathrm{sign}(K)F$, taking positive sign at zero. Use $O=(G_\perp+B_\perp)/2$. Then $\tau(O^2)\ge |K|$ by the square of the difference. Take a singular value decomposition of its rectangular off-diagonal block. Replace all $\min(p,q)$ singular values by one, including zeros, and restore the Hermitian off-diagonal form to obtain $J$. Then
$$
AJ+JA=0,\qquad J^2=\text{projection of rank }2\min(p,q),\qquad
\tau(OJ)=\tau|O|\ge\tau(O^2).
$$
Consequently, in normalized Hilbert–Schmidt norm,

```math
\|B-J\|_2^2+\|G-J\|_2^2
=\tau(B^2+G^2)+2\tau(J^2)-4\tau(OJ)
\le4(1-|K|).
```

On the support of $J^2$ the pair $A,J$ is a Pauli pair with multiplicity. That support occupies at least fraction $|K|$ of the assumed carrier dimension. The estimate concerns the **joint approximation** of the effective endpoint operators there, measured over the whole space. It does not show that a particular fraction of trials is quantum, that the physical dynamics preserve this support, or that the observer can implement $J$.

## A proposed finite trial

Use the three-tick cycle in [the interactive comparison](Reading.html). Read at $0,3$ and randomly assign the extra read at time 1 in exactly half the trials. Reset independently. Keep all endpoint outcomes, record the assignment, and use a matched delay in the uninterrupted arm. Preselect the **positive** direction before collecting data. Uninterrupted and interrupted predictions are $(1,0)$ for a Pauli cycle, $(1,1)$ for a nondisturbing classical three-bit register, and $(1,0)$ for two opposite quantum orientations. The two quantum descriptions with identical scores can be separated by the pulse in [part III](Forward.md) under its stronger assumptions.

For $n$ independent trials per arm and fixed arm means, $\widehat K$ is a sum of $2n$ independent signed scores divided by $n$. A centered variable in an interval of length $2/n$ has log moment generating function at most $\lambda^2/(2n^2)$. This follows by bounding its second derivative, the variance under exponential tilting, by $1/n^2$ and integrating twice. Multiplying those bounds and optimizing the exponential tail gives
$$
\Pr(\widehat K-K\ge t)\le e^{-nt^2/4}.
$$
For $n=8192$ in each arm the one-sided 99% margin is $2\sqrt{\log(100)/8192}=0.0474196$ to seven decimal places. Compare the observed difference with $0.90+2\sqrt{\log(100)/8192}$, about **0.94742**. This is a proposed cutoff for a lower bound above 0.90, chosen before data. Under the ideal rotating model the uninterrupted scores are all $+1$ and the number of interrupted $+1$ scores must be at most 4311 to pass. The binomial probability of missing the threshold in that idealized case is about $9.54\times10^{-7}$.

**Failure rules.** If the threshold is missed, there is no such certificate from this trial. If a separate calibration bounds a systematic upward shift in the mean difference by $\epsilon$, add $\epsilon$ to the cutoff. With no credible common-channel and readout controls, report the disturbance statistic only. Time drift, conditioning on successful runs or a middle command that also changes the tick undermine the interpretation. A classical controller programmed to disturb its register can reproduce a large difference. The statistic alone does not exclude that model. A significant excess over the rank cap with verified multiplicities would challenge the combined assumptions. No experimental shots have been collected.

For comparison with existing temporal disturbance tests, see [Schild and Emary](https://arxiv.org/abs/1507.05328) and [Wang et al.](https://arxiv.org/abs/1701.04630). Here the two-arm statistic uses a signed product at the two ends. The specific mathematical target is the support and joint approximation bound above. No claim of priority is required.
