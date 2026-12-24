# A measuring head that resets inside the same world

**R81 · Daniel John Murray · Bounded Observer programme · Local mathematical study**

[Overview](../README.md) · [Combined Lean theorems](Together.lean) · [Axioms](Lean-log.txt) · [Reproduction](check.py) · [Numbers](results.txt)

Can the source, test choice, two meters, receipt of their answers and preparation for the next round all use the same finite stocks? Can the mechanism of timing be changed without changing the meaning of the answer?

**Yes for a finite run of a specified experiment.** We construct one head for 14 rounds. Each round stores all 192 possible labels. This means one label per round, with room for every possibility. All 14 labels are available for a single read in a specified time window with probability above 0.999999. The head is returned to its starting state after every valid write. The bath, batteries and archive are changed. No heat bath at fixed temperature, continuous readout or operator pressing a reset switch is required for the finite construction.

Two clocks carry the same circuit. A finite closed clock eventually unwrites it. The second uses an unbounded separation coordinate and gives the same probability guarantee for any one sufficiently late query. Neither supplies an everlasting sequence of new records.

**Challenge the known input.** The [hidden-sign audit](Audit.md) changes only the relative phases. Keeping this bath and removing the advance knowledge cuts the best chance of 14 valid resets to below one in three million.

## 1. A reversible reset with a specified input

Use the [R80 machine](../../R80/Capture/README.md) in the three-excitation sector, with six physical modes initially at $000111$. Two four-state notebooks, a six-state question and a binary answer form a single degenerate register $Y$ with $m=192$ basis states. The eight operations form a fixed unitary $W$. Use the original coherent implementation, without dephasing or reading during the operation. Let $h$ denote the initial state of the six modes. There is an expansion

```math
 W(|h\rangle|0\rangle_Y)
    =\sum_y\sqrt{p_y}\,|\eta_y\rangle |y\rangle_Y,\qquad \|\eta_y\|=1.
```

All 192 probabilities are positive. The [calculation](results.txt) constructs each branch from the actual gates and independently reconstructs its probability from the invariant effects. The Shannon entropy of the eventual measured label is about 7.515 bits. That is a property of the readout distribution, not an entropy production rate.

Use one [finite transfer](../Fuel/README.md) on $Y$ and the next archive cell. On success it discharges its assigned battery, puts $y$ in the cell and resets $Y$ to zero. The hidden output on a successful branch is independent of $y$. As one final operation, controlled by the new archive letter $y$, apply a fixed unitary $V_y$ on the six modes with $V_y\eta_y=h$. For example, if $\alpha$ is the phase of $\langle h|\eta_y\rangle$ (choose 1 at zero), let $v=\eta_y+\alpha h$ and take

```math
 V_y=-\bar\alpha\left(I-2vv^\dagger/\|v\|^2\right).
```

We have $`v^\dagger\eta_y=\|v\|^2/2`$, hence the claimed action. It stays within the same energy sector. Isolate the archive cell from subsequent forward gates. Every successful step has the product output
$$
 |h\rangle |0\rangle_Y\ \otimes\
 \sum_y\sqrt{p_y}|y\rangle_{\rm archive}
$$
apart from the independent battery and bath. The inverse is defined on the entire Hilbert space. The head retains no information about this letter. Measuring the archive in the specified basis at the end gives an independent product of the original laws across successful rounds. There are ten work operations per round with the transfer counted as one engineered operation. Its internal gate complexity has not been minimized.

**Boundary of the result.** This resets a known source with known conditional states. An unknown incoming quantum state, an uncontrolled record in the environment, or an independent experimenter might break the factorization. The output is a coherent archive usable in a specified basis. Additional uncontrolled copying, environmental stability and the ability to predict external conditions require further assumptions. Since the target input is known, an apparatus programmed to sample the same distribution could imitate the transcript. Matching it does not certify a unique mechanism.

## 2. Count the supply once

The initial head is pure. In addition supply 14 independent maximally mixed archive cells of 192 states, 14 excited two-level batteries and a bath of $N$ two-level cells uniformly occupying the sector with exactly one excitation. All gaps are one. The bare count through all gates is $3+14+1=18$. Every swap has its reverse. Battery outputs are frozen during subsequent forward gates. In this construction discharge certifies a successful blanking, and the following modular transfer and controlled reset are exact.

For $k$ completed transfers write $g_k=\binom{N}{1+k}$. The sharp valid fraction under the [specified transfer task](../Fuel/README.md) is
$$
 p_k^{\rm transfer}=\min\left(1,\frac{g_k}{192^kN}\right).
$$
The initial unknown bath index and old cell contents have $`N\,192^k`$ equally weighted possibilities. On success they must fit into the final bath shell because the desired archive, head and battery outputs are fixed for a given input. For the coherent version the target archive vector is pure, so the same rank argument applies. Requiring only classical marginal histograms would not justify this lower bound on resources. A reversible indexing scheme packs another digit into the bath on each successful step and attains the fraction simultaneously at every prefix.

For 14 records the last capacity ratio increases strictly with $N$, since $\binom{N}{15}/N=\binom{N-1}{14}/15$. With 1,416 cells the valid fraction is 0.9996643488. **1,417 is the first size giving certainty** under these rules. The fifteenth transfer, if supplied with one further charged bit and archive cell, succeeds jointly with the first fourteen with probability at most 0.4607827858. If the same bath is independently made uniform within its new energy sector after each transfer, all 14 succeed with probability at most 0.0319620317. The same gate pattern attains it. This comparison arm needs its own mixing resource. Physical energy alone does not specify how much more it can store.

## 3. Price the query time

For the prescribed clocks, on every completed site the conditional data state is the same. This follows by conjugating the clock motion with the partial products of gates, also on the failure branches. A single query reads the clock completion flag together with the validity of the batteries and the archive. The overall success is

```math
 p_{\rm joint}(t)=p_{\rm clock}(t)\,p_k^{\rm transfer}.
```

This product is a deduction for the specified Hamiltonian. Allowing the clock to store discarded bath information or adjust its arrival probability to the outcomes changes the problem.

**Finite clock.** Use a path of $n+1$ sites with dimensionless hopping $\sqrt{(i+1)(n-i)}/2$ and phase $\theta=\Delta t$. The first $d=140$ links carry the work gates. Subsequent links are idle. As in [R80](../../R80/Capture/README.md), the clock probabilities are binomial with parameters $n,\sin^2(\theta/2)$ by reducing independent rotations to the symmetric spin subspace. Success requires position at least $d$. In the window $[\pi/3,5\pi/3]$, the worst miss probability is
$$
 4^{-n}\sum_{i=0}^{139}\binom{n}{i}3^{n-i}.
$$
It decreases as another independent trial is added. For $n=780$ it is $1.0045407573\times10^{-6}$ and for $n=781$ it is $9.1410139054\times10^{-7}$. Hence 782 positions suffice and are minimal within this binomial design. The [depth optimization](../Depth/README.md) shows why other coupling profiles must be considered before claiming general optimality. The width in energy is $781\Delta$. At $\theta=2\pi$ the head and the archive return to the launch state up to a global phase on the unmeasured orbit.

**Escaping clock.** Put the same 140 links into the [radial Hamiltonian](../Flow/README.md) with $\ell=5$, $N_{\rm path}=140$ and incoming scale $T=16384$. Normalize $f(x)\propto x^{30}e^{-x^2/2}$ and start at $-T$ with $C_{-T}f$. The diagonal $B_{00}=870=30\cdot29$ cancels the singular derivative. The nearest coupling squared is $140\cdot6\cdot145$. The mean $a=\langle x^2\rangle=61/2$ and inverse fourth moment $1/((a-1)(a-2))$ give

```math
 \|(L_B-a)|0\rangle f\|^2
 =a+\frac{140\cdot6\cdot145}{(a-1)(a-2)}=\frac{393181}{2242}.
```

By the exact scattering identity, for **any single read at $t\ge T$** the probability of failing to reach the final position is bounded by

```math
 \tfrac14(1/t+1/T)^2\,\frac{393181}{2242}
 \le\frac{393181}{2242\,T^2}<6.534\times10^{-7}.
```

This clock starts at root mean square separation about 90,484 in the chosen units. Its mean total energy is $18+(61/4)(1+T^{-2})$. The radial coordinate has unbounded range and the state has no imposed hard energy cutoff. Thus there is no conflict with the [bounded spectrum ceiling](../Window/README.md) or the recurrence of the finite apparatus. The model supplies an incoming packet, an inverse-square interaction, a specific angular matrix and the operations. Treating this coordinate as a solution to cosmological gravity would require independent derivations.

## 4. What was actually proved together

The [combined Lean file](Together.lean) imports the five accompanying proof files. It combines the finite writer recurrence with the single-operation polynomial optimum, carries a finite frequency certificate through an independent writing budget and proves the radial numerical implication given the spectral estimate and bath capacity. It also links the definitions of the bounded composition. The all-at-once optimum assumes an arbitrary composite gate on one link. The 140-link construction above implements the separate operations in order.

The [script](check.py) exercises the actual R80 gates and inverse action, all 192 conditional resets, digit identities, exact bath counts, the 782-site path, the 141-site angular spectrum and the analytic moment bound. It uses the product decomposition and never allocates a vector over all $2^{1417}$ bath configurations. It covers no errors in the engineered couplings and no physical measurements.

A useful challenge is to keep the energy transfers the same, secretly randomize the states within the bath sectors in one arm, and count *all* valid archives per launch in both arms. Measure readiness separately from conditional writing success. Differences in timing alone would challenge the independence used above. A large disagreement between the archived distributions of known check letters and the predicted independent law could expose a failed reset. None of these tests, even if passed, establishes why the initial low-entropy resources exist.
