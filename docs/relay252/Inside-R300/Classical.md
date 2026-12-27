[Reading edition](../README.md) · [R300 overview](../R300.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R300/Classical.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R300/index.html)

# When a commuting record must be written in order

Daniel John Murray · Bounded Observer · R300 · 27 December 2026 UTC

[Guide](README.md) · [Repeated quantum gate](Fixed.md) · [Calculation](../../../papers/relay-2026-12-28/Inside-R300/classical.py) · [Results](../../../papers/relay-2026-12-28/Inside-R300/classical.txt)

Take three independent fair bits and four active private states. After the last call a uniformly random position is announced. Guess the bit there from the private register. Suppose the eight possible **final private states commute**. The sharp mean success depends on when the record is written.

| Rule | Best mean |
|---|---:|
| Assign the whole word a distribution with no label heavier than $1/2$ | $3/4$ |
| One joint unitary exactly dephases the whole triple | $3/4$ |
| Three successive unitary calls supply exact fresh dephasing | $2/3$ |

The sequential upper bound even allows a different unitary at each call. A single repeated gate attains it. The comparison is about the final records. The intermediate operations may be quantum. There is no auxiliary memory accessible to the device or decoder, no feedback in the word experiment and no interaction with a purification of the starting register.

## 1. The best assignment without the writing constraint

Read the common eigenbasis first. Each label then has a best deterministic answer for every possible question, hence a decoder word. For $N$ bits and $D$ labels, let $d_j(x)$ be the $`j`$th smallest Hamming distance from input $x$ to these $D$ decoder words, allowing repeats. If each label has conditional probability at most $p$, $1/D\le p\le1$, put $h=\lfloor1/p\rfloor$. The exact optimum over such assignments is

$$
1-\frac{1}{N2^N}\min_{\text{decoder words}}\sum_x
\left[p\sum_{j=1}^h d_j(x)+(1-hp)d_{h+1}(x)\right],
$$

omitting the last term if its coefficient is zero. Move mass to the nearest available words until the cap is reached. The assignment can be chosen independently for every input.

For three bits and four labels, uniform probability on $j$ labels gives the following upper bounds $R_j$.

| $j$ | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| $R_j$ | $5/6$ | $3/4$ | $11/18$ | $1/2$ |

Among $8j$ used pairs of input and decoder label, at most four can have distance zero. This proves the first two bounds. The sum of all 32 distances is 48. The sum of the eight farthest distances is at most $24-4$ by complementing the inputs and applying the nearest-distance bound. This gives the third result. The fourth follows from uniformity. The [calculation](../../../papers/relay-2026-12-28/Inside-R300/classical.py) checks all 330 decoder multisets.

**Joint attainment.** Start with a blank bit and a maximally mixed qubit. Use the entire incoming word as a coherent control. Flip the blank by the majority bit. Within each majority class assign its four words the four operations $I,X,Z,XZ$ on the mixed qubit. Purifying the latter, the eight resulting private-plus-reference vectors are orthonormal by trace orthogonality of the four matrices. The joint signal therefore undergoes exact complete basis dephasing. The private states are diagonal and reading the majority gives $3/4$ for each position. The gate requires access to the whole triple.

**Every odd horizon.** Take $N=2k-1$, $D=2^k$, so exact dephasing caps each label at $p=D/2^N=2/D$. The sharp joint score is

$$
\frac12+\frac{\binom{N-1}{(N-1)/2}}{2^N}.
$$

For decoder word $y$ the advantage on input $x$ is $1/2-d(x,y)/N$. Discard all negative terms and replace each remaining assignment probability by $p$. The sum over inputs is the same for every $y$. The bound is attained by $D/2$ copies each of the all-zero and all-one decoder words, saturating exactly the positive terms. This reads the majority. A specified bit wins with certainty when the other bits tie, and with probability one half otherwise, giving the formula.

The joint implementation uses a blank majority bit and $k-1$ maximally mixed qubits. Each majority class has $2^{N-1}=4^{k-1}$ words, exactly enough for the distinct tensor products of the four matrices above. Even allowing a common measurement with arbitrarily many outcomes on noncommuting records gives the same upper bound. For each outcome effect $M_y$ grouped by decoder word, use the cap $`p\mathrm{tr}\,M_y`$ instead of $p$. The sum of these caps is still two. In contrast, a sequential lower bound from the R299 queue is $k/N$, by keeping one definite bit. The next sections establish its optimality for commuting records at $N=3$.


**Weighted questions in the [interactive example](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R300/index.html).** Let the first question have probability $x$ and the other two $(1-x)/2$ each. For a common list the same positive-part proof applies with the Hamming distance replaced by the total weight of wrong positions. The optimal rule compares the weighted sum of the three signs to zero. At ties assign opposite answers to complementary inputs, keeping two equally sized classes. For $0\le x\le1/2$, ordinary majority is optimal. For $x\ge1/2$ it suffices to save the first sign. The weighted accuracy with a joint writer is therefore $\max(3/4,(1+x)/2)$. This comparison grants the list the whole word at once.

## 2. Reducing the sequential bound to two labels per word

By the R299 criterion, the purified private vectors for distinct words are orthogonal. On reachable inputs each conditional operation acts isometrically, and can be extended to a private unitary for each time and incoming bit. In particular the states have a common spectrum $\lambda_1\ge\cdots\ge\lambda_4\ge0$ with $\lambda_1\le1/2$ by the spectral cap (R299).

In the common final eigenbasis, each distribution is a mixture of the uniform distributions on its first $j$ labels in decreasing weight order, with coefficients $j(\lambda_j-\lambda_{j+1})$, taking $\lambda_5=0$. Break ties arbitrarily. Granting the decoder the mixture index can only help. Write $R$ for the best mean with just the top two labels uniformly weighted. Subtracting $2/3$ from the resulting bound gives at most

$$
\frac{\lambda_1-\lambda_2-\lambda_3-3\lambda_4}{6}
 +2(\lambda_2-\lambda_3)(R-2/3).
$$

The first term is nonpositive by the cap. It suffices to prove $R\le2/3$ when $\lambda_2>\lambda_3$. If $\lambda_1=\lambda_2$ and $\lambda_3\ge\lambda_2/2$, even $R\le3/4$ suffices, since the display is then at most $(\lambda_2-2\lambda_3-3\lambda_4)/6$. Exclude that case as well.

## 3. Why the order matters

Call each word's top pair of labels its edge. Its span is the unique top two-dimensional spectral subspace. Write the word as $xyz$. Comparing the two values of $x$ at fixed $yz$, the dimension of the intersection of the two edge spans is independent of $yz$. Both states have undergone the same suffix unitary.

* If the two edges coincide, $x$ is unreadable in the uniform top-pair problem. For the other two questions the nearest-two argument on four two-bit words gives mean at most $3/4$. Thus $R\le2/3$.
* If they are disjoint, averaging over $x$ gives the uniform register independently of $yz$. Only $x$ can be guessed above chance.
* Suppose they meet in one label. Name the first two edges at $yz=00$ as ordered pairs $(0,1)$ and $(1,2)$. Changing $y$ at fixed $z=0$ acts by a common unitary on these two spans. It maps their intersection, the two lines orthogonal to the intersection inside each span, and the remaining line to the corresponding four coordinate lines. Thus it induces a permutation $A$ up to row phases. Changing $z$ similarly induces one permutation $B$ for all prefixes. The ordered edges are

$$
 e_{xyz}=B^z A^y(x,x+1).
$$

**Orientation constraint.** Two distinct underlying edges meeting at a label must use opposite positions of the ordered pair there.

To prove this, write the purified state of each word in the common register basis. Each nonzero row is a unit vector in the reference times the square root of the corresponding label weight. The unit vectors are eigenvectors of the same reference density matrix with those weights as eigenvalues. Top and bottom vectors are orthogonal even across different words. For two distinct edges meeting at a label, there is one common top label and one common bottom label. Orthogonality of the full vectors gives

$$
|\langle u,v\rangle|\le\lambda_3/\lambda_2
$$

for the two unit reference vectors at the common top label. If $\lambda_1>\lambda_2$, these vectors belong to two simple eigenspaces and must be orthogonal. Otherwise the bound is strictly below $1/2$ in the remaining case.

Apply this first to the two original edges, whose common label 1 occupies opposite positions. In the two-dimensional top reference space the other vector of each edge is the orthogonal complement of its partner. Thus corresponding positions of the two edges have overlap magnitude at least $\sqrt{1-1/4}$, and a position compared with itself gives one. The permutations $A,B$ carry these reference vectors along unchanged up to phase. The small-overlap requirement at any meeting of different edges therefore forbids the same position. This proves the constraint.

**Counting the possibilities.** Each ordered edge occurs in a directed two-edge path. No edge can also occur reversed, since its neighbor would violate the constraint for one orientation. Each vertex has at most one distinct incoming and one distinct outgoing edge. The paths are connected because any two use three of the four labels. They lie on a directed cycle of length three or four, closing a path by one edge if necessary.

If only three labels occur, a uniform edge is the complement of one missing label among three. For each binary question the difference of the two conditional distributions is minus one half the difference for the missing-label code. The advantage over chance is therefore halved. The latter code has mean at most $5/6$ by the nearest-word bound, so $R\le2/3$.

On four labels, number the cycle from the initial path. Each permutation takes that path to another consecutive path, so it is a rotation. The returned label in the top-pair problem has the form

$$
x+a y+b z+J\pmod4,
$$

where $J$ is an independent fair bit. If a coefficient vanishes, use the unreadable-bit argument above. If one equals two, averaging that bit and $J$ hides both others. Otherwise complementing inputs and shifting the origin reduces to all coefficients one. For each question the conditional distributions are $(1,3,3,1)/8$ and its one-step rotation, giving success $5/8$. This completes the sequential upper bound. The replay independently filters all $24^2$ permutation pairs by the orientation constraint.

## 4. One fixed gate attaining the bound

Start with the equal mixture of labels 0 and 1. Conditioned on an incoming bit, apply the corresponding private unitary. The table gives the image of each basis ket.

| Input | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| 0 | $-i\lvert3\rangle$ | $\lvert1\rangle$ | $\lvert2\rangle$ | $\lvert0\rangle$ |
| 1 | $i\lvert1\rangle$ | $\lvert3\rangle$ | $\lvert0\rangle$ | $\lvert2\rangle$ |

For a word $w$ concatenate the first two columns of the conditional product, dividing by $\sqrt2$ for purification. For lengths one, two and three the resulting vectors at each length are orthonormal. The [replay](../../../papers/relay-2026-12-28/Inside-R300/classical.py) checks the complete Gram matrices exactly with entries in the Gaussian integers before normalization. This suffices for fresh dephasing under all interventions. The final register is uniform on $`\{1,3\}`$ for $y=0$ and on $`\{0,2\}`$ for $y=1$. Thus the middle bit is certain and both others score $1/2$.

Even the intermediate records on basis inputs are diagonal here. The phases matter for the separate dephasing test. The $2/3$ result assumes commuting final states and exact service. It does not extend by this proof to arbitrary compatible measurements on noncommuting states or to noisy records.
