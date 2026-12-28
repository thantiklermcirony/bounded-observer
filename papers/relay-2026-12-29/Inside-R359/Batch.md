# When several observers must remain ready together

**R359 · The cost of independence for simultaneous readers**

[Single supply](Supply.md) · [Visible test](Joint.md) · [Sequential recovery](Reuse.md) · [Lean components](Batch.lean) · [Log](Batch-log.txt) · [Exact calculation](batch.py) · [Results](batch.txt)

Two observers can each pass the same test. Do they pass it independently? For the apparatus studied here the difference has a precise cost. If they can share fluctuations, a population ratio of 33 suffices in one example. Independent internal orientations need 81. In between there is a whole range where the model requires dependence between their answers. The [companion proof](Joint.md) extracts a bound from ordinary answers alone.

## 1. A simultaneous requirement

Build $k$ copies of the signed square in [R358](../Inside-R358/Square.md). At each position choose one of its four routes. All choices can be made together. Each position needs its own output register, ready at the same time as all the others, before the questions arrive. Each reader has a common rational fraction $g$ of minority copies with $`0<g\le1/2`$. All desired sign tables are scaled by the same visibility $`0<q\le1`$. Define

$$
w=\max(0,(3q-1)/2).
$$

Use the lossless model of [Supply](Supply.md). Each position has fixed local preparations and sharp anticommuting binary questions. The input qubits are independently prepared. One joint unitary per route list, independent of the labels and questions, may use a single prepared supply and arbitrary uniform ancillary registers. The local output channel at a position is fixed for its own route, independently of other inputs and routes. This is a condition on each reduced channel for product inputs. The joint state can be correlated. All statements below also hold if the joint unitary is restricted to local operations on previously distributed shares of the common supply, because the attaining examples have that form.

Compare two resources before the routes are chosen. The entropy deficit in bits of a state of dimension $d$ is $\log_2 d-S_2(\tau)$ with base-two von Neumann entropy. The population ratio $K$ is the largest eigenvalue of the supply divided by its smallest, infinite for a zero eigenvalue. Optimizations allow any finite supply dimension. The ratio fixes the energy span of a Gibbs *preparation* at given temperature. The interactions here are the degenerate operations of Supply. No energy-conserving cooling or heat budget is inferred.

## 2. Which input concentration is necessary?

At every position one route necessarily puts the desired sign in the minority, since the four link signs have negative product. Pick one such route at every position. The combination is allowed. With independently maximally mixed inputs, let $F_i$ indicate the favourable sector at position $i$. These are commuting projection tests on different registers. By the [signed channel bound](../Inside-R358/Sector.md), each has probability at least $w$. Their ranks as fractions of their respective registers are all $g$.

**Entropy deficit.** The exact least deficit is zero for $w\le g$ and otherwise

```math
k\,d_2(w\Vert g)=k\left[w\log_2(w/g)+(1-w)\log_2((1-w)/(1-g))\right].
```

Use continuous endpoint values. Each marginal has at least the indicated single-position deficit by grouping its populations into the two sectors. Subadditivity shows that the joint deficit is at least their sum. A unitary preserves deficit, adjoining uniform systems leaves it unchanged and discarding systems can only reduce it. Independent copies of a two-block supply reaching mass $w$ on fraction $g$ suffice when $w>g$. Each position can permute its heavy group into a favourable fraction of size $g$ on any route, since even the larger sector has space. Use the response of visibility one on those labels and $1/3$ elsewhere. On extra favourable labels this lower visibility uses ordinary depolarization. If $w\le g$, start uniform and reduce the final scale.

**Population ratio.** On uniform states the count $H=\sum_i F_i$ has the binomial rank law $H\sim\mathrm{Bin}(k,g)$. Write $\mathbb E_0$ for this reference expectation. This law describes dimensions. It assumes no statistical independence of the observed outcomes. For $`g<w<1`$ the exact minimum is

```math
K_k=1+\frac{k(w-g)}{\mathbb E_0[(H-kw)_+]}.
```

For $w\le g$ use one. For $w=1$ some sectors of positive rank must have zero population, so use infinity.

Indeed, feed the mixed probes into the whole apparatus. In a basis adapted to the projectors, every diagonal population of the full state lies between the smallest and largest input eigenvalues. Keeping discarded registers as spectators makes their ratio at most $K$. Divide each population by the smallest eigenvalue. The average multiplier $s_j$ on count $j$ lies in $[1,K]$. Then

```math
0\le\mathbb E_0[(H-kw)s_H]\le
k(g-w)+(K-1)\mathbb E_0[(H-kw)_+].
```

The first inequality is the required average after normalization. The second follows by using the upper multiplier on positive terms and the lower one on negative terms. The [Lean proof](Batch.lean) checks this optimization for arbitrary finite weights.

To attain the bound use equally sized label sets with designated fraction $g$ at each position. Put multiplier $K_k$ on strings with more than $kw$ designated labels and one on the rest. Normalize the spectrum. The distribution is permutation invariant, so each position sees exactly $w$. Independently on each selected route, send its designated set to favourable slots and apply the two conditional channels above. The spectrum can be supplied in advance of all route choices. No measurement of $H$ is required. This proves sharpness including the allowed marginal-channel condition.

## 3. Independence changes the answer

Suppose just the $k$ favourable events on the mixed probes are required to be independent on every route list. For $`g<w<1`$ the minimum ratio is then

$$
K_{\mathrm{ind}}=\left(\frac{w(1-g)}{g(1-w)}\right)^k .
$$

The population per direction on the all-favourable event divided by that on the all-unfavourable event is at least this large, using probabilities at least $w$ and rank fractions $g^k$ and $(1-g)^k$. Independent two-block supplies attain it even with full product channels. Thus the least entropy deficit can be attained by independent supplies, while the least ratio can require correlations. These are different optimizations.

**Large batches.** For fixed $`g<w<1`$,

$$
\lim_{k\to\infty}\frac{\log_2 K_k}{k}=d_2(w\Vert g).
$$

To see this, the denominator in the formula for $K_k$ is at most $k$ times the upper tail. Each term of that tail is at most $2^{-k d_2(j/k\Vert g)}$ by comparing the binomial mass with the mass at parameter $j/k$. There are at most $k+1$ terms and the divergence increases for $j/k>g$. In the other direction take $j=\lfloor kw\rfloor+2$ for large enough $k$. Its excess is at least one. Its binomial mass at parameter $j/k$ is at least $1/(k+1)$ because it is a mode, by successive ratios. Change parameter back to $g$ and use continuity. The polynomial factors drop out of the log per position.

## 4. An exact two-reader tradeoff

Take $k=2,g=1/4,q=5/6$, hence $w=3/4$. The formula gives $K_2=33$ and $K_{\mathrm{ind}}=81$. On the two forced minority routes put $s=\Pr(F_1), t=\Pr(F_2), h=\Pr(F_1F_2)$ and $n=1-s-t+h$. The rank fractions of the double yes and double no events are $1/16$ and $9/16$. Consequently $9h\le K n$. Substituting $h=n+s+t-1$ gives $n\ge9(s+t-1)/(K-9)$. Since $s,t\ge3/4$,

$$
h-st=n-(1-s)(1-t)\ge\frac{81-K}{16(K-9)}.
$$

This is sharp throughout $33\le K\le81$. Take $s=t=3/4$, $h=K/[2(K-9)]$. Put the following populations **per direction** on sixteen label pairs and use the same local conditional channels as before.

| Class | Number | Population of each |
|---|---:|---:|
| Both designated | 1 | $h$ |
| Only one designated | 6 | $(3/4-h)/3$ |
| Neither designated | 9 | $(h-1/2)/9$ |

These are descending and the first divided by the last is $K$. At ratio 33 the joint favourable probability is $11/16$ rather than the independent $9/16$. At ratio 81 the product spectrum becomes possible. The [exact arithmetic](batch.txt) checks 481 points on the tradeoff as well as finite rank optimizations.

An experimenter might lack a measurement of either flag. The [next proof](Joint.md) shows how the constraint reaches the visible questions. All of these conclusions require separate simultaneous registers. [Borrowing one reader](Reuse.md) has a different cost.
