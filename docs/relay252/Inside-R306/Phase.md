[Reading edition](../README.md) · [R306 overview](../R306.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R306/Phase.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R306/index.html)

# Every occupation record agrees. Does the source know the time?

Daniel John Murray · R306 · 27 December 2026 UTC · [Guide](README.md) · [Check](../../../papers/relay-2026-12-28/Inside-R306/phase.py) · [Output](../../../papers/relay-2026-12-28/Inside-R306/phase.txt)

**Yes in one four-site preparation, only partly in the other.** Both carry the same fixed total charge and have the same complete probability table for the timing pointer and all binary occupations. They differ only in phases. The source has identical access in the two experiments.

## 1 · The four-site test

Use two equally likely times. At seven the four balancing sites contain two units, at eight one. Put the pointer in charge 0 and 1 respectively. The joint pure state can be prepared in a single charge-two sector. Read the time in its charge basis. The source gets sites 1 through 3, with the fourth remaining at the reader.

* **A.** For both times use equal positive amplitudes on every word of the required weight.
* **B.** Preserve the first branch. For the single unit in the second branch multiply the four location amplitudes by $1,\omega,\omega^2,1$ where $\omega=e^{2\pi i/3}$.

In either preparation the first three sites give these probabilities.

| Setting | No unit | One unit | Two units |
|---|---:|---:|---:|
| Seven | 0 | 1/2 | 1/2 |
| Eight | 1/4 | 3/4 | 0 |

Best success by charge counting is $(1/4+3/4+1/2)/2=3/4$. For A, even arbitrary quantum processing of the three sites stops there by [Charge](Charge.md). For B, on the shared one-unit outcome the two remaining amplitude vectors are proportional to $(1,1,1)$ and $(1,\omega,\omega^2)$. Their inner product is zero. A three-mode Fourier comparison distinguishes them with certainty. Other counts already name the time. This measurement preserves charge. It requires no phase comparison between different total charges.

This is a direct comparison of two allowed quantum states. The reader need not use a random clock to perform the source discrimination check. A balanced, independently blinded list of inputs with the same conditional states suffices for an experimental control. The device that generates, stores or blinds settings would need separate accounting in an autonomous implementation.

## 2 · A two-site diagnostic

On a fresh preparation select a pair uniformly. Test its antisymmetric state $(|10\rangle-|01\rangle)/\sqrt2$. This is the projector $(I-\mathrm{Swap})/2$ on the pair. Condition on the single-unit branch. A predicts zero for every pair. B gives $|z_i-z_j|^2/8$ for phase factors $z_i,z_j$. Five pairs give $3/8$, one gives zero, so **the mean is $5/16$**. A fully dephased equal occupation mixture gives $1/4$. All three have the same occupation probabilities. With just the single-unit branch dephased the three-site optimum is $7/8$. In the shared sector the weighted conditional matrices before multiplying by the equal priors are a symmetric rank-one projector times $1/2$ versus $I_3/4$. Guess seven on the symmetric direction and eight on the other two. Together with the unambiguous counts this gives $(1/2+2/4+1/4+1/2)/2$.

With ideal detectors and independent uniformly sampled pairs on independent B preparations in the single-unit branch, no hit in 13 such trials has probability $(11/16)^{13}\simeq0.00767$. This is the likelihood of one specified outcome under B. It gives no confidence statement in favor of A against unrestricted rivals. Do not discard failures or mispreparations. Record the pointer, the charge, which pair was selected and every outcome. For real hardware, characterize stray pair asymmetry, missing events and phase errors on separate controls. Freeze the branch assignment and analysis before collecting test data. The counting and phase tests use separate copies.

**Why the pair statistic is useful beyond this example.** In any exact weight sector on $n\ge2$ sites let $\bar r$ be the mean pair hit probability. For the symmetric state $|D\rangle$ of that weight,

$$
 1-\langle D|\rho|D\rangle\ \le\ (n-1)\bar r.
$$

Here is a direct derivation. On a single site take spin operators equal to the Pauli matrices divided by two, and put $\mathbf J$ equal to their sum over sites. Since $`\mathrm{Swap}_{ij}=2\mathbf S_i\cdot\mathbf S_j+I/2`$,

```math
 \sum_{i<j}\frac{I-\mathrm{Swap}_{ij}}2=
 \frac12\left[\frac n2\left(\frac n2+1\right)I-\mathbf J^2\right].
```

Its kernel is exactly the common symmetric subspace because the summands are positive projections and transpositions generate permutations. At fixed weight its dimension is one. The other spin values are at most $n/2-1$, so the spectral gap is at least $n/2$. For completeness, in a finite spin representation the commutators $[J_z,J_\pm]=\pm J_\pm$ and $J_-J_+=\mathbf J^2-J_z(J_z+1)$ imply that each eigenspace of the Casimir has a highest magnetic weight $s$ with eigenvalue $s(s+1)$. The companion identity for $J_+J_-$ at that weight implies $s\ge0$. The possible magnetic weights differ from $n/2$ by integers. This proves the gap claim. Divide the expected sum by $n/2$ to obtain the inequality.

The trace distance to the corresponding pure symmetric state is therefore at most $\sqrt{(n-1)\bar r}$ by purifying and taking a partial trace. For each setting, no fixed fragment measurement's probability can change by more than this. Weighted by the known setting probabilities, these bounds also bound the improvement in the source's best guess over the symmetric benchmark. The comparison presupposes trusted charge sectors and no extra correlated degrees of freedom available to the source. A zero test controls each conditional density. It need not establish relative coherence between pointer branches. For related local verification approaches see [Liu et al., Efficient verification of Dicke states](https://arxiv.org/abs/1904.01979).

## 3 · The same construction changes recovery in the fourteen-site model

Use $n=14,m=8$ in [Boundary](Boundary.md). Fix the first 13 sites as an accessible set. At every other time multiply the amplitude of each occupation word on those sites by

$$
 \zeta^{\sum_{i\ \mathrm{occupied}} i},\qquad \zeta=e^{2\pi i/13},
$$

with positions numbered 0 through 12. Leave the remaining site alone. These are diagonal controlled phases. The entire probability distribution of all occupations together with the pointer remains unchanged, for any input timing weights.

Every reported count $j$ can come from at most two adjacent times. On the shared interior sectors $1\le j\le12$ the inner product of the two normalized conditional fragment states is the mean phase above over $j$-subsets. Cyclically shifting all 13 positions permutes the subsets and multiplies this sum by $\zeta^j\ne1$. The sum vanishes. Equivalently, all 13 phase residues have equal multiplicity, checked directly in the replay. Thus the source identifies the time on every interior count.

The only shared extreme is $j=13$, from times one and two. There the source prepares the worst time-one density. Time one always sees this and scores at most $1/2$. Time two sees this count with probability $1/14$, and on the other count can be challenged by its own worst density. Its total is below $1/14+(13/14)0.512<0.547$. Every later time can be challenged separately. Hence this phase preparation allows **no improvement over time eight** even with timing reoptimized and arbitrary recovery in the ideal game.

For the positive-amplitude preparation the [joint bound](Joint.md) exceeds 92.45%. The phase variant cannot exceed 91.7405%. The strict gap survives 521-packet collection. In particular take the *same* timing weights as the joint lower witness. Time one and two have zero weight, so every time in use is perfectly distinguishable in the phase variant, with all occupation records still identical. This rules out inferring the reader's guarantee from the full classical occupation law alone.

The construction uses a deliberately prepared state and conditional phases. It gives a falsifiable test of that preparation and the stipulated quantum model. No such experiment has been conducted here and the predictions follow from conventional finite quantum mechanics.
