# What a small click rate certifies

**R471 · [Definitions and exact theorem](Choice.md) · [Numerical returns](rigidity.py) · [Rank checks](rounding.py) · [Trial counts](trials.py)**

Use the normalized Hilbert–Schmidt norm on $d$ input states. Assume the two probabilities $Y,Z$ are known or have valid upper bounds for the *ideal circuit model*. All results concern this norm, which averages over input dimensions. A defect on a small subspace can be large in operator norm.

## Bounds from the counts

For $n\ge2$ set
$$
 c=(2n-1)^{-1},\quad E=(2n-1)Y,\quad L_0=(n+2)\sqrt Z,\quad
 R_0=L_0+\left(\sqrt{\frac{n}{n-1}}+\frac c2\right)\sqrt E .
$$

The measured variances give

```math
 \|C-cI\|_2^2\le E/(n-1),\qquad
 \sum_j\|W_j-cI\|_2^2\le E/4,\qquad
 \sum_j\|B_j^2-c^2I\|_2^2\le R_0^2 .
```

For the second inequality let $a=C-cI$ and $b_j=X_j+cI$. Then $\sum b_j=(n-1)a$ and

```math
 4\sum_j\|W_j-cI\|_2^2=\sum_j\|b_j\|_2^2+(2-n)\|a\|_2^2 .
```

For the third, write $`B_j^2-c^2I=H_j+\{a,W_j\}/2+c(W_j-cI)`$. Apply the triangle inequality to the list in the direct sum norm. Use $`\|W_j\|_{\mathrm{op}}\le1`$ and the square identity for $Z$.

The baseline itself satisfies $|\sqrt{\tau F(0)}-c|\le\sqrt{E/(n-1)}$. These estimates do not require a lower bound on any singular value.

## From imperfect controls to a dimension constraint

Take $G_j=\mathrm{sgn}(B_j)$, assigning $+1$ at zero. These are exact Hermitian involutions. Put $`R_i=\|B_i^2-c^2 I\|_2`$. The scalar inequality $c\big||x|-c\big|\le |x^2-c^2|$ gives $`\|B_i-cG_i\|_2\le R_i/c`$.

Let $\widehat B_i$ be $B_i$ clipped spectrally to $[-c,c]$. For any $X$,

```math
 \|\{\widehat B_i,X\}\|_2\le\|\{B_i,X\}\|_2 .
```

In the eigenbasis the corresponding entries are multiplied by the sum of two clipped eigenvalues, whose absolute value is bounded by the absolute value of their original sum. This uses oddness and the Lipschitz constant one. Apply it twice, then replace both clipped operators by $cG_j$ in succession. Both have operator norm at most $c$ at each step. For $`e_{ij}=\|\{G_i,G_j\}\|_2`$ with $i>j$ we obtain

```math
 c^2 e_{ij}\le\|T_{ij}\|_2+2(R_i+R_j),\qquad
 \left(\sum_{i>j}e_{ij}^2\right)^{1/2}\le
 U:=\frac{L_0+2\sqrt{2(n-1)}R_0}{c^2}.
```

Here $T_{ij}=T_{ji}$. We used $\sum_{i>j}(R_i+R_j)^2\le 2(n-1)\sum_i R_i^2$.

**Claim.** Write $s=2^{\lfloor n/2\rfloor}$ and $p=n(n-1)/2$. There exists a nonnegative integer multiple $r$ of $s$ such that
$$
 \frac{|r-d|}{d}\le \beta=\frac{p+2n-1}{8}U^2 .
$$
When $\beta<1$ it follows that $d\ge s/(1+\beta)$. For a proposed $d$, compare the distance to the nearest nonnegative multiple with $\beta d$. This excludes some dimensions. It never identifies a unique dimension because independent copies are indistinguishable by these counts. A trivial bound with $\beta\ge1$ gives no exclusion.

### Proof by averaging

Use the finite signed group whose elements are a sign and an increasing word on a subset of the $n$ generators. Multiply by taking symmetric difference of the subsets and inserting a minus sign per inverted pair across the two words. Associativity follows by bilinearity of the inversion parity on binary vectors. Let $z$ be the central minus sign. Map each word to the corresponding signed ordered product $\rho(g)$ of the $G_i$. This is unitary with $\rho(zg)=-\rho(g)$, though it may fail to be multiplicative.

For independent uniform words $g,h$ with subset indicators $a_i,b_j$, reordering and cancelling squares gives

```math
 \|\rho(g)\rho(h)-\rho(gh)\|_2\le S(g,h)=\sum_{i>j}a_i b_j e_{ij}.
```

Each swap costs at most the corresponding anticommutator norm. Put the $e_{ij}$ into a strictly lower triangular matrix $e$ with zeros elsewhere. Independence of the fair bits gives

```math
 16\,\mathbb E S^2=(\sum_{ij}e_{ij})^2+
 \sum_i(\sum_j e_{ij})^2+\sum_j(\sum_i e_{ij})^2+\sum_{ij}e_{ij}^2
 \le (p+2n-1)U^2 .
```

Let $L_g$ be left translation on the group register, acting trivially on the input. The map $V$ with blocks $V_h=\rho(h)^\dagger/\sqrt{|G|}$ is an isometry. Set $P_0=VV^\dagger$ and $P=\mathbb E_g L_g P_0 L_g^\dagger$. This is a positive contraction of ordinary trace $d$, commuting with every $L_g$ and supported on the negative eigenspace of $L_z$. In the following calculation $`\|\cdot\|_F`$ is unnormalized.

```math
\begin{aligned}
 \mathrm{Tr}(P-P^2)
 &=\mathrm{Tr}((I-P_0)P)
 =\mathbb E_g\|(I-P_0)L_gV\|_F^2\\
 &\le\mathbb E_g\|L_g V-V\rho(g)\|_F^2\\
 &=d\,\mathbb E_{g,h}\|\rho(g)\rho(h)-\rho(gh)\|_2^2
 \le d\,\mathbb E S^2 .
\end{aligned}
```

The first step uses invariance of $P$. For the block identity compare the two maps at row $gh$ and use unitary invariance.

Round $P$ to its spectral projection on $[1/2,1]$ with rank $r$. Each eigenvalue changes by at most $2x(1-x)$, which proves the claimed bound on $|r-d|$. The rounded range is invariant under the true left translations and still has central sign $-I$. There the generators are exactly anticommuting involutions. Pair them into commuting involutions $iG_{2j-1}'G_{2j}'$, using primes for the exact representation. Each first member of a pair switches just that pair's sign. All simultaneous sign spaces have equal dimension, proving $s\mid r$. This argument includes $r=0$.

The proof uses the standard stability idea of replacing approximate finite-group representations by exact ones in a nearby dimension. Compare [Gowers and Hatami](https://arxiv.org/abs/1510.04085) and the [Clifford group application by Slofstra, §3](https://arxiv.org/pdf/1806.05267#page=8). The estimate here is derived for the measured pair defects. We make no priority claim for the method.

## What finite trials buy

If both detectors each have ideal click probability at most $u$, then $\beta\le B_n u$, with $B_n$ obtained by evaluating the preceding formulas at $Y=Z=1$. For two independent batches of $N$ fresh attempts each, a zero count in both excludes either probability being above $u$ with false-declaration probability at most $(1-u)^N$. Indeed any one rate above $u$ bounds the probability that its batch alone is quiet. This is a single joint decision with prechosen $u,N$. It does not bound future drift, systematic error or post-selection.

The [trial table](trials.txt) uses the conservative design $\beta\le1/4$ and a one percent error ceiling, assuming ideal access. A separate two-device comparison takes far fewer trials. If absolute bias in a rate is bounded by $b$, a null-count bound $u$ on the observed probability must be replaced by $u+b$ for the ideal one. Exact zeros cannot be certified by a finite quiet run.
