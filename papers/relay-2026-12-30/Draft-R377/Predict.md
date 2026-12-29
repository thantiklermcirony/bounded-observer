# How much can a memory of the past buy?

**R377 ensemble argument · 29 December 2026 · Companion to the R376 order comparison**

[Seeded and exact calculations](predict.py) · [Output](predict.txt) · [Finite score algebra](Gain.lean) · [Axiom checks](Gain-log.txt)

Suppose an observer sees the labels of physical events and wants to predict the next label. For a general sequence, knowing the repeat frequency says very little about how useful the entire past could be. For the class below a single adjacent-pair statistic puts a sharp ceiling on that value. The labels can come from a single interacting apparatus. They need not be independent devices.

## 1. A statement that can be scored

Write $P_{ij}$ for the stationary probability that one event has label $i$ and the next has label $j$. Use a typical event, including repeats. Let $q$ be either marginal and $p=\sum_i P_{ii}$. For any allowed record $h$ of the past, let $r_h$ be the true conditional distribution of the next label. Then

```math
 \boxed{\quad
 \mathbb E\|r_h-q\|_2^2 \le p-\sum_i q_i^2 .
 \quad}
```

The right side is the excess repeat probability above independent labels of the same frequencies. If two labels are equally common and $p=0.51$, the root-mean-square change in the conditional probability of the first label is at most $\sqrt{0.01/2}\simeq0.0707$. A rare history can be much more informative.

For any probabilistic forecast $a_h$ the unhalved multiclass Brier loss is $`\|a_h-e_j\|_2^2`$ when the next label is $j$. Conditioning on $h$ shows that mean loss is $`1-\mathbb E\|r_h\|_2^2+\mathbb E\|r_h-a_h\|_2^2`$. Thus the same statement gives the directly testable inequality

```math
 \boxed{\qquad \mathbb E\|a_h-e_j\|_2^2\ \ge\ 1-p.\qquad}
```

No estimate of the base frequencies is needed. Copying the present label as a certain prediction has loss $2(1-p)$. Even the best calibrated use of past information cannot lower this by more than half in this model. This is a claim about a specified scoring rule and mechanism. It is not a limit on all prediction in nature.

## 2. The apparatus

A finite quantum system has a faithful stationary density $\rho$. The unmarked dynamics $D$ generates a unital completely positive semigroup on observables, preserving $\rho$. For each counted label use a completely positive jump map $J_i$ with intensity $k_i=J_i I$. The working assumption of separate balance is

```math
 \sigma_i=J_{i*}(\rho)=(\rho k_i+k_i\rho)/2.
```

No commutation of $\rho$ and $k_i$ is needed. Write $k=\sum k_i$, $\sigma=\sum\sigma_i$, $`b=\mathrm{Tr}\,\sigma>0`$, $KX=(kX+Xk)/2$ and $R=K-D$. Assume $R$ invertible. The full stationary evolution has generator $D+\sum_i J_i-K$. Equivalently the no-event semigroup decays in this finite setting, given the other assumptions. The label effects for the next event are

```math
 E_i=\int_0^\infty e^{-tR}k_i\,dt=R^{-1}k_i,\quad
 \sum_i E_i=I,\quad
 q_i=\mathrm{Tr}\,\sigma_i/b,\quad P_{ij}=\mathrm{Tr}(\sigma_i E_j)/b.
```

The sum identity uses $RI=k$. Both marginals agree since $`R_*\rho=\sigma`$.

An admissible past record gives an ensemble $X_h\ge0$ of unnormalized post-event states with $\sum_h X_h=\sigma$. Its weight is $`\mathrm{Tr}\,X_h/b`$, and the conditional probabilities are $`\mathrm{Tr}(X_h E_i)/\mathrm{Tr}\,X_h`$. A finite history of labels, retained past waiting times, or a coarsening stored in bounded memory is allowed, provided prediction does not change the subsequent mechanism or access future randomness. The ensemble description also permits refinements unavailable to an actual observer. Proving the inequality for this larger set makes it an upper bound. For arbitrary classical records apply the finite result to successively finer finite partitions of the bounded vector of conditional probabilities. The conditional bin averages converge in mean square by the shrinking bin width. There is no simultaneous observation of a future delay in this question.

## 3. The operator identity behind the result

For a real vector $z$ define $Y=\sum_i z_i(E_i-q_i I)$ and $d=RY=\sum_i z_i(k_i-q_i k)$. Put $C=P-qq^T$. Then $\mathrm{Tr}(\sigma Y)=0$ and

```math
 b z^T C z = \mathrm{Re}\,\mathrm{Tr}(\rho Y RY)
 =\tfrac12\left[\mathrm{Tr}(\rho Y kY)
       +\mathrm{Tr}(\sigma Y^2)+\mathrm{Tr}(\rho\Gamma_D(Y))\right],
```

where $\Gamma_D(Y)=D(Y^2)-Y D(Y)-D(Y)Y$ is positive semidefinite by the Lindblad commutator identity. The first equality uses separate balance. For the second, expand $K$ and use $\mathrm{Tr}(\rho D(Y^2))=0$. All three terms are nonnegative.

The important point is that **each of the first two terms separately bounds the prediction gain**. For every history of positive weight put

```math
 M_h=2\int_0^\infty e^{-t\rho}X_h e^{-t\rho}dt,\qquad
 y_h=\mathrm{Tr}(X_hY)/\mathrm{Tr}\,X_h .
```

The integral is algebraic inversion of the anticommutator and has no interpretation as a second physical clock. Faithfulness gives convergence. Differentiation shows $`\{\rho,M_h\}/2=X_h`$ and uniqueness in a diagonal basis of $\rho$ gives $\sum M_h=k$. In particular $M_h\ge0$ even in the noncommuting case. Set $Z_h=Y-y_h I$. Expanding squares gives the exact identity
$$
 2b\left[z^T C z-\mathbb E\left(z^T(r_h-q)\right)^2\right]=
 \sum_h\left[\mathrm{Tr}(\rho Z_hM_h Z_h)
          +\mathrm{Tr}(X_h Z_h^2)\right]
          +\mathrm{Tr}(\rho\Gamma_D(Y)).
$$
Taking the coordinate directions and summing proves the first claim. The Euclidean norm appears here because the chosen forecast loss is quadratic. No physical geometry was inferred from it.

## 4. Consequences for every label and for shared clocks

Taking all directions gives $\mathrm{Cov}(r_h)\preceq(P+P^T)/2-qq^T$. If the observer retains the last label, conditional averaging can only reduce covariance. After omitting zero-frequency labels,
$$
 C^T\mathrm{diag}(q)^{-1}C
 \preceq\mathrm{Cov}(r_h)\preceq(P+P^T)/2-qq^T.
$$
For the row transition $T=\mathrm{diag}(q)^{-1}P$ this implies $`\|Tz\|_q^2\le\langle z,Tz\rangle_q`$, or $`\|2T-I\|_q\le1`$. The measured label process need not be Markov. Its one-step transition matrix still obeys this inequality. Also the mutual information with the record, in nats, is bounded by

```math
 I(\text{next label};h)\le\log\!\left(\sum_i P_{ii}/q_i\right).
```

Apply Jensen to the logarithm of $r_{h,i}/q_i$ under the actual joint law and use $\mathbb E r_{h,i}^2\le P_{ii}$.

If $p=\sum q_i^2$, each $Y_i=E_i-q_i I$ has zero energy. In particular $kY_i=Y_i k=0$ by faithfulness, and $D Y_i$ is a Hamiltonian commutator by the zero noise term. Compress it to the support of $k$. It vanishes there, yet $R Y_i=k_i-q_i k$ lives entirely on that support. Hence
$$
 k_i=q_i k\quad\text{for every label}.
$$
Conversely these equalities give $E_i=q_i I$. From any incoming state the density of the next event of type $i$ at time $t$ is $q_i$ times the total event density because $e^{-tR}k_i=q_i e^{-tR}k$. Thus label probabilities stay fixed even if the pending waiting time is observed. The successive labels are independent with this common law. Labels can still affect later waiting times through their state updates. A common variable intensity is unconstrained.

For $N$ labels, $p\ge\sum q_i^2\ge1/N$. Equality at $1/N$ forces all $k_i=k/N$ without any sign apparatus or independence between streams. For independent devices acting on separate tensor factors, proportionality of two nonzero intensities on different factors forces both to be scalar. For two such devices the sharper lower bound is $(b_1^2+b_2^2)/(b_1+b_2)^2$. This strengthens the R376 independent-source bound and recovers its endpoint. The mechanism for converting proportionality to constant rates is the independent physical realization, not the act of counting alone.

## 5. Sharpness, imbalance and a trap

Let projective jumps reveal a fixed hidden state at unit rate. Then the last label predicts the next with certainty and the gain equals $1-\sum q_i^2$. For a mixing version reset the state at independent rate $g$ from the stationary distribution. The next label conditional on the present one has distribution $s e_i+(1-s)q$ with $s=1/(1+g)$. The ratio of gain to excess repeats is $s$. The constant one cannot be improved even if positive mixing is required. This example selects an ensemble, with no assumption that a nonmixing single path samples all states.

Now retain aggregate balance $`\sum\sigma_i=\{\rho,k\}/2`$ but allow $`\Delta_i=\sigma_i-\{\rho,k_i\}/2`$ for the individual labels. In coordinate $i$ the left side of the energy identity acquires the extra term $\mathrm{Tr}(\Delta_i E_i)$ in $b C_{ii}$. Each $\Delta_i$ has zero trace. Because $0\le E_i\le I$, the forecast loss obeys

```math
 \mathbb E\|a_h-e_j\|_2^2\ \ge\
 1-p-\frac{1}{2b}\sum_i\|\Delta_i\|_1 .
```

An accurate forecaster can witness failure of separate balance even if adjacent labels alone look independent. The bound is sharp. Advance deterministically around the four labels $+,+,-,-$ in uniform phase at the events of a unit-rate Poisson clock. Record the label of the new slot. Every ordered pair of signs has frequency $1/4$, yet the last two signs identify the phase and predict the next exactly. Here $p=1/2$, the best loss is zero, the gain is $1/2$ and the normalized imbalance sum is $1/2$. Aggregate balance holds. The individual labels are unbalanced. This is a counterexample to applying the original bound without its physical assumptions.

## 6. A finite test and proof status

For a forecast chosen before the next event form $`W=\|a_h-e_j\|_2^2-\mathbf1_{\{i\ne j\}}`$, where $i$ is the present label. Under separate balance the mean is nonnegative and $-1\le W\le2$. In $n$ independently sampled stationary trials, a predeclared rejection at $\bar W\le-t$ has probability at most $\exp(-2nt^2/9)$ under that hypothesis by Hoeffding's inequality. For example $n=400,t=1/4$ gives less than $0.00387$. A forecast algorithm can be trained on separate data. This test must not be applied to overlapping pairs as if they were independent. Unrestricted dependence and unknown sampling can also produce a violation. No experiment was run. [The classical result](Classical.md) and [the quantum result](Stream.md) derive separate tests for overlapping pairs.

[Gain.lean](Gain.lean) formalizes the finite transfer from per-label bounds to the quadratic gain and zero-surplus conclusion. The physical identity, the matrix inequalities and the extension to records beyond finite partitions are written proofs for review. [The script](predict.py) verifies exact examples and 300 finite complex matrix cases. The fitted photon result in R376 is a separate experiment and provides no direct test of the memory theorem.
