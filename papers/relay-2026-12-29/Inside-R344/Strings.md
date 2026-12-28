# Identical occupation readings at every pair of sites

**Daniel John Murray · Bounded Observer · R344 · Paper construction**

[Wiring test](Rewire.md) · [Interval program](strings.py) · [Replay](strings.txt)

Choose any two of the 120 spins before the reader acts. Test which are occupied. One can have **the same four outcome probabilities at every specified pair** with entanglement on opposite sides of the measurement. The extra agreement holds even for pairs chosen by their site labels. It needs no averaging over an observer's choice of sites.

This is a variant of the two devices in [Rewire](Rewire.md). It retains their phase scan and all their definite-wiring equivalences. The pair tests here are additional measurements on separate fresh launches. We make no equivalence claim about combining trusted measurements of both banks with later processing on the same launch.

## 1. The part to be cancelled

Keep the four active blocks, their weights $4r_j$, their labels and the two readers on those blocks exactly as in the wiring construction. In particular, the weight at order one uses local strings 1 and 3. Write $R=\sum_j r_j$ and $d=0.188280799$ as before. Replace the constant markers. The mass available is $w=1-4R$, and put $W=w/2$.

Number the bits in each bank from 0 to 59, least significant first. The difference between the occupation vectors of the high and low labels in block $j$ is $v_j$. For these particular labels every difference is zero or one.

| Block | Sites with difference one |
|---|---|
| 1 | 1 |
| 2 | 2 and 3 |
| 58 | All except 0 and 2 |
| 60 | All 60 sites |

On each active block, device I has equal weight at all four low/high corners. Device II has equal weight at the two opposite corners. The unnormalized contribution to the difference in joint occupied probabilities between devices I and II is therefore

$$
M=\sum_j r_j v_j v_j^T .
$$

The row index denotes a signal site and the column index a reference site. The two single-bank marginals already agree. It suffices to cancel $M$.

## 2. How to prepare the replacement markers

Use signs $+1$ for occupied and $-1$ for empty. The marker space in each bank is spanned by strings having at least one of each sign among sites 4 through 59. All eight active local labels have uniform signs on those 56 sites, so neither a marker nor its complement can be an active label.

Define positive coefficients

$$
(a,b,c,e)=(\sqrt{r_{60}/W},\sqrt{r_{58}/W},\sqrt{r_1/W},\sqrt{r_2/W}).
$$

Let $\delta=3/25$. An elementary draw is $\delta$ with probability $1/(1+\delta^2)$ and $-1/\delta$ otherwise. Its mean is zero and its second moment is one. Take one such draw as $Z_0$. If positive, take two further independent elementary draws and multiply both by $\sqrt{1+\delta^2}$ to get $Z_1,Z_2$. Otherwise set $Z_1=Z_2=0$. The four variables $1,Z_0,Z_1,Z_2$ are orthonormal under expectation. In particular the conditional scale exactly compensates for the probability of reaching the second draw.

The following vector is a random list of 60 desired mean signs.

$$
m=a v_{60}+b Z_0 v_{58}+c Z_1 v_1+e Z_2 v_2.
$$

By orthonormality $`W\,\mathbb E[m m^T]=M`$. To realize these means **without entering an active string**, use the following sampling rule.

* At sites 0 through 3 choose each sign independently. At site $i$ choose $+1$ with probability $(1+m_i)/2$.
* The other 56 means are equal to one value $g$. Let $n=28(1-g)$. Choose the number of empty sites among these 56 to be either $\lfloor n\rfloor$ or $\lceil n\rceil$ with expectation $n$. Choose the empty subset uniformly at that size. Each of these sites then has mean sign $1-2n/56=g$.

There are just five cases for $m$. [Directed arithmetic](strings.txt) places every mean strictly between −0.683 and 0.985. The expected empty count on the 56 sites is approximately 1.09682738 or 41.57124994, so every realized string belongs to the marker space.

Conditional on the same $m$, sample two such strings $S,T$ independently. Draw a fair independent sign $\lambda$.

| Device | Marker pair, in sign notation |
|---|---|
| I | $(\lambda S,-\lambda T)$ |
| II | $(\lambda S,\lambda T)$ |

The density operators on this part of the source are diagonal classical mixtures. Either bank by itself has the same entire distribution for both devices. But the difference of the cross-bank sign-product matrices, including the marker weight, is $`-2w\,\mathbb E[m m^T]`$. Converting a sign $s$ into an occupation $(1+s)/2$ divides this difference by four. It gives exactly $-M$.

Hence all cross-bank joint occupied probabilities agree. Equality of the individual marginals gives the other three outcomes as well. Within a bank the full marginal already agrees.

## 3. Why the original tests still agree

On a pair of markers the yes effect is $\alpha I$ with $\alpha=(d-R)/w$, approximately 0.06619. Reject marker/active mismatches and unused directions. The constant contribution remains $w\alpha=d-R$, preserving the phase polynomial. Both new marker states are separable across banks. The marker reader can be implemented by checking local membership and tossing a coin on matching marker subspaces. The active projections still certify the opposite assignments of nonseparability.

In the open-index contraction in [Rewire](Rewire.md), the yes effect on the marker sector is a scalar times a product of the two marker projections. Contracting the restricted wire leaves just that scalar, the open marker projection and the weighted source marginal on the open bank. These agree in both designs. The identity effect also gives equal marginals. Thus the argument for both outcomes, any number of copies and even arbitrary extra processing on one side with only the permitted wires on the other still applies.

## 4. What the construction leaves visible

A trusted test of the simultaneous vacuum still gives $r_{60}$ for device I and zero for device II. A pair of occupation readings cannot implement that test. Nor does occupation agreement establish equality of the reduced quantum states. For example, on bit 1 of the two banks the order-one block leaves different coherences between the two opposite occupations. The diagonal markers cannot cancel those coherences.

Run **python -B strings.py** using the standard library. The program encloses the mixture weights, conditional means and rounding limits, then checks 14,400 joint events across all 3,600 cross-bank pairs. The algebra above establishes exact equality. An interval merely containing zero would not by itself prove equality.

