# Correcting the counters while keeping their relationship

**Daniel John Murray · Bounded Observer R542 · Finite transfers**

[Why the sum is selected](Relation.md) · [Matrices](relation.py) · [Transcript](relation.txt)

## 1. A correction that keeps the complete shared answer

Use [the three-ring preparations](Relation.md) on three wrong counters. Each counter may have either wrong offset, giving eight input words $b$. For each word the three messages $q$ and the two cyclic orders $s=A,B$ give six orthogonal launch states of bare energy zero. Both types of good triangle admit the same six logical states at energy zero.

Start with a blank register. Map every launch to the corresponding three good counters in the same logical state, together with a label $(b,q)$ in the register. Choose orthogonal labels at energy zero, distinct from the blank. This is an isometry $T$ on the 48-dimensional launch space. It is zero on the orthogonal complement. All images are orthogonal to all launches. The register needs exactly 25 states **if** it must distinguish all 24 combinations and the blank, with all labels available at this energy. Storing just $b$ uses nine such labels and preserves coherent superpositions of messages, while writing $q$ into a separate readable register dephases those superpositions when the register is discarded.

One time-independent Hamiltonian implements both the correction and the writing. With bare Hamiltonian $H_0$ and $\hbar=1$, use

$$
 H=H_0+i\Omega(T-T^\dagger).
$$

The extra term commutes with $H_0$. A launch $\psi$ evolves as $\cos(\Omega t)\psi+\sin(\Omega t)T\psi$. The ready event is a nonblank label. Whenever ready, both the recorded message and the corrected site sum are the input message. An initially good blank is untouched by the interaction. This is a code-space transfer, with arbitrary joint couplings and a degenerate archive. It makes no guarantee on other wrong states. A uniform long-time sample is ready half the time and the record is unwritten again at $\pi/\Omega$.

One can start with a single energy product $|0,1,2\rangle$ in mode indices. It equals the sum of the three $A_q$ divided by $\sqrt3$. Each ready label $q$ then has probability $1/3$ conditional on readiness and agrees perfectly with the corrected sum. This produces a correlation from a specified preparation and interaction. It does not establish a pre-existing definite value of $q$. Measuring a label is an added read operation. The archive commutes with the bare energy, while readiness does not commute with the active coupling.

## 2. When two readers lose their relationship

Keep the matched good spectrum $g=(2,-3,1)$ and the bad spectrum $e=(3,-2,-1)$. Use dimensionless energies in units $\lambda$. The two-ring input

$$
 |D_q\rangle=3^{-1/2}\sum_{m=0}^2 \omega^{qm}|m\rangle_{\rm bad}|1-m\rangle_{\rm good}
$$

has energy zero since $e_m=-g_{1-m}$. The site difference yields $q$ perfectly and each ring alone is maximally mixed. Give the repair a pure work eigenstate at $X\ge0$ with a nonnegative spectrum and arbitrarily many orthogonal spent labels. Require both final rings good, each marginal independent of the equiprobable $q$, and exact conservation. Read the two outputs without access to spent work. A joint repair may act on both rings.

| Read or constraint | Sharp success |
|---|---|
| Fixed simultaneous sites after joint repair | $2/3$ at every $X$ |
| Best joint measurement after joint repair | $2/3$ for $X<2$, then $1$ |
| Only the bad ring and work can interact, either read | $(3+2\sqrt2)/9$ for $X<3$, then $2/3$ |
| Joint repair, both singles still maximally mixed | Infeasible below 2. At $2\le X<3$ both reads achieve $5/9$. From 3 the joint read reaches 1 and the site read $2/3$. |

These optima allow a record of the message in the spent work unless explicitly stated. A joint design may use separate spent tags for each message and each spectral component. Any specified output density operators below supported on energies $E\le X$ and commuting with energy are realizable this way on the three launches. Purify in each block with tags at $X-E$, choose mutually orthogonal tags between messages and extend the orthogonal mapping inside the fixed energy space to a unitary. This can fix all good blank states. It supplies no universal correction for unrelated inputs.

**Proof for joint repair.** The output is stationary. Each two-good energy block is either a singleton or a swapped pair $|ij\rangle,|ji\rangle$. The squared projection of a product of two site kets onto any block is at most $2/9$. For equal priors, summing the largest weighted probability over nine site outcomes gives at most $2/3$. It is attained using the three phase states

$$
 |T_{ij,q}\rangle=(|ij\rangle+\omega^{(j-i)q}|ji\rangle)/\sqrt2
$$

on the pair $12$ at energy $-2$. All these phase states give the same site-difference success $2/3$.

Below $X=2$, the only occupied blocks can be $11$, $12/21$ and $10/01$. The one-body populations fix the weights of both swapped blocks since symbol 2 or 0 occurs only there. If a block has common trace $t$ and dimension $d$, the three unnormalized states there are each bounded by $tI$. Any three-outcome measurement contributes at most $td/3$ to success. This proves the joint bound. At $X=2$ take the two symmetric and antisymmetric combinations of $12,21$ and a third state mixing $11,22$ equally. All three supports are orthogonal with identical one-body states.

**If both single-ring states must remain maximally mixed**, below 2 each column 0 and 2 requires row 1, overfilling that row. Up to but excluding 3 the only additional allowed entry is $22$. Row and column sums force $01,10,22$ each to have weight $1/3$. A phase state of weight $2/3$ on $01,10$ plus $22$ of weight $1/3$ attains the block bound $5/9$. From 3 use three mutually orthogonal mixtures. The first gives weight $2/3$ to the symmetric pair $01$ and $1/3$ to $22$. The second gives $2/3$ to the symmetric pair $02$ and $1/3$ to $11$. The third mixes the three antisymmetric pairs equally. Each marginal is uniform. For the site optimum use an equal mixture of the phase states on all three distinct pairs for each $q$.

**If the good ring is a spectator**, write $p_{jk}$ for the common output populations with second index $k$. Its input partner was $m=1-k$, so columns sum to $1/3$, independent of $q$. Only swapped coherences can survive and their magnitudes are bounded by $\sqrt{p_{jk}p_{kj}}$. On each swapped block add this amount to both diagonal entries of the diagonal part. That matrix dominates all three states. Summing its trace against the effects bounds either success by

```math
 \frac13+\frac23\sum_{j<k}\sqrt{p_{jk}p_{kj}} .
```

Below 3 only $01$ and $12$ can be swapped. The sum is at most $\sqrt2/3$ by Cauchy–Schwarz and the column sums. Use $p_{10}=p_{12}=1/3$, $p_{01}=p_{21}=1/6$. At and above 3 the arithmetic mean bound gives $1/2$, attained with every off-diagonal population $1/6$. Send the bad input $1-k$ to good $j$ with amplitude $\sqrt{3p_{jk}}$ and a common spent tag for energy $X-g_j-g_k$. Different input columns are orthogonal since $g_k$ is distinct for each column. All surviving fringes align at site difference $q$, attaining both bounds.

**If the spent work itself must hide $q$**, equal work marginals force fixed energy-block weights. Hence the joint score is at most $2/3$ for any supply. At $X=0$ take the orthogonal rows $(+,+,+,+),(+,-,+,-),(+,+,-,-)$ divided by two on the four joint vectors $01,10$ with a common tag at energy 1 and $12,21$ with another tag at 2. They give identical work states and fixed individual marginals. The first and third reduced pairs coincide and the second is orthogonal to both. The same construction shifts all tag energies by $X$. Requiring equal work marginals for every coherent superposition is stronger and impossible. Polarization would make all off-diagonal partial traces onto work vanish. Project on any occupied work energy and on a work vector of positive probability there. The three conditional pair vectors would have to be nonzero and orthogonal in a space of dimension at most two.

## 3. Paying for a third reader

Attach an already good spare in its ground mode of energy $-3$ to $D_q$. To store the message in the ideal three-good sum with hidden pairs, its output must have energy zero by [the classification](Relation.md). Nonnegative spent energy therefore forces $X\ge3$. At 3 the map to $A_q$ with a common spent tag at zero conserves energy, keeps the three messages orthogonal and extends to a unitary. For $X<3$ the output total energy is strictly negative and the sum read is exactly uniform. An initially excited spare changes the price. This illustrates why the condition on the initial physical state matters.

The same distinction can survive exactly, be partly recoverable, or be unreadable, depending on allowed access to the second reader, the energy supply and the required form of the record. None of these transfers derives the energy spectrum or establishes that the carrier is alive.
