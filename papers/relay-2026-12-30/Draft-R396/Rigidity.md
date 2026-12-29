# A single exchange tests the generator itself

**Daniel John Murray · R396 · Written proof, pending independent review**

[Earlier paired experiment](../Draft-R394/Pairs.md) · [Two-bit source test](../Draft-R394/Source.md) · [Earlier memory readout](../Draft-R395/Memory.md) · [Synthetic checks](rigidity.py) · [Log](rigidity.txt)

One clock chosen at random, one weak exchange, one look at its reader bit. For a tracial source of any finite size the reference **maximizes a single probability**, and equality identifies the whole Hamiltonian up to a scalar. No source field needs cancelling. No other contact is used. The exact result survives arbitrarily small positive reader polarization. Precision is the catch. With finite accuracy the answer depends on which Hamiltonians are allowed and how large a change one wants to exclude.

## 1. A fixed experiment

Use thermal units. There are $n$ labelled source qubits starting at $I/2^n$. Their reference is $A_0=-G\sum_i Z_i$ with $G>0$. Let $A$ be any Hermitian competitor on the same space. Pick $i$ uniformly and prepare its matched reader bit with state $(I+pZ_R)/2$, $`0<p\le1`$, and free generator $-GZ_R$. For a fixed wait $t>0$ run the constant generator

```math
 A-GZ_R+u(X_iX_R+Y_iY_R)/2,\qquad
 0<u\le\eta,\qquad 0<x=ut\le 1/4 .
```

Idle readers may be omitted. Return one if the reader ends in $|1\rangle$ with sign $-1$. The source and even the site label can be discarded. Write $P_A$ for this probability and
$$
 P_0=\frac{1-p}{2}+\frac p2\sin^2 x,\qquad \delta=P_0-P_A .
$$

**Theorem 1.** Always $\delta\ge0$, with equality exactly when $A=A_0+cI$. This is a finite probability identity. One launch produces one random bit. A finite sample cannot establish exact equality.

**Theorem 2.** Suppose $A$ has Pauli order at most $k\ge1$ and at each site its absolute sum of incident nonscalar coefficients is at most $J$. On writing $A-A_0=cI+\sum_{\alpha\ne I}a_\alpha P_\alpha$, define

```math
 S=\sum_{\alpha\ne I} |\mathrm{supp}\,\alpha|\,a_\alpha^2,\qquad
 b=2G+2J\sqrt{k(2k-1)} .
```

Then

```math
 \boxed{\displaystyle
 \frac{p x^2 t^2}{40(1+b^2t^2)}\,\frac{S}{n}
 \ \le\ \delta\ \le\
 \frac{p x^2 t^2}{4}\,\frac{S}{n}.} \tag{1}
```

The same bounds at a named site replace $S/n$ by the squared coefficients incident there. No metric, lattice, graph sparsity, commutativity or bound on total energy independent of $n$ enters this estimate. The field, axes, reader preparation and exchange must be calibrated.

## 2. A finite exchange controls a positive variance

Let $\tau$ be the normalized source trace and $`\|F\|_2^2=\tau(F^\dagger F)`$. Fix a site, set $`a=(X_i+iY_i)/2=|0\rangle\langle1|_i`$ and use the interaction picture of the two bare generators. The term flipping the reader from zero to one has source block $u a(s)$ with
$$
 a(s)=e^{2iGs} e^{iAs}a e^{-iAs}.
$$
Each block $a(s)$ is a norm-one partial isometry, $a(s)a(s)^\dagger a(s)=a(s)$ and $`\|a(s)\|_2^2=1/2`$. Define its variance over the whole interval by

```math
 Q_i=\frac1{2t^2}\int_0^t\int_0^t\|a(s)-a(r)\|_2^2\,ds\,dr
     =\frac12-\left\|\frac1t\int_0^t a(s)\,ds\right\|_2^2 .
```

The reference block is constant. Let $f_i$ be the reader flip probability starting in zero. Because the fully mixed joint state stays fully mixed, the actual probability of one at this site is $(1-p)/2+p f_i$.

**Finite exchange bound.** With $f_0=\sin^2 x/2$,

```math
 |f_0-f_i-x^2Q_i|\le x^2 Q_i\,E(x),\qquad
 E(x)=2\left[\cosh(2x)+\frac{\sinh(2x)}{2x}-2\right]<\tfrac12. \tag{2}
```

Here is why the correction remains small even for an almost invisible change in the Hamiltonian. Expand the zero-to-one block by the time-ordered series. Only odd lengths occur. Its squared tracial norm is $f_i$. At combined order $m=2$ the answer is $x^2(1/2-Q_i)$. For any two odd lengths summing to $m$, multiplying one ordered block by the adjoint of the other gives a trace of $m$ alternating factors $a(s_j),a(s_j)^\dagger$, with a real sign. Conjugate contributions pair, so only real parts matter. If all times equal $r$, the trace is $1/2$.

For clarity let $`d_j=\|a(s_j)-a(r)\|_2`$. The real trace of this product differs from $1/2$ by at most

```math
 \tfrac12\sum_j d_j^2+\sum_{h<j}d_h d_j
 \le \tfrac m2\sum_j d_j^2 .
```

Indeed telescope, replacing each factor in turn by its value at $r$. In each term first evaluate the one difference with all its other factors frozen at $r$. Cyclicity and the alternating partial-isometry identity reduce its real trace to $-d_j^2/2$ in the actual-minus-frozen orientation. To restore the unfrozen factors, telescope again. Each pair of differences occurs once, and every other factor is a contraction. Trace Cauchy–Schwarz bounds that term by $d_h d_j$.

Average the bound over an auxiliary uniform $r$ and the two independent ordered simplexes of times. Sorting leaves the sum of squared differences unchanged, hence its average is $2mQ_i$. For each pair of odd lengths $l,m-l$ the integrated error is at most $m^2 Q_i x^m/[l!(m-l)!]$. The sum over odd $l$ supplies $2^{m-1}/m!$. Therefore the entire tail relative to $x^2Q_i$ is bounded by

```math
 \sum_{\substack{m\ge4\\m\ {\rm even}}}
 \frac{2^{m-1}m^2x^{m-2}}{m!}=E(x).
```

The series increases with $x$ and $E(1/4)<0.34$. Absolute convergence follows from bounded contact norm alone. No smallness of $`t\|A\|`$ is required.

Averaging (2) over sites proves $\delta$ is comparable to $p x^2\overline Q$. Equality forces every continuous path $a(s)$ to be constant throughout the wait. Its derivative at zero is $i[A-A_0,a]$. Commutation with each ladder and its adjoint means commutation with the full tensor product matrix algebra. Its commutant consists of scalars. This proves Theorem 1. With extra tracial hidden qubits the same proof leaves precisely an arbitrary hidden-only summand. A fixed single port can miss an isolated change elsewhere. The uniform choice and the common sign of every deficit are essential.

## 3. From spectral mismatch to the size of every coefficient

In an eigenbasis of $A$ of dimension $D=2^n$, take frequencies $\omega_{lm}=\lambda_l-\lambda_m+2G$ with weights $|a_{lm}|^2/D$. Denote summation with these weights by $\int d\mu$. Then

```math
 Q_i=\int[1-\mathrm{sinc}^2(\omega t/2)]\,d\mu,\qquad
 h_i^2=\int\omega^2\,d\mu=\|[A-A_0,a]\|_2^2 ,
```

where $\mathrm{sinc}(v)=\sin(v)/v$ continuously at zero. The commutator has Pauli weight at most $k$. On that subspace $[A,\cdot]$ has norm at most $2J\sqrt{k(2k-1)}$ in the tracial norm. In the orthonormal Pauli basis its restricted columns have absolute sums at most $2kJ$ by overlap. Output weight is at most $2k-1$. Self-adjointness of the unrestricted commutator gives absolute row sums at most $2(2k-1)J$ there. Taking the geometric mean proves the norm bound. Thus $`\int\omega^4\,d\mu\le b^2h_i^2`$ by one further application of $[A,\cdot]+2G$.

For every real $z$,
$$
 \frac{z^2}{20(1+z^2)}
 \le 1-\mathrm{sinc}^2(z/2)\le z^2/12.
$$
The middle expression averages $1-\cos(z(v-w))$ over the unit square. For $|z|\le3$ the fourth-order lower bound is $z^2/12-z^4/360$, and beyond three the lower bound $1-4/z^2$ suffices. The quadratic upper bound works everywhere. Applying Cauchy–Schwarz to $`\int\omega^2\,d\mu`$ with factors $|\omega|/\sqrt{1+\omega^2t^2}$ and $|\omega|\sqrt{1+\omega^2t^2}$ gives
$$
 \frac{t^2 h_i^2}{20(1+b^2t^2)}\le Q_i\le t^2h_i^2/12.
$$
Finally $h_i^2$ is the sum of incident $a_\alpha^2$ with weights $1,1,2$ for letters $X,Y,Z$ at that site. Indeed it equals one quarter of the sum of squared commutator norms for $X_i$ and $Y_i$, since the cross inner product of two anti-Hermitian matrices is real. Hence $S\le\sum_i h_i^2\le2S$. Combining with (2) proves (1).

## 4. Which accuracy identifies which dynamics?

Keep $G,J,k,t,u$ fixed and write $`c_*=x^2t^2/[40(1+b^2t^2)]`$, $V=A-A_0-cI$. From a probability discrepancy at most $\epsilon$,

```math
 \|V\|_2^2\le S\le\frac{n\epsilon}{p c_*},\qquad
 \frac{\|V\|_{\rm op}}n\le
 \sqrt{\frac{\epsilon}{np c_*}\sum_{j=1}^{\min(n,k)}
                    \frac{3^j\binom nj}{j}} .
```

The second inequality sums the absolute coefficients by Cauchy–Schwarz. It holds with the word count at each order replaced by the actual support count. A test at every named site with discrepancy at most $\epsilon$ bounds every incident sum of squares by $`\epsilon/(pc_*)`$. An average test alone pays a factor of $n$ for a worst-site bound.

* $\epsilon=o(p)$ forces vanishing average squared incident error.
* $\epsilon=o(p/n)$ forces vanishing global tracial root-mean-square error.
* $\epsilon=o(p n^{1-k})$ forces vanishing operator error per site and thus the independent thermal price per site. For only $O(n)$ allowed words, $\epsilon=o(p)$ suffices for the latter conclusion.

For fixed $k\ge2$ and $J>G$, the operator scale is sharp. Use the dense diagonal family from [R394 §4](../Draft-R394/Source.md) in the present axes,

```math
 V_\theta=\theta k! n^{1-k}\sum_{|I|=k} Z_I,\qquad
 0<\theta<\min\{G,(J-G)/k\}.
```

It obeys the cap and $`\|V_\theta\|_{\rm op}/n\to\theta`$ by the all-plus word. Its scalar-free trace mean is zero. The normalized distance even to the nearest scalar is at least half that limit asymptotically. Yet $S/n=\Theta(n^{1-k})$, so even at every named site the probability deficit is only $\Theta(p n^{1-k})$. The price per site falls strictly below $\log\cosh G$ as shown in R394. The exact uniqueness theorem and a cheaper asymptotically indistinguishable rival can both hold.


## 5. A sharp cost in fresh launches for mixed bits

Fix $`0<p\le p_*<1`$ and a finite positive deadline $T_0$ and total cap $\eta$, all except $p$ fixed with size. Each launch starts a fresh tracial source and fresh independent reader bits of Bloch lengths at most $p$. Use the [R394 pair model](../Draft-R394/Pairs.md) with arbitrary constant disjoint contacts under that cap, and measure any one predetermined reader bit per launch by any finite-outcome measurement. Settings can be randomized or chosen from earlier classical results. No quantum memory connects launches. For the null $A=A_0+cI$ against all bounded-order and strength alternatives with

```math
 \inf_{c\in\mathbb R}\|A-A_0-cI\|_{\rm op}\ge dn
```

for sufficiently small fixed $d>0$, the worst-case number of launches needed for both errors below $1/3$ has order
$$
 \boxed{\Theta(n^{2k-2}/p^2)}\quad(k\ge2,\ J>G). \tag{3}
$$

**Achievability.** Choose any fixed admissible $t,u$ with $ut\le1/4$. Section 4 forces $\delta$ to be at least a constant times $p n^{1-k}$ under the separated alternative. The variance of a bit is at most $1/4$. Averaging independent launches and thresholding halfway between the reference and this guaranteed alternative bound proves the upper estimate by Chebyshev's inequality.

**Why other pair settings cannot improve the exponent.** Use $A_0+V_\theta$ with $2d<\theta$ from section 4. The path estimate of [R394 Source §4](../Draft-R394/Source.md) bounds the discrepancy of every measured reader effect by $O(n^{1-k})$ at fixed duration. Here a refinement gives the factor $p$ even if all pairs are active. We detail the refinement.

Center each contact and expand it in pair Pauli words. The sum of absolute coefficients over all contacts is at most $16\eta$, since each is bounded by the centered operator norm on that pair. Pass to the interaction picture of the free source and reader generators. At combined order $m$ in the expansions on the two sides of the state, the integrated absolute coefficient sum is at most $(32\eta T_0)^m/m!$. Each term for a fixed reader effect factors into a reader expectation and a tracial source word. For the two source laws the difference of these source factors is bounded by
$$
 q_m\binom{m}{k}+\tfrac12 q_m^2 m\binom{n-1}{k-1},
 \qquad q_m=2mT_0\theta k!n^{1-k}.
$$
Indeed an unclosed sequence of flips has zero trace. For a closed sequence in the $Z$ basis the reference phase depends on at most $m$ touched signs. The extra phase angle is a degree-$`k`$ sign polynomial whose coefficients are bounded by $q_m$ and vanish on words missing those signs. In its linear contribution only words entirely within the touched set survive averaging. The quadratic remainder is bounded by half the sum of squared coefficients by orthogonality.

Repeat the comparison with every reader tracial. The full difference then vanishes because the joint state is tracial. Subtracting this zero series term by term replaces each reader expectation by a difference of expectations on at most $m+1$ bits, including the measured one. Each tested operator is a contraction and the product-state trace norm change is at most $(m+1)p$ by telescoping. The resulting series is bounded by $p n^{1-k}$ times a convergent factorially weighted polynomial in $m$. This holds uniformly for all reader effects and thus bounds the operator norm difference of the two one-bit output states by $C p n^{1-k}$.

In the reference the selected pair evolves by itself. Its reader output has minimum eigenvalue at least $`(1-p_*)/2`$ by unitary evolution and partial trace of the initial pair. For any measurement element $E$ the reference probability is at least $`(1-p_*)\mathrm{Tr}\,E/2`$, and its change is at most $`C p n^{1-k}\mathrm{Tr}\,E`$. Summing squared changes divided by reference probabilities gives a classical chi-square divergence at most $`4C^2p^2n^{2-2k}/(1-p_*)`$. It upper bounds the relative entropy from alternative to reference. The classical chain rule sums this bound even with adaptive settings. A successful test requires total variation at least $1/3$, hence relative entropy at least $2/9$ by Pinsker's inequality. This proves (3).

A nearly pure reader is a different limit because the lower eigenvalue used here can vanish. A final joint measurement, extra memory, increasing durations, correlated launches or persistent access to the same source also change the question. At $p=0$ every launch stays tracial and reveals nothing. The result addresses the resources for recognizing a specified law among rivals. It does not reconstruct arbitrary unknown coefficients or derive the reference field from observation alone.

## 6. Reproduction

Run Python 3 with NumPy on [rigidity.py](rigidity.py). The [log](rigidity.txt) compares direct evolution with the spectral variance and with the incident coefficient formula. For the dense example a configuration of the other spins contributes detuning $`d_i=\theta k!n^{1-k}\sum_{|I|=k-1,\, i\notin I}\prod_{j\in I}z_j`$. The conditional probability deficit is

```math
 \frac p2\left[\sin^2x-\frac{x^2}{x^2+t^2d_i^2}
 \sin^2\!\sqrt{x^2+t^2d_i^2}\right].
```

Grouping by the number of minus signs evaluates the binomial average without constructing a large Hilbert space. The script also computes the binary relative entropy for this particular experiment. These checks use synthetic inputs. The general proofs above are written arguments.
