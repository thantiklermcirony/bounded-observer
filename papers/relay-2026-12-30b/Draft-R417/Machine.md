# The clock returns its battery. What has to stay behind?

**Daniel John Murray · The Bounded Observer · R417 · 30 December 2026 · Research draft**

[Guide](README.md) · [Physical levels](Shell.md) · [General clock](Controller.md) · [Exact minimum](tight.py) · [Numerical receipt](tight.txt)

Consider a clock that records two signs and how long it waited between them. We want to put the instrument back where it started. If every part of it goes back, where did the answer go?

Here are two constructions. One actually copies a first sign, waits, copies a second and restores the battery. The other is the smallest instrument for specified final tests. Its specification requires the first sign to be readable only at the end. This difference matters when inferring an internal account of events from their final record.

## 1. A machine with an intermediate reading

Take $d\ge1$ and a probability distribution $p$ on $0,\ldots,d$. The physical system is a qubit of energy $0,\Delta$ and the battery has exactly the three energies $0,\Delta,2\Delta$. All remaining registers carry zero bare energy. For either input $a=0,1$ the battery starts in the middle. Use the logical basis
$$
 |s\rangle_{\rm log}=|s,1+a-s\rangle_{SB},\qquad s=0,1.
$$
The label $a$ is fixed by the **total** bare energy. Each instruction can act independently in the two sectors while remaining a single bare-energy-preserving operator. Extend by the identity on unused energies.

A step is $U D(z)$, using **the same** known unitary $U$ each time. Only the physical qubit sees the unknown pulse $D(z)=|0\rangle\langle0|+z|1\rangle\langle1|$, $|z|=1$. This acts everywhere, including in branches that have already collected their answers. The controller does not receive $z$ as a number. We supply one setup step with $z=1$, then $d$ pulse steps. A phase at setup would be a scalar on each specified input. No pulse train is encoded in $U$.

A cyclic position register runs from 0 to $d$. The unitary performs the operation at the current position and advances by one, wrapping at the end. Use neutral blank registers for a lag, two signs and a used bit.

1. At position zero prepare the lag amplitudes $\sqrt{p_j}$ by a real orthogonal gate. On the logical qubit apply a Hadamard, copy the resulting bit to the first sign register and apply a Hadamard again. For input $a$ this produces branch amplitude $x^a/\sqrt2$ for the sign $x=\pm1$, with logical state $(|0\rangle+x|1\rangle)/\sqrt2$. Multiply the branch by $x^a$ using the sector and first sign. This removes even a relative phase between input sectors.
2. Close each branch exactly at position $j$ after its $`j`$th pulse, including $j=0$ at setup. Apply a Hadamard, copy the logical bit to the second sign and use that bit to flip the logical bit back to zero. Both copies are controlled bit additions. All further pulses on that branch act trivially.
3. At $d$ flip the logical bit by $a$ in each sector and toggle the used bit. The position wraps to zero. The battery is at the middle again. The qubit is back at $a$.

Write $Z_0=1$, $Z_j=z_1\cdots z_j$. At the finish the joint output factors as $|a,1\rangle_{SB}$ times the same neutral tape for either input, with amplitudes
$$
   f_{jxy}(z)=\frac{\sqrt{p_j}}{2\sqrt2}(1+xy Z_j). \tag{1}
$$
Thus even an arbitrary superposition of the two launch states factors back out for the specified setup. The signs record a **logical** experiment. They need not implement a measurement of bare Pauli $X$ on a general incoming qubit. In particular the tape contains no information about the launching superposition. [Bare states](Bare.md) examines that stronger requirement.

[The gate simulation](machine.py) constructs the full sparse shifts in both sectors. It checks orthogonality, readiness, amplitudes, restoration and overlaps, including nonbinary trains. [Results](machine.txt). At three ticks in the odd setting the final pulse alone reversed gives a flip with probability $1/4$. The [alternative program](Schedule.md) gives 1. With a common pulse repeated throughout they have identical flip curves.

## 2. A precise resource question

Let $S$ be the support of $p$, $s=|S|$, $\delta=\mathbf1_{0\in S}$, and

```math
 q_j=(p_j+\mathbf1_{j=0})/2,\qquad J=\mathrm{supp}\,q .
```

Summing (1) gives the coherent comparison
$$
 K(z,w)=\langle f(z),f(w)\rangle
 =\tfrac12\left(1+\sum_j p_j\overline{Z_j}W_j\right)
 =\sum_j q_j\overline{Z_j}W_j . \tag{2}
$$
Here $W_j$ is the prefix product of the second train. The reference adds a zero lag even to an odd schedule. Omitting this term gives the wrong count.

Consider **any** implementation with this same qubit, nondegenerate battery and a neutral Hilbert space of dimension $L$. All auxiliary state, including flags and output, is counted in $L$. Start with a pure common neutral blank, the central battery and either input energy. Use one setup step and $d$ pulses as above with a fixed conserving $U$. Impose three terminal tests.

* Require (2) within each launch sector for every pair of independent phase trains. This fixes a phase convention and requires coherent comparisons. Marginal probabilities alone are weaker.
* Require exact restoration of the launch energy and battery. A fixed neutral finish projection is zero at launch and all earlier steps and certain at the finish.
* Within the finished neutral space require a sharp readable lag and the product $xy$ with the probabilities from (1), or, in the stronger task, the lag and both individual signs. All labels are orthogonal outcomes. No intermediate reading is required.

Define

```math
 A=\sum_{t=0}^{d-1}\mathbf1_{\max J>t},\qquad
 B=\sum_{t=0}^{d-1}|\{j\in J:j\le t\}|,\qquad
 R=\begin{cases}2s-\delta&\text{lag and product},\\4s-2\delta&\text{lag and both signs}.\end{cases}
```

**Theorem.** The exact minimum neutral dimension is
$$
 \boxed{L_{\min}=1+\max(A,B)+R.} \tag{3}
$$
The occupied total-energy sectors each have dimension $2L$. The unrestricted qubit–battery–neutral product has dimension $6L$. These counts include setup and a sharp archive. The [signal-only count](Controller.md) uses different resources.

### Necessity

In either energy sector let $v_t(z)$ be the vector after setup and $t$ pulses. Write $Q$ for the excited-qubit projection. Extend two arbitrary prefixes by one pulse $u,v$ respectively and then a common suffix. All later common unitaries cancel in their inner product, as does the step's $U$. Comparing the constant and $\bar u v$ terms of (2) gives

```math
 \begin{aligned}
 \langle(I-Q)v_t(z),(I-Q)v_t(w)\rangle&=\sum_{j\le t}q_j\bar Z_j W_j,\\
 \langle Qv_t(z),Qv_t(w)\rangle&=\left(\sum_{j>t}q_j\right)\bar Z_t W_t .
 \end{aligned}
```

Independent prefix products are distinct characters, so the ranks are the number of supported $j\le t$ and the indicator of a remaining tail. Sign pulses alone suffice for this rank argument.

For $`s<t<d`$ give the two states arbitrary next pulses, then the same $d-t-1$ additional pulses. One must finish while the other remains unfinished. Hence their inner product immediately after the two next steps is zero for every choice of those two phases. Separating constant and phase terms again gives orthogonality **within each qubit level** between different times. Their dimensions therefore add to $B$ and $A$. These spaces lie entirely in the neutral unfinished subspace since the finish test commutes with $Q$.

The initial blank is orthogonal to every $v_t$ for $`0\le t<d`$ by applying the same $d-t$ steps to both. The earlier path uses its first step as setup. Choose that pulse to be 1. Since the blank has definite qubit energy it adds one dimension in level $a$. Allowing both launches requires the common unfinished dimension to be at least $1+\max(A,B)$. Each of the $R$ labels has positive probability for some train, and different labels must be distinguishable in the finished space. This proves (3) as a lower bound. In fact $q_0>0$ implies $B\ge d\ge A$, so the answer simplifies to $1+B+R$.

### Attainment

Reserve a common launch slot, then reuse neutral indices between the two qubit levels. At time $`t<d`$ allocate a different ground-level slot for every $j\in J$ with $j\le t$, and one excited-level slot if the tail is nonempty. Slots in a given level are disjoint over times. Reserve $R$ neutral labels for the finish.

The intended ground amplitudes are $\sqrt{q_j}Z_j$. The active amplitude is $\sqrt{\sum_{j>t}q_j}Z_t$. Setup prepares these at $t=0$. After the next pulse only the active term has acquired the extra factor. Send each stopped term forward unchanged. Split the active one in the ratio of square roots of the next weight and remaining mass, omitting zeros. At the terminal step put each distinct character into an orthonormal output vector in qubit level $a$.

Those vectors exist explicitly. For both signs take the coefficient of $Z_j$ in (1), treating $Z_0$ as the constant, and divide by $\sqrt{q_j}$. For the product alone take the coefficients of $\sqrt{p_i}(1+bZ_i)/2$ at labels $(i,b)$, $b=\pm1$, with the same division. Omit identically zero entries. Opposite signs cancel the cross terms. Equation (2) is exactly their orthonormality after division. The pulse-independent instructions map orthogonal input slots to orthonormal vectors at successive positions. Their union extends to a real orthogonal matrix in each shell. Together these extensions are a single fixed $U$.

**A limit on inference from the finished tape.** Even perfect final tests need not imply an earlier nondisturbing record of the first sign. Take $d=2,p_2=1,a=0$. Put $C_h=\tfrac12\sum_{x,y}h(x,y)|x,y\rangle$ in the completed ground sector. The last instruction sends the stopped and active slots to $C_1,C_{xy}$. Choose the orthogonal completion to send an otherwise unused excited input to $C_x$. Such a slot exists because the excited sector has $L$ dimensions and only $A$ assigned. For a pre-last state $v$ with previous phase one, a prior projector $P_+$ selecting the same coherent branch as the final first-sign projection $\Pi_+$ would have to obey $UD(z)P_+v=\Pi_+UD(z)v$ for every last pulse. The constant term on the left is orthogonal to $C_x$ since its preimage is ground level. The one on the right is $(C_1+C_x)/(2\sqrt2)$. This completion precludes that earlier record.

| 32 ticks | $A$ | $B$ | Readable lag and product | Readable lag and both signs |
|---|---:|---:|---:|---:|
| Even | 32 | 272 | **306** | **339** |
| Odd | 31 | 288 | **321** | **353** |

[Minimal implementation](tight.py) · [Checks on both energies and 238 extra cases](tight.txt). The columns count orthogonal neutral states, not bits. A binary implementation can use nine neutral qubits for each of these four tasks if arbitrary gates are available. The minimum concerns Hilbert dimension only. It need not minimize gate complexity.

## 3. What is spent and what is returned

A shift to the next blank tape cell can be built into the cyclic device at position $d$. With a finite bank of such cells the fixed rule can run again until it encounters a used cell. The usable first-cycle finish test then concerns the written cell. The bank and any indexing needed to access its history must be counted separately.

There is a simple obstruction to indefinite free reuse. The coherent outputs span exactly $|J|$ dimensions by (2). Over $n$ independently variable trains the product kernel has rank $|J|^n$. No common reversible cleanup can preserve that kernel and shrink the joint surviving space further. If each complete label string must remain sharply readable, at least $R^n$ neutral directions are required since all strings are possible. If only a running total matters, this argument no longer applies to the retained labels. [Reset](Reset.md) gives the general condition for restoring an unknown input while transferring its history elsewhere.

## 4. The physical input still owed

Free evolution under $H_S+H_B$ multiplies a whole shell by one scalar. The flip signal disappears. The relative pulse is therefore essential. At fixed $z$ the repeated step has a Hermitian logarithm in each energy sector, but this observation neither supplies variable pulses nor makes the finish detector invariant under that logarithm. [Rate](Rate.md) bounds access to an unknown frequency in a fixed Hamiltonian. [Invariant](Invariant.md) tests what a fully invariant detector can learn. Supplying a physical clock, a blank and a way to compare trains remains a substantive part of an observer theory.
