# Fourteen records from a finite supply

**Daniel John Murray · Bounded Observer programme · R81 · 24 December 2026 · Local mathematical study**

[Guide](../README.md) · [Earlier writer](../../R80/Tape/README.md) · [Earlier clock](../../R80/Capture/README.md) · [Replay](check.py) · [Numbers](results.txt) · [Lean](Fuel.lean) · [Axiom report](Lean-log.txt)

Give the device one charged battery cell per word and an archive in which **every cell starts completely random**. The device must store each incoming word faithfully, clear its source register and discharge the battery cell for that write. Where can the old, random contents of the archive go?

In this model the answer is the set of states available to a finite body as it takes up energy. The best success probability for a complete sequence depends on how much of that set is still unused. Keeping track of it can change an experiment drastically.

Take 128 identical two-level bath cells initially uniform over states with exactly one excitation. A word has 16 possible values, the size of the two sign pairs in R80. Here is the maximum probability that **every write through the indicated word** is valid.

| Through word | Preserve the bath's actual state | Re-equilibrate within its new energy after each success |
|---:|---:|---:|
| 6 | 100% | 100% |
| 7 | 100% | 94.53% |
| 10 | 100% | 39.28% |
| 14 | **100%** | **3.26%** |
| 15 | 63.25% | 1.44% |
| 16 | 26.04% | 0.59% |

Along a successful sequence both baths gain exactly one excitation per write. Their energy readings agree. A history of how much room is occupied inside an energy level matters even when a thermometer could miss it. The second column is achieved by a finite, reversible, autonomous construction. The last column requires a separate mixing operation. All numbers are model predictions.

## 1. What is being stored

The input to each stage is an unknown symbol $x$ in a degenerate $m$-state source register. Valid operations should implement one of the following isometries on the specified basis. Here the second slot is the output archive cell.

$$
  |x\rangle\longmapsto |x,x\rangle
  \quad\text{or}\quad
  |x\rangle\longmapsto |0,x\rangle.
$$

The first retains a readable source. The second returns that register blank. On superpositions extend linearly. In the first case this can entangle the two registers. It does not clone arbitrary quantum states. An input entangled with other records is allowed. The incoming words need no particular distribution.

There are $n$ source cells, $n$ maximally mixed independent archive cells, $n$ initially excited battery bits and a bath of $N$ bits at exactly $j$ excitations, initially maximally mixed within that sector. All bit gaps are one. Sources, archive, bath and battery initially factor, apart from arbitrary correlations among sources and their isolated partners. Require $j+n\le N$. Give each stage its new source, archive cell and battery bit plus the whole bath. It cannot touch future supplies, earlier outputs or other memory. Each gate conserves total bare energy. Count a write as valid only if the relevant source and archive are correct **and** its battery bit has reached the ground state. The discharge requirement is part of the task. It makes the energy cost and failure flag identifiable. Allowing arbitrary hidden battery outputs changes the task.

These are transfer costs once the symbols exist. For the [integrated experiment](../../R80/Capture/README.md) one can prepare $n$ independent copies of its data registers at launch, with six modes at $000111$, four clean notebook bits, a clean six-state question register and a clean tag bit per copy. Their meter circuits can precede the transfer gates on a longer autonomous path. The four signs are the $m=16$ source, and the remaining data are untouched partners. Storing the entire question and tag as well requires $m=192$. All of those initial resources are additional to the archive calculation.

## 2. Exact law and simultaneous construction

Write $g_k=\binom{N}{j+k}$ for the bath multiplicity. For any $k$ between 0 and $n$ the sharp probability for the first $k$ valid writes together is

$$
 \boxed{p_k=\min\left(1,\frac{g_k}{m^k g_0}\right).}
$$

**Upper bound.** Fix a basis word of length $k$. The occupied input subspace has dimension $m^k g_0$, with a uniform density there. All first $k$ successful outputs have one prescribed source string, one prescribed archive string, every used battery discharged, and bath energy $j+k$. Their subspace has dimension $g_k$. A unitary cannot put more than a fraction $g_k/(m^k g_0)$ of the initial weight there. This holds even if the first $k$ letters can be processed together. In a clock construction the claim refers to a fixed clock output, or the conditional data circuit at its designated stage. An arbitrary clock able to retain extra garbage would be an extra resource.

**One device attains all prefixes at once.** At stage zero the live bath states have indices $`0\le r<D_0=g_0`$. Suppose every successful branch so far has a uniform live bath over the first $D_{k-1}$ states at its energy, independent of the source. At stage $k$ let $z=0,\ldots,m-1$ denote the old contents of its archive cell. Set
$$
 D_k=\min(mD_{k-1},g_k),\qquad t=mr+z .
$$
Use the same gate for both comparison arms. Extend the indexing over the full input shell. For $0\le t<\min(mg_{k-1},g_k)$ interchange the following basis states, written in battery, bath, archive order.
$$
 |1,r,z\rangle\ \longleftrightarrow\ |0,t,0\rangle .
$$
The two bath indices are in consecutive energy sectors. This is a disjoint family of equal-energy swaps. Leave every other state unchanged. With the live input battery charged, precisely the swaps for $`t<D_k`$ are reached and put a blank at the next archive site. Now add the source letter to the archive modulo $m$. If a reset is required, subtract the resulting archive letter from the source. On any archive value $z'$ just before addition, the reset map is
$$
 (x,z')\mapsto(-z',z'+x),\qquad
 (a,b)\mapsto(b+a,-a)
$$
for forward and inverse respectively. Thus success has the desired output on every letter and leaves a uniform live bath of size $D_k$. Earlier failures remain failures because their charged flags are frozen. No test of those flags is needed for the next gate.

The actual joint success is $D_k/(m^kg_0)$. For an arbitrary sequence of sector sizes the recurrence gives the running minimum of $g_i/(m^ig_0)$ over $0\le i\le k$. Here
$$
 \frac{g_i}{m g_{i-1}}=\frac{N-j-i+1}{m(j+i)}
$$
decreases with $i$. A positive sequence with decreasing adjacent ratios takes its minimum on an interval at one of its ends. This proves the boxed formula. It matters that surplus capacity is not discarded when the ratio first falls below one.

**Quantum error.** Including the discharged flags in the ideal output, the least possible half diamond distance to the indicated isometry on the first $k$ letters is exactly $1-p_k$. A basis input and the yes/no projection onto its desired output give the lower bound. For the constructed channel the live set depends only on the mixed environmental index, independently of all input amplitudes. Its successful branches act as the ideal isometry with the same hidden data for every input. Tracing the bath therefore gives $p_k$ times the ideal channel plus $1-p_k$ times a channel with a failed flag. This saturates the bound even with arbitrary isolated partners. If the flags are ignored this particular lower bound need not apply.

## 3. The control and the cost of starting over

In the comparison arm, replace the bath after each write by the maximally mixed state at its current excitation count. Within a successful branch this erases the restriction to $D_k$ accessible states. The best next success is now a fresh one-letter problem. Thus
$$
 p_k^{\rm mixed}=\prod_{i=1}^{k}\min\left(1,\frac{g_i}{m g_{i-1}}\right).
$$
Independent uniform permutations within each shell, with the keys inaccessible, realize this mixing on the diagonal states in the construction. For an arbitrary bath input first apply independent random signs to its basis states to erase the off-diagonals on average, then the permutations. Those keys are additional resources. No closed-system equilibration is assumed. For testing, count **all** launches, check collisions or missed discharges, and compare full prefixes, with bath energies and transfer gates independently calibrated. Keep the same swaps in both arms. A failure to reach a maximum can also mean imperfect control.

### Partial mixing with a hidden schedule

After each step, with independent probability $\alpha$, re-equilibrate the bath within its shell. The schedule is invisible to the writer. One finite implementation for rational $\alpha$ uses an independent finite coin and random permutations at each stage, initially supplied as mixed registers. Include the sign keys just described if the replacement must work on all states. Neither these registers nor earlier flags can be used later as workspace. This comparison spends additional space for the control keys.

Let $B(i,k)=\min(1,g_k/(m^{k-i}g_i))$. For a known schedule, condition on success up to each mixing time. That event fixes the energy. A fresh uniform shell then begins a block, and its optimal success is $B(i,k)$. Remarkably the same swaps above attain this bound for **every block starting location**. No knowledge of the schedule is needed. Because earlier flags are frozen, failure cannot become success. Conditioning on the last mixing event gives the sharp recurrence
$$
 P_0=1,\qquad P_k=(1-\alpha)^{k-1}B(0,k)
 +\sum_{i=1}^{k-1}\alpha(1-\alpha)^{k-1-i}P_i B(i,k).
$$

Adding a cut to a block can only decrease success because $\min(1,u)\min(1,v)\le\min(1,uv)$ for nonnegative factors. Couple the cuts for two probabilities by the same independent uniform random numbers. Whenever the no-cut and all-cut answers differ, the success probability is **strictly decreasing** in $\alpha$. Indeed for $\alpha_2>\alpha_1$, with probability $(\alpha_2-\alpha_1)^{k-1}$ every random number is between the two thresholds, giving those two extreme schedules.

For the 14th write, probabilities $\alpha=0,0.05,0.10,0.50,1$ give cumulative success **100%, 56.87%, 32.48%, 3.59%, 3.26%** respectively. Thus a single population frequency identifies the mixing probability in this calibrated family. Finite data give uncertainty. A changed battery or a different loss process can also change the frequency. Test a second prefix held out of the estimation to challenge the model.


At $k$ perfect writes the live bath entropy in bits has increased by $k\log_2 m$. The unused room in its final energy sector is $\log_2[g_k/(m^k g_0)]$ bits. For a completely full shell there is no such surplus. A necessary inequality for $p_k\ge1-\epsilon$ with $k\ge1$ is
$$
 k\ln m+\ln(1-\epsilon)
 \le\sum_{i=1}^k \ln\frac{N-j-i+1}{j+i}
 \le k\ln\frac{N-j}{j+1}.
$$
The first inequality is also sufficient in the preserved arm. This calculation uses a sharp initial energy and a finite battery. It is distinct from the independent Gibbs-bath heat identity of [Reeb and Wolf](https://arxiv.org/abs/1306.4352).

If every used battery must instead be restored to the charged state while keeping the specified correct registers, the final bath energy is back to $j$. The dimension bound gives $m^{-k}$ for joint success. It is attained by applying just the modular writes to the initially mixed cells. Running all gates backwards does recover the battery and the initial bath by unmaking the archived answers. Neither the initial battery excitation, the low-excitation bath, its special shell preparation nor the externally specified coupling pattern has been derived here.

## 4. General stationary supplies and catalysts

Consider any stationary initial supply, including correlations between archive and hidden bath and any allowed battery. It is independent of the sources. For an unrestricted block operation let $\lambda_{e,i}$ be the unnormalized eigenvalues in total bare energy $e$, sorted from largest down. For a fixed correct source string, archive and flags, let $b_e$ be the dimension of the remaining allowable hidden space there. Then the maximum common success probability is
$$
  p=\sum_e\sum_{i=1}^{b_e}\lambda_{e,i}
$$
with zero padding. The sharp error $1-p$ holds for the ideal isometries with the stipulated flag outputs, as long as the flag and archive targets do not restrict the hidden space differently for different input letters.

To prove this, an occupied eigenvector contributes its weight times a projection probability $x_i\in[0,1]$. Unitarity gives $\sum_i x_i\le b_e$ in each sector. Moving weight toward the largest eigenvalues proves the bound. For attainment use a supply-only unitary within each energy sector to send the leading eigenvectors to blank archive, correct flags and distinct allowed hidden states. Then perform the modular writes. No claim of a common optimal online apparatus is made for arbitrary spectra. With a stationary Gibbs supply, a degenerate archive and **no battery or flag**, each sector is uniform, so exact-word success is only $m^{-k}$ at any temperature. Conversely two degenerate $m$-state cells uniformly distributed over $(a,a)$ each look completely mixed. Subtracting one from the other yields a blank with certainty.

An exactly returned stationary catalyst cannot improve the bound if it begins independent and must end independent of **everything else** for each basis input. Let $R,R'$ denote the initial and final states excluding the catalyst, with Hamiltonian $H$, and let $C$ be its returned state with Hamiltonian $K$. For each integer $d\ge1$ and real $t$, total conservation gives

```math
 \mathrm{Tr}(R^d e^{tH})\,\mathrm{Tr}(C^d e^{tK})
 =\mathrm{Tr}((R')^d e^{tH})\,\mathrm{Tr}(C^d e^{tK}).
```

The catalyst factor is strictly positive. Independence gives the factorization. Stationarity and independence of the exponential functions of different energies give equality of power sums in every sector. Finite power sums determine the eigenvalues there, so the original upper bound still applies. A restored marginal with uncounted final correlations is outside this argument.

## 5. An internal clock and a replay

Each full step above is a finite conserving unitary $U_j$ including the transpositions and arithmetic. Put it on bond $j$ of a clock of $n+1$ degenerate sites, initially at site zero. With $E$ the sum of the bare energies and a fixed rate $\gamma>0$, take
$$
 H=I\otimes E+\gamma\sum_{j=0}^{n-1}\sqrt{(j+1)(n-j)}
  \bigl(|j+1\rangle\langle j|\otimes U_j+\mathrm{h.c.}\bigr).
$$
No pulse is required between letters. The controlled change of basis by the successive circuit prefixes reduces this to the weighted path of the [earlier machine](../../R80/Capture/README.md), a [fixed-coupling transfer](https://arxiv.org/abs/quant-ph/0309131). At site $k$ the conditional operation is precisely the first $k$ gates. Its position probability is
$$
 \binom nk\sin^{2k}(\gamma t)\cos^{2(n-k)}(\gamma t).
$$
At $\gamma t=\pi/2$ every run reaches the end. At $\pi$ the initial state returns up to a common phase within the fixed energy shell. The device is fully reversible. Simultaneous attainment means the same gate sequence realizes the prefix optima. Observing an intermediate site can disturb propagation. Measure prefixes on separate launches or use the frozen flags at transfer. The clock starts localized, the couplings are engineered, and reading at the peak requires a timing convention. Fixing the largest bond $J$ requires $\gamma=J/\max_j\sqrt{(j+1)(n-j)}$, so the peak time grows linearly at large $n$.

[Python](check.py) checks 189,100 exact binomial cases, 44 partial-mixing examples against direct propagation of bath populations and both six-bit-bath permutations on a fixed charge shell for three binary writes. Their exact success sequence is $1,5/6,5/16$. Direct propagation of 32,256 amplitudes tests the reset device on success and failure inputs at seven times. [Lean](Fuel.lean) checks the unitary matrix upper bound in an energy sector, weight maximization, multiplicative cancellation, reversible modular arithmetic and the log-concave recurrence. Its recurrence assumes a positive infinite sequence. For a finite binomial segment extend it beyond the final positive value with a constant positive ratio no larger than its last ratio. The physical resource assignments, channel distance, catalytic interpretation, binomial specialization and clock argument are written proofs. No laboratory observations are claimed.
