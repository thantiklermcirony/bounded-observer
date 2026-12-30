# One qubit can ask the question. How precisely must it hear the answer?

**Daniel John Murray · Bounded Observer R439 · Written theorem for review**

[Guide](README.md) · [Prior work](Context.md) · [Algebra](Interference.lean) · [Simulation](pairs.py) · [Output](pairs.txt)

Keep one path qubit beside the port. Each setting specifies one Pauli sequence on the first path and another on the second. Start the path in an equal superposition. A cyclic clock of $n$ positions initially set to zero implements a sequence as one repeated control. Include all sequence pairs in a catalogue of at most $16^n$ settings. The port can start in any state. End by measuring the path together with the port.

## Exact probabilities for every setting

For each setting the off-diagonal path block starts at half the port state. Each controlled operation updates that block by
$$
 X\longmapsto V X W^\dagger .
$$
The intervening device acts on the port and its own private memory, without touching the path. Path $X$ and $Y$ measurements with port effects give the real and imaginary components, with sign fixed by the block convention. Varying the two sequences independently gives the response to every product of such maps.

These maps span the full complex space of linear maps on port matrices. Indeed the four Paulis span all qubit matrices. Left and right multiplication by matrix units can select any one entry and put it in any output position. Thus agreement by multilinearity extends to all intermediate maps. The same argument applies to arbitrary retained references by expanding their input, operations and final effect in matrix entries and summing the resulting products. Each branch of an adaptive experiment gives a sum of these terms. The reconstruction uses linear combinations across settings. The [formal check](Interference.lean) proves the span and extension steps including an explicit signed permutation family in any finite dimension. The single-qubit principle has [direct precedent](Context.md).

In particular, agreement implies agreement for a circuit that supplies fresh Bell halves and stores all the results. For $q$ positive Pauli probabilities the ideal state then has rank $q^n$. Private dimension $m$ with launch rank $r$ must satisfy $mr\ge q^n$ by the joint rank bound. For a pure launch this is attained by a register labelled by all words, with initial amplitudes equal to the square roots of the probabilities. At each tick apply the front letter and rotate the word. Distinct words remain orthogonal. See also [the process calculation](../Draft-R438/Process.md).

For fair phase noise, [the mixed cyclic device](Blocks.md) attains $m=2^{n/2}$ for even $n$. These statements use exact ensemble probabilities. They put no limit on how many times the experimenter would have to start again.

## At fixed accuracy the same list of questions costs much less

Take the special case of independent fair $I,Z$ events. Require distance at most $0<\epsilon<1/2$ for the specified Pauli path settings with clock starting at zero, **every** path and port input, any prefix and any final effect. For a pure launch the optimal order of private dimension at fixed $\epsilon$ is
$$
 \boxed{m=\Theta_\epsilon(n)} .
$$
Only order $\log n$ private qubits are needed. Here the scheduling clock is internal to the examiner. Coherently controlling a superposition of different schedules beyond the two paths changes the test family.

**Lower bound.** For each binary word $x$ choose a path that, starting from port zero, flips the port before each tick as needed to set its ideal computational bit to $x_j$. Undo its final bit by including a last controlled flip in the terminal measurement. For any pair $x\ne y$, the fresh signs make the ideal reduced path completely incoherent. In the simulator purify the private launch on $r$ additional dimensions. Each corrected path produces a unit vector $\psi_x$ in complex dimension $2mr$, independently of the other path's choice. The coherence is half the inner product. Thus $|\langle\psi_x,\psi_y\rangle|\le2\epsilon$.

Their real Euclidean separation is at least $h=\sqrt{2-4\epsilon}$. Pack disjoint open balls of radius $h/2$ inside the ball of radius $1+h/2$ in real dimension $4mr$. Volume gives
$$
 2^n\le (1+2/h)^{4mr}.
$$
For $r=1$ this proves the linear lower bound. This auxiliary distance is induced by the Hilbert norm. No physical space is postulated by the packing argument.

**Upper bound without a private clock.** Fix a cyclic table of $M$ signs. The private register starts in an equal pure superposition of offsets. Apply $Z$ on a minus sign, do nothing on a plus sign and advance the offset by one. At any tick the offset states for different starts are orthogonal. Tracing them out averages uniformly over starting points.

We want the average product of signs at every nonempty subset of the first $n$ positions relative to a starting point to have absolute value at most $\epsilon$. Choose $M=n-1+K$ independent fair signs offline with
$$
 K=\left\lceil 8\epsilon^{-2}((n+1)\ln 2+1)\right\rceil .
$$
For any fixed nonempty subset, the products from the first $K$ offsets are independent fair signs. In increasing order of offset, the last selected position always reveals a new fair sign. There is no wrap for these offsets. Their mean has absolute value above $\epsilon/2$ with probability at most $2\exp(-K\epsilon^2/8)$, by applying the exponential moment bound $\cosh t\le e^{t^2/2}$ to their sum. Summing over fewer than $2^n$ subsets gives probability below one. The remaining $n-1$ terms change the bound on the full mean to at most $\epsilon/2+(n-1)/M\le\epsilon$. Fix any successful table.

Each Pauli is a permutation of computational basis vectors with phases. Each of the four path and port basis vectors therefore follows a definite bit history. In a matrix entry comparing two such vectors the noise contributes the product on the subset where the histories differ. An empty subset gives exact agreement. A nonempty subset has ideal mean zero and table mean of modulus at most $\epsilon$. Removing the common deterministic unitary, the error in each entry of input $\rho$ is at most $\epsilon|\rho_{ij}|$. Its Hilbert–Schmidt norm is at most $`\epsilon\|\rho\|_2\le\epsilon`$. In dimension four this bounds trace distance by $\epsilon$. The definite clock position at the end adds no error. This proves the upper bound, also for prefixes.

[Check the table](offsets.py) · [Transcript](offsets.txt). The check enumerates all nonempty subsets and compares small path circuits. At fixed precision the experimenter can still reconstruct the process algebraically from exact data. The error in inferred large experiments need not be small when each available reading has small error. The distinction is between what an exact table implies and what can be certified from its measured entries.

[How the cost varies with precision](Precision.md) gives the intermediate rates.
