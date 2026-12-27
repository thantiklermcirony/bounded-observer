# What must escape a finite interior?

**R259 · Daniel John Murray · A finite test with conserved charge**

[Guide](README.md) · [Boundary assumptions](Boundary.md) · [Calculations](capacity.py) · [Matrix constructions](frames.py)

A box contains twelve binary slots and exactly three units of charge. Four slots come out. The benchmark is the result of sampling four ordered slots from a uniformly random arrangement. Can the emerging record look exactly like that for **every superposition** of a hidden quantum message?

| What the instrument can distinguish at the end | Largest possible input dimension |
|---|---|
| Only the total charge in the four slots | 4 |
| Every ordered word of four zeros and ones | 1 |
| Every joint measurement, including interference within a charge sector | 0 |

Here 4 means a two-qubit input space. A 1 means one known pure input, with no alternative to hide. A 0 means even a single pure input cannot give the specified marginal. The observer, the expected distribution and the absence of additional purifying systems are part of this statement.

## 1 · One finite test for every instrument of the specified kind

A $K$-dimensional logical input is encoded isometrically into an allowed physical space. Write that space as an orthogonal direct sum of blocks

$$
\mathcal H=\bigoplus_\alpha (\mathbb C^{a_\alpha}\otimes\mathbb C^{h_\alpha}).
$$

The observer can read the block label and use every operator on its first factor. Operators between blocks and the second factor within each block are inaccessible. The required record in block $\alpha$ is a positive matrix $\sigma_\alpha$ of rank $r_\alpha$, with total trace across blocks one. Discard zero-weight blocks. Require this same record for all unit input vectors. All degrees that can purify the output must be included in the stated space.

**Criterion.** The encoding exists if and only if

$$
\boxed{\quad K r_\alpha\le h_\alpha\quad\text{in every occupied block.}\quad}
$$

Diagonalize each prescribed matrix on its support, with positive eigenvalues $\lambda_{\alpha s}$. Expand the encoding of the $`i`$th input basis vector as

```math
V|i\rangle=\bigoplus_\alpha\sum_s\sqrt{\lambda_{\alpha s}}\,
 |s\rangle\otimes |u_{\alpha s i}\rangle .
```

There is no term in a null direction since its probability is zero. Fixed output on each basis vector forces the hidden vectors to be orthonormal in $s$ at each fixed $i$. Applying the same condition to normalized sums of two basis inputs with relative phases 1 and $i=\sqrt{-1}$ makes the cross matrices vanish. Thus for fixed $\alpha$ all $K r_\alpha$ vectors are mutually orthonormal. Conversely choose any such frame in each hidden factor and use the displayed formula. Normalization and constant output follow directly, including when the input has an untouched reference. The frame tests in [Lean](Record.lean) start after this reduction.

This is the finite no-hiding argument applied to each accessible block. See [Braunstein and Pati, equations 2–3](https://arxiv.org/pdf/gr-qc/0603046#page=2) and the related [Knill–Laflamme error-correction criterion](https://arxiv.org/abs/quant-ph/9604034). The present calculation compares different instruments, keeping the same underlying physical space and the same benchmark.

## 2 · Fix the conserved count

Of $n$ binary slots exactly $q$ are occupied. A specified set of $t$ slots emerges, leaving $n-t$ hidden. In the block where $j$ units emerge, put

$$
a_j=\binom tj,\qquad d_j=\binom{n-t}{q-j},\qquad D=\binom nq,\qquad
p_j=\frac{a_j d_j}{D}.
$$

Only $j$ with $a_j d_j>0$ enter. The sector decomposition is the standard one for an additive charge, as in [this fixed-charge calculation, equation 1](https://arxiv.org/pdf/2504.06146#page=2). Our benchmark is the fully mixed state on the total sector. Its outgoing marginal in block $j$ is $(d_j/D)I_{a_j}$. This is an assigned target. The actual encoding has a **pure** output on pure inputs in the whole $n$-slot space.

| Observer | Block label | Rank requested per block | Hidden dimension per block | Maximum $K$ |
|---|---|---|---|---|
| Counter | $j$ | $1$ | $a_j d_j$ | $\min_j a_j d_j$ |
| Word reader | Individual word | $1$ | $d_j$ | $\min_j d_j$ |
| Joint detector | $j$ | $a_j$ | $d_j$ | $\min_j\lfloor d_j/a_j\rfloor$ |

The counter sees **one final total**. If it keeps the total after every step it can recover the entire word by differences. The joint detector needs no phase reference between different total charges. The untouched interior already removes all such coherences. A superposition of words with the same charge can be analysed by charge-preserving measurements.

The formulas are exact over isometries in the specified sector. Any one can be extended to a unitary there by completing bases for a given input subspace. No circuit depth, locality or emission dynamics follows from this extension.

## 3 · The last possible cut

For $`0<q<n`$ define $m=\min(q,n-q)$. A pure input giving the full benchmark exists precisely for $t\le m$. At $t=m$ the largest dimension is one.

For $t\le m$, complement each outgoing word of weight $j$ and append a fixed word of length $n-2t$ and weight $q-t$. This injects the $a_j$ outgoing labels into the $d_j$ hidden labels of weight $q-j$. Thus $a_j\le d_j$ in every sector. At $t=q\le n/2$, the all-occupied outgoing word leaves a unique empty interior. At $t=n-q\le n/2$, the all-empty outgoing word leaves a unique full interior. Either forces $K\le1$.

For $t>m$, take the minority species, occupied slots or holes. The branch with every minority member outside has positive benchmark probability. It has $\binom tm>1$ outside arrangements and exactly one interior arrangement. The joint rank test fails even for $K=1$. For the degenerate cases $q=0,n$ the entire sector has dimension one throughout.

For twelve slots and six units the joint capacities at successive cuts are $924,462,126,42,11,3,1,0,\ldots$. With three units they are $220,55,10,1,0,\ldots$. These are existence thresholds for the exact benchmark. The time when a particular device departs from it can be earlier. A departure with $K=1$ detects the missing purification, and cannot by itself convey a hidden message.

## 4 · How far must the observation move?

Use trace distance, half the trace norm of the difference. For a pure input, the exact minimum distance between the outgoing state and the benchmark is

$$
\boxed{\quad \epsilon_1=\frac{1}{D}\sum_j d_j\max(0,a_j-d_j).\quad}
$$

In block $j$ the actual state has rank at most $d_j$. The projection onto the missing support has zero actual probability and benchmark probability at least $d_j\max(0,a_j-d_j)/D$. Add these mutually orthogonal tests. This lower bound allows the actual block probabilities to change.

It can be attained **while preserving the exact probability of every word**. Put $h_j=\min(a_j,d_j)$. In each sector take $h_j$ normalized columns of the $a_j$-dimensional Fourier matrix. Use them as the outgoing vectors of equal Schmidt weights $p_j/h_j$ paired with $h_j$ orthogonal interior words. Superpose the sector vectors with these amplitudes. Every diagonal is $p_j/a_j$ since every Fourier entry has squared modulus $1/a_j$. The only negative eigenvalues of actual minus target occur in the discarded directions. Their total magnitude gives the bound.

For a logical input entangled maximally with a reference of dimension $K$, the analogous test on reference and exterior gives at least

$$
\epsilon_K\ \ge\ \frac{1}{KD}\sum_j d_j\max(0,Ka_j-d_j).
$$

The comparison state is the product of the maximally mixed reference and the target. The block rank remains at most $d_j$ on the actual output. We claim equality above only for $K=1$. Access to the reference is an extra experimental resource.

**The four-slot test.** With $n=12,q=3,t=4$ the pairs $(a_j,d_j)$ are $(1,56),(4,28),(6,8),(4,1)$. Only the last fails. There the actual optimal state above has the equal superposition of the four words with a single zero. A projection onto that superposition clicks with unconditional probability $4/220$ in this construction and $1/220$ for the benchmark. The difference is $3/220$. Every word count agrees. For other pure states the optimal test direction can change, but the minimum trace distance cannot decrease.

## 5 · When the first outgoing bit already reveals a difference

The single-bit case has an exact worst-case error formula for **all** input dimensions. Write $a=\binom{n-1}q$, $b=\binom{n-1}{q-1}$, allowing zeros outside range. For $1\le K\le a+b$ prescribe occupied probability $p$. Minimize the worst absolute probability error over isometries, testing every unit logical input. Then

```math
\epsilon=\max\{0,\ p\,\mathbf1_{K>b},\ (1-p)\,\mathbf1_{K>a}\}.
```

Indeed the occupied effect $E$ on the code obeys $0\le E\le I$, $`\mathrm{rank}\, E\le b`$ and $\mathrm{rank}(I-E)\le a$. Conversely these conditions suffice by placing the two square roots in the two hidden sectors. The error is $`\|E-pI\|`$. A shortage of occupied dimensions forces a zero eigenvalue. A shortage of empty dimensions forces a unit eigenvalue. If both sectors fit, take $E=pI$. If only one fits, always emit that value. If neither fits, take a projection of rank $K-a$. This proves the formula.

For the full nontrivial sector $K=D$, some pure inputs force 0 and others force 1, even though a uniform ensemble yields $p=q/n$. Equal average emission and independence from every microscopic input are different demands. A symmetry or dynamical argument would be needed to choose an ensemble.
