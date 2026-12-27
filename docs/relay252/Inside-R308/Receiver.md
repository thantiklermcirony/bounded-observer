[Reading edition](../README.md) · [R308 overview](../R308.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R308/Receiver.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R308/index.html)

# What reaches a finite reader?

Daniel John Murray · R308 · 27 December 2026 UTC · [Guide](README.md) · [Clock test](Timing.md) · [Calculation](../../../papers/relay-2026-12-28/Inside-R308/receiver.py)

An observer tracks a mode of a free fermion field. Other modes can be occupied, correlated and unknown. A clock and a set of contact sites determine an ordinary one-particle transfer matrix. What probability of recovering a quantum state does that matrix actually imply?

**Result.** Under the preparation and access rule below, one number gives two operational optima. If the fraction of the input mode norm squared in accessible outputs is $\eta$, the largest probability gap for two occupation settings is $\eta$. The best probability of recovering its half of a Bell pair is

```math
 F_*=(1+\sqrt{\eta})^2/4 .
```

The same matched output mode attains both. Arbitrary collective processing cannot improve them. In particular a field in a different background can change raw detector counts without changing either calibrated test.

## 1 · Preparation, signs and access

Use a finite complex one-particle space. Its fermionic Fock space has dimension $2^n$ for $n$ modes. Annihilation and creation operators satisfy $`\{a_u,a_w^\dagger\}=\langle u,w\rangle I`$ and $`\{a_u,a_w\}=0`$. A particle-number-preserving one-particle unitary acts on every exterior power. We allow any number of such steps, including swaps with prepared auxiliary modes. The whole network is one such unitary.

One input mode is designated. Its occupancy carries a bit, or its two levels are correlated with a spectator in a normalized Bell state. The other modes start in an arbitrary **parity-even density operator independent of that pair**. This means commuting with parity and permits a filled sea, as well as mixtures of even and odd particle numbers. The symbol for the input mode will also denote its propagated vector $u$ of norm one.

Use the occupation tensor convention with the input first, then at the exit all the accessible output modes first, with the known fermionic exchange signs. A fixed external reference precedes everything and never interacts. A Bell pair of empty and occupied alternatives can have even total parity. With a fixed number convention, use the one-particle Bell pair instead and interchange the reference labels. No isolated odd expectation is required. An actual experiment needs the correct fermionic swaps and a joint test with the retained reference. A spin swap without its double-occupation sign implements a different network.

Let $P$ be the accessible output projection in one-particle space. Put $`\eta=\|Pu\|^2`$ and $w=Pu/\sqrt\eta$ when nonzero. The observer sees the modes in $P$ and independent apparatus. It gets no information from the complement or the reference before decoding. We allow every deterministic decoding channel on its output block as an upper bound, including channels that would require additional physical controls.

## 2 · All occupations in the other modes cancel in the calibrated gap

Write $a=a_u$, let $\sigma$ be the global output for an empty input, and use angle brackets for its expectation. Then $a\sigma=0$ and the occupied input gives $a^\dagger\sigma a$. Since the two states commute with parity, any observed probability difference can be tested with an even effect $E$ on the accessible block by averaging with parity. Thus

```math
 \Delta_E=\langle aEa^\dagger-E\rangle
 =\langle\{a,[E,a^\dagger]\}\rangle
 =\eta\,\langle\{b,[E,b^\dagger]\}\rangle,\quad b=a_w .
```

The inaccessible part of $a^\dagger$ commutes with $E$. The inner commutator is odd on the accessible block, so the inaccessible part of $a$ anticommutes with it. In the order with mode $w$ first, the final double bracket has both diagonal blocks $E_{11}-E_{00}$ and zero off-diagonal blocks. Its norm is at most one because both blocks are effects. Choosing $E=b^\dagger b$ gives equality. At $\eta=0$ the same argument gives zero.

For example, let the occupied probability of the prepared mode be $p$, without coherence with its empty alternative. For fixed background the matched click probability is $c+\eta p$, where the empty-input background $0\le c\le1-\eta$ is measured by a control launch. This detects a change of preparation without pretending that every click came from the target.

## 3 · The coherent test

Let $\mathcal N$ be the channel to the accessible modes, with Pauli inputs $X,Y,Z$ in the occupation basis. The preceding result gives $`\|\mathcal N(Z)\|_1=2\eta`$. For the $X$ test a Hermitian contraction $E$ may be taken odd by its parity decomposition. Its pairing with the output difference is

```math
 \mathrm{Tr}\, E\,\mathcal N(X)
 =\langle a E + E a^\dagger\rangle
 =\langle\{a+a^\dagger,E\}\rangle .
```

Only the accessible component contributes, so the absolute value is at most $2\sqrt\eta$. Here $a+a^\dagger$ projected onto the accessible modes is $\sqrt\eta(b+b^\dagger)$ and the last Majorana operator has norm one. Replacing it by $i(b^\dagger-b)$ gives the $Y$ bound. Choosing the corresponding accessible Majoranas attains both. These norm comparisons can be evaluated as even correlations with the spectator.

Expand the Bell projector as $(II+XX-YY+ZZ)/4$. For any decoder each output Pauli pulls back to a Hermitian contraction. The Bell score is bounded by one quarter of $1+\sqrt\eta+\sqrt\eta+\eta$, using the trace norm bounds with the factor $1/2$ from the normalized input pair. Decoding precisely $w$ with a fixed phase attains the three terms together by the same calculations. The output bias from a filled background drops out. This proves the formula, including the endpoint $\eta=0$ where a constant output suffices.

## 4 · A moving sequence of contacts

In the reader's coordinates let $U$ be the free one-step propagator, $P_0$ the sites visited and $Q=I-P_0$. At a visit transfer the selected modes to fresh empty output slots by fermionic swaps. Leave the rest of the field in place. For visits separated by $s_1,\ldots,s_j$ free steps the surviving target vector is

```math
 x_0=u_{\rm in},\quad a_j=P_0 U^{s_j}x_{j-1},\quad
 x_j=Q U^{s_j}x_{j-1},\qquad
 \eta_j=\sum_{\ell\le j}\|a_\ell\|^2=1-\|x_j\|^2 .
```

The last equality telescopes by unitarity. The output mode is the stream of $a_\ell$ divided by $\sqrt{\eta_j}$. A sequence of two-mode rotations combines it into one persistent accumulator. At each step use the accumulated target amplitude and the newly arriving amplitude as a two-component vector. A unitary rotates it to its norm and zero. Discard the unused output in the correct fermionic ordering. Zero pairs need no rotation. This uses known coefficients, fresh slots and control of phases. It gives no bound on clock precision, cooling cost or recycling.

This is an intervention. An uninterrupted propagating field without the swaps gives a different signal. [Giovannetti and Burgarth](https://arxiv.org/abs/quant-ph/0508022) describe quantum transfer using receiver memory. [Meidan, Barkai and Kessler](https://arxiv.org/abs/1903.05907) analyze moving first detections. Here the norm left by successive projections underlies a coherent state-transfer score, with an optimum valid even in a populated independent background. See the [small Fock-space replay](../../../papers/relay-2026-12-28/Inside-R308/receiver.txt) and the [long-time calculation](Timing.md).
