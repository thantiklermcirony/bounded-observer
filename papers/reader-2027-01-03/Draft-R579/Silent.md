# When a silent sector can be excluded

**R579 · One directional comparison with a reused reference**  
[Contact theorem](Contact.md) · [Single-axis construction](silent.py) · [Checks](silent.txt)

Suppose the [contact theorem](Contact.md) has given a kinetic space comprising an active Clifford sector and a common silent kernel. On one normalized direction the incoming eigenvalues are then among $-1,0,1$, and the zero projection is the silent projection. The receiving qubit has eigenvalues $-1,1$. Can an apparently successful transfer have originated partly in the silent sector?

## A finite bound with changing outputs

For this direction let $K$ be the fixed velocity operator of the reference. It has at most $d$ distinct eigenvalues if the reference dimension is $d$. Use the following assumptions for $N\ge1$ transfers.

* Each fresh record has the same directional law $(p_-,p_0,p_+)$. Its velocity and the reference velocity are independent at the start of the transfer.
* The distribution of their sum is conserved in each transfer. The reference velocity distribution after each step is passed to the next step. State changes are allowed. There is no additional uncounted store of this charge.
* At the end of step $j$, the receiving sign has probabilities $(q_{j,-},q_{j,+})$. The **joint** distribution of this sign and the reference velocity factors. This is required only for the chosen direction, and is weaker than quantum product return. It is a statement about the actual joint state, which separate histograms cannot establish.

Let $m$ count the steps with both output signs possible. The probabilities may differ at every step. There is no separate assumption of independence among the output records.

**Theorem.** If $p_0>0$, the spectrum of $K$ has at least $2m+1$ distinct levels. Thus $\lceil d/2\rceil$ such mixed sign distributions suffice to rule out a silent contribution, once the active and silent decomposition is known. This count does not replace the use count for obtaining that decomposition.

### Proof

Partition the reference levels into classes modulo the integers. All record velocities here are integers. Choose a class of positive initial weight, write its elements as $c+k$ for integer $k$, and let $R_j(z)$ be the Laurent polynomial whose coefficient at $z^k$ is the marginal weight of level $c+k$ after step $j$. The initial polynomial is $R_0$. The sum law preserves this class's weight. Define
$$
 P(z)=p_-+p_0 z+p_+ z^2,\qquad Q_j(z)=q_{j,-}+q_{j,+}z^2 .
$$
Independence at the two ends and conservation give the polynomial identity
$$
 P R_{j-1}=Q_j R_j .
$$
The common factor $z$ used to shift record exponents into $0,1,2$ cancels. This is an identity of finite distributions, valid also at complex $z\ne0$.

If $p_0>0$, then $P(ix)$ has positive imaginary part for $x>0$. Each mixed $Q_j(ix)$ has a positive root. Multiplying the step identities, $R_0(ix)$ must therefore have at least $m$ positive roots **counting multiplicity**, including repeated output laws. Its real and imaginary parts have respectively the even and odd exponents of $R_0$, with possible changes of sign. Each nonzero part has at least $m+1$ terms. Indeed a real Laurent polynomial with $s$ nonzero terms has at most $s-1$ positive roots including multiplicity. Divide by its lowest power, differentiate to drop the constant, and use induction and Rolle's theorem.

Choose one occupied parity in $R_0$. There are at least $m+1$ distinct levels of that parity. The term $p_0 z$ gives a nonzero coefficient of the **other** parity in $P R_0$ since coefficients are nonnegative. As $Q_1$ has only even exponents, this other parity occurs in $R_1$. Apply the same root argument to the remaining steps. At least $m-1$ mixed responses remain when $m\ge1$, so this opposite parity requires at least $m$ levels. The two sets are disjoint in the same spectrum of $K$, proving the claim. For $m=0$ the dimension bound is immediate.

The result excludes silent mass on the fresh state's support, since a positive state giving its kernel projection zero weight has orthogonal support. The entire cyclic span it generates is then active because the active space is invariant. Completely unreachable silent states remain unconstrained.

## Pure and mixed receiving states

A pure receiving marginal automatically factors from the reference. For a finite sequence of pure qubit outputs, choose a single normalized direction other than the finitely many axes parallel to their Bloch vectors. Then both signs occur with positive probability at every step. This use of a generic direction assumes the kinetic Pauli directions span at least a plane, and the same transfers conserve all those directional sums. It is a mathematical choice for a proof, without any prior knowledge of the polarizations. A mixed sign distribution may come from a pure qubit.

For a mixed qubit, both signs have positive probability in any direction, but factorization of the measured charges is a separate requirement. The silent-input singlet example in [the contact study](contact.py) violates exactly this inference. The reference and receiving signs on the singlet are anticorrelated even though both marginals look random.

If all outputs are deterministic on a single fixed axis, this root count gives no information. For a constant sign $+1$ there is a simpler check. The smallest occupied reference level changes each time by the smallest occupied input velocity minus one, by conservation and endpoint independence. A strictly negative change cannot persist for $d$ transfers on $d$ levels. Thus every input velocity is $+1$. The largest level handles the $-1$ case.

## The one-axis bound is tight

For any list of $m$ mixed signs take a reference with levels $-m,\ldots,m$. Start with the distribution of the sum of the $m$ desired signs. After step $j$ use the distribution of the sum of $j$ independent incoming velocities and the remaining $m-j$ desired signs, all terms independent for defining this distribution. Each convolution identity above holds. This attains the bound $d=2m+1$ for the **single conserved direction**.

There is also a quantum implementation for this comparison. Realize each distribution by the pure vector of its square-root amplitudes. Choose orthogonal incoming and receiving record labels. At step $j$ the desired product input and output vectors have equal norms of their projections in every eigenspace of the total velocity. Exchange each nonzero pair of normalized projections by a unitary swap, acting identically on the remainder. This preserves the full distribution of the sum and produces the required product output exactly. [The script](silent.py) checks varying sign weights, including a partially silent input. This construction allows a different unitary at each step and makes no claim to conserve the transverse directions or to implement the full contact dynamics.

The exclusion theorem is exact. Very small probabilities, imperfect charge conservation and approximate independence would require a stability estimate before drawing an experimental conclusion.
