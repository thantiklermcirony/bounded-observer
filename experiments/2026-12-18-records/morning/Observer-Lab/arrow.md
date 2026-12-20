# How many readings reveal an arrow?

*An observer remembers neighbouring readings. A snippet and its reverse have been put in the same pile. What information survives?*

## The result in one experiment

The [last example in the project’s arrow check](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/from-inside-2026-12-17/checks/check_arrow.py) has three possible readings. From each, it moves one way around the ring with probability 0.8, the other way with probability 0.1 and stays with probability 0.1. Start it in its stationary distribution, which is uniform.

I constructed a second process with the same three symbols. Its next reading can depend on the last two. Every finite string of its readings is as likely as its reverse. **Every unoriented snippet of length three or shorter has exactly the same probability under the two processes.** This includes the result of every question about the three readings that ignores orientation.

| Observable | Project’s ring | Reversible rival |
|---|---:|---:|
| Centred question “at the first place?” at lag one, normalized | −0.3500 | −0.3500 |
| Same question at lag two | −0.2450 | −0.2450 |
| Arrow statistic $r_1^2-r_2$ | 0.3675 | 0.3675 |
| Four readings of the form A B C A with A, B, C distinct, either direction | 51.3000% | 46.9444% |
| Outer two readings agree, **given that the middle two agree** | **17.0%** | **41.5%** |
| Relative entropy rate of the oriented record versus its reverse, nats per step | $0.7\ln 8$ | 0 |

The last row describes models with their time order retained. The observer in this experiment never sees that row. The fourth and fifth rows are possible additions to the observer’s record. The fifth requires only two comparisons for equality and a tally. It keeps 10% of the four-reading windows for this example.

The project's [formal theorem](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/from-inside-2026-12-17/formal/FromInside/Arrow.lean) uses powers of one transition matrix. That is the first-order condition on the observed states. The reversible rival breaks precisely that condition. The example limits the reading of the theorem one might take away from the [paradox discussion](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/from-inside-2026-12-17/THE_CLOSED_MAP.md). It leaves the formal result intact.

## 1. A sharp memory bound

Use a finite alphabet, stationarity and ordinary reversal of the sequence of readings. A symbol is unchanged under reversal. Assume access to the probability of each finite window up to reversal, with no shared orientation between windows. Overlaps or a clock that links successive snippets can supply extra information. A memory bound $m$ here means that conditional probabilities of the next visible symbol depend on at most the last $m$ visible symbols. A finite hidden machine need not have such a bound.

**Claim.** Given a strictly positive, stationary, irreversible first-order chain and an integer $m\ge1$, single-window distributions of length **$m+2$** are sufficient to distinguish it from every reversible process of visible memory at most $m$. Length $m+1$ can never suffice. This is about exact distributions. Finite-sample performance depends on how frequently the relevant windows occur.

### Why shorter windows cannot decide it

Let $P(w)$ be the probability of a word, $w^R$ its reversal, and $q(w)=(P(w)+P(w^R))/2$. This is a convenient way to store the observed distribution. It splits the mass of a nonpalindromic pair equally and leaves a palindrome alone. Both left and right marginalisation are consistent by stationarity.

For a context $h$ of length $m$, start with distribution $q(h)$ and take the next symbol $a$ with probability

$$R(a\mid h)=q(ha)/q(h).$$

Marginalisation shows that $q(h)$ remains stationary and all length-$`m+1`$ probabilities are $q$. For longer words the path probability is the product of the $q$ values for all length-$`m+1`$ blocks divided by the product for the interior length-$`m`$ overlaps. Reversal preserves both products. Positivity permits reaching any context in $m$ steps, including the starting one. Thus the rival is stationary, reversible, mixing and uses at most $n^m$ contexts for $n$ symbols.

This is the canonical Markov extension applied to the reversal-symmetrized law. The construction itself works for any strictly positive stationary source. For background on canonical Markov approximations see [Fernández and Galves](https://webspace.science.uu.nl/~ferna107/papers/fergal.pdf). Increasing the allowed memory supplies another reversible rival for every fixed window length. A mixture that chooses one global direction for ever could also match all symmetrized windows, at the cost of losing ergodicity. The finite-memory construction avoids that cost at each fixed length.

### Why one more reading suffices

Take a palindromic middle word $h$ of length $m$. In a process with memory at most $m$, the symbols immediately to its left and right are conditionally independent given $h$. Write their two probability vectors as $u$ and $v$. Pool the two ends, so the observer measures $s=(u+v)/2$ and the fraction $C$ of endpoint matches. Then

$$
C=\sum_i u_i v_i,\qquad
\sum_i s_i^2-C=\tfrac14\sum_i(u_i-v_i)^2 .
$$

Reversibility forces $u=v$ because the middle word reads the same both ways. For the first-order chain choose $h=jj\ldots j$ with $j$ incident to a nonzero stationary current. Such a state exists by irreversibility, and the run has positive probability. With stationary weights $p$ and transition matrix $K$,

$$u_i=p_i K_{ij}/p_j,\qquad v_i=K_{ji}.$$

They differ at this $j$. The positive gap is readable in a window of length $m+2$. It cannot occur in any reversible process of memory at most $m$. No physical ruler is used. The sum of squares is an identity between coincidence probabilities. This proves the claim.

For the ring, at a repeated middle symbol, the two endpoint distributions are permutations of $(0.1,0.8,0.1)$ with the off-centre entries exchanged. Their dot product is $0.17$. Pooling first gives $(0.1,0.45,0.45)$ up to ordering, with coincidence probability $0.415$. The gap stays at $0.245$ for every run length. Each extra repetition makes the selected event ten times rarer.

For comparison the continuous-turn event in length $L+1$, with the rival fitted through length $L$, has probabilities $a^L+b^L$ and $(a^{L-1}+b^{L-1})^2/(a^{L-2}+b^{L-2})$ where $a=0.8,b=0.1$. Their difference is $(ab)^{L-2}(a-b)^2/(a^{L-2}+b^{L-2})$. At $L=3$ that gives $513/1000$ versus $169/360$. The pause test was chosen after examining the models.

## 2. A test with a defined null and a sigma threshold

**Design calculation only. No experimental sample has been collected.** Fix the three-symbol alphabet and four-reading window in advance. The null is any stationary reversible process on those symbols with visible memory at most two. Choose independent stationary trials and retain the first 300 with matching middle symbols. Count how often the outer two agree. Select on the middle pair alone. Do not slide a window along one run and treat the overlaps as independent trials.

Given any middle pair $jj$ of positive probability, the two endpoint laws coincide under the null. Therefore $C_j=\sum_i s_{i|j}^2\ge1/3$. The same bound holds after pooling the accepted middle symbols. With identically distributed independent trials the count has a binomial distribution with parameter at least $1/3$. The worst lower tail occurs at $1/3$.

* **Decision rule.** At most 60 matches in 300 qualifying windows gives a one-sided null probability at most $\sum_{i=0}^{60}{300\choose i}2^{300-i}/3^{300}=2.281475\times10^{-7}$, equivalent to $5.044$ standard deviations on a one-sided normal scale.
* **Power.** For the fixed project ring the probability of passing this threshold is $0.92550$. At a 10% retention rate the expected number of independent four-reading trials is 3,000. This is an expectation with a fixed accepted sample size.
* **What would be excluded.** A small count would challenge the specified class of reversible short-memory models. Longer memory, changed labels under reversal, selection, drift and dependence between trials are separate explanations. Conventional probability theory also predicts this result. It cannot by itself favour the whole observer programme over conventional science.
* **What would invalidate the calibration.** Picking the example or window after seeing the experimental counts, repeated looks at a running tally, variable symbol definitions, or testing many endpoints need a fresh design or multiplicity correction. A simulation from a known transition table tests the arithmetic only.

## 3. What the three-reading record already contains

Now impose the first-order assumption on the actual observed states. Use only frequencies up to reversal. For $i\ne j$, let $x=p_iK_{ij}$, $y=p_jK_{ji}$. The observer can count the combined traffic $c=x+y$ and the palindrome probability $P(iji)$. Since $xy=p_jP(iji)$,

$$d_{ij}=|x-y|=\sqrt{c^2-4p_jP(iji)}.$$

Thus the one-step relative entropy of the forward and reversed paths, in nats per step, is exactly

```math
\mathcal I=\sum_{i<j} d_{ij}\log\frac{c_{ij}+d_{ij}}{c_{ij}-d_{ij}}.
```

This gives the magnitude of time asymmetry while leaving its orientation unknown. It is a relative entropy of a record. Converting it to heat or physical dissipation requires additional assumptions on the physical reversal and unobserved degrees of freedom. See [Roldán and Parrondo](https://arxiv.org/abs/1201.5613). In noisy data, a negative estimated discriminant can arise from sampling variation. Simply clipping it to zero biases inference.

**The full ambiguity.** Keep the middle reading $j$ and randomly swap the two endpoints. The observed conditional table is $T_{ik}^{(j)}=q(ijk)/p_j$. Its row sums give $s$. First-order dynamics give

$$T^{(j)}=(uv^T+vu^T)/2,\qquad ss^T-T^{(j)}=dd^T,\qquad d=(u-v)/2.$$

This residual is positive semidefinite of rank at most one. Any nonzero $d$ is determined up to a single sign for that middle reading. For adjacent readings the signs must obey $p_jd_i^{(j)}=-p_i d_j^{(i)}$. Therefore the number of compatible positive first-order matrices, with labels fixed and valid first-order input, is exactly **$2^c$**, where $c$ counts connected components of the nonzero-current graph containing at least one edge. Each component can be reversed independently. Reversing a component swaps the incoming and outgoing probability vectors there, retains stationarity and keeps every symmetrized triple. Isolated zero-current states contribute no choice. This is a compatibility criterion for ideal data. Passing it cannot establish the absence of extra memory.

## 4. A deterministic way to choose the question

For the project's scalar correlation test, put $D=\mathrm{diag}(\sqrt{p})$, $M=DKD^{-1}$, $S=(M+M^T)/2$ and $A=(M-M^T)/2$. The unoriented lag-$`t`$ joint frequencies divided entrywise by $\sqrt{p_i p_j}$ give $B_t=(M^t+(M^t)^T)/2$. In particular $S=B_1$ and

$$S^2-B_2=-A^2=A^TA.$$

Choose an orthonormal eigenbasis $v$ of $S$ including $\sqrt p$. Each of the other vectors defines a centred unit-variance real question $f_i=v_i/\sqrt{p_i}$. Then $`r_1^2-r_2=\|Av\|^2`$ exactly, since $v$ is an eigenvector. Summing these gaps gives $`\|A\|_F^2`$. This finds a positive gap whenever there is a current. It does not promise a global maximum over all questions. The geometry used here is the covariance of the recorded answers.

The project's [mirror argument](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean) already uses diagonalisation. [questions.py](questions.py) implements this version using only symmetrized endpoint tables as inputs. It checks 160 balanced and 160 unbalanced generated examples. On the ring both orthogonal questions give 0.3675.

**Link to clocks.** Row-normalizing a complete table of positive comparison slopes produces a transition matrix. The forward and reverse products on any cycle are divided by the same row factors. Thus reciprocal calibration of all cycles is equivalent to detailed balance of this constructed walk by the [Kolmogorov cycle criterion](https://arxiv.org/abs/2003.05779). The clock and question tests can expose the same algebraic failure. The constructed walk supplies no independent measurement of a physical arrow.

## 5. Why discarding the middle can lose information forever

There are two strictly positive five-state chains with exactly the same unordered endpoint tables at **every** separation and different values of $\mathcal I$. Write $J$ for the all-ones matrix and set

$$
a=(1,-1,0,0,0)^T,\quad b=(0,0,1,-1,0)^T,\quad
c=(1,1,-1,-1,0)^T,\quad d=(1,1,1,1,-4)^T.
$$

With $u=a+b$, use

$$
K_\pm=\big[10J+3uu^T+4(ab^T-ba^T)\ \pm\ (cd^T-dc^T)\big]/50.
$$

The rows and columns sum to one and every entry is positive. Both have uniform stationary weights. The constant direction, the $a,b$ plane and the $c,d$ plane are orthogonal invariant spaces. The two operators are identical on the first two spaces and transposes on the last one. Every power therefore has the same symmetric part. Yet their relative entropy rates are about 0.223122 and 0.364614. The single palindrome $P(0,2,0)$, indexing from zero, already separates them at $133/12500$ versus $33/2500$.

Five labels are minimal for this particular loss of information in the first-order model. On at most four labels, $A$ kills $\sqrt p$ and acts on a space of dimension at most three. A skew matrix in those dimensions is determined by $-A^2$ up to sign. In dimension three, $`-A^2=\|w\|^2I-ww^T`$ for the cross-product representative $w$. The lower dimensions follow by padding with zero. Thus lags one and two already fix the transition up to reversal and fix $\mathcal I$.

## 6. Reproduction

[arrow.py](arrow.py) uses rational probabilities. It checks the rival distributions through two readings beyond the matching window for $L=2,\ldots,6$, and checks the five-state example through lag 12. The proofs above handle arbitrary lengths. It checks the edge formula on all 3,375 positive three-state transition tables whose entries are multiples of $1/7$. Of these, 219 balance and 3,156 do not. A fixed subsample also tests full reconstruction and palindrome gaps for memories 1–3. A six-state example yields four orientations. The binomial tails use rational arithmetic before normal conversion. None of these enumerations count as experimental observations.

*Proposed mathematical results and an experimental design. No formal verification, empirical significance or claim of priority.*
