# How many sites must one interaction involve?

**Bounded Observer R584 · Necessary interaction order**  
[Common optimum and its premises](Common.md) · [Separate-port obstruction](Local.md)

Use the global work assumption and the strictly positive asymptotic optimum of [Common](Common.md), for fixed occupation $`0<q<1/2`$. Suppose each Hamiltonian on $n$ qubits is a sum of terms acting on at most $k=k_n$ sites, with arbitrary overlaps and strengths. Then approaching the optimum requires

$$
 \boxed{\displaystyle \liminf_{n\to\infty} k_n/n\ \ge\ 3q-2q^2.}
$$

At $q=1/3$ this gives **at least $7/9$ of all sites asymptotically**. Merely counting the bits that change would give $2/3$. The additional cost arises because a matrix element can also depend on bits that stay fixed. The bound is necessary. No construction attaining this particular fraction is claimed.

## 1. Which entries matter?

Write $\rho(x)=q^{|x|}(1-q)^{n-|x|}$ for a binary input string. Remove the diagonal of $H$ to obtain $A$. This preserves the order bound since taking the computational diagonal of a term preserves its support. For $M=\sum_{x,y}\rho(x)|A_{yx}|^2>0$, put probability $\rho(x)|A_{yx}|^2/M$ on ordered pairs. Stationarity gives $|x|=|y|$ and we write $j$ for the number of occupied sites that become empty. Exactly $2j$ bits change.

By [Common](Common.md), $`M\to y_*^2/4>0`$, the largest count-sector width $`W\to y_*`$, and $j/n\to q$ under this probability. The input still has $|x|/n\to q$. Indeed $\sum_y|A_{yx}|^2$ is the energy variance of the basis vector $x$, bounded by $W^2/4$ by centering at its sector midpoint. Hence

```math
 \mathbb E\left|\,|x|/n-q\,\right|
 \le \frac{W^2}{4M}\sqrt{\frac{q(1-q)}n}.
```

Define the mean fractions $b=2\mathbb E j/n$ of changed sites and $c=\mathbb E(|x|-j)/n$ of sites occupied on both sides. Boundedness gives $b\to2q$ and $c\to0$.

## 2. Count also the dependence on unchanged bits

The normalized vector

$$
 |\Psi\rangle=M^{-1/2}\sum_{x,y}\sqrt{\rho(x)}A_{yx}|y\rangle|x\rangle
$$

is a bookkeeping device, with output and input bits grouped into one pair at each site. It equals the action of $A/\sqrt M$ on the first register of a product of vectors $|\Omega\rangle=\sqrt{1-q}|00\rangle+\sqrt q|11\rangle$. For each site let $P_i=I-|\Omega\rangle\langle\Omega|$ on its pair. A term of support at most $k$ leaves all other pairs in $|\Omega\rangle$. It therefore gives a vector in the spectral subspace $\sum_i P_i\le k$ of these commuting projections. The sum of the terms lies in that same subspace, regardless of cancellations.

This is the product Fourier degree bound in the biased basis. In each diagonal pair subspace the direction orthogonal to $\Omega$ represents the centered, normalized occupation. Both changed-bit directions are automatically orthogonal to $\Omega$.

At site $i$ write $p_{00,i},p_{11,i}$ for the probabilities of the two unchanged outcomes in $\Psi$. The squared norm of the contraction with $\langle\Omega|$ is at most $(\sqrt{(1-q)p_{00,i}}+\sqrt{q p_{11,i}})^2$ by the triangle inequality. The averages of $p_{00,i},p_{11,i}$ are $1-b-c,c$. Cauchy–Schwarz on the cross term gives the finite bound

$$
 \frac{k}{n}\ge \frac1n\sum_i\langle\Psi|P_i|\Psi\rangle
 \ge 1-\left(\sqrt{(1-q)(1-b-c)}+\sqrt{qc}\right)^2.
$$

Taking limits gives $1-(1-q)(1-2q)=3q-2q^2$.

## 3. Independent check using the ordinary Walsh basis

For a prescribed pair of disjoint sets of $j$ rising and $j$ falling sites, write the matrix element as $g(z)$ on the remaining $N=n-2j$ unchanged bits. Every contributing term must include all $2j$ changing sites. Thus $g$ has Walsh degree at most $k-2j$. If this is negative, the entry vanishes. Otherwise Cauchy–Schwarz on its Walsh coefficients gives

$$
 \mathbb E_q |g|^2\le\sup_z |g(z)|^2
 \le\left(\sum_{s=0}^{\min(k-2j,N)}\binom Ns\right)\mathbb E_{1/2}|g|^2 .
$$

The specified changing input bits carry a further weight ratio $[4q(1-q)]^j$ between the biased and uniform laws. The uniform total off-diagonal mass is also at most $W^2/4$ by the same variance bound. Consequently the product of the ratio and the binomial sum cannot be exponentially small throughout any fixed neighborhood of $j/n=q$ along the optimizing sequence.

For $\kappa=\liminf k/n\ge2q$, pass to a subsequence realizing that limit. Bounding the binomial sum by $\exp[N h(\min(1/2,(k-2j)/N))]$ gives the weaker necessary inequality

```math
 (1-2q)\,h\!\left(\min\left\{\tfrac12,\frac{\kappa-2q}{1-2q}\right\}\right)
 \ge q\log\!\frac1{4q(1-q)},\qquad
 h(s)=-s\log s-(1-s)\log(1-s).
```

Here $h$ uses natural logarithms and continuous endpoint values. For $d\le N/2$ the sum bound follows by weighting every term with $(d/N)^s(1-d/N)^{N-s}$, at least $\exp[-Nh(d/N)]$ for $s\le d$, and using the binomial theorem. For $d>N/2$ use $2^N$. Strict failure of the displayed inequality would, by continuity, make the mass exponentially small on a whole neighborhood. At $q=1/3$ this Walsh check gives approximately $0.67508$, consistent with the stronger biased bound $7/9$.

Both estimates concern the number of qubits in a single term of the given Hamiltonian. They do not constrain the number of terms, establish a spatial distance law, or cover extra mediator systems outside the specified qubits.
