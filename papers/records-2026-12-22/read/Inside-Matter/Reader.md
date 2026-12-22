[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Matter/Reader.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What can matter measure about its own representation?

**Daniel John Murray · The Bounded Observer · Research in progress · 22 December 2026**

[Combined result](../../collection/Inside-Matter/Matter.lean#L68) · [Simulation](../../collection/Inside-Matter/reader.py) · [Transcript](../../collection/Inside-Matter/reader.txt) · [Guide](README.md) · [Verification](Checks.md)

## 1. The question that closes here

Suppose a physical charge has $n$ possible internal components, called colours. Its observer can make neutral pairs and test whether two charges together are in the distinguished neutral state, the singlet. Can the observer read $n$ without seeing any colour separately, choosing a direction in space or assuming the strength of an electric field?

**Yes, conditional on the pair operations.** The shortest experiment needs no loop. The longer experiment tests how the local field carries information. Agreement is a consistency requirement. The same answer has different implications in the two experiments.

Here is precisely how much mathematics has already gone in. A set $M$ of trips comes with composition, unit and reversal. A complex return $W$ satisfies [exchange positivity](../../collection/One-Proof/InsideKernel/Law.lean#L107) on every finite array of trips and permutations, with $W(1)\ne0$. This is a strong hypothesis about composition of experiments. The [reconstruction](../../collection/One-Proof/InsideKernel/Law.lean#L257) supplies a finite complex representation $Q$ preserving multiplication and adjoint, with $`W(g)=\mathrm{tr}\,Q(g)`$ and $W(1)=n$ a positive integer. No spatial coordinates or spatial metric enter. Complex scalars, the composition rule, exchange tests and an absolute normalization do enter.

Apply this law to the **selected carrier**. A trace on all fields combined counts a different space. Identifying a particular irreducible carrier with the probe in [the matter spectra](Source.md) is a physical hypothesis. Probabilities below use the normalized quantum measurement rule. The matrix implications hold independently of that interpretation.

## 2. Bring a new partner to the detector

Use distinguishable modes of a carrier and its conjugate. Put $a=1/\sqrt n$ and $|\Omega\rangle=a\sum_i|i,\bar i\rangle$. This state and its projector are invariant under $U\otimes\bar U$ for every unitary $U$. Let the arriving wave have entries $B_{iz,x}$, where $z$ holds all other systems and $x$ labels arbitrary coherent input columns. It may have been changed, filtered or entangled on the way. Bring in a fresh neutral pair $\bar j,k$ in $\Omega$, independent of **all** of $B$. Perform the singlet test between the arrival and $\bar j$.

```math
C_{ij,kz,x}=a\,\delta_{jk} B_{iz,x},\qquad
Y_{kz,x}=\bar a\sum_i C_{ii,kz,x}=B_{kz,x}/n .
```

Thus $C^\dagger C=B^\dagger B$ and $Y^\dagger Y=B^\dagger B/n^2$. If some amplitude arrives, the success fraction is $1/n^2$. Every correlation in $B$ survives in the new carrier on this branch. [Swap.lean](../../collection/Inside-Matter/Swap.lean) proves the identities for arbitrary finite index sets. The special case of two pairs at rest compares partners from different pairs at the same site.

This is the single successful contraction of [quantum teleportation](https://arxiv.org/abs/quant-ph/0003070). There is no claim of a new teleportation law. The point here is that it calibrates a local reader even if the field dynamics are completely unknown. It needs a fresh maximally entangled reference and an identified projector, which are substantial resources. The factor $1/\sqrt n$ is the normalization of the invariant pair. An experimenter need not program it if the pair source and the matching transition are selected physically. [Source.md](Source.md) discusses possible couplings and what has to be calibrated.

**Two controls.** With partners from the same undisturbed pair, the reading is one. With partners from separate pairs, it is $1/n^2$. A common unknown detection efficiency cancels in their ratio if there are no false positives and the acceptance is independent of the answer. With arbitrary unknown background a third calibration is required. If a flavour label of size $d$ is included in the maximally entangled reference and tested as well, the result is $1/(nd)^2$. Six fully coupled modes could stand for either $2\times3$ or $3\times2$. A colour-only test must leave that label alone or control its state. Preparing two pairs with hidden correlations can also spoil the identity.

## 3. Send the original partner round the world

This time the reference has travelled in the same history as the particle being tested. Its correlations matter. Take the last link uncorrelated with the previous motion and initially in a fixed pure state. Include environmental purifications among its output modes $z$. Write the last hopping isometry as

```math
J|j\rangle=\sum_{iz} T_{z,(i,j)}|i,z\rangle,\qquad (B_j)_{iz}=T_{z,(i,j)}.
```

Its normalization is $\mathrm{tr}(B_j B_k^\dagger)=\delta_{jk}$. Ask whether the arrival frame can be changed independently of the departure frame. The following **finite sufficient test** is in [Crossing.lean](../../collection/Inside-Matter/Crossing.lean).

1. Choose $n^2$ reversible trips $g_i$ with nonsingular matrix $`G_{ij}=W(g_i^*g_j)`$. This is a certificate about the law. It does not give physical access to all the trips.
2. For each arrival rotation $U=Q(g_i)$, the same field operation $R$ works for every $j$, with $U B_j=B_j R$ and $U^\dagger B_j=B_j R^\dagger$. A unitary independent change on the field compensating the arrival rotation has this property.

Then every $B_jB_k^\dagger$ commutes with every $U$. The $U$ span the matrix algebra since $G$ is their Hilbert–Schmidt Gram matrix. Their commutant consists of scalars. Taking traces and reading back the entries gives

$$
B_jB_k^\dagger=\delta_{jk} I/n,\qquad T^\dagger T=I_{n^2}/n,\qquad \dim Z\ge n^2.
$$

In particular the link must have at least $n^2$ independent **occupied** modes. This bound concerns the isometric output environment. It need not be a local storage cost in an already correlated field. Up to an isometric change of output basis the link has the form $T=I/\sqrt n$. This loss of input information at the mobile carrier is related to the [no-hiding theorem](https://arxiv.org/abs/gr-qc/0603046).

Let $A_{ij,x}$ keep the original parked partner $i$ and the incoming mobile index $j$. On success the unnormalized residual amplitude is $\bar a T A$. Its Gram matrix is again $A^\dagger A/n^2$. Here the information goes to the field. This differs operationally from the new-pair experiment, where it goes to the surviving carrier.

A simultaneous change of frame at both vertices is too weak. The identity map with a one-dimensional environment respects that change, yet an originally neutral pair returns with probability one. It still gives $1/n^2$ against a fresh independent pair. This is a direct counterexample to inferring local transport symmetry from the calibration alone.

## 4. Is the finite test empty?

No. On $U(n)$ take the shift $X|j\rangle=|j+1\bmod n\rangle$ and $D|j\rangle=e^{2\pi i j/n}|j\rangle$. The $n^2$ matrices $X^pD^q$ have Gram $nI$ by the trace of a shift and a geometric sum. In $S(U(n)\times U(2))$ choose the weak determinant to compensate the first determinant. Complex conjugation preserves this example for the dual. The representation permits the list. An actual gauge theory might give its observer access to a much smaller collection of holonomies.

**An unavoidable signal on the same list.** If every reversible trip in a spanning list had $|\mathrm{tr}(U)/n|=1$, then every $U$ would be scalar, since

```math
\left\|U-\frac{\mathrm{tr}\,U}{n}I\right\|_{\rm HS}^2
 =n(1-|\mathrm{tr}\,U/n|^2).
```

For $n>1$ this contradicts spanning. [Visible.lean](../../collection/Inside-Matter/Visible.lean) formalizes the contradiction. By [Matter.decision](../../collection/Inside-Matter/Matter.lean#L33), at least one trip has strictly negative two-turn score for $n=2$, strictly positive for $n=3$. The remaining signs are weakly in the same direction. No spectral list is supplied to the theorem. [Spectrum.lean](../../collection/Inside-Matter/Spectrum.lean) derives it from the unitary matrix. The [single-pair projection algebra](../../collection/Inside-Matter/Sign.lean) turns the spectrum into a timing experiment described in [Plaquette.md](Plaquette.md).

A useful paper bound quantifies this. Let $d=n^2$, $\lambda$ the least eigenvalue of $G/n$ and $`r_i=|\mathrm{tr}\,U_i/n|^2`$. Project the normalized matrix vectors $U_i/\sqrt n$ off the identity direction. Their residual Gram is $G/n-zz^\dagger$ with $`z_i=\overline{\mathrm{tr}\,U_i/n}`$. It is positive semidefinite. On $z^\perp$ every unit vector has quadratic form at least $\lambda$. The residual trace is therefore at least $(d-1)\lambda$. Applying the squared-loss bound of [Dynamic.md](Dynamic.md) and Jensen to a uniformly chosen trip yields

```math
(2n-5)\overline T\ \ge\
\frac{(1-\bar r)^2}{n-1}\ \ge\
\frac{(1-1/d)^2\lambda^2}{n-1},\qquad n\in\{2,3\}.
```

This lower bound tends to zero when the list becomes ill conditioned. It concerns frozen unitary loops under the two specified schedules. A finite menu certificate depends on $n$ and presumes sufficient access to $W$. The score itself can be read without knowing $n$ or reconstructing that menu. The dynamical error bound is separate.

## 5. A reader that pays for motion

A concrete gauge-invariant realization uses distinct oriented links on a closed route. Consecutive vertices are different. The root has distinct starting and returning orbitals, with a parked conjugate charge and a neutral bit. Keep link sectors $\mathbb C|0\rangle\oplus \bar V_{\rm head}\otimes V_{\rm tail}$. On one fresh bond use

$$
J|j,0\rangle=n^{-1/2}\sum_i|i\rangle|\bar i,j\rangle .
$$

It obeys $(U_h\otimes\bar U_h\otimes U_t)J=JU_t$ on the incident space. Extend by zero outside that domain. This is a partial isometry. The Hamiltonian contains both it and its adjoint. Full multiplication by an arbitrary group element on every flux sector is a stronger operation. The finite model implements the single-pass sector and exact backtracking. For related formulations see [Zohar and Burrello](https://arxiv.org/abs/1409.3085) and [Zohar's local measurement protocols](https://arxiv.org/abs/1911.11156).

Each occupied link costs $\epsilon_i$. Supply a second bond with the same endpoints and energy coefficient. Its neutral two-state cell has an unextended pair in the ground state. Applying the same isometry to one member along that second bond produces the excited, still gauge-invariant state, with one unit of this bond's flux. Assume equal orbital energies. Multiply the main hop by the lowering transition of this local cell. Both transitions act within the two vertices and their two links. The excited cells are consumed along the path and restored on backtracking. In the paired sectors the energy of every visited set $S$ is

$$
\sum_{i\in S}\epsilon_i+\sum_{i\notin S}\epsilon_i=\sum_i\epsilon_i .
$$

The equality needs no setting of $n$ by the observer. Making the cells identical and loading them costs resources. This construction assumes an engineered joint transition and a prepared source. It does not explain the initial preparation or the emergence of a thermodynamic arrow.

After $L$ link hops add one step at the root, $C=P\otimes X_{\rm bit}+(I-P)\otimes I$, with $P=|\Omega\rangle\langle\Omega|$. Let $N=L+1$. The ready state at position zero is a singlet, empty route, excited cells and zero bit. Let $v_j$ denote the normalized state obtained by the first $j$ operations with orbital label $j$. They are orthogonal by the orbital labels. Each reverse operation takes $v_{j+1}$ to $v_j$. Add diagonal energies plus the adjacent forward and reverse terms with coefficients $-J_0\sqrt{(j+1)(N-j)}$. In this subspace $H V=Vh$, where $V$ has columns $v_j$ and $h$ is the tridiagonal chain with those entries and diagonal cell energies. This Hamiltonian is static.

[Motion.lean](../../collection/Inside-Matter/Motion.lean) proves the exponential identity $e^{zH}V=Ve^{zh}$ for all complex $z$ given the intertwining. To use its arrival hypothesis, extract the terminal orbital, undo the last bit gate in the mathematical description, select the zero bit and fix the previous link labels. For each such choice only the terminal column survives, with its last hop of the form $J$. Sum the identities over these orthogonal labels. Undoing the gate here expresses what the recorded bit measures. There is no laboratory reversal step. The construction of $V$ above is a paper argument.

For matched cells this is the [perfect transfer chain](https://arxiv.org/abs/quant-ph/0309131). In the permutation-symmetric states of $N$ bits, the sum of single-bit flips has exactly the specified matrix elements by counting available flips. Hence $P_{\rm end}=\sin^{2N}(J_0t)$, unity at $\pi/(2J_0)$ and $\binom{2N}{N}/4^N$ on long uniform time averaging. Bounded maximum hopping forces $J_0$ to decrease for long paths. The record can be undone by motion away from the end. A stable archive requires another physical step.

In [the full sparse simulation](../../collection/Inside-Matter/reader.py) the matched three-link example has 90,000 basis states in the paired cell sectors. At $J_0t=0.8$ just 7.01% arrive and 0.779% give yes. At $\pi/2$ all arrive and 11.11% give yes. In the two-link example, leaving the energy cost uncompensated reduces arrival to 7.74% at $\pi/2$ but leaves the fraction among arrivals unchanged. Darkness gives no ratio. All results are computed from the amplitudes, including the zero bit.

## 6. When the detector acts on what it measures

Give the final yes bit an additional energy of $3J_0$ in the matched two-link example. At $J_0t=\pi/2$ the three-colour reading drops from $0.111111$ to $0.037693$. The Hamiltonian still respects gauge symmetry. The meter can drive the state outside the assumed trajectory subspace. This is a failure of the physical inference under a changed hypothesis.

A different reading can cancel this bias. Take a complex frequency $z$ with positive imaginary part and interrogate the response $(z-H)^{-1}$ on the initial state. Use a real last-gate coupling $c$, scalar energy $d_L$ at the gate and energies $b_0,b_1$ at the two physical outlets. Each has no further connections. Put $u=z-d_L$, $v=z-b_i$. Resolve the gate input into the singlet and orthogonal components. The gate maps each isometrically to its own outlet. For a component with feed $F$, gate amplitude $G$ and outgoing amplitude $Y$ the equations are

$$
uG=F+cY,\quad vY=cG,\qquad
Y=\frac{c}{uv-c^2}F .
$$

The denominator cannot vanish off the real axis because it is the characteristic polynomial of a Hermitian two-site matrix. The feed from the previous orbital is through the fresh hop. The previous orbital can already include arbitrary feedback. In the paired sector the incident link is empty there. The zero input bit subspace together with its controlled image at the terminal is preserved because each outlet energy is scalar. A direct route into either outlet, or extra couplings mixing the two components, invalidate the reduction.

Repeat with the meaning of the physical outlets reversed. Let $y_A,f_A,y_B,f_B$ be the four unnormalized logical yes and no intensities in the two runs. The upstream feeds can differ. The two gains must exchange exactly. The [port proof](../../collection/Inside-Matter/Ports.lean) and the last-link identity give

$$
f_A f_B=(n^2-1)^2 y_A y_B,\qquad
p_{\rm inferred}=\frac1{1+\sqrt{f_A f_B/(y_A y_B)}}=\frac1{n^2}
$$

whenever both yes intensities are positive. The product identity is formalized without division. Gains for separate trials can be overall rescaled because each trial contributes one factor on each side.

| Three-colour example | Snapshot | Frequency 1 | Frequency 2 |
|---|---:|---:|---:|
| Ordinary no/yes | 25.5299 | 22.4480 | 0.3355 |
| Reversed no/yes | 2.8085 | 2.8510 | 190.7703 |
| Combined estimate | 0.105624 | 0.111111 | 0.111111 |
| With extra drift in reversed yes | 0.105441 | 0.104589 | 0.124479 |

The [two frequencies](../../collection/Inside-Matter/reader.py) in hopping units are $5.63+0.4i$ and $4.18+0.1i$. The snapshot uses $J_0t=\pi/2$. Swapping a snapshot alone fails. [Filter.md](Filter.md) derives a finite coherent timing implementation, including a clock precision bound in a separate five-state example. This implementation assumes control over the whole evolving Hamiltonian. The one-pair path with an unbiased terminal does not need this control.

## 7. What this decides

One law fixes the integer **for a given return function**. One physical experiment can read it even if it knows nothing about the past field. A second experiment can check whether the way information moves is consistent with independent local rotations. A third relates it to [electric spectra](Electric.md) and [collider colour factors](Jets.md) if the carrier is the defining colour representation or its dual and the specified dynamics hold. The operations and assumptions are different, so their agreement would test the identification.

There is a sharp logical limit. For every $n$ take the defining action of $U(n)$ and its trace. Each satisfies the exchange law, admits the clock-and-shift list, supports independent reference pairs and has the explicit matched-link apparatus. Thus even all these possibilities together do not force $n=3$. Further, adding a scalar to all occupied-bond energies without adjusting the cells changes the arrival history while preserving the integer and the conditional ratio. The same mathematical law supports distinguishable dynamics.

These are constructive counterexamples to unique selection from this set of premises. They leave open which additional requirements on a world capable of replenishing and comparing records could rule out those alternatives.
