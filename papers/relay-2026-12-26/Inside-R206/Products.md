# Why a reader pays for only its own collisions

**Daniel John Murray · The Bounded Observer · R206 · 26 December 2026**

[Guide](README.md) · [Lean proof](Products.lean) · [Dependency report](Products-log.txt)

If ten readers meet, many collisions occur without touching reader one. Comparing its empty and occupied alternatives cancels every such factor. This is useful even when the readers are entangled by scattering. The result below counts errors in a scalar, elastic, factorizing model. It assumes the specified packet preparations and phase-sensitive readout.

## 1 · The phase on one branch

Fix the bit $b$ and the incident rapidities. Each of $N$ readers is prepared with equal amplitudes on vacuum and a normalized pair of particle packets. Use disjoint rapidity modes so occupation subsets label orthogonal alternatives. A branch has occupied subset $S$ of size $n$. Its scattering multiplier is

```math
 P_b(S)=\left(\prod_{i\in S} A_i B_{i1}^{(b)} B_{i2}^{(b)}\right)
 \prod_{\{i,j\}\subseteq S,\ i\ne j} C_{ij},
 \qquad C_{ij}=\prod_{k=1}^4 c_{ij,k}.
```

The first product uses one internal collision and two source collisions per occupied reader. In the second product each **unordered** pair is used once, with one collision for each of its four pairs of particles. All multipliers have modulus one. Assume

$$
 |A_i+1|\le e,\qquad |c_{ij,k}+1|\le e,\qquad
 |B_{it}^{(b)}-z_b|\le f,
 \qquad |z_b|=1,\quad z_1^2=-z_0^2 ,
$$

with nonnegative bounds $e,f$. The target per occupied reader is $\lambda_b=-z_b^2$, so $\lambda_1=-\lambda_0$. Each cross product targets $(-1)^4=1$. In the ideal model the output for one reader is $(|0\rangle+\lambda_b|2\rangle)/\sqrt2$. The two alternatives are orthogonal, with no population change. The two-particle ket denotes the specified **pair of modes**.

For unit numbers, $|ac-bd|\le |a-b|+|c-d|$ by adding and subtracting $ad$. Iteration gives

$$
 |P_b(S)-\lambda_b^n|
 \le \left(n+4\binom n2\right)e+2nf .
$$

The target over the entire subset expansion factors into independent reader states. Its two possible records have zero overlap for $N\ge1$, since the unnormalized inner product is $(1+\bar\lambda_0\lambda_1)^N$. A uniform branch bound transfers to the state norm by orthogonality of distinct subsets and unit total weight. This global bound controls coherent accuracy of the entire state.

## 2 · Testing one reader

For $i\notin S$, compare the branch with reader $i$ occupied against the same spectator branch with reader $i$ empty. The ratio is exactly

```math
 w_i=P_b(S\cup\{i\})/P_b(S)=A_i B_{i1}^{(b)}B_{i2}^{(b)}
        \prod_{j\in S} C_{ij}.
```

There are $|S|$ new unordered reader pairs. All factors depending only on spectators, including their source interactions, cancel. Thus

$$
 |w_i-\lambda_b|\le (1+4|S|)e+2f .
$$

For sharp phases the probability of the wrong sign in the two-dimensional code is $|w_i-\lambda_b|^2/4$.

**Finite-width packets.** In the outgoing scattering representation, trace out the source and the other readers. For the marginal of reader $i$ one may integrate over the common spectator rapidities and occupations because the scattering multiplier is diagonal, the source bit alternatives here are evaluated separately, and the incident packets are independent across readers. With fixed spectators, write $g$ for the normalized occupied pair packet of reader $i$. Its conditional state is $(|0\rangle+|w_i g\rangle)/\sqrt2$ up to a common phase. The multiplier $w_i$ can vary across the pair packet. Write $u=\langle g,w_i g\rangle$, its average under the pair probability measure. The wrong and right code projections have probabilities $|u-\lambda_b|^2/4$ and $|u+\lambda_b|^2/4$. Their sum can be less than one.

Assign outcomes outside the two code projections by a fair coin, independently of the bit. The total wrong probability including this assignment becomes

$$
 p_i=\frac{|u-\lambda_b|^2}{4}+
 \frac12\left(1-\frac{|u-\lambda_b|^2}{4}-\frac{|u+\lambda_b|^2}{4}\right)
 =\frac{1-\mathrm{Re}(u\bar\lambda_b)}2
 =\mathbb E_{|g|^2}\frac{|w_i-\lambda_b|^2}{4}.
$$

This identity includes leakage. Counting all leakage as a failure instead gives an upper bound of twice this value. Neither convention discards failed readings. A finite local implementation of the two code effects needs its own approximation allowance.

Averaging over spectators gives the simple bound $p_{\rm err}\le ((4N-3)e+2f)^2/4$ for each reader. For independent balanced input readers, the number of occupied spectators has a binomial distribution with mean $(N-1)/2$ and variance $(N-1)/4$. This distribution survives the diagonal scattering unchanged. The resulting improvement is

$$
 p_{\rm err}\le \frac{((2N-1)e+2f)^2+4(N-1)e^2}{4}.
$$

The probability of at least one erroneous reader is at most the sum of their error bounds whenever the measurements are jointly performed. This union bound needs no statistical independence of the outputs.

## 3 · Optional phase correction at calibrated packet centers

A known, bit-independent shift of the readout basis can reduce the cost further. First consider fixed central phases for the reader pairs. For each $i$ the spectator average of the product of the cross phases is

$$
 m_i=\prod_{j\ne i}\frac{1+C_{ij}}{2}.
$$

Use targets $\lambda_b m_i/|m_i|$ for the two readout signs when $m_i\ne0$. If $m_i=0$, choose any common rotation of the signs. With exact internal and source target phases, the balanced error is then $(1-|m_i|)/2$. Since

$$
 \left|\frac{1+C_{ij}}2\right|=\sqrt{1-|1-C_{ij}|^2/4},
$$

the product bound $1-\prod t_j\le\sum(1-t_j)$ on $[0,1]$ and $\sqrt{1-x}\ge 1-x$ give

$$
 p_{\rm center}\le \sum_{j\ne i}\frac{|1-C_{ij}|^2}{8}
 \le 2(N-1)e^2 .
$$

This concerns one reader's marginal. It does not undo the reader entanglement. For finite widths let $d$ bound the change of each individual cross collision from its center. Retain the original internal and source bounds $e$ and $f$ over the full packets. Then the deviation from the center response with ideal internal and source phases is at most $\eta=e+2f+4(N-1)d$. The triangle inequality in the probability-weighted $L^2$ norm of the residual gives $p_{\rm err}\le(\sqrt{p_{\rm center}}+\eta/2)^2$. This option assumes control of the central cross phases and relative readout phase. The uncorrected §2 bounds need neither a fitted rotation nor the extra parameter $d$.

## 4 · Scope of the formal proof

[Products.lean](Products.lean) contains 21 checked declarations. Products.branch and Products.uniform give the errors for any finite occupied subset and budget. Products.toggle and Products.wrongPort compare two subsets differing at one site and count the incident reader pairs. Products.signs, Products.orthogonal and Products.codeOrthogonal establish the ideal sign and overlap identities. Products.linearScore, Products.sharpScore, Products.mixture and Products.balancedBound verify the balanced score and its finite-mixture transfer. Unused indices in Products.Data can take their ideal phases. No result assumes the whole theory has a finite-dimensional Hilbert space.

The physical packet identification, integral version, binomial average, union bound and optional center correction are arguments on this page. The field model, the preparation and implementation of its local measurements are separate inputs.
