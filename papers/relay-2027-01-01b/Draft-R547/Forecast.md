# Predict a reading before opening the last envelope

**Daniel John Murray · Bounded Observer R547 · 1 January 2027 · Written consequence and prospective design**

[Theory](FromInside.md) · [Code](real.py) · [Results](real.txt) · [A separate hidden-switch test](Blind.md)

Choose $m\ge1$ unitary loop labels from a single fixed model of known positive size $d$. Normalize a bag of size $k$ by $d^k$. This normalization is for this test only. The number of cycles in a journey comparison can change, so substituting these values directly in the original counts test would change it.

Write $`z_j=\mathrm{Tr}\,T(g_j)/d=a_j+i b_j`$ so $|z_j|\le1$. The single readings are $a_j$. For two separate loops, including repeated labels, the pair reading $s_{ij}$ obeys

$$
 D_{ij}=a_i a_j-s_{ij}=b_i b_j .
$$

Two separate loops and a single concatenated word are different questions. We know the singles and may request only unordered pairs from the menu. No other relations are given. We count distinct settings with exact answers for guaranteed prediction in the worst case.

## One comparison per entry

Scan self-pairs until the first $D_{pp}>0$. Previous entries have $b_i=0$. Choose $b_p=\sqrt{D_{pp}}$ and request the remaining $D_{pj}$ to obtain $b_j=D_{pj}/b_p$. If no pivot exists all imaginary parts vanish. The total is **$m$ settings**. The answer determines every real bag score from this menu, since a simultaneous sign flip changes none of them.

This is optimal. On the all-zero table, omitting even one self-pair permits a nonzero imaginary part there. Every answer so far would be unchanged. A design fixed before any pair answers must include **all $m(m+1)/2$ settings**. For each missing off-diagonal pair, choose just those two imaginary parts nonzero and switch the sign of one. Only the missing pair changes. This lower bound holds already at size two. On free generators realize $z=r e^{i\phi}$ by a diagonal unitary with entries $e^{i\phi}(r\pm i\sqrt{1-r^2})$. Known relations or extra permitted queries can change the cost.

## An error bound that survives a vanishing pivot

Suppose the measured singles and requested pairs have simultaneous absolute error at most $\delta>0$. Clip to $[-1,1]$. Use all $m$ diagonals, choose a largest estimated diagonal $\widehat D_{pp}$, then read the $m-1$ remaining entries of its row. Set

```math
 U=\widehat D_{pp}+3\delta,\qquad
 g_i=\mathrm{clip}_{[-U,U]}(\widehat a_i\widehat a_p-\widehat s_{ip}).
```

Then $\max_i b_i^2\le U\le b_p^2+6\delta$. A negative $U$ contradicts the premises. Predict $s_{ij}$ by clipping $\widehat a_i\widehat a_j-g_i g_j/U$ to $[-1,1]$, using zero for the fraction when $U=0$. **Every pair error is at most $14\delta$.**

Indeed the product of two singles has error at most $2\delta$. Each $g_i$ is within $3\delta$ of $b_i b_p$ since the target lies inside the clip interval. In their product each factor is bounded by $U$, so the two replacements cost at most $6\delta$ after division by $U$. The remaining error $|b_i b_j|(U-b_p^2)/U$ is at most $6\delta$. For $U=0$ every $b_i$ vanishes. Clipping the final answer cannot increase error. For a sampled adaptive design the simultaneous error guarantee must account for selection, for instance by covering all eligible settings in advance.

## A specific future test

Prepare a control in $|+\rangle$ with one maximally mixed target per loop. Conditionally apply the product of the operations on separate targets. The off-diagonal of the control density matrix is half the normalized trace or its conjugate, so the $X$ readout has mean equal to the normalized real score. This requires calibrated phase control, repeatable preparation and suitable independence. It is an implementation proposal within ordinary quantum mechanics.

Predeclare seven settings $A,B,C,AB,BB,BC,AC$ and 1,200 independent signs per setting with stable means. Here $AB$ denotes a bag. Reserve $AC$ unseen. Using [Hoeffding's bound](https://doi.org/10.1080/01621459.1963.10500830) for signs and a union bound, all seven intervals of radius $h=\sqrt{2\log(14/0.05)/1200}=0.0969088\ldots$ cover simultaneously with probability at least 95%.

For training data form intervals for $D_{AB},D_{BB},D_{BC}$ by interval arithmetic on the first six means. If the lower end for $D_{BB}$ is positive, project

$$
 s_{AC}=a_A a_C-D_{AB}D_{BC}/D_{BB}
$$

onto an interval by the same arithmetic and intersect with $[-1,1]$. Flag if the reserved interval is disjoint. If the pivot is uncertain, return inconclusive. The false flag guarantee is joint over all measurements. It is not conditional on having selected a particular training outcome.

**Synthetic example.** Suppose each single has 600 positive signs, $AB$ and $BB$ each have 114, and $BC$ has 1,086. The means are $0,0,0,-0.81,-0.81,+0.81$. A realization has $z_A=z_B=0.9i$ and $z_C=-0.9i$. The point prediction for $AC$ is $+0.81$. Put $l=0.81-h-h^2$ and $u=0.81+h+h^2$. The projected interval $[l^2/u-h^2,u^2/l+h^2]\cap[-1,1]$ is approximately **[0.531036, 1]**. At most 860 positives out of 1,200 in the sealed setting would flag a mismatch for those training values.

A mismatch challenges a common fixed model together with the readout assumptions. Agreement on this menu does not establish the law on every word. No physical trials were run. The script also checks 3,279 exact instances, 15 single-entry ambiguities and 1,000 perturbed tables. These checks illustrate the written proof.
