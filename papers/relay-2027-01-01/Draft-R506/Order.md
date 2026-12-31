# The same inference without an external clock

[Guide](README.md) · [Two-plane test](Records.md) · [Machine checks](Kernels.md) · [Calculations](order.py) · [Results](order.txt)

The original question asks whether observers can establish the behavior of their own records without first being handed the physical stage they hope to reconstruct. Here we remove the numerical duration, stationarity and differentiability assumptions from the identification theorem. We retain an ordering of interventions and a rule for composing the operations between them.

## 1. A condition stated entirely in observed probabilities

Let the available marks form any totally ordered set. For each pair $a\le b$ and each finite number $n$ of exposed $d$-level systems, assume a visible positive trace-preserving real linear map $V_n[b,a]$ on the symmetric matrices. Keep the permutation and disposal assumptions of [Records](Records.md#1-contract). Require identity over a repeated mark and

```math
V_n[c,b]\,V_n[b,a]=V_n[c,a].
```

This is a real assumption about memory. If a record affects a later operation, include it in the description before imposing such a composition rule. The marks label the history. There are no equal-step or length requirements.

On any passage $a$ to $b$ let $F[b,a]$ denote the joint failure probability of the two independent four-ray preparations in [section 2](Records.md#2-the-observable-condition). Each passage is tested on separate repetitions. Inserting physical measurements during the actual passage can change the law. For any finite list of marks $`a=a_0<\cdots<a_k=b`$, define
$$
S=\sum_{i=1}^k F[a_i,a_{i-1}],\qquad
B[b,a]=\inf_{\text{finite lists from }a\text{ to }b} S .
$$
For the empty passage take zero. The marked lists do not have to be nested. The test plane can be specified separately for each passage if all the choices are included in the protocol.

**Theorem.** If $B[b,a]=0$ on every passage, there is exactly one family of real completely positive trace-preserving maps on the full matrices at every size that agrees with all the visible answers, composes along the marks and respects permutation and disposal. More generally, even when $B$ is positive, two such families can differ on a given passage by at most $16 B[b,a]$ in total variation for **any** final measurement, allowing any protected ancillary system. Cap this bound at one. For $d=2$, existence holds without any condition on $B$.

## 2. Proof

**Approximate a passage.** By the static argument in [Records, sections 3 and 4](Records.md#3-the-representation-supplied-by-the-records), at each passage there is a family of real channels whose answers on visible states differ by at most $16F$ in trace distance, uniformly over all sizes. The construction replaces orbits on the exceptional part by identity. A real density output on either side has trace one. At $d=2$ an exact static choice is available instead.

**Combine a finite set of requirements.** Fix finitely many marks, and between each consecutive pair choose a finite list with arbitrarily small total cost. At $d=2$ use just the consecutive pairs with exact choices. Compose the selected channels on the small pieces to define the maps between all the original marks. They compose exactly, including at every size, and preserve disposal and permutations. Their visible error over any requested passage is at most 16 times the sum of the costs on its pieces. Indeed the ideal intermediate outputs are real densities and the approximate channel contracts trace distance. This proves the claim by telescoping. The total cost can be made arbitrarily small because the initial list is finite.

**One family for all marks.** The space of assignments of real channels to all triples $(b,a,n)$ is compact in the product topology by compactness of finite-dimensional Choi sets and the compact product theorem. Each constraint on agreement, disposal, permutation or composition has a continuous nonnegative residual using finitely many coordinates. For any finite list of constraints the construction above makes all residuals arbitrarily small. Assign unused coordinates arbitrarily. The closed conditions that residuals be at most each positive tolerance have the finite intersection property. A point in their common intersection has all residuals zero. The abstract compactness argument is [Record506.glue](Record.lean).

**Uniqueness and stability.** For any two exact completions of a passage their directing measures have the same orbit law. On $f<1/4$ the completely positive orientation is unique. The two averages therefore have a common channel contribution of mass at least $1-16F$. The other contributions each have mass at most $16F$. This gives a trace distance bound of $16F$ even for an arbitrary input entangled with a protected spectator, since every selected component is a channel. Apply the bound to any list of pieces. The trace distance between the two evolving states increases by at most $16F$ per piece by contraction and the triangle inequality. Infimizing gives $16B$. If this vanishes, the two families agree on every input, hence as maps on full matrices. This also proves the continuous uniqueness statement when $F(s)=o(s)$ by using equal subdivisions in that special case.

## 3. Recovering the answer constructively

Assume there is a completion. For each piece retain its visible even block. Fill its missing odd block using the cubic expression from [section 6](Records.md#6-what-actually-determines-the-missing-entries). Mixed parity terms vanish. Call the resulting linear estimator $R_i$. It need not be positive.

On Hermitian inputs, using induced trace norm, $R_i$ differs from the true channel by at most $24F_i$. To see this, project input and output test onto their odd parts by $(X-X^T)/2$. This contracts both trace norm and operator norm. For any such unit-norm input and dual test, the latent coefficient has modulus at most one. The cubic estimate therefore applies directly by trace norm duality. Its added $Y$ input on the plane is divided by two and the added $Y$ test has operator norm one. The resulting even Hermitian tensors are real symmetric. This estimate uses the ordinary induced norm, with no claim of the same constant after arbitrary tensor extension of the estimator.

Since a channel contracts the Hermitian trace norm, multiplication of the estimators has error bounded by
$$
\prod_i(1+24F_i)-1\ \le\ \exp(24 S)-1 .
$$
Expand the product into error terms or iterate the triangle inequality. Every sequence of lists with cost tending to zero thus reconstructs the same full map without fitting a generator or a timeline. At fixed size $n$ the required visible coefficients use at most $n+3$ slots. Full existence still uses the hierarchy at every size.

## 4. Examples and limits

**Independent changes.** Suppose on each mark interval a visible signal contracts by a factor $r$ in $(0,1]$ under independent depolarization. The factors multiply along the order. The double failure probability is $(1-r)^2/4$. Along any list with the largest single loss tending to zero the sum tends to zero, since $\sum_i(1-r_i)\le-\log\prod_i r_i$. No regular spacing is required.

**Synchronized changes.** Use the first [common-event example](Stress.md#1-the-entire-one-system-rate-interval-can-survive). Let $r$ be the probability no event occurs. The double failure probability is $(1-r)/4$. At least one event erases both visible inputs independently conditional on the common event history. The sum over any list is at least $(1-\prod_i r_i)/4$. The single-piece list attains this lower bound. A finer list cannot remove that ambiguity.

The condition involves an infimum, not a claim that adding every possible checkpoint improves a test. One finite list with small cost already bounds the disagreement of any two completions, subject to calibration errors and the assumptions. A proof of zero cost need not be experimentally available. No external clock was used in the argument. No direction of time, causal order or capacity to implement these interventions has been derived.
