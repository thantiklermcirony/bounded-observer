# One recoiling recorder with expansion as its clock

**R56 · Reduced quantum dynamics**  
[Question and status](README.md) · [Quantitative proof](Bounds.md) · [Selection of the clock law](Selection/README.md) · [Algebra](Branch.lean) · [Checks](Checks.md)

Can the expanding-branch law, the material clock, the field that carries the message, and the massive bodies that keep the answer all describe the **same** evolution? The comparison below places the complete regulated Hamiltonian inside one spectral square root. The motion of the supporting body takes up total momentum including quantum fluctuations. The controller consumes or returns work through the dependence of the Hamiltonian on volume. A separate [positive clock](Time/README.md) tests a different way of paying for a schedule. Its assumptions and result are separate.

**Result in the stated model.** In each of a family of expanding systems, either sign chosen at the sender is correctly stored with probability greater than **0.9995256**. The model has no chosen external time history for its rate of expansion. It still programs the gates as functions of volume. The common translation constraint is exact in the model. The remaining local gravitational constraints are open.

## 1. Common units and physical registers

Use $c=\hbar=1$, $b=e^y$, $v=b^3$, $h=1+2/v$, $K=6/v$, $a^2=K/(3hb^2)$, $z=(v-1+2\log v)/3$. Here $h$ is the **unloaded** rate. The matter label $z$ is a function of volume. Let $d\tau=dy/h$ be a comparison parameter. It is proper time for the unloaded solution only. Then $dz/d\tau=vh^2$, $1\le v<13$, $vh^2<18$ and $\Delta\tau<0.55$ through $0\le z\le 11/2$. The side of the torus is $1/5$ in units $H_0^{-1}$. The nonconstant scalar oscillators use the same canonical variables as [the baseline](Base/Wave/README.md). Units of energy are $H_0$.

Use two balls with centers separated by $1/20$, each of radius $1/50$, with 4,913 labels per laboratory. Keep the [ordered guides](Base/Guide/README.md), [packet shapes and contact law](Base/Contact/README.md), [encodings, pulses and final write](Base/Recorder.md). For clarity, use **only** the order-eight packet and guide schedule, outbound crossing at $5/16$ and returning pickup at $49/16$, with absolute momentum ratio $5/4$. The sender signs are definite. The receiver compares the two unanimous strings in superposition, reverses its encoding and writes a $Y$ reading using the central qubit. Occupancy multipliers act on rank labels as in the guide model. None of the time-triggered carrier SWAPs of the alternative design are used. The three fixed central slots are at rest in the reference coordinates.

Use this sequence of models indexed by integers $s\ge1$.

| Quantity | Choice |
|---|---:|
| Action scale $\sqrt{\mathcal A}$ | $10^{52}s^{18}$ |
| Rest mass per carrier $M$ | $10^{13}s$ |
| Mass of the frame $m$ | $10^{24}s^4$ |
| Carrier momentum band $|p|\le B$ | $B=10^{28}s^{12}$ |
| Spatial scalar wave number $`0<k\le\Lambda`$ | $\Lambda=10^6s$ |
| Total oscillator occupation in the fixed basis | $N=10^{26}s^4$ |

The frame is a single global material mode of a homogeneous support. Its center coordinate identifies where the guides and material profiles sit. There is no microscopic elasticity model. All carrier variables use **one common band** for propagation and load. This removes the mismatch between the conserved free motion and a narrower stress window in the prior guide. Compression remains nonlocal. The unrolled guides have continuous relative positions and infinite-dimensional Hilbert spaces even at finite $s$. A band limits wave number and energy, not the length of each line.

## 2. Paying the total momentum, including fluctuations

Let $X$ be a periodic origin, with $P_X=-i\nabla_X$. Use relative coordinates along the lines, and scalar modes in coordinates translated with the body. All profiles and supports are fixed relative to that same body. The generator of translating the **whole assembly** is $P_X$. The mechanical momentum assigned to the frame is

```math
 P_{\rm body}=P_X-P_{\rm g}-P_{\chi},\qquad
 P_{\rm g}=\sum_{\text{lines }l}u_l\sum_{i\in l}p_i,\quad
 P_\chi=\sum_{\mathbf k}\mathbf k\,c^\dagger_{\mathbf k}c_{\mathbf k}.
```

The $u_l$ are the oriented unit guide directions. The guide generator is the simultaneous translation of all bodies on that line, which preserves ordering. The field sum uses signed traveling modes formed from the real mode pairs. The band and occupation cuts commute with these translations. In the classical canonical one-form, a displacement of the origin adds $\sum_i p_i u_l\cdot dX$ from the line variables and $P_\chi\cdot dX$ from the translated field. Including $P_{\rm body}\cdot dX$ gives the displayed canonical momentum. This is a choice of coupling to a reference carrying the transverse constraints. No separate transversely free bodies are inferred from it.

The Hamiltonian is independent of $X$. Impose the **normalizable** sector $P_X=0$ by the normalized constant function of $X$. A periodic origin with an independent, discrete mechanical spectrum would generally fail because the internal line momenta are continuous. Here the generator quantized by the period is the total canonical momentum. Equivalently, conjugating the relative wavefunction by $\exp(-iX\cdot(P_{\rm g}+P_\chi))$ changes to a twisted domain with boundary phase $\exp(-iL(P_{{\rm g},i}+P_{\chi,i}))$ in direction $i$. There the derivative represents the mechanical momentum. No delta-normalized momentum eigenstate of the guides is needed.

On this sector add
$$
 H_{\rm body}=\sqrt{m^2+(P_{\rm g}+P_\chi)^2/b^2}.
$$
It counts rest energy and recoil, even if opposite nominal flights cancel. The measured spin projection commutes with the total translation. The [combined recoil calculation](Spread/README.md) uses the [full field momentum](Field/README.md). Total translation symmetry by itself neither constructs local stress in the supports nor solves the momentum constraint separately at each point. The model assigns no additional independent momentum to the standing controls.

## 3. The energy inside the gravitational constraint

Let $\langle\cdot\rangle$ be the spatial mean. Let $P$ project onto the guide band of every orbital and the total occupation cap in the oscillator basis that diagonalizes the free scalar at $z=1$. Use the canonical field variables of the [wave calculation](Base/Wave/README.md) and define
$$
 H_\chi=\left\langle\frac{\pi^2}{4\mathcal A v}+\mathcal A v a^2|\nabla\chi|^2\right\rangle,\qquad
 H_{\rm g}=\sum_i [M\sigma_{3,i}+(p_i/b)\sigma_{1,i}].
$$
All retained vacuum energies are included. Restrict the orbital exterior product to the ordered chamber. The standing central slots contribute $3M$.

For the nonconstant load use $G=e/(2h)$, $`\mu=3\Delta^{-1}\mathrm{div}\,j/2`$, $p_L=\Delta^{-1}\partial_i\partial_j\Pi_{ij}$ as in the [load definitions](Base/Recorder.md). The inverse Laplacians return zero mean. The [guide matrices](Base/Guide/README.md) now use the band $B$ on both sides instead of $1.3M$. Include the three stationary profiles. On the band $\mathcal A v\bar e=H_{\rm g}+3M$ exactly. Use only $G_\perp=G-\bar G$ for nonconstant terms. The frame is homogeneous with no separate inhomogeneous potential.

For the full pulse and gate profiles $R$ with the [guide occupancy sums](Base/Guide/README.md), put $x=R/h^2$, $Y=\sqrt{I+x}$, $F=R/(2hK)$, $D=\mathcal A v h^2$. Here $F$ is the scalar displacement profile. Use $`\{U,V\}=UV+VU`$. The model energy is

```math
\begin{aligned}
 H=P\bigg[&
 H_{\rm g}+3M+H_{\rm body}+H_\chi+D(\langle Y\rangle^2-I)\\
 &+\mathcal A v\left\langle a^2|\nabla F|^2
 -(2a^2\Delta F+2KG_\perp-3p_L)\chi
 -K\{G_\perp,F\}-\{G_\perp,\mu\}\right\rangle\bigg]P .
\end{aligned}
```

Evaluate functions of occupancy and label operators and products of profiles **before** the outer projection. Load coefficients already act within the guide band, extended by zero on its complement. In particular $P\langle Y\rangle^2P$ need not equal $(P\langle Y\rangle P)^2$. Only the oscillator sum is truncated at $\Lambda$. Contacts use the original profiles.

The material term implements the [variance correction](Selection/README.md). Through second order it gives $\mathcal A v\bar R-\mathcal A v K^2\langle F_\perp^2\rangle$. The mean square must enter only once. Before truncation, the quadratic expansion of the outer root for the contribution $U=\mathcal A v\bar R+H_{\rm g}+3M$ supplies $-U^2/(4D)$, including the missing mean material square, mixed term and load square with symmetric ordering. For compressed operators we bound the actual effect directly. This higher-order choice is not known to follow from the full local constraints.

## 4. Expansion and work

Assume the homogeneous constraint and expanding-branch quantization

```math
 p_y^2=4\mathcal A^2v^2\left(h^2+\frac{H}{\mathcal A v}\right),\quad
 i\partial_y\Psi=2\mathcal A v h\sqrt{I+H/D}\,\Psi .
```

Use the flat scale action $-\mathcal A v(\dot y^2/n+n h^2)$ with lapse $n$, where $h$ in the action is the background function of $y$. Adding a canonical matter action with lapse term $-nH$ gives $p_y=-2\mathcal A v\dot y/n$ and the constraint by lapse variation. The effective rate operator is $h\sqrt{I+H/D}$. Choosing the expanding spectral branch before quantization is a premise. Equivalence to a second-order quantum constraint is open.

After removing a scalar phase and converting to $\tau$, the generator is
$$
 G_D(H)=2D\big(\sqrt{I+H/D}-I\big).
$$
For each $s$, the [bounds](Bounds.md) give $`\|H\|<D/2`$. The projected operators are bounded, and vary continuously in norm in $y$. The oscillator sector is finite. The guide bandwidth, masks and ordered-to-free unitary are fixed, with time dependence in continuous pulses and coefficients. The square root has a uniform spectral margin. The time-ordered series gives a unique unitary on the constraint sector.

Let $B_y=2\mathcal A v h\sqrt{I+H/D}$ and $\mathcal P=-\partial_y H/(3\mathcal A v)$ at fixed canonical coordinates. On smooth portions,
$$
 \frac{d}{dy}\langle H\rangle_\Psi
 =\langle\partial_y H\rangle_\Psi+i\langle[B_y,H]\rangle_\Psi
 =-3\mathcal A v\langle\mathcal P\rangle_\Psi.
$$
The identity integrates through pulse boundaries by continuity. This accounts for volume work on the field, mass motion, recoil, signal, contacts and gates in the same state, with no factorization assumption. It defines a generalized pressure for the prescribed constitutive energy. This global balance does not explain local work in the supports, how the clocked controls arise or how to achieve their precision. The pulse table and initial state still encode substantial design information.

## 5. Scope of the family

The [error proof](Bounds.md) compares the stored bit to the continuum wave protocol. Every error tends to zero as $s$ increases. This gives convergence of **one probability** on a sequence of different systems.

At fixed Newton constant and dimensionless side, $\sqrt{\mathcal A}\propto1/H_0$ and each physical mass is its tabulated value times $H_0$. The first system uses a physical box $10^{22}$ times larger than the R55 example and carriers with $10^{-22}$ times its physical mass. Along the family, carrier mass scales as $s^{-17}$ and frame mass as $s^{-14}$ in fixed physical units. Even the physical wave cutoff scales as $s^{-17}$. The construction trades scale and energy density against accuracy. No realizable laboratory, fixed-scale renormalization, strictly local interactions or derivation of matter from bounded observation follows.
