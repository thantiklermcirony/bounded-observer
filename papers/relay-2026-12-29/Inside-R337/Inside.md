# Can an observer made of the waves tell their speeds apart?

**Daniel John Murray · Bounded Observer · R337 · Mathematical draft for review**

[Guide](README.md) · [Why other tones fool one detector](Guards.md) · [Checks](Checks.md)

## 1. Claim

Two kinds of wave live on the same network. A contact can turn two excitations into one and write a mark. Can this apparatus record whether the long-wave speeds agree, with no outside pulse during the run?

**Yes in this family.** The experiment uses a finite time-independent Hamiltonian, a fixed preparation independent of the unknown ratio, a local conversion contact, a finite internal clock and a finite register. With one inspection at a uniformly unknown time in the first clock period, its error is below one percent under either promise

$$
R=1\qquad\text{or}\qquad |R-1|\ge 1/600 .
$$

Here $R>0$ is the long-wave face speed divided by the vertex speed. [Guards](Guards.md) handles alternative resonances. The [continuation counterexample](Continuation.md) breaks this inference as soon as certain longer-range couplings are allowed. The comparison requires very long coherence.

**Consequence.** Both kinds of world can contain an observer in the operational sense of an apparatus able to make and hold a comparison. Its preparation and interaction are supplied. Deriving the emergence, persistence or experiences of observers is a further problem.

## 2. A tone comparison with no ruler

Use the regular triangular torus of side three, with steps $(1,0),(0,1),(1,1)$ and their reverses. Let $B$ be its oriented edge-by-vertex difference matrix and $D$ its consistently oriented edge-by-face boundary matrix. In vertex, face and edge order the single-excitation generator is

```math
H_R=\begin{pmatrix}
0&0&B^t\\
0&0&\sqrt6 R D^t\\
B&\sqrt6 R D&0
\end{pmatrix}.
```

There are 9 vertices, 18 faces and 27 edges. This is the [R331 incidence model](https://github.com/thantiklermcirony/bounded-observer/blob/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/docs/relay327/Tones.md) in units of the vertex hopping frequency. Multiplying the entire Hamiltonian by a positive constant changes the time unit only.

Since $B^tD=0$, vertex and face launches access orthogonal invariant subspaces. Put $s=|1+e^{ix}+e^{i(x+y)}|$ for the two translation phases on the repeated grid. Summing the six vertex neighbours gives $B^tB$ eigenvalue $9-s^2$. The dual has two faces per cell, with three links between the sublattices. The eigenvalues of $D^tD$ are $3\pm s$. The ratio of positive acoustic frequencies is $\sqrt6 R/\sqrt{3+s}$ and tends to $R$ in every direction at zero. Speed is defined on the periodic continuation. The device uses only the small finite cell.

In that cell $x,y$ take values $0,\pm 2\pi/3$, giving $s=3,\sqrt3,0$ with counts $1,6,2$. Vertex launches see positive frequencies $\sqrt6,3$. Face launches see positive frequencies $R\sqrt{6\lambda}$.

| $\lambda$ | Multiplicity on faces | Positive frequency at equal speeds |
|---|---:|---:|
| $6$ | 1 | $6$ |
| $3+\sqrt3$ | 6 | $\sqrt{18+6\sqrt3}$ |
| $3$ | 4 | $\sqrt{18}$ |
| $3-\sqrt3$ | 6 | $\sqrt{18-6\sqrt3}$ |

Every nonzero mode has half its squared norm on the initiating sector and half on edges, using the singular vectors of the corresponding block. Negative frequencies and zero modes are included in the estimates.

Fix a vertex $i$ and an incident face $f$. The positive vertex eigenspace at 3 has projector diagonal $2/(2\cdot9)=1/9$ at each vertex. Use the normalized projection of $|i\rangle$ into that **vertex-generated** space as the pulse $v$. It is the same vector for every $R$, including at a degeneracy between the two sectors. It can be specified by the vertex Laplacian and $B$ alone. Preparing this coherent state across the small cell is an assumption. The face eigenspace at the top positive face frequency has projector diagonal $1/(2\cdot18)=1/36$ on each face. These diagonals follow by symmetry and the half-weight rule.

Launch two distinguishable pulses $A=v\otimes v$ with total energy 6. The face tone at $6R$ matches that energy when $R=1$. The contact overlaps with $A$ by $1/9$ and with the top face state by $1/6$. Their product $1/54$ calibrates the clock.

## 3. The register and clock

Let $d=512$. On the $d$ equally weighted numbers $x_k=-1+2k/(d-1)$, orthonormalize $1,x,\ldots,x^{d-1}$ with positive leading coefficients. Multiplication by $x$ in this basis gives a real symmetric matrix $J$. Its diagonal vanishes by reflection symmetry. Its only nonzero entries are positive nearest-neighbour hoppings $q_j=J_{j+1,j}$, by degree, orthogonality and the leading coefficients. Its norm is one. State zero has equal spectral weights $1/d$ because the constant polynomial is one.

Use a small coupling $\epsilon=10^{-9}$. A reference register can evolve under $H_c=\epsilon J/54$, starting at label zero. Its period up to phase is

$$
T=54\pi(d-1)/\epsilon.
$$

At times $mT/d$ for $`0\le m<d`$ its states are mutually orthogonal by the finite geometric sum. They form an internal time basis. A counter with this calibration has a finite phase range, and it cannot supply a count of how many complete periods have elapsed.

Write $c(t)=\langle0|e^{-itH_c}|0\rangle$. Averaging over any interval of length $T$ removes the cross terms, giving $\langle|c|^2\rangle=1/d$. Moreover, starting in any vector $w$ in this register, the mean probability at zero is $`\|w\|^2/d`$. For a launch tested against itself the residual return is minimized by these uniform weights among $d$ orthogonal frequencies, since $\sum w_k^2-1/d=\sum(w_k-1/d)^2$ for normalized probability weights. [Mean.lean](Mean.lean) checks the weight argument.

## 4. One time-independent device

Label zero holds the two-pulse space. Each label $1,\ldots,d-1$ holds one pulse. The dimension of one register with its wave space is $54^2+(d-1)54=30510$. At zero the free Hamiltonian $K_0$ is $H_R\otimes I+I\otimes H_R$. At each other label it is $H_R$. Put $u=|f\rangle$ for the primary port. In [Guards](Guards.md) a two-face contact replaces $u$. Use

$$
K=K_0+\epsilon V,\quad
V=q_0|1,u\rangle\langle 0,i i|+
\frac23\sum_{j=1}^{d-2}q_j |j+1,u\rangle\langle j,u|+\text{adjoints}.
$$

The first hop annihilates two pulses at $i$ and creates one at the adjacent face, or reverses this event. The subsequent hops require the pulse at the contact. There is no lookup of a predicted speed. A literal mark bit may be flipped on both directions of the first hop. From a blank bit this gives an isometric copy of the same evolution with the bit set exactly at labels above zero. This is a local memory attached to the contact, with degenerate bare energies. The bit can be unmarked. A second blank bit flipped alongside the first would give a second copy of the same mark, with a correspondingly stronger assumed contact.

The Hamiltonian is Hermitian, the total energy is conserved and the expectation at launch is 6 per device. The launch has energy spread $`\epsilon q_0\|u\|/9`$ for that full Hamiltonian. This accounts for back reaction and includes the interaction energy. It supplies no cost estimate for preparing the state or restoring blanks. The two-pulse sector is finite, and negative eigenvalues are allowed. A common additive energy shift on the whole device is harmless. Independent shifts for different particle counts would change the resonance.

The comparison is about the **free propagation law** measured by a contact on a finite sample. Adding this Hamiltonian throughout an infinite medium could change the bulk waves. The result does not assert that the fully interacting spectrum is unchanged.

## 5. Bound all the other modes

Use only the invariant space generated by the launch and the contact vectors under the free blocks. On the two-pulse side these are sums of vertex frequencies from $0,\pm\sqrt6,\pm3$. Only the normalized projection $A$ of $|ii\rangle$ at energy 6 is reached in that eigenspace. No assumption of a nondegenerate full spectrum is needed. On each one-pulse label keep one normalized projection of $u$ at each frequency that it sees. The orthogonal complements are never reached.

The norm of $V$ is at most 2 for every contact below. Indeed the off-diagonal block norms are at most $2q_j$, so the absolute quadratic form is bounded by twice that of $J$ on the vector of component norms. At all times the full state satisfies

```math
\|(K_0-6)\psi(t)\|\le
\|(K-6)\psi(0)\|+\epsilon\|V\|\le(2+2/9)\epsilon .
```

This uses conservation of the norm of the energy residual. If the excluded free modes are at least $1/2$ away from 6, their combined norm is below $\eta=5\epsilon$ at every instant. Write $P$ for the retained projection and $Q=1-P$. Starting at any time $t_0$ compare $P\psi$ with evolution by $PKP$ on that subspace from $P\psi(t_0)$. The forcing term in the difference equation is $\epsilon PVQ\psi$. Unitary evolution and integration give

```math
\|P\psi(t_0+t)-e^{-itPKP}P\psi(t_0)\|
\le 2\epsilon\,t\,\eta\le\delta=0.00087
\qquad (0\le t\le T).
```

The last numerical bound uses $\pi<22/7$. Here and below a register event is a sum of complete label projections and commutes with $P$. The error in its probability is at most $2\delta+\eta^2$.

## 6. How long the mark lasts

At $R=1$ retain $A$ and the energy-6 face component on each nonzero label of the primary device. The closest other free energy is separated by at least $3-\sqrt6>1/2$ in the accessible space. The retained Hamiltonian is exactly $6I+H_c$. The first transition uses the product $1/54$. For the later transitions $(2/3)(1/6)^2=1/54$ gives the same multiplier.

The probability of staying blank in the primary register, averaged over **any** interval of length $T$ since launch, is at most

$$
(1/\sqrt d+\delta)^2+\eta^2.
$$

Indeed the root component of the comparison vector has root-mean-square at most $1/\sqrt d$ by Section 3. Use the triangle inequality in mean square plus the excluded probability. In the middle half of the **first** period the ideal root amplitude is bounded by $\sqrt2/d$, from the geometric sum. Replace $1/\sqrt d$ by $\sqrt2/d$ there for a pointwise bound. The readout has a broad window. It is reversible and will not keep a permanent mark.

For comparison, if $R=1/2$, every face energy is at most 3. The total probability of a mark is at most $((2+2/9)\epsilon/3)^2$ at all times by the same energy-residual inequality. The observer can thus distinguish these two worlds using a fixed apparatus. Other ratios require [additional checks](Guards.md).
