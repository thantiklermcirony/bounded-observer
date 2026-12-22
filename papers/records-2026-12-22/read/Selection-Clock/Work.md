[All studies](../../ORDER.md) · [Original source](../../collection/Selection-Clock/Work.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Turning temporal order into stored energy

[Chapter guide](README.md) · [What the ordering contains](Matching.md) · [A selector with finite reserve](Engine.md) · [Calculation](../../collection/Selection-Clock/work.py) · [Results](../../collection/Selection-Clock/work.txt)

**Question.** Could the old negentropy proposal do physical work for a reader inside the system? Specify which features of the world the reader can change. Keep the letters and their counts intact. Allow their ordering to be spent. Supply a thermal bath at temperature $T$ and a finite energy store. How much can the store gain?

**Answer under ideal reversible operations.** Per letter on a long stationary ergodic history, the sharp limit in expected stored energy, in units of $k_BT$, is

```math
\boxed{\lim_{L\to\infty}\frac{E\,\Delta E_{\rm store}}{L k_BT}=H_1-h .}
```

The equality describes an attaining protocol. The right side is also an upper bound on the limiting rate for all protocols under the assumptions below. For independent pairs with the order of the first tape protected, replace the right side by $I(X;Y)$ in nats. For a stationary first-order Markov history these values coincide. The attainable rate in **free energy** has the same limit. The energy enters from the bath. The record supplies an entropy increase that permits the transfer.

Information engines and work from temporal correlations have substantial prior literature, including [Mandal and Jarzynski](https://arxiv.org/abs/1206.5553), [Boyd, Mandal and Crutchfield on entropy rates](https://arxiv.org/abs/1507.01537) and [their correlation-powered engine](https://arxiv.org/abs/1606.08506). The question here fixes protected statistics, uses a finite ladder and connects the rate to the earlier bounded binary equation. We do not assert priority for the general principle.

## 1. Accounting

Condition on the protected data $C$ in [the counting theorem](Matching.md). Equal-energy reorderings have uniform reference measure. The initially fair bank and independent random selector seeds have uniform measures too. Supply all bath bits independently in Gibbs states, a store initially in a known level independent of the data, and no other source of low entropy. If auxiliary logic is used it must be restored. We allow any global energy-preserving permutation within each protected sector, including an externally scheduled sequence of such gates. We supply no clock dynamics or manufacturing cost. The size of the store in levels must obey $\ln |\mathcal S|=o(L)$.

The product of uniform references and Gibbs laws, including the store's Gibbs reference, is invariant. Relative entropy to it is conserved by the full permutation. Restricting to the final store can only decrease it. Since $D(\rho\Vert G)=E_\rho E/(k_BT)-H(\rho)+\ln Z$, this gives

```math
E\,\Delta E_{\rm store}/(k_BT)-\Delta H_{\rm store}\le F_L,
\qquad E\,\Delta E_{\rm store}/(k_BT)\le F_L+\ln|\mathcal S|.
```

Here $`F_L=E\,D(q_C\Vert U_K)`$ is the ordering resource, in nats. Averaging conditional estimates is valid even when the store becomes correlated with $C$. Its unconditional entropy is at least its conditional entropy. The same bound holds for random mixtures of the gates. Thus [the finite ceiling](Matching.md) gives the proposed upper rate. A prepared blank tape, unreturned controller or hidden source of fresh input would alter this bound.

## 2. A finite transfer

Write $B=1$ for a desirable bit of the bank, $E=1$ for an excited bath bit, and $j$ for a level in the store. Let a single level spacing be $\delta k_BT$. At integer gap $\ell$ the thermal bit has excitation probability $h_\ell=(1+\exp(\ell\delta))^{-1}$. Use only the following transpositions where both levels exist. Other states stay fixed.

$$
(1,1,j)\longleftrightarrow(0,0,j+\ell).
$$

The bank is degenerate. Total energy is conserved on each microscopic input. Away from boundaries this exchanges the bank's zero indicator and the bath's excitation. If the bank has zero frequency $q$, the expected change is $\ell\delta(h_\ell-q)$ in thermal units. This expression holds for the mean over many correlated bank positions so long as each bath bit is fresh.

For one position use descending gaps $k,k-1,\ldots,0$. Every step after the first sees the preceding bath marginal. Telescoping gives the exact mean

$$
G_k(q)=\delta\sum_{\ell=1}^k(h_\ell-q).
$$

For example, subtract the gain at $k-1$ from the gain at $k$ to get $\delta(h_k-q)$. Choose the last positive increment, allowing ties and truncating at $m$. The maximum is $`\delta\sum_{\ell=1}^m(h_\ell-q)_+`$. If $\delta\to0$ and $m\delta\to\infty$, this converges uniformly in $q\in[0,1]$ to

```math
G(q)=\int_0^\infty [(1+e^w)^{-1}-q]_+\,dw
=\begin{cases}\ln2-H_{\rm binary}(q)&q\le1/2,\\0&q>1/2.\end{cases}
```

The integral follows by evaluating at $w=\ln[(1-q)/q]$ when $`0<q<1/2`$. Monotonicity bounds the sum error by $\delta/2$ and the omitted tail by $e^{-m\delta}$. All binary entropies here use natural logs.

## 3. No advance calibration

Use [the reversible arrangement gate](Matching.md) on $L$ letters and $b=cL$ fair bits. Set $m=\lceil\sqrt b\rceil$ and $\delta=m^{-1/2}$. For sufficiently large $b$, reserve a uniformly random subset of $m$ bank positions. Keep those bits and the independent subset seed unchanged. Supply the entire thermal array for every gap up to $m$ on every other position. Choose $k$ by the sample zero fraction $\widehat q$ and apply the corresponding gates to the remainder. This is a controlled permutation. There is no second copy of the unknown source or of its distribution.

Given the bank word, write $q'$ for the remaining zero fraction. Uniform sampling without replacement gives $E|q'-\widehat q|\le b/(2(b-m)\sqrt m)$ from the finite population variance. For $\widehat q>0$, the selected initial gap is at most $\ln m$ in thermal units. For $\widehat q=0$ the gap can reach $\sqrt m$. This latter event needs care. If the full zero fraction is $q_0$, its probability is at most $(1-q_0)^m$ and on it $q'=b q_0/(b-m)$. Thus the expected absolute change in the selected gain on replacing $\widehat q$ by $q'$ is bounded by

$$
\frac{b}{b-m}\left[\frac{\ln m}{2\sqrt m}+\frac{\sqrt m}{m+1}\right]\to0.
$$

We used $q_0(1-q_0)^m\le1/(m+1)$. This also covers a perfectly ordered limiting bank. The measured zero fraction converges in probability to $`1-p_*`$ by [the counting theorem](Matching.md) and the sample variance bound. Bounded continuity of $G$ and $m/b\to0$ now give mean gain per bank bit $`G(1-p_*)=J(2p_*-1)`$. Multiplication by $c$ attains the ceiling without knowledge of the law.

A store starting at level $bm$ with levels $0,\ldots,2bm$ suffices. For any prefix of one descending sequence the displacement is at most $m$ levels in absolute value. To see this, sum the gaps times changes of a zero indicator. Telescoping leaves one negative initial term and nonnegative coefficients of subsequent indicators summing to the starting gap. The store therefore never prevents an intended exchange, and $\ln(2bm+1)=o(L)$. The large initial reserve is a resource for handling fluctuations. Only its net gain is counted.

## 4. Where the effect can be tested

For the two histories in [the matched-pair example](Matching.md), a single gap $\ln 3$ gives a mean transfer per bank bit of **−0.27465** for the fixed hidden sign and **+0.15813** for Markov feedback with 256 interior letters. These are predictions for the specified ideal device. The negative sign means the store is supplying energy. The fixed-sign source cannot power sustained positive extraction while its sufficient statistic is protected. The limiting optimized rates per letter are zero and $\ln2-H_{\rm binary}(0.1)=0.3680642$ respectively. The first follows from exact conditional uniformity at every length, independently of ergodicity.

For the [450-site count process](../Locality/Peak.md), limiting rates per recorded transition are **1.679769** at $A=1.043122863$, **1.670583** at 1.05 and **1.318977** at 1.1025. Here the unit is $k_BT$, and a count is one letter. The rates assume that the recording is supplied and can be rewritten. They do not give power per second. They make no allowance for making the source, delivering the tape, building the clock or sorting the words. At equilibrium a complete cycle would have to pay for restoring the spent input.

[The finite check](../../collection/Selection-Clock/work.txt) enumerates short thermal paths and averages over the exact hypergeometric sample law for fixed bank compositions. With 100,000 bits and 10% zeros the specified protocol gives 0.35410 thermal units per bit, below 0.36806. With a fair composition sampling error can cause a net loss. These tests isolate the transfer step. They are not measured efficiencies or a finite-size forecast for the 450-site source.
