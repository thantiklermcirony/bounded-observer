[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Comparison/Intervention.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The concealed swap experiment

[Guide](README.md) · [Probability of every history](Potential.md) · [Lean identities](../../collection/Inside-Comparison/Active.lean) · [Exact computations](../../collection/Inside-Comparison/potential.py) · [Transcript](../../collection/Inside-Comparison/potential.txt) · [Apparatus controls](Control.md)

**Question.** Could a reader that reacts only to its previous answers look exactly like a reader learning a persistent external fact? Yes, for arbitrarily long passive records. A concealed change to the source gives the two accounts different predictions.

## 1. The two mechanisms

Start with a fresh fair orientation $B=\pm1$ for each block. In the physical model it decides which source feeds which arm. Given $B$, each fresh ready label agrees with $B$ with probability $p=m^2/(n^2+m^2)>1/2$. Keep the sources and reset the instrument or use fresh blanks. The [preservation theorem](../../collection/Inside-Comparison/Factor.lean) provides the ideal source behaviour. The independence, blank supply and detection conditions must be implemented.

An alternative device sees only its own sign history. With current score $S$ equal to the sum of its past signs, it generates plus with probability $(1+\delta\tanh(\ell S))/2$, where $\ell=\log(m/n)$ and $\delta=2p-1$. The [history theorem](../../collection/Inside-Comparison/Flow.lean#L49) shows that it has precisely the same law on **all** passive sign sequences. This alternative can remember the entire history, unlike the [earlier last-sign control](../Collective/Negentropy.md).

Choose a fixed cut $j$ in a block of $k$ readings. After $j$ ready labels a separate controller tosses a fair, concealed coin. For one outcome reverse the source connections for the remaining $k-j$ readings. For the other perform a sham operation with no net reversal. Keep the output label convention fixed. The recorder and scorer receive no command information. Before seeing the command, the scorer must guess whether a reversal occurred.

A generator with no causal access to that coin scores **50%** on average, regardless of how intelligently it uses its past. In contrast, a reader whose next signs follow the actual orientation carries information across the cut. This is a test of the effect of the intervention on the readout. A feedback device told the command can match the effect by flipping its inferred orientation. A classical noisy sensor of the wiring can also pass.

## 2. Optimal command decision

Let $a,b$ be the laws of the first segment at the two orientations, and $c,d$ the corresponding laws of the second segment with freshly prepared detectors. For independent segments conditional on the orientation and command, the sham and reversal laws are

$$
Q_0=(a\otimes c+b\otimes d)/2,\qquad Q_1=(a\otimes d+b\otimes c)/2.
$$

Their difference factors as $(a-b)\otimes(c-d)/2$. The optimal rule predicts a reversal if the two segment likelihood decisions disagree. For equal command priors this chooses the larger of the two probabilities for each pair of records. Call $D_r$ the total variation distance between the orientation laws of $r$ readings. Summing the absolute difference gives

$$
\boxed{V(Q_0,Q_1)=D_j D_{k-j},\qquad P_{\rm win}=(1+D_jD_{k-j})/2.}
$$

[Active.advantage](../../collection/Inside-Comparison/Active.lean) checks the factorization of variation over arbitrary finite alphabets. [Together.compare](../../collection/Inside-Comparison/Convergence.lean#L92) includes the history-level equality
$Q_0(u,v)-Q_1(u,v)=2P(u)P(v)z(u)z(v)$,
where the two forecasts restart at zero on their respective segments. Discarding their order and counting the whole batch instead can lose this information.

The task here is to guess **which command occurred**. A different task is to guess in one block which *mechanism* generated the signs, given the command afterwards. For an equal prior over the physical model and the specific passive generator above, the sham arm is identical under both. The joint variation is half that between the two commands, so the best mechanism decision wins with probability $1/2+D_jD_{k-j}/4$.

## 3. Where to cut

**Recorded labels.** For $X_r\sim{\rm Bin}(r,p)$ the optimal orientation decision uses a majority vote, breaking ties fairly. Its advantage is $`D_r=P(2X_r>r)-P(2X_r<r)`$. Removing a uniformly random vote from an even sample preserves the majority with a fair resolution of ties. Therefore $D_{2a}=D_{2a-1}$, and conditioning on whether the even sample ties gives

$$
D_{2a+1}-D_{2a-1}=(2p-1)\binom{2a}{a}[p(1-p)]^a,\qquad a\ge1.
$$

These positive increments decrease since their successive ratio is $(4-2/(a+1))p(1-p)<1$. The odd subsequence has decreasing successive ratios and is log concave. For even $k$, moving one reading from an even segment to the other even segment strictly improves the product. For two odd segments, moving two readings from the longer to the shorter improves it whenever their lengths differ by at least four. Thus choose the nearest balanced **odd** lengths. For odd $k$ the even length is equivalent to one less, so the same argument applies to $k-1$ effective votes. These optima compare fixed cuts.

**Coherent access.** Before irreversible recording, let the two orientation states be the ideal ready products with one-site overlap $v=2mn/(m^2+n^2)$. Replace variation by trace distance. The factorization still holds because the singular values of a tensor product are pairwise products. Optimal orientation tests on the two segments, followed by comparing their decisions, attain it. Now $D_r=\sqrt{1-v^{2r}}$. The product squared is $1+v^{2k}-v^{2j}-v^{2(k-j)}$, maximized as close as possible to equal lengths. The [adaptive measurements](Potential.md) can implement the two decisions on fresh qubits, restarting the prior at the cut. Coherent access makes a different cut optimal.

## 4. A fixed design before any trials

Take sources with three and four components, so $p=16/25$ and $v=24/25$. Twelve is the first even count split in the passive experiment. Use a distinct cohort for the active test.

| Before and after | Label win probability | Coherent win probability |
|---|---:|---:|
| 1 and 11 | 59.35% | 60.78% |
| 3 and 9 | 62.72% | 66.81% |
| **5 and 7** | **64.12%** | 69.10% |
| **6 and 6** | 62.41% | **69.36%** |

The exact best label probability is $7643290444985837/11920928955078125$. The finite integer check [Active.twelve](../../collection/Inside-Comparison/Active.lean) compares all eleven possible cuts via the signed majority numerators. The [script](../../collection/Inside-Comparison/potential.py) independently sums the two count laws. The coherent maximum is $1-(24/25)^{12}/2$. The equal-prior, one-block mechanism test at 5 and 7 wins with probability 57.06%.

**Proposed primary test.** Run 106 independent blocks with independent fair commands, a 5 and 7 split and fixed label readings. Predict reversal if the majorities disagree. This calls for 1,272 ready labels in the ideal experiment. Lock the predictions before unblinding the commands. If at least 62 predictions are correct, the exact upper tail under command blindness is 0.049121. At the ideal win probability the chance of reaching this threshold is 0.903729. Both are binomial sums with no normal approximation. These numbers address detection of command dependence. Testing the specific predicted probability and competing physical models requires separate goodness-of-fit checks.

**Controls and stopping rule.** Randomize the initial orientation independently. Match the timing, switches and signals of the sham and swap. Isolate the coin, score blind and preserve attempts, blank flags, drift and timestamps. Before data collection fix a common attempt cap and assign independent random guesses to any incomplete blocks, retaining all 106 commands. With independent completion probability $c$ and unbiased failures the win advantage becomes $cD_5D_7$, reducing power. Command-dependent losses or leaked routing can create a spurious win. Report completion by arm, use equal-source controls, and test for predictability from timing and blank flags alone. Do not keep collecting until the threshold is reached.

This is a prospective calculation with no new experimental observations. Even exact agreement would establish compatibility with this conditional device model. It would leave open the origin of the interaction, physical time, and whether matter in nature has to realize such a comparison.
