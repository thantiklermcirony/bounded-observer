# What turns a set of binary controls into quantum bits?

**Daniel John Murray · Bounded Observer R396 · Main reconstruction argument · 29 December 2026**

[Guide](README.md) · [Proof of the speed estimate](SpeedTest.md) · [Small examples](controls.py) · [Results](controls.txt) · [Supporting Lean](Controls.lean)

Imagine a sealed device with several yes-or-no questions and several controls. It has a background motion of its own. Each control reverses one answer and leaves the other answers alone. A row of ordinary independent switches can do that. What distinguishes a pair of controls acting on **the same quantum degree of freedom** from controls acting on different ones?

There is a finite table of returns and flips that settles the matter in a precise model. At the least total mean-square strength capable of producing the required flips, the table forces the algebra of independent qubits. It also forces the unknown background to act entirely outside that algebra. Neither the dimension of the room, a list of subsystems, Pauli matrices, locality of the controls nor a spectrum of the drift is put into the proof.

**Important boundary.** We start after the finite matrix representation in the [founding work](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/THE_ONE_LAW.md). We assume a complex finite quantum realization, unitary evolution under a common drift, linear addition of static controls, a repeatable experimental preparation of full support and a specified way to ask an initial question. We characterize the minimum over realizations. No law saying nature minimizes that cost has been derived. We give a counterexample to inferring minimality from the table alone.

## 1. A finite experiment with no assigned sites

Use a common positive waiting time, absorbing its units into the generators. Write $D$ for an unknown Hermitian matrix of any finite size $d$. The controls are $m$ unknown Hermitian matrices $A_a$. Subtract their normalized traces so that identity terms never incur a charge. This does not change any probability. A setting with real coefficients $u_a$ uses
$$
 U(u)=\exp[-i(D+\sum_a u_a A_a)] .
$$
The cost convention is
$$
 K=\sum_{a=1}^m\tau(A_a^2),\qquad \tau(L)=\mathrm{Tr}(L)/d .
$$
This is the sum of squared root-mean-square spectral spreads in the chosen control units. The normalization fixes the amplitude of a single challenge at $\pi/2$. No cost is assigned here to the common drift or to building and reading the apparatus.

Question $a$ initially has effects $E_a,I-E_a$ with $0\le E_a\le I$. Begin with a faithful density matrix $\rho$. Ask the question, wait under the chosen setting, then ask the same question. The first measurement uses the positive square roots of the two effects (the Lüders instrument). For example, the probability of plus then minus is
$$
 \mathrm{Tr}\left[(I-E_a)U(u)\sqrt{E_a}\rho\sqrt{E_a}U(u)^\dagger\right].
$$
A return means the two recorded signs always agree. A flip means they always differ. Every row refers to fresh launches on the same device. The initial state need not be maximally mixed. It may vary by row if each has full support. No joint measurement of distinct questions is required.

First assign each unordered pair of different control labels a prediction, **together** or **separate**. These names refer only to the setting and outcome below. For the main case take $m=2n$ and a matching of $n$ together pairs. The remaining pairs are separate.

| Setting | Question | Required record |
|---|---|---|
| No added control | Each in turn | Return |
| $(\pi/2)A_a$ | $a$ | Flip |
| $(\pi/2)A_a$ | Each $b\ne a$ | Return |
| $(\pi/\sqrt 2)(A_a+A_b)$ for a together pair | $a$ | Return |
| $(\pi/2)(A_a+A_b)$ for a separate pair | $a$ | Flip |

Use either fixed ordering of the last two rows. The table contains $m+m^2+\binom m2$ setting-and-question tests. Weighting each positively, zero mean incorrect-record probability is equivalent to the entire ideal table. A finite sample of correct records alone cannot establish exact zero.

## 2. Minimum cost and equality

**Theorem.** For the matching table the minimum is $K=m$. In every minimizing realization, after a change of coordinates,

```math
 \mathcal H=(\mathbb C^2)^{\otimes n}\otimes\mathcal L,\qquad
 A_{2j-1}=X_j,\quad A_{2j}=Z_j,\quad D=I\otimes D_* .
```

Here pairs have been ordered consecutively, $X$ swaps two coordinates and $Z$ changes the sign of the second one. Identities are implicit. Equivalently, if each installed control has calibrated spectral half-width at most one, every perfect realization has this form. Indeed the variance of the spectrum about its mean is at most its mean square about the midpoint of its range, hence at most one.

**From records to operator identities.** Both forbidden histories in a return row have zero probability. Faithfulness makes their matrix amplitudes zero, since $`\|L\sqrt\rho\|_{\rm HS}=0`$ forces $L=0$. In the baseline row this gives

```math
 \sqrt{I-E_a}\,U_0\sqrt{E_a}=0.
```

The rank of $E_a$ is therefore at most the multiplicity of its eigenvalue one. There can be no intermediate eigenvalues. Write $Q_a=2E_a-I$. All returns and flips now mean exactly $Q_a U Q_a=U$ and $Q_a U Q_a=-U$, respectively, by the two forbidden blocks. This argument uses the prescribed instrument.

**From a flip to a minimum speed.** Fix a label, suppress its index, set $\lambda=\pi/2$ and put
$$
 y(v)=e^{ivD}e^{-iv(D+\lambda A)},\qquad a=y(1).
$$
The baseline commutes with $Q$ while the driven endpoint anticommutes. Thus $QaQ=-a$ and $\tau(a)=0$. In matrix space with $`\|L\|_2^2=\tau(L^\dagger L)`$, the path joins orthogonal unit vectors $I,a$ at constant squared speed $\lambda^2\tau(A^2)$.

Set $z(v)=I\cos(\lambda v)+a\sin(\lambda v)$, $w=y-z$. The endpoints of $w$ vanish. Integration by parts, $z''=-\lambda^2z$ and $`\|y\|_2=\|z\|_2=1`$ give

```math
 \lambda^2(\tau(A^2)-1)
 =\int_0^1(\|w'\|_2^2-\lambda^2\|w\|_2^2)\,dv
 \ge \tfrac34\int_0^1\|w'\|_2^2\,dv .
```

For the inequality expand each component in Dirichlet sine modes, whose squared frequencies start at $\pi^2$. This proves the lower bound and controls the integrated error in the velocity when the cost is nearly minimal.

At equality $y=z$. Evaluating the derivative at zero gives $a=-iA$ and unitarity gives $A^2=I$. Hence $y(v)=e^{-i\lambda v A}$. Its exact differential equation is $y'=-i\lambda e^{ivD}Ae^{-ivD}y$. Comparing derivatives gives $[D,A]=0$. Applying this to every single row at total cost $m$ proves
$$
 Q_a A_b Q_a=(-1)^{[a=b]}A_b .
 \tag{1}
$$
The drift cancels from all endpoint tests, even if it has arbitrarily large frequencies.

**Two controls at once.** Write $A=A_a,B=A_b$ and $C=(AB+BA)/2$. This Hermitian contraction commutes with both controls. By (1) a pair test requires $e^{-it(B-A)}=\pm e^{-it(B+A)}$. Taking Hermitian parts on each eigenspace of $C$ gives
$$
 \cos(t\sqrt{2-2c})=\pm\cos(t\sqrt{2+2c}).
$$

* Together, $t=\pi/\sqrt2$ and the sign is plus. The sum of the two arguments is at most $2\pi$, with equality only at $c=0$. Their absolute difference is strictly below $2\pi$. Equal cosines require $c=0$. Thus $AB=-BA$.
* Separate, $t=\pi/2$ and the sign is minus. The sum lies in $[\pi,\sqrt2\pi]$ and the absolute difference is at most $\pi$. Opposite cosines require sum or absolute difference $\pi$, hence $|c|=1$. Now $[A,B]^\dagger[A,B]=4(I-C^2)=0$.

The converses follow by exponentiating. The together pulse is $-I$ and the separate pulse is $-AB$. See [pair stability](Robust.md) for the effect of imperfect pair records with ideal single tests.

**Extraction.** Call the first pair $X,Z$ and let $P=(I+Z)/2$. The isometry $v\mapsto(Pv,PXv)$ has inverse $(u,w)\mapsto u+Xw$ on two copies of the positive eigenspace of $Z$. In these coordinates $X$ swaps and $Z$ changes the second sign. An operator commuting with both is the same operator on the two copies. Iterate on the remaining controls and the drift. [Lean](Controls.lean) checks this algebraic splitting, divisibility and the scalar commutant at minimum dimension under the stated sign relations. The inference of those relations from histories is a written proof.

To attain the bound take the specified $n$ pairs, $D=0$ and each question equal to its partner's control. The theorem predicts all subsequent static or piecewise control sequences on the extracted factors by ordinary two-level rotations, up to an independent evolution on $\mathcal L$. A question is the partner control times a sign on $\mathcal L$ by (1). That sign need only commute with the drift **endpoint**. For example, $X\otimes I,Z\otimes I$ admit the mutually commuting questions $Z\otimes Z,X\otimes X$. Time-dependent responses of the questions can still involve hidden motion.

## 3. A dimension rule for any graph

Place an edge between labels declared together. The adjacency matrix over the binary field has rank $2r$. Put $s=m-2r$. For **any** graph the minimum remains $m$. At that minimum the algebra of the controls and the allowed dimensions are
$$
 \bigoplus_{1}^{2^s} M_{2^r}(\mathbb C),\qquad
 d\in 2^{m-r}\mathbb N_{>0}.
$$
The multiplicities of all summands agree. With four controls, for example, zero edges require at least sixteen dimensions. Two disjoint edges require only four. It costs space to provide a separate reversible sign change for each independent commuting control.

**Proof.** The previous argument through the pair tests is unchanged. A word indexed by a binary vector is the ordered product of controls whose coordinates are one. Multiply by a phase if needed to obtain a Hermitian sign. Commuting two words costs exactly the sign given by the binary adjacency form. Each nonempty word is traceless since conjugating by the question for any included coordinate reverses it. The $2^m$ words are therefore orthonormal in normalized trace.

Pick two vectors with pairing one and split off their plane. Explicitly, add multiples of these vectors to every remaining vector to cancel its two pairings. Repeat until all remaining pairings vanish. This produces $r$ planes and $s$ null directions. The corresponding new words generate the original algebra, since the basis change is invertible and only scalar phases arise when multiplying. Each plane supplies one extracted qubit. The remaining $s$ signs are central. For any choice of their eigenvalues the joint projection is the product of $s$ factors $(I\pm Z_j)/2$. Every nonconstant term has trace zero. Each joint projection thus has rank $d/2^s$ and contains the $r$ qubits, proving the divisibility and equal multiplicities. Central projections separate the blocks, and products on the planes span their full matrix algebras.

Conversely use $r$ ordinary Pauli pairs and $s$ independent diagonal signs on $r+s$ qubits, reverse the basis change and rephase to Hermitian signs. Every desired linear sign change on words is implemented by a Pauli word on the planes and swaps of the diagonal signs. Indeed on each plane the two letters flip each other's sign, and on each null direction an extra swap flips that letter alone. This gives (1) in the original basis. Choose $D=0$ and replicate the construction for larger multiplicities. See the [finite enumeration](graph.txt).

## 4. What survives an attempt to fool the test?

A bank of independent commuting flips passes the baseline and every single-control trial. It fails the together test with probability $\sin^2(\pi/\sqrt2)$, about 0.633. This comparison addresses a particular classical construction. A controller free to recognize the experimental context and return answers from a lookup table can imitate any finite table.

Even within the assumed quantum dynamics, multiplying every ideal control by three passes every row. The cost rises to $9m$ and intermediate rotations change. A hidden sector with zero initial population can also evade all tests. The [direct histories](controls.txt) illustrate both failures. A different experiment using [additional timing and an intermediate question](Fringes.md) removes the strength premise, at the cost of stronger access to the initial state and timing.

This argument combines familiar ingredients. See [speed limits for implementing unitaries](https://arxiv.org/abs/2406.03964), [quasi-Clifford algebras of graphs](https://arxiv.org/abs/2105.08637) and [many-qubit self-testing](https://arxiv.org/abs/1610.03574). The last uses two players and entangled states. This experiment assumes a specific dynamical model of a single device. No priority or device-independent certification is claimed. The observed graph is still an input. Why a physical world should offer these controls, records or preparations remains open.
