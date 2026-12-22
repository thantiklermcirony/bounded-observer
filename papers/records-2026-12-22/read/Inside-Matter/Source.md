[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Matter/Source.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can the proposed matter supply the source and the recorder?

[The two spectra](../Collective/Rival.md) · [Earlier electric reader](../Reference/Record.md) · [Phase-independent comparison](../Internal-Paths/Channel.md) · [Recalculate](../../collection/Inside-Matter/source.py) · [Output](../../collection/Inside-Matter/source.txt)

**Yes at the level of representations.** Both candidate spectra already contain a colour carrier, the partner needed for an ordinary charged mass and a colourless charged species that can supply a neutral pair. Under explicit assumptions about the accessible modes, a local conversion between two kinds of neutral pair gives a second way to read the colour multiplicity. It works even with no loop. A hidden multiplicity can defeat it. A loop and an idle reference resolve that particular ambiguity in the vacuum model below.

## 1. Follow the fields through the weak vacuum

Take $G_n=S(U(n)\times U(2))$, with defining blocks $U,V$, $n=3$ or 2, and $t=\det V=(\det U)^{-1}$. A star denotes the dual representation. Use the ordinary exterior-algebra family at three colours and the two-colour family specified in [the earlier comparison](../Collective/Rival.md). Call the weak scalar $v\in V$.

| Role | Three colours | Two colours |
|---|---|---|
| $A$, the colour probe | $`U^*=\Lambda^2 U\otimes\Lambda^2 V`$ | $U=t^{-1}(U\otimes\Lambda^2 V)$ |
| $B$, weak dual | $`V^*=\Lambda^3 U\otimes V`$ | $`V^*=t^{-1}V`$ |
| $`C=A^*\otimes V`$ | $U\otimes V$ | $tU\otimes V$ |
| $D$, the determinant | $t$ | $t$ twice |
| Other weak-singlet colour carrier | $t^{-1}A=\Lambda^2 U$ | $t^{-1}A=t^{-1}U$ |

All entries are genuine representations of the stated group. In particular $`U^*=tU`$ for the two-dimensional block by the alternating form. Replacing a dual by an unshifted defining doublet on the strength of the simple $SU(2)$ symmetry alone would lose the determinant. These decompositions use the actual group, including its quotient. The lists of left-handed Weyl components in one copy are

$$
A+B+C+t^{-1}A+D+1
\quad\text{and}\quad
A+B+C+t^{-1}A+2D+1+t^2+t^{-1}B
$$

respectively, with the ordinary neutral singlet optional. [The check](../../collection/Inside-Matter/source.py) expands all exterior weights modulo the common determinant relation and compares these characters, including multiplicities. It also checks linear, cubic and the two mixed abelian anomaly sums. It introduces no new Weyl fields. The global anomaly arguments and their spin assumptions are those of the [earlier analysis](../Collective/Rival.md), not an inference from those four sums. The distinction between local and global cancellation for group quotients is discussed by [Davighi, Gripaios and Lohitsiri](https://arxiv.org/abs/1910.11277).

Choose the second basis vector as the direction of $v$. Its stabilizer is

```math
H_n=\{(U,\mathrm{diag}((\det U)^{-1},1))\}\simeq U(n).
```

Consequently $`B|_H=t^{-1}\oplus 1`$ and $`C|_H=tA^*\oplus A^*`$. Gauge-invariant Yukawa terms include $`A\,C\,v^\dagger`$, $`(t^{-1}A)\,(C\wedge v)`$ in the weak indices and $`D\,(B\wedge v^\dagger)`$, with the two spinors contracted in each term. The first pairs $A$ with $`A^*`$ in the vacuum. The second pairs $t^{-1}A$ with its dual. The third pairs one $D$ with the charged component of $B$. These terms are allowed. A nonzero mass requires a nonzero coupling. The [full two-colour mass construction](../Collective/Rival.md) accounts for the remaining components.

On the electric subgroup $U=e^{-i\theta/n}I_n$ and $V=\mathrm{diag}(e^{i\theta},1)$, $A$ has charge $+1/3$ for three colours and $-1/2$ for two. $D$ has charge $+1$ in both. An individual colour carrier in this list is charged. A carrier and its antiparticle have opposite charges. They give a neutral source with a singlet in $`A\otimes A^*`$, using the particle and antiparticle modes of one Dirac species. Counting that antiparticle as a further independent Weyl multiplet would be an error. Before breaking, modes of a Weyl field and its antiparticle still transform dually, but a bare Dirac mass for $A$ has not been supplied.

This establishes availability for the **specified two families**. The broader [signed classification](../Reference/Classification.md) concerns net weights and can allow different actual spectra. No assumption of asymptotic free coloured particles, a weakly interacting vacuum, mass degeneracy or absence of confinement follows from this table.

## 2. A neutral interface at a site

Use one selected orbital, spin and flavour mode for each of two opposite charges. Let $a_i^\dagger,b_i^\dagger$ create the carrier and its antiparticle, $i=1,\dots,n$. In the empty sector

$$
K_+=\sum_i a_i^\dagger b_i^\dagger,\qquad
|\Omega_A\rangle=\frac{K_+|0\rangle}{\sqrt n}.
$$

Unitarity gives $`\sum_i U_{ji}\overline{U}_{ki}=\delta_{jk}`$ in the carrier representation. The pair operator is a gauge singlet, even in the fermions. In the one-pair sector the projector $K_+K_-/n$, $K_-=K_+^\dagger$, measures the singlet. Acting on the carrier by any unitary $W$ around a closed loop gives return amplitude $\mathrm{tr}(W)/n$. Its squared modulus can be read without choosing a phase. A charge displaced from its partner needs a gauge dressing. Transport along a chain of links attaches exactly the ordered product whose endpoint transformations cancel those of the two sources. See [Heinzl et al. on trial states for separated sources](https://arxiv.org/abs/0709.3486). Spatially separated bare colour kets do not supply this construction.

One can address the singlet without setting a coupling proportional to $1/\sqrt n$ by calibrating against an identity trip. A neutral $D$ pair is converted into the $A$ pair by an invariant vertex $gK_+d c+\mathrm{h.c.}$, with $c,d$ the colourless particle and antiparticle annihilators. The inverse vertex can deposit a mark in a different, initially empty, colourless pair mode. This uses a local quartic effective interaction chosen for the model. Ordinary lepton annihilation to hadrons [has experimental precedent](https://arxiv.org/abs/0706.2813). It does not establish the ideal mode-selected interaction or a readable storage device.

Suppose a finite path of clock or orbital positions admits just one shortest sequence from the input pair to the output pair. Its $L$ hops between conversion vertices transport the carrier once around the loop. Keep the partner fixed. The output is orthogonal to the input even though both are singlets. Require distinct entry and exit modes so there is no direct conversion shortcut. The first nonzero *possible* term of the output amplitude occurs at order $m=L+2$ in elapsed time $h$:

```math
\frac{(-ih)^m}{m!}\,g_{\rm in}g_{\rm out}\Big(\prod_{\ell=1}^L J_\ell\Big)
\mathrm{tr}(W).
```

Indeed the two vertices give the unnormalized singlet contraction. Any diagonal energy insertion costs an extra step. This argument assumes a finite Hamiltonian or a prepared vector in the required power domains, a final position measurement and matched branch-independent hopping scalars. It remains valid at leading order in the presence of an electric energy preserving position and the pair sectors. For a quantum gauge field the trace acts by multiplication on its wavefunction. The ratio of output probabilities to a matched identity route therefore tends to $\mathbb E|\mathrm{tr}(W)/n|^2$. Backtracking supplies a reference on an even route with the same number of hops. A spectator pair tensor $G$ multiplies the unnormalized contraction by $\mathrm{tr}(GG^\dagger)$ if spectator transport is trivial and the two vertices are matched. The factor cancels even for unequal spectator weights.

In the electric vacuum with Haar holonomy this gives $1/n^2$. To see this, average $W|i\rangle\langle j|W^\dagger$. The average is scalar by irreducibility and its trace is $\delta_{ij}$, hence it equals $\delta_{ij}I/n$. Summing the corresponding diagonal products gives $`\mathbb E|\mathrm{tr}\,W|^2=1`$. The [finite test](../../collection/Inside-Matter/source.txt) uses the $n^2$ shift and phase matrices, only one of which has nonzero trace. This checks the same second moment. The chosen vacuum law and the cost of resolving probabilities of order $h^{2m}$ matter. Exact cancellation in a ratio does not ensure that a finite experiment can collect enough marks.

## 3. A Pauli test with no loop

The same interface has a second consequence. A singlet pair cannot be treated as an unrestricted boson. Each $a_i^\dagger b_i^\dagger$ squares to zero and different pair creation terms commute. Thus

```math
\|K_+^k|0\rangle\|^2=(k!)^2\binom nk,\qquad
K_+|k\rangle=\sqrt{(n-k)(k+1)}\,|k+1\rangle
```

for normalized states with $k$ pairs. The first identity counts distinct occupied subsets. The second is the ratio of successive norms. It is the flat-weight instance of [composite-pair blocking](https://arxiv.org/abs/1310.8488). In particular two identical pairs in the same orbital and spin modes occupy the antisymmetric two-carrier colour sector and its dual. To access both symmetric and antisymmetric sectors in two simultaneous transports one must supply distinguishable modes or compensate by another degree of freedom.

Take $m$ orthogonal colourless pair slots. Write $J_+=\sum_{s=1}^m c_s^\dagger d_s^\dagger$ and start with every slot occupied and the colour modes empty. The slots can be distinct orbital labels of one species. Let $J_-=J_+^\dagger$ and use the autonomous Hamiltonian

$$
H=H_0+gK_+J_-+\bar gK_-J_+.
$$

$H_0$ preserves the pair counts. It may include detuning and interactions. The total Hamiltonian conserves energy. The conversion separately conserves the assigned bare energy only at resonance. No empty classical memory is created. The initial occupied source and the number readout are resources.

Observe the number $k$ of emptied colourless slots. On the symmetric ladders the forward coupling is $g(k+1)\sqrt{(n-k)(m-k)}$. Whenever the other terms preserve these ladders the full evolution reduces to a tridiagonal matrix. For the leading coefficient only preservation of counts is needed because no term of $H_0$ can help empty $k$ slots in $k$ factors. For fixed $k\le\min(n,m)$ and finite dynamics,

```math
P_k(h)=(n)_k(m)_k|gh|^{2k}+O(h^{2k+1}),\qquad
\lim_{h\to0}\frac{P_2(h)}{P_1(h)^2}
=\frac{(n-1)(m-1)}{nm},
```

where $`(s)_k=s(s-1)\cdots(s-k+1)`$ and $g\ne0$. The mark here means a **net** occupancy at the measurement time. It is reversible. The three-slot results are

| Colour modes | Limiting ratio | All three slots empty |
|---|---:|---|
| 2 | $1/3$ | Impossible at every time |
| 3 | $4/9$ | $36|gh|^6+O(h^7)$ |

Two slots suffice for the ratio. Three slots give a one-sided exclusion by counting. Under exact mode isolation a single observed triple rules out two colour modes. Failure to see a triple in a finite sample does not select two colours. At $H_0=0$, $g=1$, $h=0.3$, the [full fermion calculation](../../collection/Inside-Matter/source.txt) gives about 1.93% triple probability in the three-colour model. The ratio at that time is far from the limiting value. The script computes the full occupation-state actions with fermion signs before comparing to the reduced couplings and uses a 50-term exponential series. In the tested three-slot sectors $`\|Hh\|\le 2.1`$ on the reachable ladder by the largest row sum. The omitted operator tail is bounded by $e^{2.1}2.1^{51}/51!$ before roundoff.

## 4. The hidden multiplicity counterexample

The test counts independent available modes. If $d$ spectator modes per colour have identical access, replace $n$ by $nd$. With equal couplings, matched count energies and the same colourless slots, **three colours with two spectators and two colours with three spectators give identical population histories in this apparatus**. The reduced Hamiltonians are identical. Even arbitrarily many repetitions cannot separate them by those marks. This is why the six-dimensional common carrier in [the two-use experiment](../Internal-Paths/Channel.md) is an important control.

With a justified bound $1\le d\le2$, a five-slot battery gives possible maxima $`\{2,4\}`$ for two colours and $`\{3,5\}`$ for three. The maxima here refer to the support over accessible times. They require all active modes to be coupled and no leakage. Unresolved spins, additional flavours, unobserved orbital excitations, annihilation into other channels or a detector with uncounted losses can erase the inference. Relative phases around a loop, visibility of a singlet and Pauli capacity are three distinct pieces of information.

The source construction closes the representation and statistics question inside these models. It does not derive a particular gauge group, a resonant interaction strength, confinement dynamics, spatial localization, the preparation history or the lifetime of the readout from observer axioms.
