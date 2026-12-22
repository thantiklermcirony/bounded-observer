[All studies](../../ORDER.md) · [Original source](../../collection/Internal-Paths/Channel.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The difference between two uses and two fresh starts

[Research guide](README.md) · [Formal algebra](../../collection/Internal-Paths/Blind.lean) · [Calculation](../../collection/Internal-Paths/channel.py) · [Values](../../collection/Internal-Paths/channel.txt) · [The determinant test](Loops.md)

Suppose the observer has access to the device alone. It cannot put the device in a coherent superposition with an idle arm. The phase of a unitary matrix $A$ is therefore hidden. **Can it still distinguish the two proposed colour assignments?**

For a nonscalar loop, yes in the following model. The observer can send two inputs through the *same* unknown unitary channel, prepare entangled reference pairs and measure the outputs jointly. Both alternatives act on a common carrier of dimension $N$ with possible identical spectator copies, in an unknown basis. The spectrum comes from either two or three unit phases with equal multiplicity per entry. This is a promise about the possible devices. No laboratory claim of access to a free coloured particle is being made.

## 1. A pair of worlds that look identical on one use

Make the visible carrier six dimensional. In the first model take $\mathrm{diag}(-1,-1,1)\otimes I_2$. In the second take $\mathrm{diag}(u,\bar u)\otimes I_3$, where $u=(1+i\sqrt 8)/3$. Both are compatible with the chosen determinant rules, even with an identity weak block. At the start of each trial a hidden uniform random permutation relabels the six coordinates. The reader does not see that permutation.

For any diagonal unitary with phases $z_i$ and normalized trace $a$, the shuffled channel fixes diagonal entries and multiplies each off-diagonal entry by

$$
\frac{\sum_{i\ne j}z_i\bar z_j}{N(N-1)}
=\frac{N|a|^2-1}{N-1}.
$$

The two traces are $-1/3$ and $1/3$, giving the **same channel** with multiplier $-1/15$. This is equality of maps on all matrix units. Ancillas and adaptive processing cannot help if the shuffle is independently renewed after each use. Equal-prior error stays at $1/2$ for any number of such uses.

Hold the shuffle fixed for two consecutive calls. Send one half of a normalized maximally entangled pair through both calls. Test whether the pair returns to its initial state. The overlap is $\tau(A^2)$ because $`\langle\Omega|(X\otimes I)|\Omega\rangle=\mathrm{tr}\,X/N`$. In the first model return is certain. In the second, $\mathrm{Re}(u^2)=-7/9$, so return probability is $49/81$.

On any failure choose the second model. If all pairs return choose the first. At equal priors the error after $k$ independent pairs is $\tfrac12(49/81)^k$. It falls from **6.696% after four pairs** to **4.051% after five**. This is a threshold for that decision experiment. No claim of universal sample optimality follows. The [Lean arithmetic](../../collection/Internal-Paths/Blind.lean) and [numerical replay](../../collection/Internal-Paths/channel.txt) check the constants.

An observer can encounter two identical one-use laws and learn the difference only by testing which relationship persists across observations. The physical correlation here is the shared shuffle. A reset between the calls erases precisely the information being sought.

## 2. A test for the whole pair of families

Write $a=\tau(A)$ and $b=\tau(A^2)$. Removing the determinant channel from [the loop identities](Loops.md) gives the signed witness

$$
T=1-|2a^2-b|^2-\big(|3a^2-b|^2-4|a|^2\big).
$$

It is invariant under $a\mapsto za,\ b\mapsto z^2b$ for every unit phase $z$. Changing basis, taking complex conjugates or repeating identical copies has no effect either. The proof uses eigenvalues with multiplicities. Equal values in the phase list are allowed.

**Three entries.** For $x,y,z$ of unit modulus, $3a^2-b=2xyz\bar a$, so the parenthesis vanishes. Put $f=2a^2-b$. For $x_i=x,y,z$,

$$
3(1-|f|^2)=\sum_i |2a-x_i-f\bar x_i|^2 .
$$

Expand the squares and use the means of the first and second powers. Thus $T\ge0$. At equality all entries solve $X^2-2aX+f=0$. Distinct roots would have mean $a$, which is impossible for three entries taking both values with unequal multiplicity. Hence $T=0$ exactly at a scalar. [Lean](../../collection/Internal-Paths/Blind.lean#L84).

**Two entries.** Now $2a^2-b=xy$ and $a^2=xy|a|^2$. It follows that $T=-(1-|a|^2)^2\le0$, again with equality exactly at a scalar. [Lean](../../collection/Internal-Paths/Blind.lean#L110).

No test using this isolated unitary channel can distinguish scalar phases on the common carrier, since all act as the identity. The [stronger determinant comparison](Loops.md) narrows that exception to scalar fifth roots by using an additional reference. Thus the two tests say precisely what was gained by paying for that reference.

## 3. One measurement with two parallel uses

Expand the score as

$$
T=1+4|a|^2-13|a|^4-2|b|^2+10\mathrm{Re}(a^2\bar b).
$$

[Lean verifies the expansion](../../collection/Internal-Paths/Blind.lean#L156). To see why even the last term is accessible, prepare two maximally entangled pairs and apply the device once to the first half of each. This gives $|\psi\rangle=|A\rangle|A\rangle$ with $|A\rangle=\sum_{ij}A_{ij}|i,j\rangle/\sqrt N$. Put $P=|\Omega\rangle\langle\Omega|$, $|F\rangle=|\Omega\rangle|\Omega\rangle$, and let $|J\rangle$ be the result of swapping the two untouched halves of $|F\rangle$.

Contracting indices gives $\langle F|\psi\rangle=a^2$, $\langle J|\psi\rangle=b/N$ and $\langle F|J\rangle=1/N$. In particular the two interfering alternatives have the same number of applications. The [phase obstruction](Gauge.md) cancels. The following Hermitian observable has expectation $T$.

$$
M=I+2(P\otimes I+I\otimes P)-13|F\rangle\langle F|-2N^2|J\rangle\langle J|
+5N(|F\rangle\langle J|+|J\rangle\langle F|).
$$

The carrier dimension $N$ is supplied by the laboratory register. It is the same under both hypotheses. A joint measurement and calibration are required. No bypass or chosen phase for $A$ is used. This operator proof is on paper and checked numerically. Lean covers its target polynomial and sign, not construction of the laboratory operations.

A binary readout is possible. The plane spanned by $F$ and $J$ has orthonormal basis $F,H$ where $H=(NJ-F)/\sqrt{N^2-1}$. Each one-pair projector fixes $F$ and kills $H$. Thus the restriction has diagonal entries $0,3-2N^2$ and off-diagonal entry $3\sqrt{N^2-1}$. On the orthogonal complement the remaining eigenvalues are 1 and 3 for $N\ge2$. Let $\lambda_-,\lambda_+$ be the extreme eigenvalues. Use the positive effect $(M-\lambda_- I)/(\lambda_+-\lambda_-)$ and its complement.

For the pair in section 1 the expected scores are $32/81$ and $-64/81$. At $N=6$ the corresponding positive outcome probabilities are about 0.94971 and 0.93443. The [binomial calculation](../../collection/Internal-Paths/channel.py) gives **2,520 independent pairs** to reach 5% error with this particular binary readout. That compares poorly with the five-pair decision tailored to those two devices. The general measurement works across unknown spectra. The simpler two-pass example only separates the selected pair. Distinguishability by itself says little about the most economical observation.

The signed mean survives an arbitrary mixture inside either promised family whenever the two calls of each trial share the same unitary. Any nonzero weight on nonscalar loops gives a strict sign. Arbitrarily small signals near scalars preclude a uniform finite trial guarantee. More general noisy channels, unequal representation multiplicities, unavailable ancillas and a changing device within a trial are outside this result.

## 4. What if the observer does not know how long the device stays fixed?

In the explicit shuffled example let the second call keep the first shuffle with probability $\rho$ and redraw independently otherwise. Use the same delay and the same stochastic rule in two randomly interleaved experiments. A redraw may accidentally repeat a shuffle. The quantity $\rho$ is the probability of **retaining the setting**, not the probability that two matrices happen to be equal.

* Measure the return probability $R$ after the two successive calls on one half of an entangled pair.
* On other trials apply the calls to separate entangled pairs, keeping the first output until the second is available. Measure the swap of the two entire output pairs. Its mean is $S=|\langle A_1|A_2\rangle|^2$ for fixed calls and is averaged over trials. This follows by swapping the two kets in their product and taking its overlap with the original.

With independent redraws both means have the same baseline $c=23/135$. For $R$, applying the averaged channel twice squares its off-diagonal multiplier $-1/15$, giving $c=(1+5/225)/6$. For $S$, the mean is the purity of the averaged normalized pair state. That state has diagonal entries $1/6$ and off-diagonal entries $-1/90$ on the six matching basis vectors. Squaring and tracing gives the same number. For retained settings $S=1$ and $R$ has the value in section 1.

Consequently $S=c+\rho(1-c)$ in **both** models, so a control can estimate the persistence itself. For every $\rho>0$ the unknown persistence cancels in the slope

```math
\boxed{\frac{R-c}{S-c}=
\begin{cases}
1 & \text{three-colour example},\\
11/21 & \text{two-colour example}.
\end{cases}}
```

The exact rational check enumerates all 720 relative permutations, fixing the first by symmetry, then tests retention probabilities $0,1/100,1/4,1$. At $\rho=1/4$ the swap mean is $17/45$ in both cases. The return is $17/45$ in one and $113/405$ in the other. At zero persistence both means equal the baseline and the ratio is undefined. Near zero the ratio is poorly conditioned. A sample with uncertain denominator cannot be treated as a successful distinction.

For a decision without division use $21(R-c)-16(S-c)$, whose mean is $+5\rho(1-c)$ or $-5\rho(1-c)$. Independent sampling errors of magnitude at most $\eta$ on the two means perturb it by at most $37\eta$. Only trust a sign outside that band on the event that the bounds hold. This analysis assumes identical retention statistics in both experiments. A changed delay, control-dependent disturbance or different noise law can invalidate the cancellation. The general importance of temporal correlations has prior context in [Pollock et al., operational Markov condition](https://arxiv.org/abs/1801.09811). The specific slopes here follow from the two constructed channels.
