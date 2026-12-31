# Can a relationship itself travel?

**R523 · Two carriers, one lost convention at a time**  
[How to prepare the states](Shared.md) · [Finite check](transfer.py) · [Output](transfer.txt)

The exact comparison assumes the receiver knows what counts as the same clock operation. Here we remove that assumption in stages. How much information survives the journey if both carriers undergo a common but unknown disturbance? This links the phase construction to the two-carrier question in R522.

Let $H$ have odd order $q\ge3$ as in [Shared.md](Shared.md). Write $|a\rangle$ here for the phase eigenvector $v_a$, and prepare

$$
\Psi_h=\frac1{\sqrt q}\sum_{a\in H}|a,ah\rangle .
$$

These are orthonormal. Either half alone is exactly maximally mixed, independently of $h$. They can be prepared using the coarse controls. Allow the receiver both carriers together and no side information about the disturbance. Count messages decoded with certainty on a single pair for **all** allowed disturbances. All inputs are chosen before transport. The sender can use either the displayed $q$ words or any coherent states within their span.

| Possible transport | Maximum using only the $q$ displayed words | Maximum using their whole span |
|---|---:|---:|
| Common translation of labels $a\mapsto ga$ | $q$ | $q$ |
| Common translation and unknown interchange of carriers | $(q+1)/2$ | $q$ |
| Arbitrary common unitary $V\otimes V$ | 1 | 2 |
| Arbitrary independent unitaries $V\otimes W$ | 1 | 1 |

The bounds hold even for unrestricted measurement effects. The attaining readouts are available over $K$ with the stated wiring and a square root of two if needed. This table concerns a stipulated transmitted subspace. With prior entanglement outside it or a classically transmitted frame the budget can change.

## Proof

Common translation simply reindexes each sum. All $q$ messages survive and the dimension of the span prevents more. The reader $D$ of Shared.md sends $\Psi_h$ to $|0\rangle_{\mathrm{coord}}\otimes |h\rangle_{\mathrm{record}}$. The first ket is the original coordinate zero, since the sum of all $v_a$ divided by $\sqrt q$ equals that coordinate vector.

Interchange $F$ takes $\Psi_h$ to $\Psi_{h^{-1}}$. Only the identity is its own inverse in this odd group. Words in each inverse pair can be confused, leaving one identity and $(q-1)/2$ pairs. Retaining coherence recovers the lost capacity. Use $\Psi_1$ together with both normalized signs of $\Psi_h\pm\Psi_{h^{-1}}$ for one representative of each pair. These are $q$ orthogonal eigenstates of interchange. The receiver can use $D$ followed by a two-point change of basis on each inverse pair. The sign is an observable relative phase in the superposition. Swapping the entire pair changes only a global phase.

For unrestricted common rotation it suffices to study invariant measurements. Average any candidate measurement over the compact unitary group acting on both carriers. A probability that is one or zero on every transported state stays so under averaging. For a success probability averaged over equally likely messages and worst case over common rotation, the average upper-bounds the worst case. An invariant procedure attains the bound below uniformly.

An invariant effect has the form $\alpha P_++\beta P_-$, where $P_\pm=(I\pm F)/2$. To verify this, commuting with every diagonal unitary on both factors first separates the unordered pairs of coordinate indices. Permutations force one common coefficient on the repeated-index vectors and the same two-by-two block with equal diagonal entries and equal off-diagonal entries on every distinct pair. Mixing two basis vectors equally sends a repeated-index vector to one with nonzero symmetric distinct-index part, forcing the same coefficient on both. Only the antisymmetric coefficient remains free.

The swap expectation of $\Psi_h$ is one for the identity and zero otherwise. Thus the identity lies entirely in the symmetric sector and every other displayed word has half its probability in each sector. No two displayed words are perfectly distinguishable after arbitrary common rotation. In the full span one normalized difference is antisymmetric. It and the identity give two perfect messages, and two sectors preclude a third. With all $q$ displayed words equally likely the **optimal worst-case average success probability is $3/(2q)$**. Guess the identity on a symmetric outcome, and any fixed nonidentity word on an antisymmetric outcome. The two largest sector likelihoods are $1$ and $1/2$, proving optimality.

For arbitrary independent rotation the averaged effects are scalar. Independent diagonal phases separate all ordered coordinate pairs and independent permutations equate their coefficients. Every input gives the same averaged output statistics, leaving one perfect message and success $1/q$ on the uniform displayed family.

## Test and limitations

For $q=3$ send $\Psi_1,\Psi_4,\Psi_7$ with equal priors. A calibrated joint reader gets all three. Without an ordering convention, the latter two can exchange places. Their plus and minus superpositions restore all three labels. If the common basis is also unknown and unrestricted, a swap test still separates the minus state perfectly from $\Psi_1$. It returns the antisymmetric outcome with probability $1/2$ on each of the original two nonidentity words.

These probabilities yield an experiment testing transport and coherence. Independently randomizing each carrier is a useful control. The average bounds refer to the specified rotation ensembles or worst-case guarantees, not a small set of fixed rotations. A mixture of only a few rotations can retain more distinguishable information. If each actual transported codeword is within trace distance $\epsilon$ of the ideal output, the probability of any one measurement event changes by at most $\epsilon$, directly from the operational characterization of trace distance. This is a conditional error estimate.

The arithmetic symmetry of Shared.md preserves **which** outcomes have zero probability. A physical common translation in this experiment leaves each prepared state invariant and preserves **all** its probabilities. Confusing the two symmetries would give an incorrect account of what the observer can learn. No experimental data have been collected.
