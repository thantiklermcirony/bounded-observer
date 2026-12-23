# Two extra states reproduce the phase law

**R76 · Daniel John Murray · Bounded Observer programme**  
[Guide](../README.md) · [Probe law](../Meter/README.md) · [Bounded composition](../Bridge/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Relay.lean) · [Compiler](Lean-log.txt)

The direct meter responds to the energy of its own interaction. Could a simpler microscopic interaction give the same results? Replace the last exchange by three transitions with two temporary states. The interaction is now linear in the sum of the probes. **The phase comparison is exact at every gap.** We also obtain the transition magnitude of the direct model as a controlled approximation.

## 1. One time-independent generator

Remove the last hop of the [funded clock](../../R75/Streams/README.md). Write $A$ for the resulting block with constants subtracted. Let $L,R$ be the penultimate and final configurations. Add copies $a,b$ of them with a local flag. The only path through the new terminal section is $L\leftrightarrow a\leftrightarrow b\leftrightarrow R$. Both neighbors of the center have raw heights 17, forcing every outer slope by the distances to the pinned ends. The central height and a flag on the incident pair thus suffice to recognize these configurations. When flagged disable shoulder moves via the shared slots. There are no further moves there.

Use the basis with the old data gates removed. In the physical basis the original operation on data and momentum runs on the middle hop. Write $S=\lambda M$ for the [probe operator](../Meter/README.md) including gain and restrict to $`\|S\|\le1`$ for this design. Define

```math
H=\begin{pmatrix}A&W^\dagger\\W&D\end{pmatrix},\qquad
W=\sqrt{g\Delta}\left(|a\rangle\langle L|-|b\rangle\langle R|\right),\qquad
D=\Delta\begin{pmatrix}0&I+iS\\I-iS&0\end{pmatrix}.
```

The tilt at both temporary configurations vanishes for the two selected flux patterns. The two central slopes cancel at either height. The signs of the weak bonds fix the overall phase convention. In the paired case the interaction in $D$ is a sum of two terms, each involving one probe and the common transition. No product of probe operators appears in the microscopic generator.

Choose $g=10^{-8}$, $\gamma=g/18$, $\Delta=10^{-4}$, $\nu=10^{-13}$ and the same $B,b_{\rm packet}$ as before. These rates differ from the direct meter. After restoring the slot offset $C=B/2-b_{\rm packet}-5\nu/4$, the central norm is bounded by $`\sqrt2\Delta+\sqrt{g\Delta}<C`$ on this path. The other central exchanges act on disjoint pairs with norm at most $g$. The idle flag changes see opposite incident signs, and the middle transition changes height by two with the original signs. Half shares therefore preserve positivity and the signed edge equation by the [R75 argument](../../R75/Geometry/README.md). There is a band on each side of zero in the centered auxiliary spectrum. We assume a launch in the unflagged space, without requiring preparation in the ground state. The gap relative to processing speed comes at the cost of a slow clock.

## 2. Exact phase

In a sector $S=s$, the middle forward amplitude is $\Delta(1-is)$. A change of phase on $b,R$ removes its phase and leaves a real bond of magnitude $\Delta\sqrt{1+s^2}$. The original transfer to $R$ therefore carries a factor $e^{-i\arctan s}$ relative to that real-bond problem. This includes paths that repeatedly return. After the phase change the evolution in sectors of opposite sign is identical.

Completion means $R$ with its flag cleared. The reference includes the same two extra states at $S=0$. The canceling sector is identical to that reference. Thus the single-probe rotation, [paired identity](../Pair/README.md) and [UHL comparison](../Bridge/README.md) follow exactly whenever the readings exist. No approximation enters the phase argument.

## 3. Controlling the approximation to the speed

Since $`D^2=\Delta^2\,\mathrm{diag}(I+S^2,I+S^2)`$, $E=D^{-1}$ has norm at most $1/\Delta$. Put $`A_*=A-W^\dagger E W`$. The diagonal blocks of $E$ vanish and the lower left block is $(I+iS)^{-1}/\Delta$. The effective forward exchange is exactly $g(I+iS)^{-1}$ without a diagonal correction. This algebra alone would not justify evolving with $`A_*`$.

For the comparison define a column operator $J$. Direct multiplication gives

```math
J=\begin{pmatrix}I\\-EW-E^2WA_*\end{pmatrix},
\qquad HJ-JA_*=\begin{pmatrix}-W^\dagger E^2 W A_*\\ E^2 W A_*^2\end{pmatrix}.
```

For the initial word $u$, both $Wu$ and $`WA_*u`$ vanish, so $Ju=(u,0)$. The tilt vanishes on the first two words. The initial rank couplings give $`\|A_*u\|=g`$ and $`\|A_*^2u\|=\sqrt{3-2/324}\,g^2<2g^2`$. These norms are invariant under evolution by $`A_*`$. Integrate the derivative of $`e^{-i(T-t)H}J e^{-itA_*}u`$ using $`\|W\|=\sqrt{g\Delta}`$ and project onto the original configurations. There the norm of the difference from the effective evolution is at most

```math
Tg\,\frac g\Delta(1+2\sqrt{g/\Delta}).
```

Only the projection onto the original configurations has this bound. The comparison vector can have nonzero temporary components.

At $T=9\pi/g$, adding $4\nu T$ for the tilt gives an error below $0.00402$ against ideal scalar transfer. Bound the completed amplitude directly. At $s=0$ its ideal magnitude is one. At $|s|=1$ it lies between 0.9093 and 0.9094 by the [interval computation](../Meter/results.txt). Hence $P_0>0.9919$, $`0.819<P_r<0.835`$ and conditional Bell fidelity exceeds 0.5429. Time is in model units. Maintaining coherence at that duration is a separate physical problem.

## 4. Scope

Even a gain in the middle hop unrelated to the signed scale gain could give the same phase comparison. Detecting temporary occupation or studying the clock outside its slow regime can distinguish this implementation from the direct interaction. The [two-port mechanism](../Contact/README.md) supplies another route under different physical assumptions.

[Lean](Relay.lean) checks the block identities, scalar inversion and numerical implications. The norm estimate, flag implementation and phase argument are written proofs. The [calculations](results.txt) directly evolve small generators, test the block residual and compare 327-state rank chains without tilt. The full guarantees use the written bound with the previous interval calculation.
