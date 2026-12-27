# Seven labels, one clock

**R265 · An assumption that can reverse a delivery comparison**

[Guide](README.md) · [Phase theorem](Phase.md) · [State and brackets](recovery.py) · [Calculation](sectors.py) · [Numbers](sectors.txt)

R264 compared two ways to deliver seven old qubits to a receiver trying to recover a Bell partner for the eighth. It assumed that each successful carrier delivered its label unchanged. We can now change that assumption while keeping **every scalar arrival probability** fixed.

## 1 · A specified intervention

Let each label qubit acquire $\mathrm{diag}(1,e^{i\gamma})$ per flight tick, independently of direction. Freeze the label when it is written. Keep the success flag and erase all fine time and site information from the receiver. Assume $\gamma/(2\pi)$ is irrational for the first comparison.

* **Separate.** Seven independent copies of the same motion experiment transport one qubit each, with independent flags and independent conditional hit times. Their labels may be entangled. The flight does not inspect the label.
* **Together.** One carrier holds the seven-qubit register. On a hit every qubit has undergone the same duration of evolution. On a miss no qubit arrives.

Both designs give each individual label success probability $q$. They use different carrier capacities and correlations. Individual reliability alone is held fixed. Use the large-separation limit of [Phase](Phase.md), with any velocity selection done afterwards as specified there. For opposing modes with magnitudes $s$ within the bands and a sufficiently late deadline, $q=4s/(1+s)^2$. The value $8/9$ corresponds to $s=1/2$. The endpoint $q=1$ in the table below is an ideal delivery comparison, only a limit for the interior two-direction family.

Each independently delivered qubit now undergoes complete dephasing. Averaging the independent phases measures the received bits in the computational basis and forgets the outcome except for the classical bit values. This channel breaks entanglement with a reference for any input. A deterministic Bell score above $1/2$ is impossible, even if the receiver can process all the delivered bits together.

For a common carrier the phase of a bit string $x$ depends only on its weight $|x|$, the number of ones. Only cross terms between different weights disappear. Inside a fixed weight, all coherences survive. If the increment has finite projective order $h$, the surviving classes are weights modulo $h$. Orders eight and above have the same effect on seven labels as the continuous circle. Every order above one still dephases a single independently delivered qubit.

This use of a shared phase is established in work on quantum reference frames. See [Bartlett, Rudolph and Spekkens](https://arxiv.org/abs/quant-ph/0610030). The calculation here applies it to monitored first-contact times and one specified reconstruction task.

## 2 · How the numerical target is set

The state generator in [recovery.py](recovery.py) reproduces the prefix of the R264 example. Begin with ten qubits in zero. Mix using 80 random two-qubit gates on randomly chosen pairs, emit a random wire, mix the remaining wires using four times their number of gates and repeat. For reproducibility the code fixes the order of random draws, QR phases and seed 1. The eighth wire released is the Bell target. The first seven wires are the old outputs. Two wires remain inaccessible. This is a particular finite circuit, with all degrees of freedom specified.

Write $p(\rho)$ for maximum Bell fidelity under deterministic local decoding of the available part of the target-plus-received state $\rho$. For unnormalized blocks include their mass in $p$. Independent dephasing gives a classical string $x$, with subnormalized target state $\rho_x$. The branch optimum is $\lambda_{\max}(\rho_x)/2$, by the Bell identity against a product state and preparation of a top eigenvector with conjugated coefficients.

For a common clock let $\Pi_j$ project onto a weight class. Because the classes are orthogonal and readable locally,

$$
p_{\rm shared}=\sum_j p((I\otimes\Pi_j)\rho(I\otimes\Pi_j)).
$$

In each block the receiver can choose its own map. For a normalized block on target and held system, let $\rho_{AE}$ denote its complementary state including the target. Each trial state $\sigma_E$ gives the lower bound $F(\rho_{AE},I_A/2\otimes\sigma_E)^2$ by purification overlap, with $F$ the root fidelity. For an upper bound put $R=\rho_{AE}$ and choose positive definite $H$. Cauchy–Schwarz gives

```math
p\le \mathrm{Tr}(R H^{-1})\ \lambda_{\max}(\mathrm{Tr}_A H/2).
```

The code uses the tangent choice $`H=\sqrt R(\sqrt R\,(I/2\otimes\sigma_E)\sqrt R)^{-1/2}\sqrt R`$ in nonsingular blocks. Odd held dimensions are padded by a zero column to construct an explicit decoder. For smaller blocks use the primal Bell effect $E\ge0$ with $`\mathrm{Tr}_A E=I/2`$ and dual $I\otimes Y\ge\rho$ to bracket the optimum between $\mathrm{Tr}(\rho E)$ and $`\mathrm{Tr}\,Y/2`$. These are the R264 numerical methods. The estimates are floating-point results, not certified intervals.

## 3 · The comparison changes

Let $b_k$ be the average of the independent dephased scores over the subsets of $k$ old outputs. Let $c$ be the common dephased score on a hit. In this example $b_0\simeq0.2620761$, $b_7\simeq0.3892350$ and $c\simeq0.9269177$. The unconditional Bell scores include a decoder on empty arrivals.

$$
I(q)=\sum_{k=0}^7\binom7k q^k(1-q)^{7-k}b_k,\qquad
C(q)=(1-q)b_0+qc .
$$

Write $C$ in the same Bernstein basis. The coefficients of $C-I$ are $b_0+k(c-b_0)/7-b_k$. From the [calculation](sectors.txt) they are zero at $k=0$ and respectively about $0.0921,0.1808,0.2650,0.3441,0.4177,0.4833,0.5377$ thereafter. The signs give strict preference for the common carrier for every $q>0$. Projecting further to exact weights is always allowed, so finite common orders above one cannot do worse than this common score.

| Per-label delivery | Separate, hidden phase | Together, hidden phase | Together, protected |
|---:|---:|---:|---:|
| 2/3 | 31.69% | 70.53% | 74.64% |
| 8/9 | 36.04% | 85.30% | 90.78% |
| 0.95 | 37.56% | 89.37% | 95.22% |
| 1 | 38.92% | 92.69% | 98.85% |

At $8/9$ the original passive-label comparison gave about 93.29% separate against 90.78% together, with a single change in ranking near 77.48% delivery. Those reference scores are reproduced from the [R264 log](reference.txt). The crossing disappears under the hidden clock. Advancing the memory with the matching clock restores the original comparison. The motion, exposure to loss and availability of an internal phase reference are distinct experimental controls.

## 4 · How much extra space suffices?

To carry **all possible states of seven logical qubits**, use the 128-dimensional logical space. Map its basis isometrically to 128 different ten-bit strings of weight five. Their common phase is scalar at every tick, so the label is exact on every hit, at any distance. No limiting theorem is required for sufficiency.

For a continuous unknown common phase on $n$ physical qubits, each output sector has rank at most $\binom{n}{\lfloor n/2\rfloor}$. Exact transmission of an arbitrary $k$-dimensional state requires some sector of dimension at least $k$. To see this, input a maximally entangled state of rank $k$. Each positive sector and each encoder and decoder Kraus branch must yield a vector proportional to the same pure Bell state. Every nonzero such branch has rank at least $k$ and factors through the sector. Thus spreading over several smaller sectors cannot rescue the whole state. The same argument applies to the limiting uniform phase channel, assuming no other assistance.

For $n=9$ the largest sector has 126 states. For $n=10$ it has 252. Hence ten physical qubits are necessary and sufficient in this architecture. The claim does not price an arbitrary alternative carrier or the smaller task of recovering just one Bell partner. A readable clock, a matched storage Hamiltonian, a finite phase subgroup or access to a phase reference changes the resource count.
