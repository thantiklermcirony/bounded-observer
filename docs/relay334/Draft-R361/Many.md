[R361 review draft](README.md) · [Reading guide](../README.md) · [Archived source](../../../papers/relay-2026-12-29/Draft-R361/Many.md) · [Lean index](../../../proofs/relay334.md) · [Rebuild](../build.py)

# What would it cost to answer a whole list?

**R361 · Simultaneous questions · Written proof in finite quantum theory**

[One question](../../../papers/relay-2026-12-29/Inside-R360/Seed.md) · [Checks](../../../papers/relay-2026-12-29/Draft-R361/many.py) · [Results](../../../papers/relay-2026-12-29/Draft-R361/many.txt) · [Successive trials with memory](Cost.md)

Imagine two laboratories parting with a box of prepared equipment each. Give them separate lists of random questions. Each laboratory can use its **whole** list to produce its answers. How much interaction before separation does the observed agreement require?

There are two sharply different answers. The best possible score for a million entries can be prepared with less than twice the integrated interaction norm required for one. That construction puts exponentially many channels into a single interaction. Limiting the structure of the interaction changes the conclusion, even when the answers are imperfect.

## 1. Resources and result

Start in a product state across a fixed split, possibly conditioned on a free shared classical label. Purify locally and keep all environments. Use unitary preparation, including coherent controls, with Hamiltonian $H_L+H_R+J$. Charge $`A=\int\|J\|_\mathrm{op}\,dt/\hbar`$. Give each laboratory a fresh independent uniform $N$-bit question **after** the last contact. Both entire strings are independent of all preparation, including the label. Allow any local joint measurement producing an $N$-bit answer. No subsequent communication, dropped answers or postselection.

Entry $i$ wins when $a_i\oplus b_i=x_i y_i$. Let $w$ be the population mean win probability across entries. No assumption of independent answers.

* At $`w_*=(1+1/\sqrt2)/2`$, the exact minimum of $A$ is $\arccos(2^{-N/2})$. This holds for a worst-case or mean budget over labels.
* Write $R$ for the operator Schmidt rank of $J$, the least number of product operators whose sum is $J$. Set $C(R)=2\sqrt R$ for $1\le R\le e^2$ and $C(R)=e\log R$ for $R>e^2$. Zero coupling contributes zero. In natural logarithms,

```math
\mathbb E\int C(R(t))\|J(t)\|_\mathrm{op}\,dt/\hbar\ \ge\
\begin{cases}
N\log 2 & w=w_* ,\\
0.00195\,N & w\ge0.85 .
\end{cases}
```

Use the stronger line when both apply. There is a strictly positive coefficient for every fixed $w>3/4$. The second bound is deliberately conservative. The expectation averages classical preparation branches. We may also sum the integrand over separate Hermitian terms $J_j$ with their individual ranks and norms. Do not use a single term's rank with the norm of the whole Hamiltonian.

For example, if every crossing term acts on just one qubit on each side, its rank is at most four, even with local ancillary systems. The sum of integrated term norms is at least $N\log(2)/4$ at perfection and $0.00195N/4$ at 85 percent. Independent pair rotations give an upper cost of $\pi N/4$ at perfection. If the **whole** coupling has bounded operator Schmidt rank, even its unsplit norm cost must grow at least linearly. At any fixed positive total action cap, a persistent advantage requires exponentially growing peak rank over time and preparation labels as the lists lengthen. These are constraints on a generator, not a distance, a speed, an energy bill or a graph of space.

## 2. Why perfect answers require so many directions

Dilate the joint measurements locally with a common blank ancilla and a setting-dependent unitary. For each fixed string the answer signs are commuting reflections. Fix a coordinate, the classical label and all the **other** questions. This leaves a standard CHSH test. Its score cannot exceed $`w_*`$, so equality of the full mean implies equality in every such test of positive weight, almost surely for continuous labels.

Write $A_0,A_1,B_0,B_1$ for its reflections and $\psi$ for the prepared pure state. Suppress tensor identities. The sum of squared norms of $(A_0-(B_0+B_1)/\sqrt2)\psi$ and $(A_1-(B_0-B_1)/\sqrt2)\psi$ equals four minus $\sqrt2$ times the CHSH expression. Hence

$$
A_0\psi=(B_0+B_1)\psi/\sqrt2,\qquad A_1\psi=(B_0-B_1)\psi/\sqrt2 .
$$

These identities invert as well. Fixing Bob's context shows that changing Alice's other questions leaves each vector $A_x\psi$ unchanged. On Alice's Schmidt support this gives equality of the operators by the Schmidt expansion. Each $A_x$ preserves that support since the right side acts only on Bob. The reduced state commutes with each $A_x$ by partial trace and Hermiticity of its transferred operator. Interchanging sides gives the same facts for Bob.

Within an entry $A_0,A_1$ anticommute on the support. Transfer two successive applications in reverse order to Bob and use $`\{B_0+B_1,B_0-B_1\}=0`$. Across entries all chosen signs commute there, since the two questions can occur in one string. On every positive eigenspace of Alice's reduced state, simultaneously diagonalize the $N$ zero-question signs. The corresponding one-question signs flip exactly their own coordinate. All $2^N$ joint eigenspaces therefore have the same dimension. Each positive eigenvalue has multiplicity at least $2^N$, hence is at most $2^{-N}$.

Consequently the entropy is at least $N\log 2$, and the largest overlap with a product vector is at most $2^{-N/2}$. In the interaction picture the initial vector is product and the angular speed is at most $`\|J\|/\hbar`$ by the energy variance bound. This proves the claimed angle. For attainment put $d=2^N$, $u=|0,0\rangle$ and $v=\sum_{j=1}^{d-1}|j,j\rangle/\sqrt{d-1}$. The norm-one generator

$$
G=i(|v\rangle\langle u|-|u\rangle\langle v|)
$$

rotates $u$ in that plane to $d^{-1/2}\sum_{j=0}^{d-1}|j,j\rangle$ in angle $\arccos(1/\sqrt d)$. This is exactly $N$ Bell pairs in binary notation. The usual $Z,X$ and $(Z\pm X)/\sqrt2$ measurements attain the score. The ordinary matrix rank of $G$ is two, while its **operator Schmidt rank** is $2(d-1)$ by expansion in orthogonal matrix units. This difference explains the small price of the global rotation.

## 3. What survives imperfect answers

Let $S$ be the entropy of the prepared pure state on one side, conditional on a single label. Dephase the state in its Schmidt expansion to obtain a separable comparison state. The quantum relative entropy to this state is $S$. All subsequent observations, including fresh questions, give classical distributions $P,Q$ respectively. By [data processing](https://arxiv.org/abs/1512.06117), $S\ge D(P\Vert Q)$. For any real payoff $F$, tilting $Q$ by $e^F$ and using nonnegative relative entropy gives

$$
S\ge \mathbb E_P F-\log\mathbb E_Q e^F.
$$

Under $Q$ it suffices to bound deterministic classical answers depending on entire local strings, by convexity. Write $Z=\sum_i A_i(X)B_i(Y)(-1)^{X_iY_i}$ for the sum of win signs. For integer $t\ge1$ and $s>0$, set $F=sZ/t$ and

$$
M_t(s)=\tfrac12\left(e^s+2^{-t}\sum_{k=0}^t {t\choose k}e^{s|2k/t-1|}\right).
$$

Then $(\mathbb E_Q e^F)^t\le M_t(s)^N$. Here is the step protecting against arbitrary dependence between answers. By Jensen first condition on the entire left string $X$ and take $t$ independent copies of the right string. For these fixed copies let $u_i,v_i$ be the sums of Bob's signs divided by $t$ in the two groups with $Y_i=0,1$. Whatever Alice does, the exponent is at most $s\sum_i|u_i+(-1)^{X_i}v_i|$. Now the bits $X_i$ really are independent. For $k$ copies in the first group, the average of $e^{s|u+v|}$ and $e^{s|u-v|}$ is separately even and convex in $u,v$. On the rectangle $|u|\le k/t, |v|\le1-k/t$ its maximum is $(e^s+e^{s|2k/t-1|})/2$. After this replacement only the group counts remain, independent binomials across columns. This proves the moment bound.

Apply it for each label and average. Since the expression is affine in the score,

```math
\mathbb E S\ \ge\ N\,[s(2w-1)-\log M_t(s)]/t.
```

At $w\ge0.85$ use $t=12$, $s=11/20$. The [rational check](../../../papers/relay-2026-12-29/Draft-R361/many.py) proves $M_{12}(11/20)<\exp(0.3616)$. More generally $M_t'(0)\le(1+1/\sqrt t)/2$ by the binomial variance, so a large enough fixed $t$ and a small enough $s$ work for any $2w-1>1/2$.

This is a population inequality. An estimate from one noisy list requires a separate confidence argument. For example, for the event $Z\ge Nh$ under any classical strategy the same proof gives probability at most $\exp(-N[sh-\log M_t(s)]/t)$ by Markov's inequality. No binomial distribution for the wins was assumed.

## 4. How fast can the entropy grow?

Here is a direct finite-dimensional bound in terms of instantaneous operator Schmidt rank. Work in a Schmidt basis at one time with positive probabilities $p_i$. For a Hermitian term $J$ put $J_{ij}=\langle i,i|J|j,j\rangle$ and

```math
f(z)=\sum_{i,j}\sqrt{p_i p_j}\,(p_i/p_j)^{z/2}J_{ij}.
```

On $\Re z=0$, $`|f|\le\|J\|`$. On $\Re z=1$ the bra has coefficients of absolute value $p_i$ and the ket has coefficients of absolute value one. For each bra basis product, $J|i,i\rangle$ has Schmidt rank at most $R$ and Euclidean norm at most $`\|J\|`$. Its coefficient matrix therefore has trace norm at most $`\sqrt R\|J\|`$. Pairing with a diagonal matrix of operator norm one proves $`|f|\le\sqrt R\|J\|`$ there. Hermiticity gives the other edge. The three-lines inequality on each half-strip gives $`|f(z)|\le R^{|\Re z|/2}\|J\|`$ for $|\Re z|\le1$. The finite sum is bounded on these strips.

Differentiating the entropy along Schrödinger evolution gives $|\dot S_J|=2|f'(0)|/\hbar$. Indeed the commutator with $\log\rho_L$ inserts $\log p_i-\log p_j$. Zero Schmidt values contribute zero at first order, since a zero singular value grows at most linearly and $-x^2\log x^2$ has derivative zero at zero. Equivalently use the Hermitian dilation of the coefficient matrix and differentiate the trace of that continuously differentiable scalar function. Cauchy's estimate on radius $`0<a\le1`$ now gives

```math
|\dot S_J|\le 2 R^{a/2}\|J\|/(a\hbar).
```

Choose $a=1$ for $R\le e^2$ and $a=2/\log R$ above. Free local terms contribute zero. Sum over crossing terms if desired and integrate from the product start. This proves the second claim for piecewise continuous finite-dimensional generators.

## 5. Scope and related work

This calculation uses existing quantum mechanics. Parallel CHSH self-testing has a substantial literature, including [McKague](https://arxiv.org/abs/1609.09584). Entangling rates and restrictions on couplings have been developed by [Bravyi](https://arxiv.org/abs/0704.0964), [Van Acoleyen, Mariën and Verstraete](https://arxiv.org/abs/1304.5931) and in [spectral small-incremental entangling](https://arxiv.org/abs/2509.12014). The proofs above give the specific comparison used here. No priority or optimality claim for the rate constants is made.

The independent whole-list premise is stronger than a low average defect of individual question generators. The [48,000 launches](Trial.md) are successive interventions. They allow dependence on earlier records, so the list result cannot be substituted for their analysis. [The sequential extension](Cost.md) gives a different bound for that setting.
