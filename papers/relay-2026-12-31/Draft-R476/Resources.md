# The cost of being ready for a question

**R476 · [Guide](README.md) · [Conserved signs](Sectors.md) · [Calculation](resource.py) · [Results](resource.txt)**

One carrier can supply the reference for a specified comparison. Suppose the comparison is announced only **after** the reference has been prepared. How well can the same preparation cover every pair of endpoints?

## 1. One relative sign

Use the [binary charge](Sectors.md) $g=\partial x+b(p)$ on a connected graph with $c\ge2$ contracted vertices. Here $x$ lists active sign bits, $\partial$ is incidence modulo two and $b$ is the parity of local carrier counts. A crossing changes both summands equally. Only adjacency is required.

Fix two orthogonal known words $|a\rangle,|b\rangle$ in definite charge sectors $g_a,g_b$ with $\Delta=g_a+g_b$. Include unchanged degrees of freedom in the words. The input is either $(|a\rangle+|b\rangle)/\sqrt2$ or $(|a\rangle-|b\rangle)/\sqrt2$ with equal priors. An independent reference $\rho$ has sector blocks $\rho_{h,k}$. Allow **every** measurement commuting with total charge. This is more permissive than the fixed walk. Write $`p_h=\mathrm{tr}\,\rho_{h,h}`$.

**Claim.** The optimal success probability is

```math
 P_\Delta(\rho)=\frac12+\frac12\sum_h\|\rho_{h,h+\Delta}\|_1
 \ \le\ \frac12+\frac12\sum_h\sqrt{p_hp_{h+\Delta}}.
```

For a pure reference equality holds in the upper bound. It reaches one precisely when $p_h=p_{h+\Delta}$ for every $h$. In particular $\Delta=0$ permits perfect comparison without a reference.

**Proof.** Allowed measurements see only diagonal total-charge blocks. The difference of the two input densities before this restriction is $(|a\rangle\langle b|+|b\rangle\langle a|)\otimes\rho$. In the block of charge $g_a+h$ its off-diagonal term is $\rho_{h,h+\Delta}$ with its adjoint below. Its trace norm is twice the sum of singular values of this term. For equiprobable hypotheses, projecting onto the positive part of the difference achieves one half plus one quarter of its trace norm, since the difference is traceless. The projector respects the restriction. Summing gives the formula.

Factor $\rho=TT^\dagger$ and write $T_h$ for its block rows. Then $`\|T_hT_{h+\Delta}^\dagger\|_1\le\|T_h\|_2\|T_{h+\Delta}\|_2`$ by Hilbert–Schmidt Cauchy–Schwarz and trace-norm duality. A rank-one factor saturates it. The squared distance between the square-root weights and their translate is two minus twice their overlap. This proves the equality condition for pure states. Equal weights alone need not help an incoherent mixture.

## 2. Readiness before endpoints are known

Supply $r$ labelled carriers with arbitrary coherent preparation, no exclusion and no additional charged resource. A fixed background charge can be translated away. Available occupation parities are exactly

```math
 S=\{h\in\{0,1\}^c:\ |h|\le r,\quad |h|\equiv r\pmod2\}.
```

Place one carrier at each odd vertex, then add the remainder in pairs. Every distribution on $S$ is realized by a superposition of one representative per sector. The case $r=0$ stipulates a neutral reference.

If the question $\Delta=e_i+e_j$ is known, one carrier equally spread across $i,j$ suffices. Now choose the reference **before** the question. The words and pair are disclosed for the final measurement. Only one question is asked per preparation. Every pair is feasible as a charge difference on a connected contracted graph, by toggling the links of a path.

Let $A$ be adjacency on $S$ with edges between words at Hamming distance two. Denote $M=\binom c2$. Then

```math
 \boxed{\max_\rho\min_{i<j}P_{e_i+e_j}(\rho)
 =\frac12\left(1+\frac{\lambda_{\max}(A)}M\right).}
```

**Proof.** Write $f_h=\sqrt{p_h}$ and extend by zero. The worst overlap cannot exceed its average over questions. The average is $f^\mathsf{T}Af/M$, bounded by the top eigenvalue divided by $M$. Taking absolute values cannot lower the quadratic form, so there is a nonnegative top eigenvector. Sum its coordinate permutations and normalize. This gives a nonzero symmetric top eigenvector. Every question now has the same overlap by permutation symmetry. A pure reference with these amplitudes realizes the bound.

Perfect readiness requires invariance under every pair flip. These generate all even translations, transitive on the parity class. Uniform support needs $r\ge c-1$ and this suffices. Equivalently, place one carrier in a balanced superposition over the endpoints of each edge of a spanning tree. The $c-1$ independent choices give uniform parity since the binary incidence columns of a tree are independent. Adding a carrier at a definite vertex translates all occupied sectors together, proving monotonicity for intermediate targets.

## 3. From many sectors to a short recurrence

Use normalized uniform vectors on layers $j=|h|$ of the allowed parity. The diagonal of $A$ in this basis is $j(c-j)$. Between layers $j$ and $j+2$ the entry is
$$
 \sqrt{\binom{c-j}2\binom{j+2}2}.
$$
These are the counts for flipping one of each kind, or two of one kind, with layer normalization. The symmetric top eigenvector lies in this subspace.

There is a second way to compute the value. Let $B$ be ordinary one-flip adjacency on the cube restricted to layers $0$ through $R=\min(c,r+1)$. On the parity block $S$ we have $B^2=cI+2A$. Every intermediate one-flip neighbour from $S$ is present. Returning to the same word has $c$ paths and reaching another word at distance two has two. The two parity blocks of the square have equal top eigenvalues since they are the two products of a rectangular matrix and its transpose. Thus, with $\Lambda=\lambda_{\max}(B)$,

```math
 P^*=\tfrac12\left(1+\frac{\Lambda^2-c}{c(c-1)}\right).
```

The one-flip radial matrix has consecutive entries $\sqrt{(j+1)(c-j)}$. Accordingly $\Lambda$ is the largest zero of $D_{R+1}$, where
$$
 D_0=1,\qquad D_1=x,\qquad D_{j+1}=xD_j-j(c-j+1)D_{j-1}.
$$
This is a Krawtchouk recurrence. The cube spectra have a literature including [Avni and Samorodnitsky](https://arxiv.org/abs/2411.14597). Here they arise from an optimization over physically available charge differences.

For $c\to\infty$ and $r/c\to\alpha$ put $a=\min(\alpha,1/2)$. The maximum row sum bounds $\Lambda/c$ from above by twice the largest scaled consecutive entry, tending to $2\sqrt{a(1-a)}$. For $a>0$ take a constant normalized vector on a growing interval of $o(c)$ layers just below the maximizing entry. Its quotient gives the same limit. For $a=0$ use nonnegativity. Hence

```math
 P^*\longrightarrow \tfrac12+2a(1-a)=1-2(1/2-a)^2 .
```

Accuracy approaching one can require far fewer carriers than exact readiness.

## 4. Numerical and formal checks

The original writer ring has 35 active bonds and 35 contracted vertices. Use that number for a **hypothetical** choice among 595 questions. The actual [two-display experiment](Main.md) uses prescribed paths and a specified comparison. Its accuracy is a different quantity.

| Carriers | Worst success for one subsequently announced pair |
|---:|---:|
| 0 | 50% |
| 1 | 52.8571% |
| 14 | 91.8047% |
| 20 | 98.8010% |
| 21 | 99.2744% |
| 24 | 99.9113% |
| 34 | 100% |

The [integer calculation](resource.py) tests whether $(2p-1)MI-A$ on the radial subspace is positive definite by its leading minors. All positive means $`p>P^*`$. Bisection gives [brackets of width 10⁻¹⁰](resource.txt). It also compares with full matrices and every question in 60 small cases. For $p=0.99$ the shift is $5831/10$. [Charge.lean](Charge.lean) checks the scaled recurrences at 20 and 21 carriers, plus selected charge and overlap identities. The measurement and spectral proofs are written arguments.

The setting is related to [Gour and Spekkens on quantum reference frames](https://arxiv.org/abs/0711.0043) and [Barbiero and colleagues on binary gauge fields](https://arxiv.org/abs/1810.02777). Preparation of arbitrary coherent references and admission of all compatible measurements are strong assumptions. A hardware protocol could perform worse. No claim about all physical observers follows from the carrier count alone.
