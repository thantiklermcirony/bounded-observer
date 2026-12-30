# When a warning becomes rarer as the experiment gets longer

**Daniel John Murray · Bounded Observer R442 · 30 December 2026 · Written theorem for review**

[Study guide](README.md) · [Budget argument](Dual.md) · [Worked model](Model.md) · [Time scale](Time.md) · [Fixed law](../Draft-R441/Main.md)

A warning with probability of order $1/N$ per visit sits exactly where the survival chance after $N$ visits can stay between zero and one. How much of the history must a simulator remember?

## Model

Use [R441's access conditions](../Draft-R441/Main.md). For each horizon $N$, one private pure launch, one stationary unitary, a quiet port and a projected warning retained exactly through $N$. The reference uses the same instrument on every visit of that horizon. Both target and replacement can vary with $N$. Input space $S$ and output port $A_{\rm out}$ have fixed finite dimensions $s,h$. A user can save all outputs, keep quantum references and supply a fresh allowed input on every quiet step. All user registers are external. Error is the largest trace distance (half the trace norm difference) of the complete flagged user states through any prefix. This includes the probability of the branch being observed.

Let the quiet maps $K_{i,N}:S\to A_{\rm out}$ converge to $K_i$ in a common finite Kraus list, allowing zero padding. Define
$$
 D_N=I-\sum_i K_{i,N}^\dagger K_{i,N}\succeq0,\qquad
 N D_N\longrightarrow A\succeq0 .
$$
Thus the limiting quiet map preserves trace. Write $\sigma_{\rho,N}$ for the environmental matrix with entries $\mathrm{Tr}(K_{i,N}\rho K_{j,N}^\dagger)$, and $\sigma_\rho$ for its limit. Use bits and define
$$
 H(\rho)=S(\sigma_\rho),\qquad d(\rho)=\mathrm{Tr}(A\rho)/\ln 2 .
$$

## Result

For fixed $0<\epsilon<1$, let $m_N^\star$ be the least total apparatus dimension sufficient at error at most $\epsilon$. Put $B=-\log_2\epsilon$. Then

```math
 \boxed{\displaystyle
 \lim_{N\to\infty}\frac{\log_2 m_N^\star}{N}=
 R_\epsilon=\max_{0\le x\le1,\ \rho}\{x H(\rho):x d(\rho)\le B\}.}
```

The fraction $x$ is how much of the experiment the examiner needs. The optimal strategy for the lower bound uses **one repeated input purification**. The upper bound allows entanglement and feedback at every visit.

In particular if $A=aI$ with $a>0$, the answer is $\max H$ times $\min(1,\ln(1/\epsilon)/a)$. At zero hazard it is $\max H$. In [an unequal-hazard example](Model.md) both the best input and the most revealing time matter. These are families of experiments. A time scale and a physical mechanism for changing the interaction strength need their own justification. See [the time check](Time.md).

## 1 · A test at a fraction of the horizon

Take $`0\le R<R_\epsilon`$. Pick $\rho,x$ with $xH(\rho)>R$ and $`xd(\rho)<B`$ by slightly shortening a maximizing prefix if necessary. Repeat the same input purification for $n=\lfloor xN\rfloor$ visits and store the outputs and references. Put

```math
 p_N=\mathrm{Tr}\,\sigma_{\rho,N}=1-\mathrm{Tr}(D_N\rho).
```

The all-quiet weight satisfies $p_N^n\to 2^{-x d(\rho)}>\epsilon$. Given that branch, the eigenvalue distribution is the product of $n$ copies of the spectrum of $\sigma_{\rho,N}/p_N$, ignoring zeros.

These spectra vary with $N$, but their entropies converge to $H(\rho)$. The self-information variance is uniformly bounded, since $y(\log_2 y)^2$ extends continuously to zero and the number of entries is fixed. Chebyshev and the spectral support split in [R441](../Draft-R441/Main.md) show that any projection of rank at most $2^{NR}$ captures vanishing conditional weight. The simulator on the quiet branch has rank no greater than its total dimension. Ask for quiet and the complement of its support. A device below this size on any subsequence must eventually fail there, even on the unconditional event. This proves the lower bound.

## 2 · An upper bound uniform in the examiner

Let $F_N$ be the single-step moment function of [R441](../Draft-R441/Main.md) for the instrument at horizon $N$. Zero or dependent Kraus entries can be removed by a unitary change of basis. This preserves the nonzero environmental spectrum for every input. For every fixed $u>0$,
$$
 N F_N(u/N)\ \longrightarrow\ \max_\rho(uH(\rho)-d(\rho)).
$$
To prove this uniformly, let $s_i$ be the eigenvalues of the normalized quiet environment and put
$$
 f(s,t)=(1+t)\log_2\sum_i s_i^{1/(1+t)} .
$$
The quantity to maximize before multiplication by $N$ is $\log_2 p_N+f(s,u/N)$. Uniformly in $\rho$, $p_N$ tends to one, $N\log_2 p_N\to-d(\rho)$, and the normalized environment converges to $\sigma_\rho$. Here $f(s,0)=0$ and its derivative in $t$ is the entropy of the normalized powers of $s$. This derivative is continuous on the compact probability simplex times $[0,1]$, including zero entries. The mean value theorem and uniform continuity therefore give the asserted limit.

Apply the first-crossing construction separately for each $N$ at $t=u/N$, with a fixed candidate rate $R>R_\epsilon$. It gives one stationary unitary with dimension at most

```math
 [h(N+1)+sN(N+1)/2]\,2^{NR}
```

and worst error at most $2^{-uR+N\max(0,F_N(u/N))}$. The last expression tends to $2^{-uR+G(u)}$, where $G(u)=\max(0,\max_\rho(uH(\rho)-d(\rho)))$. Entropy of a density matrix is continuous and concave here. Concavity follows by diagonalizing a mixture, using scalar concavity on the diagonal distributions and the entropy increase of taking each diagonal. Hence [the scalar dual argument](Dual.md) gives a finite $u>0$ for which the limiting bound is strictly below $\epsilon$. All sufficiently long horizons meet the error budget. Let $R$ decrease to $R_\epsilon$.

## 3 · What an observer can still distinguish

For a dimension budget $\lfloor 2^{NR}\rfloor$ at an interior rate $`0<R<\max H`$, the least achievable error tends to $2^{-C(R)}$, where

```math
 C(R)=\min\{x d(\rho):x H(\rho)\ge R,\ 0\le x\le1\}.
```

Indeed choose $R'>R$ and a minimizing pair at $R'$. The prefix test bounds limiting error below by $2^{-C(R')}$. For the upper bound use an intermediate rate $`R''<R`$ close enough that the polynomial overhead fits the budget eventually. Optimizing the fixed slope gives $2^{-C(R'')}$ by [duality](Dual.md), capped at one. Continuity of the convex cost in the interior proves equality. Exponentially specified size alone need not settle the error at an endpoint.
