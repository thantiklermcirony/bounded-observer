# Can all the comparison systems be moving?

[Main theorem](Edge.md) · [Formal limits](Kernels.md) · [Calculation](three.py) · [Output](three.txt)

An isolated reference could beg the very question an embedded observer is trying to answer. Here three moving real two-level systems serve as one another's comparisons. They can be different and their motion can be correlated. A second set of readings measures how far the inference could go wrong. The price is controlled randomization and joint readout.

## 1. What the observer wants

The apparatus has three slots. Each use exposes all three to the same unknown joint real channel $E$ on eight real dimensions. For slot $i$ define its reduced channel by supplying the other two slots maximally mixed and tracing them out after the call. The desired coefficient is the gain $g_i$ of that reduced channel on the skew direction $R=XZ$. Equivalently,
$$
g_i=\mathrm{Tr}(R_i^T E(R_i))/8 ,
$$
where $R_i$ includes identity on the other two slots. This is a mathematical definition. A skew matrix by itself is never prepared. We use no assumption that $E$ factors.

## 2. A common procedure for two kinds of test

Use a uniform random product $Q$ of three independent letters from $I,X,Z,R$. Put it before the call and apply $Q^T$ immediately afterward. Take a new independent choice every time. The same call, insensitive to which procedure is used except through its input, must be available in all trials. The random controls and the apparatus for reading signs are trusted. All outcomes count.

**Why the random step works.** Write each real Kraus matrix in the orthogonal basis of the 64 products $P$ as $K_j=\sum_P a_{jP}P$. Conjugating by $Q$ changes each term by a sign. For two different words there is a position at which the letters differ. The product of their two signs averages to zero over the four equally likely local choices. Therefore the averaged channel is a mixture of conjugations by $P$ with probabilities $w_P=\sum_j a_{jP}^2$. These sum to one by trace preservation. The diagonal response on every word, including $R_i$, is unchanged by averaging. This is the usual [Pauli averaging method](https://arxiv.org/abs/1907.13022). See also [real randomized benchmarking](https://arxiv.org/abs/1801.06121).

For each error word let $B_i=1$ if letter $i$ is $X$ or $Z$, and zero otherwise. Exactly the marked letters reverse $R$. Write $p_i=\mathbb E B_i=(1-g_i)/2$ and $r_{ij}=\mathbb E B_i B_j$. The two procedures are as follows.

1. Read $W_{ij}=R_iR_j$ just before the random control and again after undoing it. Let $m_{ij}$ be the probability of a sign change. An error word reverses this sign if exactly one letter is marked. Thus $m_{ij}=p_i+p_j-2r_{ij}$. Use a separate setting for each pair. The initial sign read must be repeatable.
2. Separately, for each slot pick $X$ or $Z$ independently and uniformly. Read the chosen signs before and after the controlled call, keeping the same axes within that trial. Let $F_{ij}$ be the chance that both local signs change. Conditional on the word, the flip probabilities are $0,1/2,1/2,1$ for $I,X,Z,R$, respectively. Conditional joint probabilities multiply because the axes were independent. Thus $0\le r_{ij}\le4F_{ij}$.

These conclusions allow arbitrary input states. For each word, a repeatable first read and the relation of commutation or anticommutation settle whether the sign changes. To read the three local signs together use their joint product projections with repeatable updates. The hidden word is a representation of the averaged channel. It need not describe a literal microscopic event.

## 3. A finite bound, then an exact limit

Set $e=(m_{12}+m_{13}-m_{23})/2$. Elimination gives $p_1=e+r_{12}+r_{13}-r_{23}$. Hence
$$
\boxed{e-4F_{23}\le p_1\le e+4(F_{12}+F_{13}).}
$$
Intersect with $[0,1]$. Relabelling gives the other two bounds. The factor four in the pair estimate is attained when the two affected letters are both $X$. The lower and upper corrections here can separately be attained by isolated double reflections on slots $2,3$ or $1,2$. We do not claim the sharpest possible interval given every reported statistic.

For finite data estimate the three $m$ and three $F$ probabilities with errors included. For example with $n$ independent trials per setting the six frequencies all have errors at most $\sqrt{\log(12/\alpha)/(2n)}$ except with probability at most $\alpha$, by [Hoeffding](https://doi.org/10.1080/01621459.1963.10500830) and the union bound. Shared shots within the local setting are allowed. Use the lower and upper endpoints on each side of the inequality. This does not cover drift of the tested channel or faulty controls.

Now consider a differentiable family $E_s$ starting at identity. If every double frequency satisfies $F_{ij}(s)=o(s)$, then

```math
-g'_1(0)=m'_{12}(0)+m'_{13}(0)-m'_{23}(0).
```

Thus the initial decay rate of one slot is determined by three relative readings, even though no slot is known to stand still. If the reduced channel is itself a continuous time-homogeneous semigroup, this gives its complete skew evolution. That extra premise does not follow from the derivative. The small-coincidence condition is sufficient. It can reject harmless simultaneous $R$ errors. Small numbers at a single time cannot establish a limit. The finite inequality above remains usable at each actual duration.

## 4. A failure that survives every experiment within these three slots

At joint Poisson events of rate $\gamma$, apply one of two jump channels. Both discard slots two and three and replace them with independent maximally mixed states. On slot one, the first channel mixes the orthogonal actions $I,R$ equally and the second mixes $X,Z$ equally. Between events nothing changes.

The reduced input on slot one of any real symmetric joint density is symmetric. Both mixtures send it to $I/2$. Therefore both jumps send **every** three-slot density to $I/8$. On the symmetric subspace both evolutions are identical for every duration. Even arbitrary joint interventions and adaptive protocols using the three slots with classical memory give exactly the same records. The statement excludes another coherently retained system through the call and access to the event process.

On the skew direction $R_1$ the two jump gains are $+1$ and $-1$. Exponentiating $\gamma(E_{\rm jump}-I_{\rm map})$ yields gains $1$ and $e^{-2\gamma s}$. Here $F_{ij}(s)=\gamma s/4+O(s^2)$, so the sufficient condition fails. A fourth protected real two-level system could distinguish the two evolutions by the comparison in [section 2](Edge.md#2-measuring-the-missing-number-with-a-retained-system).

The same example works for **any fixed number** of real two-level slots by discarding all but the first at each jump. Hence no fixed size of the observer alone makes its records complete for arbitrary joint channels. Extending the tested system and requiring its previous action to persist when an extra memory is available are distinct physical commitments. This is the point at which an account of the reliability of records has to address how the apparatus couples to its surroundings.
