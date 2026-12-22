[All studies](../../ORDER.md) · [Original source](../../collection/Selection-Clock/Engine.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Why a physical reader might keep one setting longer

[Chapter guide](README.md) · [Try the selector](../../collection/Selection-Clock/index.html) · [Order transfer](Matching.md) · [Full energy budget](Work.md) · [Arithmetic](../../collection/Selection-Clock/selection.txt)

The old example chose a strength of 1.05. [The full-record calculation](../Locality/Peak.md) puts the greatest information between successive counts near 1.04312 at 450 sites. What would cause anything inside the model to prefer the latter? This paper gives one mechanism and measures where it fails.

## 1. A choice made only when the store is empty

Offer $n\ge2$ streams. A register $i$ selects a stream. Each setting is equally costly to hold. A finite store has levels $j=0,\ldots,H$ of energy $j\Delta$ with $H\ge1$. The same rule operates at each tick. Supply a fresh independent fair coin.

* On one face, when the store is empty, exchange the setting with a fresh uniformly random setting register. Otherwise do nothing.
* On the other face, use a fresh block from the selected stream to prepare one desired bit with probability $p_i$ of being one. Use either [a two-pair comparison](Compare.md) or a uniformly selected position from the [ordered bank](Matching.md). Supply a fresh thermal bit with excitation probability $h=1/(1+W)$, $W=\exp(\Delta/k_BT)$. Swap $(1,1,j)$ and $(0,0,j+1)$ in the order desired bit, thermal excitation, store. All other states stay fixed.

These are controlled permutations. The exchange conserves energy exactly, with the desired bit energetically degenerate. The data, thermal bits, random choices and timing are inputs. They can be provided on separate tapes for every channel and tick, with unused tapes left untouched. The spent data and discarded bits carry the rest of the information. The model describes repeated interactions with a supplied environment. It does not explain how a closed universe continually prepares that environment.

## 2. The selection law

First take independent blocks per stream per tick, with $`0<p_i<1`$. The upward and downward probabilities away from the ends are $u_i=p_i h/2$ and $v_i=(1-p_i)(1-h)/2$. There is a positive drift exactly when $\ln[p_i/(1-p_i)]>\ln W$. Define

$$
R_i=\frac{u_i}{v_i}=\frac{p_i}{(1-p_i)W},\qquad
Z_i=\sum_{j=0}^H R_i^j .
$$

At stationarity the exact probabilities are

$$
\boxed{\rho(i,j)=\frac{R_i^j}{\sum_s Z_s},\qquad \Pr(i)=\frac{Z_i}{\sum_s Z_s}.}
$$

Adjacent levels satisfy detailed balance. At the bottom every setting has equal weight and transitions are symmetric. The finite chain communicates and has holding probabilities, so it has this unique attracting distribution. [Lean](../../collection/Selection-Clock/Selection.lean) checks the ratio, drift, balance and stationarity algebra.

If the best bit probability is unique and its ratio exceeds one, its share tends to one exponentially in $H$, up to polynomial factors. At ratio one the advantage is linear in $H$. If all ratios are below one, limiting shares are proportional to $1/(1-R_i)$. Ties split equally. In a finite irreducible chain no setting is kept forever.

For a common bank size per letter $c$, [long blocks](Matching.md) give $cJ(2p_i-1)\to I_i$ with $`p_i\to p_{*,i}\ge1/2`$ in the paired or first-order Markov cases. Hence any finite menu with a unique maximum and

$$
I_{\rm best}>cJ\left(\tanh\frac{\Delta}{2k_BT}\right)
$$

will concentrate on that maximum for sufficiently long blocks followed by growing reserve. Use nats. The selector never evaluates $I_i$, the strength $A_i$ or a gradient. Its preference comes from the arrangement gate and the rule to change settings at zero. Different $c$, different level spacings or a different task can reverse that preference. The selector chooses **what to read**. Tuning a physical coupling would require a separate actuator and a calculation of its cost.

### Consecutive blocks from one chain per stream

The same strict conclusion holds for the finite positive Markov sources here, even without independent restarts. At each tick each source supplies $L$ interior letters plus a fresh endpoint, retaining the old and new endpoints as boundaries. The new endpoint is the start of the next block. Reorder only the interior. The stream advances whether used or skipped. Require independent source innovations and no additional information about future blocks in the controller.

For any fixed starting letter, the mean of a uniformly sampled bank bit tends to $`p_{*,i}`$. Indeed convergence in probability for a stationary history still holds conditional on a fixed positive-probability starting letter. There are finitely many starts and settings, so convergence is uniform. Given the controller's past, the present success probability is therefore between $`p_{*,i}\pm\epsilon`$ for large enough $L$. This step needs uniform control over starts. Ergodicity alone need not give it for an arbitrary hidden state.

In any stationary law of the augmented finite chain, summing the flow over each setting forces equal bottom masses because switches are uniform there. Summing over the levels above a given edge forces the upward and downward flows on that edge to agree. Their average probabilities conditional on the source starts can differ across levels. The ratio of consecutive masses still lies between $`R(p_{*,i}-\epsilon)`$ and $`R(p_{*,i}+\epsilon)`$, by monotonicity, taking interior bounds for the finite noisy cases. The same geometric bounds thus separate the winning stream when the limiting gap and positive drift are strict. This argument supplies a ranking, while the exact finite formula above uses independent bit supplies.

## 3. The cost in time

Let $\eta=(n-1)/(2n)$ be the probability of actually changing setting on a tick at zero. From zero, the expected rounds to a switch are $Z_i/\eta$. From full, add

$$
T_H=\frac1{v_i}\sum_{\ell=0}^{H-1}(H-\ell) R_i^\ell .
$$

For the proof, let $T_j$ be the mean time to zero, $T_0=0$. First-step conditioning yields $v_i(T_j-T_{j-1})=1+u_i(T_{j+1}-T_j)$ with the final upward term zero at $H$. Summing the backward recurrence gives the formula and $T_1=v_i^{-1}\sum_{\ell=0}^{H-1}R_i^\ell$. A visit to zero costs one step plus a possible excursion before the next chance to switch, giving $(1+u_i T_1)/\eta=Z_i/\eta$.

For illustration, choose five settings and a load $W=15$ for the two-pair gate after seeing the scores. At capacity 64 the candidate 1.03510124 holds **71.30%** of stationary time. Starting empty and uniformly distributed it has **38.32%** after 10,000 ticks. At capacity 256 its stationary share reaches **99.01%**, but even a reader starting empty in the runner-up setting takes **353 billion ticks on average** to switch. A larger store protects mistakes too. Mean holding times are sensitive to rare excursions.

For the long-block limiting gate with $c=9$ and illustrative $W=3$, the best of the five is 1.043122863. At capacity 64 its stationary share is 40.89%. After 100 million ticks from the same initial law it has reached 33.97%. These are [matrix calculations](../../collection/Selection-Clock/selection.py), using the limiting bit probabilities and equal tick durations. The two chosen loads show behaviour in different regimes. Neither was inferred from the manuscript. Setting-dependent physical waiting times multiply the corresponding stationary occupation weights by their mean durations.

## 4. Why this does not create energy for free

With independent blocks, consider the controller's reference law $G$ uniform on settings and Gibbs on reserve levels. A switch tick preserves $G$. With a fair input bit a feed tick also preserves $G$. The actual conditional input bit at setting $i$ costs relative entropy $J(2p_i-1)$ against the fair reference. The chain rule, projection and convexity under the random tick give

$$
D(\rho_{t+1}\Vert G)-D(\rho_t\Vert G)
\le \tfrac12\sum_i \Pr_t(i)J(2p_i-1).
$$

Every term comes from consumed correlations. Using only one position from a large bank wastes almost all its potential per letter. At stationarity there is no continuing net rise in stored energy. [Using the whole bank](Work.md) gives a different device with an extensive ideal rate. Its operations cannot be counted again as fuel for this selector.

The construction uses no spatial metric. It assumes a supply of records, a clock, energy gaps, a bath, controlled interactions and memory. [A second model with multiplying shares](Growth.md) shows an alternative mechanism and a reversal when the resource rule changes. The [capacity](Coarse.md) and [delay](Delay.md) calculations give further reversals without changing the source law. These assumptions are where a proposed universal selection principle has to earn its force.
