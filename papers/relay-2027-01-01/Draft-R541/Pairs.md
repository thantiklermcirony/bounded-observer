# How much can a source do with only a pairing?

**Bounded Observer R541 · A stationary counterexample**

[Exact calculation](pairs.py) · [Results](pairs.txt)

Two preparations have the same selector, the same probability for every list and the same quantum state on all inspected batches, conditional on the list and the sign. Even revealing the shared pairing leaves those data identical. Yet at eight inspections one preparation gives **97.70%** accuracy on all thirteen and the other **92.49%**.

## A symmetric selector

Let $k=8$ or $9$, $m=13-k$. Choose a uniform matching $h$ with $m$ disjoint pairs and $13-2m$ single positions. Give each pair of selector sites the state $(|10\rangle-|01\rangle)/\sqrt2$ and each single site $|1\rangle$. Reversing the order of a pair changes only an overall sign. Read the occupied sites as a list $L$. Its $k$ entries include all singles and one member of each pair.

This state is stationary under the same exchange Hamiltonian for every matching,

```math
A=\sum_{i<j}(I-\mathrm{Swap}_{ij}).
```

On the space of $k$ occupied sites, $A$ is $km$ times the identity minus the adjacency matrix for replacing one selected site by one omitted site. At any supported list exactly $m$ neighboring lists have support. Each exchanges partners and reverses the amplitude. At an unsupported list some pair is doubly occupied or empty. Swapping that pair fixes the list, commutes with $A$ and negates the state. The output amplitude there is therefore zero. The eigenvalue is **$m(k+1)$**, equal to 45 or 40.

Given $h$, the $2^m$ possible lists are equiprobable. Averaging over $h$ gives a uniform list by permutation symmetry. The joint preparation below is invariant under simultaneous relabeling and stationary with frozen evidence. The matching is a supplied common cause. Nothing here derives its distribution from equilibrium.

## Two preparations

Give the two signs equal prior odds. Write $p=27/128$ and $q=1-p$. A flag of one gives a correct decisive answer and zero gives an erasure. For a quantum realization use the R540 batch states $\tau_{s,1}$ and $\tau_{s,0}$, the normalized restrictions of $\rho_s$ to the conclusive subspace and its complement. Their supports are disjoint and $p\tau_{s,1}+q\tau_{s,0}=\rho_s$. Use a tensor product conditional on the complete flags. Only the flags are duplicated.

* **Independent.** Give all thirteen positions independent Bernoulli$`(p)`$ flags.
* **Paired.** Give each of the $k$ groups in $h$ an independent Bernoulli$`(p)`$ flag. Both members of a pair use their group's flag.

In both cases the selector and evidence are prepared separately given $h$ and the sign. At eight inspections, knowing the pairing narrows 1,287 possible lists to 32. Even given all flags as well, the best guess of the actual list succeeds with probability only $2^{-m}$. Every supported list takes one representative of every group. Consequently in either preparation, given $h,L,s$, the entire inspected state is $\rho_s^{\otimes k}$. Every individual omitted batch also has state $\rho_s$. In fact the omitted batches considered together form a product in both preparations. The difference lies across the cut.

Any analysis of the ordinary list readout and its selected batches has the same distribution in the two worlds. An arbitrary measurement of the selector alone also agrees. Changing the list measurement or consulting extra evidence changes the experiment.

| Inspected | Independent accuracy on thirteen | Paired accuracy on thirteen |
|---|---:|---:|
| 8 | 97.701639% | 92.486172% |
| 9 | 97.701639% | 94.071120% |

The all-erasure probabilities are $q^{13}$ and $q^k$. The reader accepts the first decisive answer and guesses fairly otherwise. Under the R540 restriction to one pass and memory of energy span two, the all-erasure product carries no readable sign, so both accuracies are optimal there. Since all thirteen erasing implies the selected $k$ erase, $q^k$ is the largest possible all-erasure probability given this inspection law. The paired example attains it without advance knowledge of the list.

## One extra comparison

Compare the flags of two distinct batches. If their probability of being partners is $r$, disagreement has probability $2pq$ in the independent world and $(1-r)2pq$ in the paired world. This difference is the full total variation distance of the two flag tables. The equal cells gain exactly the mass lost by the unequal cells. Orthogonal flag supports and identical states within each cell make the same distance optimal for a joint test of just those two batches.

| Pair fixed before seeing the flags | $r$ |
|---|---:|
| Two fixed labels before seeing the list | $m/78$ |
| Both selected or both omitted | 0 |
| One selected and one omitted, given only the list | $1/k$ |
| Known partners with the matching revealed | 1 |

For the third row, conditional on $L$ the omitted sites are matched to a uniform injection into $L$. At eight the gap in disagreement probability is **4.16 percentage points**. With equal prior odds on the preparations the best single guess from that pair succeeds only **52.08%** of the time. A disagreement between known partners excludes the ideal paired model. An agreement proves neither model.

If the full inspected count $J$ is retained, read one specified omitted flag. Its conditional chance of a hit is $p$ in the independent world and $J/k$ in the paired world when the matching is hidden. An empty inspection followed by a hit is impossible in the paired world and occurs with probability $q^kp$ in the independent one. The total variation distance using the count and the extra flag is $\mathbb E|J/k-p|$ for $J\sim\mathrm{Bin}(k,p)$. At eight this is about 0.119. These are population predictions for two specified models. A finite record of agreements cannot establish independence against all possible shared causes.
