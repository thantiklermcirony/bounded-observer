# Every short word can still leave the future open

**Daniel John Murray · Bounded Observer R437 · Written theorem for review**

[Guide](README.md) · [Stationary extensions and precedent](Context.md) · [Proof](Envelope.lean) · [Report](Envelope-log.txt) · [Enumeration](extremes.py) · [Output](extremes.txt)

Let $s_n$ denote the probability of $n$ consecutive quiet outcomes from a stationary binary record. Start with $s_0=1$. The losses $d_i=s_i-s_{i+1}=P(10^i)$ are nonnegative and decreasing. For a homogeneous positive, trace-nonincreasing, subunital quiet map $T$ started at normalized identity, the same statements hold since $d_i=\tau(T^i(I-T(I)))$. For any $m\ge1$ and $k\ge0$,
$$
 \max(0,s_m-kd_{m-1})\le s_{m+k}\le s_m .
$$
Sum the next $k$ losses. The result applies to the quantum experiments in [Main](Main.md) and [Bell](Bell.md). The full record in each case is stationary when all outcomes are retained and the averaged full channel preserves normalized identity. The bound itself needs only the quiet-map properties.

**Sharpness.** Even fixing all length-$`m`$ word probabilities, both endpoints are attained simultaneously over all future horizons by two stationary processes. For rational tables both can be realized by uniformly launched permutations of the same size. The lower endpoint eventually reaches zero whenever $d_{m-1}>0$. When the last drop vanishes, the two bounds already agree. See [Context](Context.md) for the real-valued coupling argument.

## Construction with a fixed number of labels

Clear denominators to counts on $D$ sites. Give each word of length $m$ that many directed edges from its length-$`(m-1)`$ prefix to its suffix. Stationarity balances each vertex. Remove the $L=Ds_m$ self-loops at the all-zero vertex. The remaining graph is still balanced and decomposes into circuits. It visits the distinguished vertex $p=Dd_{m-1}$ times. At $m=1$ there is just one vertex and the remaining edges are ones.

* For the upper endpoint keep the removed loops as permanently quiet cycles.
* For the lower endpoint distribute them as equally as possible among the $p$ visits, keeping each group contiguous. If $p=0$, keep them as permanent cycles.

Read one bit per edge around each circuit, with uniform initial phase across all edges. Overlaps preserve the given words. A string of $m+k$ zeros requires $k+1$ consecutive zero loops. A group of $t$ loops contributes $`(t-k)_+`$ starts. Balanced sizes give $`\sum_i(t_i-k)_+=(L-kp)_+`$ for integer $k$. This proves the claims. Rational mixtures on a larger common set of labels give any rational intermediate value at a fixed horizon.

If only a rational convex decreasing prefix is specified, use $D(d_i-d_{i+1})$ cycles of one mark followed by $i$ zeros for $`0\le i<m-1`$, and $Dd_{m-1}$ cycles with one mark followed by $m-1$ zeros. These occupy $D(1-s_m)$ positions. Add $Ds_m$ quiet fixed points and use the construction above. Thus the scalar shape conditions suffice for such prefixes.

**A single orbit changes the answer.** If a table is realized by a single $D$-cycle with at least one mark, permanent quiet cycles are forbidden. Removing the loops from the realizing circuit leaves one tour. For $L>0$ there is at least one visit available. Putting all loops there maximizes the sum of positive parts since joining two groups cannot reduce it. Hence the sharp upper endpoint becomes $`(L-k)_+/D`$, with the same lower endpoint. For $L=0$ future silence is impossible. With unbounded cycle size one can repeat the tour and concentrate the scaled number of loops in one visit, approaching the stationary upper bound at any fixed horizon even while eventual detection remains certain.

## What the comparison permits

Use the common cyclic shift for $A$ and the same shift preceded by a sign change at a mark for $B$, with just idle control. The comparison writes the bit while advancing the label. An observer interrogating the consecutive bits cannot improve the interval by adapting how they process them. Operations such as reversal, relabelling or inspecting the internal state enlarge the experiment. The extremal examples need not have the same outcome law under those operations.

The [checks](extremes.txt) cover 6,611 convex prefixes, 432 stationary word tables and 576 quantum horizon inequalities. They also show that even every silence probability together can miss a difference in the frequency of three consecutive marks. The Lean results concern the abstract inequalities and sequences. The graph and quantum constructions above are written proofs.
