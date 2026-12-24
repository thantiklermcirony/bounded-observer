[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R119/Offset/Pulse.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# A clock can carry the phase and still defeat the coupling

[Overview](../README.md) · [Accuracy with uniform exchanges](Many.md) · [Calculation](../../../../papers/records-2026-12-25/Inside-R119/Offset/pulse.py) · [Output](../../../../papers/records-2026-12-25/Inside-R119/Offset/pulse.txt)

An energy ladder supplies a phase standard. Translating its preparation upward preserves every relative phase and every overlap with a translated copy. Even so, one common family of energy-conserving interactions **cannot guarantee any advantage over guessing** at arbitrarily high placements. This is a restriction on the available Hamiltonians. It disappears on a finite specified range if the degree of the interaction is unconstrained.

## 1. The distinction in one experiment

For a ladder annihilation operator $a$, $`a|n\rangle=\sqrt n\,|n-1\rangle`$. In a resonant exchange with a two-level signal, sector $n$ therefore rotates by a pulse area proportional to $\sqrt n$. The [constant exchange construction](Return.md) uses instead $S|n\rangle=|n-1\rangle$ for $n>0$ and $S|0\rangle=0$. The extra factor is the inverse square root of the number operator on its positive subspace. This shift is related to the energy translations used by [Åberg](https://arxiv.org/abs/1304.1060).

For an exact finite example use clock $(|n-1\rangle+|n\rangle)/\sqrt2$ and sign qubit $(|0\rangle\pm|1\rangle)/\sqrt2$. Rotate the pair $|0,n\rangle,|1,n-1\rangle$ by angle $\tau\sqrt n$ toward the ground outcome for plus. Read the signal energy. The extreme sectors cannot distinguish the signs. For equal priors the success is
$$
           P_n=\tfrac12+\tfrac14\sin(2\tau\sqrt n).
$$
At $\tau=\pi/4$, placements $n=1,4,9$ give 75%, 50%, 25% respectively. A normalized exchange of strength one gives 75% at all three. An apparatus able to swap the meanings of its two answers can improve 25% but cannot extract anything at the middle setting from this readout. One example by itself cannot exclude a more elaborate pulse sequence. The next result addresses that objection.

## 2. What counts as a fixed polynomial reader?

Use one harmonic ladder and a finite internal system consisting of the signals, a pointer and other finite ancillary states. Internal excitation $R$ has integer eigenvalues. The conserved charge is $Q=a^\dagger a+R$. An initial ancillary state commutes with its excitation. Within an excitation it can be arbitrary. The independent clock has a fixed finite profile and is translated up by $q$ without other changes. Either of the equally likely signal preparations is obtained from the other by conjugation with its excitation parity. All $N$ equal signs of [the copy experiment](Many.md) have this property.

Allow any fixed finite sequence of finite-duration pulses. In each pulse the Hamiltonian is a finite Hermitian matrix polynomial in $a,a^\dagger$ with constant internal matrix coefficients, preserving $Q$. The free evolution can be included. Durations and coefficients can vary between pulses and are independent of placement. Sectorwise Hermitian blocks define the evolution unambiguously. Requiring a lower energy bound only narrows the class. For example, a sufficiently large polynomial in $Q$ can raise the sector floors without changing the invariant readout.

At the end allow any measurement commuting with both $Q$ and internal parity $Z=(-1)^R$. Reading a degenerate pointer, the oscillator number, or a joint classical function of these qualifies. A terminal measurement able to compare opposite parity directions inside a sector would already supply the missing measurement interaction. The finite pointer assumption alone would not justify allowing that final operation free of charge.

**Theorem.** For every such reader and finite clock profile there are arbitrarily high placements, common to all its pulses, at which the two accessible output distributions approach each other in total variation. Thus its infimum sign success is at most one half, even with an optimal relabelling of the terminal records at each placement. The best worst-case value in this class is exactly one half. The same argument covers any fixed finite collection of readers or profiles with the stated resources.

## 3. Proof

**Signed square root.** Restrict to placements $q=l^2$ for positive integers $l$. There are only finitely many total energies $l^2+k$ for the full input, with the offsets $k$ independent of $l$. For large $l$, identify each such sector with the whole internal space by pairing excitation $r$ with occupation $l^2+k-r$. Within a polynomial word every raising or lowering contributes a factor $\sqrt{l^2+c}$ with an integer $c$ independent of $l$. Continue that factor at infinity as
$$
              z\sqrt{1+c/z^2},\qquad z\ \text{real},\quad |z|\ \text{large}.
$$
Its value at $-l$ is the negative of the physical factor at $l$. A charge-preserving matrix element from $r$ to $r'$ contains an even number of ladder factors for equal parities and an odd number otherwise. Hence every continued pulse satisfies
$$
          H_k(-z)=Z H_k(z) Z .
$$
Here and below $Z$ acts on the internal space in the sector identification. One may first discard all monomials of nonzero net charge by averaging over common phase rotations. Hermiticity holds on the real branches by the same word formula and parity identity.

**Analytic diagonalization.** Put $w=1/z$ and choose an integer $d$ at least the degree of the pulse. The matrix $w^d H_k(1/w)$ is analytic near zero and Hermitian for real $w$. The one-real-parameter eigenvalue theorem gives an analytic unitary basis and real analytic eigenvalues through zero, including degeneracies. See [Rellich's theorem as stated by Barbarino and Noferini, Theorem 1.1](https://arxiv.org/pdf/2211.15539#page=2). Thus for each pulse of duration $t$, in a basis tending to the same limit as $z\to\pm\infty$, the phase divided by $2\pi$ on each eigenvector is
$$
           t\lambda(z)/(2\pi)=P(z)+c_0+O(1/|z|),
$$
where $P$ is a real polynomial with no constant term. The sign of the continuation matters. Diagonalizing independently in order of increasing energy at positive and negative infinity would obscure this relation.

**Simultaneous recurrence.** For finitely many such polynomials there are arbitrarily large positive integers $l$ on which every $P(l)$ and $P(-l)$ tends to zero modulo one. To see it, choose a rational basis $1,\beta_1,\ldots,\beta_s$ for the rational span of one and all coefficients. Multiply the input integer by a common denominator $D$. Each polynomial at $\pm D n$ is now an integer polynomial plus integer combinations of $\beta_j n^a$ for positive $a$. These coordinates are jointly equidistributed modulo one. Every nonzero integer character gives a polynomial with at least one irrational nonconstant coefficient by rational independence, so the Weyl criterion and [Weyl polynomial equidistribution](https://arxiv.org/abs/2201.07138) apply. Visit successively smaller boxes about zero at increasing integers. If the coefficients are rational there is nothing left to approximate.

**Loss of the sign.** Along that subsequence, both $e^{-itH_k(l)}$ and $e^{-itH_k(-l)}$ converge to the same unitary, since only the identical constant eigenphases and limiting basis remain. The parity identity forces the limit to commute with $Z$. The same holds for the finite product, jointly on all occupied sectors. Dephasing the input in $Q$ changes no terminal probabilities. The two inputs in these blocks are related by $Z$ since the other internal ancillas are stationary. Their final probabilities for every parity-preserving effect therefore differ by a quantity tending uniformly to zero. For example the trace distance between an evolved state and its limiting evolution is at most the norm difference of the two unitaries. This also controls arbitrary classical processing of the final pointer. A reader ignoring the input guesses with probability one half.

## 4. How to escape and what remains testable

On any **finite** known set of occupations, interpolate a real polynomial $f$ with $f(n)=1/\sqrt n$ on the required positive integers. Then $a f(a^\dagger a)$ and its adjoint implement the normalized shift on all the indicated edges. Include all intermediate occupations visited by the sequence. A polynomial in $Q$ can stabilize unused sectors. This construction may require a high degree and precise coefficients. Hence the theorem is not a universal failure prediction for a given finite laboratory.

A nonpolynomial coupling, a continuously modulated control outside the finite pulse model, a duration chosen from a measured level, a second phase standard, or a specially prepared internal resource may change the conclusion. Some such changes have substantial resource costs. The proof does not bound them all. In particular an apparatus that first records the exact number may destroy precisely the adjacent coherence it needs.

The claim concerns uniform success at all placements for each fixed apparatus. It does not permit exchanging the limits of increasing allowed placement and increasing hardware complexity. The exact three-setting example above is a finite prediction only for its single specified pulse. The general recurrence has no useful laboratory time or energy cutoff in this proof. No experimental observations are claimed.
