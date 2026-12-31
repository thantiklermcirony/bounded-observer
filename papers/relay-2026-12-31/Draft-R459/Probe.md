# What an observer can recover through a quantum contact

**Daniel John Murray · Bounded Observer R459 · Written proof for review**

[Guide](README.md) · [Spin count](Boundary.md) · [Bell probe](gram.py) · [Hidden motion](drift.py) · [Prior work](Context.md)

## 1 · Inputs to the experiment

Take a visible register of dimension $d=2^p$ for $p$ calibrated qubits and a finite inaccessible system with unknown density $\rho>0$. Start every sequence with the same $\rho$ independent of the visible laboratory. Use the **same hidden system** for every step of a sequence. Set $\hbar=1$. For a time-independent finite Hamiltonian write

```math
 H=I\otimes H_E+\sum_{s\ne0}P_s\otimes B_s,\qquad
 B_s=\mathrm{tr}_{V}[(P_s\otimes I)H]/d .
```

Here $P_0=I$ and the $P_s$ are the Pauli strings orthonormal for normalized trace. At this step there is no locality assumption on $H$.

The observer can wait for a calibrated short duration, swap in half of a fresh maximally entangled pair, keep all outgoing halves and references coherently, and do joint state tomography. Each slot uses $2p$ qubits of joint record space, for $2pk$ qubits over $k$ slots without compression, plus control and readout resources. The clock, preparation, stability and ability to repeat the experiment are supplied. This exact identification argument assumes access to limiting coefficients from arbitrarily short waits. It is distinct from the finite [one-qubit decision](Test.md).

## 2 · A positive table of words

Write $U(t)=e^{-itH}=\sum_s P_s\otimes K_s(t)$. In the Bell basis $(P_s\otimes I)|\Phi\rangle$, a slot has hidden operator $K_s(t)$ for outcome label $s$. For a chronological word $w=(s_1,\ldots,s_k)$ set $K_w=K_{s_k}\cdots K_{s_1}$. The joint record density has row $v$, column $w$ equal to
$$
 \mathrm{tr}(\rho K_w^\dagger K_v).
$$
Tomography gives both quadratures. Reading only individual Bell labels would lose the off-diagonals. In [the numerical check](gram.txt) a direct simulation with fresh Bell pairs gives the same two-slot density as this product formula. A hidden reset between slots changes it.

Put $z=-it$. Then $K_s=z B_s+O(t^2)$ for $s\ne0$ and $K_0=I+z H_E+O(t^2)$. Insert identity labels to equalize word lengths and divide the relevant entries by $\bar z^{a} z^{b}$ for $a,b$ nonidentity labels on the two sides. The limit is the word Gram matrix
$$
 G(W,V)=\mathrm{tr}(\rho W^\dagger V).
$$
A scalar visible field or pair coefficient appears as a multiple of the identity operator. With a nontrivial hidden coefficient, its scalar part can differ from its expectation in the actual launch. [Boundary](Boundary.md) shows how to separate them in the spin model.

The matrix is positive on any finite list of words. Its null vectors are exactly the zero operator combinations since $\rho$ is faithful. Thus all linear relations, products, adjoints, and the state on the generated algebra are recovered. This is the operational meaning here of the positive return table used in the [programme's finite representation work](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean). The present experiment uses a possibly nontracial state. It does not assume that table supplies the physical multiplicities of a representation.

An exact stopping test starts with $I$, adds generators and extends a basis by left multiplication. At a plateau every longer word stays in the span. Gram systems determine the coordinates. This test requires no numerical rank tolerance in the mathematical limit. A singular launch permits false plateaus, as the hidden direction in [gram.py](gram.py) illustrates.

## 3 · Which hidden motion matters?

If a linear combination of same-length path operators has the expansion $L(t)=z^a W+O(t^{a+1})$, move a real identity-labelled slot from one end to the other and subtract. Then
$$
 K_0 L-L K_0=z^{a+1}[H_E,W]+O(t^{a+2}).
$$
The unknown correction to $L$ cancels at the required order. This is a linear combination of paths in the coherent record, not a demand for a controllable inverse of the unknown evolution. Concatenation gives products of leading terms. Padding by identity **labels** preserves the coefficient, even though the physical interaction still occurs. The adjoint of a commutator is the negative commutator of the adjoint. Hence all Gram entries are available for the unital star algebra

```math
 \mathcal A=\mathrm{alg}^*\{(\mathrm{ad}_{H_E})^n B_s:
     s\ne0,\ n\ge0\},\qquad \mathrm{ad}_{H_E}(X)=[H_E,X].
```

At each step close the current basis also under this commutator, products of basis elements and adjoints. A plateau now determines the derivation on the algebra and proves closure, with finitely many increases since the hidden space is finite. It need not certify the full hidden dimension. Identifying the smaller contact algebra of section 2 does not require this extension.

## 4 · Completeness of the description

Within this access model the labelled algebra, its state and the derivation are a complete invariant of visible experiments. Necessity follows from the extraction above. For sufficiency use the interaction picture with respect to $H_E$. At time $u$ the visible coupling to $P_s$ uses $`e^{iu\mathrm{ad}_{H_E}}B_s`$ in $\mathcal A$. Every controlled branch is obtained by time ordering, multiplications and linear combinations of these coefficients and the known external operations. The series converges in finite dimension. The final hidden unitary is common to branches of the same physical experiment and disappears in the trace. Probabilities are evaluations of the recovered state on these products. This includes references and adaptive visible operations on a common physical time line. It does not authorize superpositions of different total durations with independent hidden phase references.

Thus two descriptions with an isomorphism preserving the named operators, state, identity, product, star and derivation predict exactly the same records. An unobserved Hamiltonian acting on a decoupled spectator can change without any trace in them. Conversely, if the identified operators in a chosen representation generate the full hidden matrix algebra, the commutator action determines its generator up to a real scalar in that representation. A larger physical implementation may still include a spectator.

In [the two-hidden-qubit test](drift.txt), the specified contact frame spans enough directions that the linear commutator map has rank 15. Twenty four-slot paths give the Gram coordinates for the chosen basis and differences. The extrapolated traceless Hamiltonian has Frobenius error about $3.0\times10^{-6}$ at the last synthetic time. Restricting access to one hidden qubit leaves three missing directions at first order. An intervening hidden interaction can make a later record depend on one of those directions.

## 5 · Limits

An error in a raw matrix entry can be amplified by $|t|^{-(a+b)}$ when extracting an order-$`(a,b)`$ term. High derivative order, near dependence and small hidden eigenvalues are genuine obstacles. Without an independent lower bound on the relevant probabilities or singular gaps there is no claim of a uniform finite-sample procedure for the general problem. The resource counts above also leave open how to build and power this laboratory inside the same dynamics.
