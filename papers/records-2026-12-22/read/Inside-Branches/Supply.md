[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Branches/Supply.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A clock built from what the detector gives you

[Project guide](README.md) · [Earlier collision](../Inside-Collisions/Selection.md) · [Proofs](../../collection/Inside-Branches/Supply.lean) · [Exhaustive checks](../../collection/Inside-Branches/supply.py) · [Counts](../../collection/Inside-Branches/supply.txt) · [Higher degrees](Higher.md)

Can one detector run both the straight sections and the junctions, even when its bias is unknown? **Six independent bits per attempt suffice, and five cannot work** for all neighbour counts from zero through three. A separate fair bit is available for ties. The claim concerns a common probability of redrawing the chosen site. Absolute seconds and the site schedule still need a physical mechanism.

## 1. Specify the task before optimizing

Use the earlier dimension comparison $v=2nm/(n^2+m^2)$, and write $a=(1+v)/2$, $b=(1-v)/2$, $s_j=a^j+b^j$. A completed detector trial supplies one fresh bit with probability $b$ of one, conditional on the [comparison record](../Inside-Comparison/Control.md). Assume that the accepted detector records are independent of each other and of the target, and use no other source of information about $v$. The rule must work at infinitely many values, as obtained for instance from $m=n+1$.

The target signs have zero external field. Each neighbouring unlike pair is one wall. Choosing the wall weight ratio $b/a$ gives $\tanh J=v$. Hold all neighbours fixed during an attempt. The two possible central signs differ in wall count by $j$, the absolute neighbour sum. For $j>0$ call the sign with fewer walls low and the other high. The required transition is to leave the old sign alone on rejection and, with probability $C(v)$ independent of the initial sign and the neighbours, draw low or high with probabilities $a^j/s_j$ and $b^j/s_j$. At a tie use equal probabilities. A successful redraw may repeat the old sign.

## 2. The six-bit gate

Split the six bits into a pair, a triple and a single. Accept precisely when the pair is unanimous and the triple is unanimous. The groups need not agree with one another. Then

$$
C=s_2s_3=\frac{(1+v^2)(1+3v^2)}8.
$$

For $j=1,2,3$ select the group of size $j$. Regard all-zero as low and all-one as high. Exchange its label with the target label. If the labels differ, flip the central sign and complement the chosen group. Otherwise keep everything. At $j=0$ use an independent fair bit as a flip instruction. Rejection is the identity.

Every move is its own inverse. A central change adds or removes $j$ walls, while the group loses or gains $j$ ones. Their sum is conserved. This is energy conservation if all walls and supply ones have the same energy cost. The acceptance test survives the exchange. Changing a site changes all incident wall indicators together, preserving every loop parity. The chosen group conditioned on acceptance has exactly the two required weights, independent of the previous sign. [All 3,840 cases](../../collection/Inside-Branches/supply.txt) include both values of the tie coin. Enumeration counts possible inputs. The probabilities are checked by integer coefficients in each supply weight class.

If every site has degree three, only $j=1,3$ occur. A triple and a single suffice with acceptance $s_3$. Three bits cannot suffice. The argument below then uses $s_3$ alone and the negative coefficient of $ab^2$ in $b(a^2-ab+b^2)$.

## 3. Lower bound even with arbitrary auxiliary randomness

Pad any adaptive rule with unused inputs to a hard cap $N$. Given the full word, every event has a conditional probability in $[0,1]$ independent of bias. Consequently its probability is a polynomial in $b$ of degree at most $N$. In its unique homogeneous representation $\sum_{h=0}^N c_h a^{N-h} b^h$ the coefficients satisfy $0\le c_h\le\binom Nh$. This applies separately to every starting sign and neighbourhood. It requires no microscopic conservation assumption.

For each imbalance the two flip probabilities are $C b^j/s_j$ and $C a^j/s_j$. Their sum is $C$. Agreement at infinitely many biases implies a polynomial identity after clearing denominators. In the variable $b$ with $a=1-b$, both $s_2=1-2ab$ and $s_3=1-3ab$ are quadratic, coprime to $b$ and each other. Thus $C$ is divisible by $s_2s_3$. The $j=1$ flip $bC$ requires degree at least five.

At cap five the only candidate is a positive constant times $s_2s_3$. But

$$
b(a^2+b^2)(a^2-ab+b^2)=a^4b-a^3b^2+2a^2b^3-ab^4+b^5
$$

has negative coefficients. At cap six every candidate has $C=s_2s_3(ua+wb)$. Two coefficients of $bC$ are $w-u$ and $u-w$ by [the explicit expansion](../../collection/Inside-Branches/Supply.lean). Hence $u=w$. Taking the endpoint $b=0$ gives $u\le1$. This proves optimality of the six-bit rate throughout the family.

**Change the budget.** With seven bits the residual quadratic is $ua^2+wab+zb^2$. Endpoints give $u,z\le1$ and the two internal coefficients of $bC$ at weights three and five require $w\le2u+z$ and $w\le u+2z$. Hence $w\le3$. The choice $(1,3,1)$ gives $C_7=s_2s_3(1+ab)$. The [second reversible gate](../../collection/Inside-Branches/supply.py) attains it by pairing accepted word labels of weights differing by $j$, with 7,680 exhaustive cases. [Higher.md](Higher.md) derives the general decision rule and a separate optimum in expected sample count. A specified known bias, correlated reservoirs or coherent access to a state are different resources.

## 4. One observation in each of two devices

On the [outward coherent star](Spin.md) the squared low-to-high frequency ratio is $R=1/(1+3v^2)$. The six-bit contact and the three-sign coefficients obey

$$
4CR=s_2,\qquad \alpha=\frac{v(1+2R)}3,\qquad \beta=\frac{2v(R-1)}3.
$$

A direct comparison can avoid absolute time calibration. Hold the neighbour sum fixed at $j=1$ or $3$. Prepare each central sign in turn. Measure $U_j=\Pr(-\to+)$ and $D_j=\Pr(+\to-)$ after the same exposure distribution, independent of the initial sign. Under a redraw with nonzero activation the normalized difference $F_j=(U_j-D_j)/(U_j+D_j)$ cancels that activation, even if it differs between settings. The same cancellation holds for a stationary two-state continuous-time Markov generator with the specified detailed-balance ratio.

$$
F_1=v,\qquad F_3=\frac{3v+v^3}{1+3v^2},\qquad
\boxed{\ R=\frac{3F_3/F_1-1}{8}=\frac1{1+3F_1^2}\ } .
$$

For $n=3,m=4$, $F_1=0.96$, $R=0.26561836$, $\beta=-0.47000425$ and the six-bit acceptance is $0.90430496$. The ratio is measured separately on the coherent device. Keep it out of the classical fit. Inward orientation predicts $v^2/(3+v^2)$, although on a line the two orientations have the same bulk dispersion. If the independent values disagree beyond calibrated uncertainty, at least one of the shared comparison, specified contact and orientation assumptions fails. An agreement would test that joint model. Running both formulas on the same supplied number is a consistency check only.

## 5. What if the reader does not know when a redraw happened?

For attempted updates on a known site, $Q_i=(1-C)I+CP_i$. Since $C>0$, $P_i=(Q_i-(1-C)I)/C$. Expanding products in both directions proves that the [span over every finite schedule](Rank.md) is unchanged. This algebra can amplify errors. It also fails to justify replacing a prescribed sequence by a single average over unrecorded sites.

The specific probabilities in [Signals.md](Signals.md) use **completed** redraws. To implement a prescribed sequence of $d$ successes, retry each site until it accepts. This costs $6d/C$ biased samples on average. With a hard cap of $h$ attempts per site, report timeouts separately. Their probability is at most $d(1-C)^h$. Success timing is independent of the pre-contact spins under the ideal gate, so conditioning on completion leaves the prescribed redraw law. Fresh detector trials, rejected trials, controller position, fair controls, record storage, reset and the physical rate of making a bit remain real costs. A [closed finite clock](../Inside-Collisions/Clock.md) can carry a prescribed program. These calculations do not derive the program or an inexhaustible source of independent trials.
