# Can an observer check the pair assumption?

**Daniel John Murray · Bounded Observer R429 · 30 December 2026 · Local working proof**

[The law inferred with a pair assumption](../Draft-R428/Signs.md) · [Echo measurements](../Draft-R427/Echo.md) · [Check](order.py) · [Output](order.txt)

The sign theorem assumed that each interaction in the unknown motion touches at most two qubits. Here that premise can be tested using just **one more aggregate statistic** beyond its singleton data. It is an average of product autocorrelations, not a count of shots. This result still assumes the identified qubits constitute the full system, static Hamiltonian evolution, calibrated time and the normalized trace. A hidden multiplicity changes the answer.

## 1. A nonnegative certificate from two averages

Let $n\ge2$. Write an arbitrary Hermitian matrix as $H=\sum_S H_S$ in orthogonal Pauli supports, including $H_\varnothing$ scalar. Put $`e_S=\|H_S\|_2^2`$ in normalized trace and $e_k=\sum_{|S|=k}e_S$. The first derivatives of the one-site records determine the fields exactly as in [R428](../Draft-R428/Signs.md), even with all higher terms present. Thus $e_1$ is known.

For a set $T$, choose independently a uniform Pauli from $I,X,Y,Z$ at each site of $T$, identity elsewhere. Let

```math
 F(T)=\lim_{t\to0}\frac{1-\mathbb E_P\tau(Pe^{itH}Pe^{-itH})}{t^2}
 =\frac12\mathbb E_P\|[P,H]\|_2^2
 =\sum_{S\cap T\ne\varnothing}e_S.
```

The second equality follows by differentiating twice. For the last one, each overlapping Pauli term anticommutes with probability one half. Distinct output strings for a fixed $P$ are orthogonal. Thus one detector can test the aggregated response without determining the coefficient of each product separately. Preparing a joint input and reading the corresponding product still requires resources beyond the singleton experiment.

Put $`G=\sum_i F(\{i\})`$ and let $\overline F_2$ be the average $`F(\{i,j\})`$ over uniformly chosen unordered distinct pairs. Define
$$
 \boxed{Z=(2n-3)G-n(n-1)\overline F_2+e_1
       =\sum_{k\ge3} k(k-2)e_k.}
$$
Indeed $`F(i)+F(j)-F(ij)=\sum_{S\supseteq\{i,j\}}e_S`$. Summing over pairs gives $\sum_k\binom{k}{2}e_k$. Double the result, subtract $G=\sum_k k e_k$ and restore the singleton term.

Consequently $Z=0$ **if and only if** the drift is at most two-body. A negative exact answer contradicts the measurement assumptions. The squared distance $D_{\rm out}$ to this family in normalized trace obeys the sharp bounds for $n\ge3$
$$
 Z/[n(n-2)]\ \le\ D_{\rm out}=\sum_{k\ge3}e_k\ \le Z/3 .
$$
A single nonzero product on three or on all $n$ sites attains the corresponding equality. Passing supplies the missing premise of R428. The remaining full-rank and sign tests still apply separately.

For a proposed list of allowed edges, add twice the sum of $F(i)+F(j)-F(ij)$ over forbidden pairs to $Z$. This is still nonnegative and vanishes exactly for a generator on the permitted sites and pairs. The forbidden-edge weighting uses additional knowledge of which pair was sampled. A single average with nonuniform sampling can implement it using the known singleton values.

## 2. What the additional statistic buys

On four qubits take $H=Z_1Z_2+Z_3Z_4$ or $H'=Z_1Z_2Z_3Z_4$. Every singleton table agrees at every lag. Longitudinal axes stay fixed, each transverse self-return is $\cos(2t)$ and all other entries vanish. Each spin belongs to one commuting term in each model. For both $G=4$ and $e_1=0$. Yet $\overline F_2=5/3$ for the first and $1$ for the second, so the answers are respectively zero and eight. Even unlimited waiting with singleton records alone cannot test the full class uniformly. This example is rank deficient on the pair side. It proves a worst-case obstruction, with no conclusion about the minimum extra information for the generic cases alone.

If an unobserved spectator is permitted, all the formulas for $F$ still count support on active sites after summing over spectator coefficients. But the first derivatives recover only the visible fields, missing the positive weight $u$ on active singletons coupled to traceless spectator operators. Now the displayed test measures $\sum_{k\ge3}k(k-2)e_k-u$. For example $Z_1 Z_2 Z_3+\sqrt3 Z_1 Z_r$ with spectator $r$ gives a false zero. This is a direct reason to verify the multiplicity in [R427](../Draft-R427/Normalizer.md).

There is a test of **active order alone** even with unknown multiplicity. For distinct $i,j,k$, sum the three singleton values, subtract the three pair values and add $F(ijk)$. Inclusion–exclusion gives the total weight whose active support contains all three sites. Sum over all triples to obtain $\sum_k\binom{k}{3}e_k$. This vanishes precisely when the active order is at most two. Once that holds, the earlier $Z$ gives $-u$. These two tests still miss spectator couplings supported on active pairs. To check those, measure visible pair coefficients by joint output slopes and compare their squared sum with the inferred pair weight. Equivalently apply [the projection residual](../Draft-R427/Drift.md) for a pair span. The spectator alone is unidentifiable by active returns.

## 3. What finite readings can reject

Suppose the spectral diameter is bounded by $W$. At nonzero time $t$ replace $F(T)$ by the measured numerator divided by $t^2$. If the mean autocorrelation is accurate to $\xi$, the error is at most
$$
 u(t)= W^4 t^2/24+\xi/t^2.
$$
The autocorrelation is real and even. Its fourth derivative is bounded by $W^4$ in the energy basis. This bound applies directly to averaged settings. If the separately estimated field weight has absolute error at most $v$, and the same $u(t)$ bounds the per-site mean $G/n$ and pair mean, then
$$
 |\widehat Z-Z|\le n(3n-4)u(t)+v .
$$
This is an absolute bound. Its size grows quadratically with the site count. A positive lower endpoint rejects a purely pair law. An interval touching zero gives an upper bound on higher terms without certifying their absence. Trial noise, time jitter and calibration of the pair preparation have to be covered. A correlated preparation error can invalidate the comparison.

The ingredients are related to the influence and coverage identities discussed in [Echo, Section 6](../Draft-R427/Echo.md) and to [Hamiltonian property testing](https://arxiv.org/abs/2403.02968). Here the purpose is a narrow compatibility test between two stages of reconstruction. Neither priority nor optimal sample complexity is claimed.
