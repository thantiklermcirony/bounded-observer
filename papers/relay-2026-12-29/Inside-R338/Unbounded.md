# Can the reader do without a frequency ceiling?

**Daniel John Murray · Bounded Observer · R338 · Exact finite alternative**

[Guide](README.md) · [Short-wait theorem](Return.md) · [Calculations](alias.py) · [Results](alias.txt)

Yes for a decision using ideal probabilities and exact timing. Robust inference still needs control of the unseen frequencies.

Suppose the system is finite dimensional with a fixed Hermitian generator $H$. There is no assumed bound on the eigenvalues or the dimension. As before use a normalized trace return including **all** levels. For any time $t$ write

$$
P(t)=|\mathrm{Tr}(e^{-itH})/D|^2.
$$

Choose three positive base times whose reciprocals are linearly independent over the rationals, for instance a common time unit times $1,1/\sqrt 2,1/\sqrt 3$. Independence follows by isolating a radical and squaring. At each base time $t$ ask whether the following two identities hold,

$$
P(2t)=(2P(t)-1)^2,\qquad P(3t)=P(t)(4P(t)-3)^2 .
$$

**Theorem.** All three tests pass exactly when the centered generator squares to a scalar. Nine return probabilities suffice. Two base times can be fooled even using **all** positive integer multiples of both, if each sequence is tested for the form of a balanced pair.

## Proof by looking at pairs of energies

For a scalar generator or equally populated energies $\mu\pm a$, the probability is $\cos^2(at)$. Double and triple angle identities prove necessity.

For sufficiency pick two independent uniform indices $j,k$, counting multiplicities. At a passing time set

$$
z=1-\cos(t(\lambda_j-\lambda_k)),\qquad u=1-P(t)=\mathbb E z.
$$

The characteristic function of the energy difference gives $\mathbb E\cos(nt(\lambda_j-\lambda_k))=P(nt)$. Expanding the two equations gives

$$
\mathbb E z^2=2u^2,\qquad \mathbb E z^3=4u^3,\qquad
\mathbb E[z(z-2u)^2]=0.
$$

Every term is nonnegative. Thus any two sampled phases on the unit circle are identical or have the same nonzero chord distance. Three distinct phases, if present, must form an equilateral triangle.

Suppose there were three distinct underlying energies. At each passing base time, two of their phases coincide or the three form such a triangle. In either case at least one of the three nonzero energy differences equals $2\pi$ times a nonzero rational divided by that time. The same difference cannot serve at two times since their ratio is irrational. Hence the three times use the three distinct pairs. But their oriented differences sum to zero, a forbidden rational relation among the reciprocals. This also rules out a repeated nonzero difference between two different pairs.

Only one or two energies remain. In the latter case some base time resolves the two phases, since simultaneous coincidence would give a rational ratio. At that time $u>0$, so the probability of unequal phases is exactly $1/2$ by $`z\in\{0,2u\}`$. If one energy has fraction $w$, this says $2w(1-w)=1/2$. Thus each has half the levels. The spectral theorem finishes the proof.

## What two time scales can miss

For any positive base times $s,t$ use four equally weighted levels with energies $\pm\pi/s\pm\pi/t$, all independent sign choices. The returns are

$$
P(x)=\cos^2(\pi x/s)\cos^2(\pi x/t).
$$

On multiples of either time the corresponding factor is one. Both sequences even fit the **same** pair, with $a=\pi/s+\pi/t$, yet the centered square has two distinct values. For irrational $s/t$ all four energies differ. For rationally related times, a scalar-valued sequence of ones can also be simulated by energies with a common phase period. This is a lower bound even for joint use of all returns on two such time grids. It makes no minimality claim for general measurement designs.

## The cost of an exact time

There is no uniform stability at unbounded frequencies. Given any finite list of durations and tolerance, arbitrarily large frequencies can have phases close to one at every duration. To see this, place the fractional parts of the vectors $n(t_1,\ldots,t_N)/(2\pi)$, for integers $0\le n\le Q^N$, into $Q^N$ equal boxes of the unit cube. Subtract any two in one box. The positive difference gives an integer frequency whose phases are within $2\pi/Q$ of a full turn modulo $2\pi$. As $Q$ increases either the differences become unbounded or a repeated difference gives an exact common period and all its multiples work. Appending such a frequency to three zero energies gives returns arbitrarily close to one and unbounded centered square defect.

## Can the frequency itself be recovered?

Yes, exactly in this idealization. Suppose two nonnegative half-splittings $a,b$ fit the three base returns. At each time $t$ one has $(a-b)t\in\pi\mathbb Z$ or $(a+b)t\in\pi\mathbb Z$. At least two times use the same alternative. Their irrational ratio forces that combination to vanish. In either case $a=b$. One may enumerate the inverse-cosine candidates of the first return in increasing order and compare them to the other two in exact real arithmetic. There is no uniform finite frequency cutoff for that search.

Repeat the nine-probability decision at the ten settings of [Return](Return.md). This certifies the **form** and uniquely specifies the centered squared dispersion of an affine three-control family from 90 ideal probabilities without a frequency ceiling. No finite-precision guarantee follows. The time grids, the exact probabilities, the affine promise and access to all levels are substantial inputs. A practical reconstruction benefits from the short-arc bound. The precision and range of a clock are physical resources.
