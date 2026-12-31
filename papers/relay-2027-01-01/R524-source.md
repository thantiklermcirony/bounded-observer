# Can a source hide the answers in a common past?

**R524 supplement · A stronger test and its failure under feedback**  
[Receiver](Draft-R524/Commands.md) · [Return identity](Draft-R524/Returns.md) · [Checks](R524-source.py) · [Transcript](R524-source.txt)

Two observers can see perfectly fair tosses and agree on every result while missing how the questions were chosen. Does that destroy the capacity test? It depends on when information can cross between source and receiver.

## A bound that survives any prearranged correlation

Fix the receiver and absolute task of [Commands](Draft-R524/Commands.md). Permit the entire command string $c$ to be drawn in advance with any correlation whatsoever with the initial receiver state. The only restriction on this joint preparation is that subsequent operations conditioned on the chosen string obey the stated measurement dynamics, with no further input except the commands. Let $q(y,c)$ be the measured distribution of the initial display and command string. List its cell probabilities in decreasing order, padding by zeros. For $n$ internal levels,

$$
p_{\rm all\ correct}\ \le\ \sum_{i=1}^n q_{(i)}.
$$

**Proof.** Let $K_c=P_{c_T}U_{c_T}\cdots P_{c_1}U_{c_1}$. Conditional on the initial display and string, any initial density matrix is bounded by $P_y$ because it has trace one in that sector. The conditional probability of success is therefore at most $`s(y,c)=\min(1,\mathrm{tr}\,K_c P_y K_c^\dagger)`$. The sum of these ceilings is at most $n$. Indeed $\sum_y P_y=I$ and $\sum_c K_c K_c^\dagger=I$ by successively summing over the earliest command. A weighted sum of numbers between zero and one whose sum is at most $n$ is bounded by the mass of the $n$ heaviest cells. Move weight to the heaviest cells first.

Consequently, if the **joint** initial display and string are uniform, the original ceiling $n/k^{T+1}$ holds even if the source and receiver have a common hidden past. At total variation distance $\eta$ from uniform, add at most $\eta$ to this ceiling. This is a statement about the underlying law. Estimating that distance from a small sample of long strings is a separate statistical problem.

If only the string is known to be uniform, the same proof omitting the first label gives $n/k^T$. A cyclic tape of $T$ symbols chosen uniformly and rotated one place at each step can reproduce its own upcoming string perfectly in $k^T$ states. Its initial display is the last command. Each marginal looks fair. Together they expose the shortcut. This example ignores the incoming command and pays for the entire string in the initial correlation.

## The corresponding entropy account

Write $\rho_c$ for the launch conditional on a prearranged string, after nonselective initial reading, and $\bar\rho$ for the average. Let $C$ have marginal $q_C$ and let $U$ be uniform over strings. The classical string register and quantum receiver start in the block diagonal state with blocks $q_C(c)\rho_c$. Compare with $U\otimes\pi$. The same measurement on both, including the commands in the protocol but reporting only errors $E$, and monotonicity of relative entropy give

$$
D(\bar\rho\Vert\pi)+\chi(C:\mathrm{receiver})+D(q_C\Vert U)
\ \ge\ T\log k-H(E).
$$

Here $\chi=S(\bar\rho)-\sum_c q_C(c)S(\rho_c)$. The left side follows by expanding the logarithm on each block and adding and subtracting $S(\bar\rho)$. The reference produces uniform error strings by the reference identity in [Commands](Draft-R524/Commands.md). With a uniform string and perfect tape replies, the tape example has zero cost in the receiver marginal and exactly $T\log k$ in correlation. Mistaking the marginal for the entire physical system misses that term.

## A fair-looking source that escapes the stronger test

Take two levels, a fair initial bit and two commands. The predicted ceiling for a uniform joint law would be $2/8=1/4$. Have the receiver ignore both commands. Apply at each step the real rotation with first column $(\sqrt{3}/2,1/2)$ and read the bit projectively. It stays put with probability $3/4$. Draw the first command fairly. The **source sees the first response** before selecting the second command.

Call a first reply a hit if it matched the first command. Let $u$ be the probability of this hit given the initial bit and first command. If $u=3/4$, repeat the first command with probability $2/3$ on a hit and never on a miss. If $u=1/4$, repeat it always on a hit and with probability $1/3$ on a miss. In both cases the source repeats with probability $1/2$ conditional on the initial bit and first command. All eight observed initial-bit and command cells are uniform.

Yet success on both is $(7/16+3/16)/2=5/16$. The second command favors the more likely second answer just when the first was correct. Conditioning on the complete command string now selects particular first measurement outcomes. There need be no initial state that produces those conditional paths when that same string is imposed in advance.

The conclusion is specific. The common-past model survives arbitrary initial correlations in the dimension test if the joint cells are controlled. A live feedback path can defeat it even with those same cells. A useful experiment would compare live selection with independently replayed strings on the same receiver, retaining the complete schedule and mismatches. For this example the success rate falls from $5/16$ to $1/4$. All values here are mathematical or simulated.
