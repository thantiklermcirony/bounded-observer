# A measuring device made from the same kind of motion

[Guide](README.md) · [Theorem](Mask.md) · [Guards](Guard.md) · [Try the swaps](index.html)

## Acquisition without a pulse schedule

The probe has two fermion modes per time bin, ordered $R_0,A_0,\ldots,R_{T-1},A_{T-1}$ followed by the system. Use increasing creation order. In each pair set

$$
d_i^\dagger=(R_i^\dagger+A_i^\dagger)/\sqrt2,\qquad
e_i^\dagger=(-R_i^\dagger+A_i^\dagger)/\sqrt2.
$$

Prepare one particle in each $d_i$ and none in any $e_i$. Write the resulting determinant as $D$. At each tick mix the arriving $A_i$ with the same system port $a$ by the real one-particle matrix

```math
\begin{pmatrix} c&s\\-s&c\end{pmatrix},\qquad
-1<c<1,\quad s=\sqrt{1-c^2}.
```

Vacuum and double occupancy are fixed. Then the system takes its usual step $U$. The reference half of each pair passes by untouched. The input is uncorrelated with the system. All outputs remain coherent and available for the final number readout. The rotation may have unknown $c$ but must have the stated phase convention, be the same on every bin and respect the calibrated rail basis.

A fixed conveyor can implement the timing. On each rail use a forward line and a spare line. Exchange cells $F_j,B_j$ in parallel, then $B_j,F_{j+1}$ in parallel. A forward cell travels one site right and a spare cell one site left. Use fermionic swaps, implemented by a rotation and a phase. A sufficiently long periodic line with empty spare cells and a fixed tap avoids any recirculation before acquisition ends. Undo the known fermion permutation in the mode convention for readout. No choice of pulse times depends on the unknown step. This construction assumes wires, an ordered supply of pure pairs and a common clock. The proof concerns the number of probe pairs, excluding conveyor overhead.

## The four records of one bin

Put $\alpha=(1+c)/2$ and $\eta=2(1-\alpha)/\alpha$. Work in the interaction picture, removing the common final $U^T$ where the superscript denotes a power. The bin starts in $d_i$. On the branch with unchanged occupation the two endpoint occupations give the same amplitude, since $(1+c)/2=(c+1)/2$. Projecting onto $e_i$ instead subtracts the two arms. The four conditional operators before dividing by the reference are

| Final record | Operator at tick $i$ |
|---|---|
| $d_i$ alone | $\alpha I$ |
| $e_i$ alone | $(1-\alpha)(2a_i^\dagger a_i-I)$ |
| Empty | $`-(-1)^{T-1-i}s\,a_i^\dagger/\sqrt2`$ |
| Both | $`(-1)^{T-1-i}s\,a_i/\sqrt2`$ |

An exchange crosses the $T-1-i$ later bins, each still odd. The mode $R_i$ lies before the active mode. The doubly occupied record in $d,e$ order equals the one in $R,A$ order. Earlier bins require no crossing. The signs matter when different records are recombined.

After division by $\alpha^T$, the reference $D$ gives $I$. The ket $d_iD$ has an additional removal sign $(-1)^i$, so its amplitude is $`(-1)^T\sqrt{\eta}\,a_i^\dagger`$. For the record $u_{ij}=e_j^\dagger d_iD$, insertion after removal contributes $(-1)^{j-1}$ when $`i<j`$ and $(-1)^j$ when $i>j$. Multiplying the two transfer factors chronologically gives

```math
P_{ij}/\eta=
\begin{cases}
-a_j a_i^\dagger & i<j,\\
a_i^\dagger a_i-I/2 & i=j,\\
a_i^\dagger a_j & i>j .
\end{cases}
```

In a contiguous subwindow all earlier and later outcomes can be held fixed in this calculation. Their extra signs are common within each interference comparison. A hole always removes one particle and a promotion removes none in total. Summing probabilities over the outside occupations is therefore legitimate.

## What the observer must read

A normalized sum $\sum_i \overline{b_i}d_iD$ is a determinant. Rotate the filled rail to make the designated hole one mode. Its orthogonal complement stays occupied. For a fixed $j$, filling this hole with $e_j^\dagger$ instead leaves the same complement. Thus the promoted record and $D$ have $T-1$ occupied modes in common. A complex rotation of the last mode gives any desired superposition of the two. Only equal particle counts interfere.

Adjacent Givens rotations and phase shifts can eliminate the hole coefficients one at a time along the rail. Bring the target empty mode alongside by fermionic swaps, mix and count. With adjacent rails this costs order $T$ local gates per selected projection in addition to storage, readout and classical comparison. Measurements in different bases require repeated launches. Later settings may use the result of earlier launches. The acquisition is stationary. The final choice of basis, counting, comparison, preparation, reset and isolation from the filter are resources still granted to the observer.

For an input $\rho$, terminal effect $G$ and $F=U^{-T}G U^T$, the raw probability for reference-scaled amplitude $X$ is

$$
p(X)=\alpha^{2T}\mathrm{Tr}(F X\rho X^\dagger).
$$

A common probability of passing the filter divides all counts if the sample consists of survivors. The filter acts on the hidden system only and is independent of the tape basis. Use even physical states and effects for a parity-respecting local implementation. General positive matrices in the displayed tensor convention are also a mathematical model.

## A check against the earlier pulse calculation

Let $M_{ij}$ be the probability of the plus combination of $D,u_{ij}$ minus that of the minus combination, each normalized by $\sqrt2$. If the reference survives and $`s_0<t`$,

```math
\frac{M_{t s_0}-M_{s_0 t}}{2\eta p(I)}
=\frac{\mathrm{Re}\,\mathrm{Tr}[F(a_t a_{s_0}^\dagger+a_t^\dagger a_{s_0})\rho]}{\mathrm{Tr}(F\rho)}.
```

For a maximally mixed input and no filter this is the real normalized trace of the mixed anticommutator. For arbitrary weights, exchanging a creator and annihilator under that trace need not be legal. The [main test](Mask.md) uses the whole amplitude relation to avoid that mistake. The raw scale $2\eta\alpha^{2T}=4(1-\alpha)\alpha^{2T-1}$ is maximized at $\alpha=1-1/(2T)$. This optimizes that factor alone.

[Direct evolution](passive.py) checks the earlier contrast. A separate [two-ancilla protocol](majorana.py) implements the Majorana product with parity-even pulses and pair readout, allowing particle-number changes by two. A [tilted control](majorana.txt) needs both quadratures. That experiment has different control assumptions.

## Identical echoes, distinct physics inside the example

Consider two occupation bits. The ordinary swap exchanges single occupancies and leaves double occupancy alone. The fermionic swap also reverses the sign on double occupancy. Both square to identity. They give the very same tracial mixed return, zero at odd lags and one at even lags. Neither a longer nor a more accurate scan of that statistic distinguishes them.

The first creator dependence is $b=(-1,0,1)/\sqrt2$. The record $(-u_{01}+u_{21})/\sqrt2$ gives amplitude $`\eta\{a_1,a_0^\dagger\}/\sqrt2`$. This operator vanishes for the fermionic swap. In the ordinary case the anticommutator moves one specified single occupancy into the other with amplitude two. Its trace is zero. Its squared norm is positive on a mixture. With three bins, input $I/4$ and no final selection the ordinary probability is

$$
p_{\rm mixed}=\alpha^6\eta^2/2=2\alpha^4(1-\alpha)^2 .
$$

Vacuum makes both results dark. Add a first pair and require that pair to end empty, placing its particle in the sample before the remaining three pairs test it. This is a single joint final count. In the ordinary case it has raw probability

$$
p_{\rm vacuum}=(1-c^2)[2(1-\alpha)\alpha^2]^2=16\alpha^5(1-\alpha)^3 .
$$

It peaks at $c=1/4$ with probability $0.08046627\ldots$ per launch. The fermionic result stays zero. [All 44 simulations](swap.txt) propagate the full probe and system. The zero is exact in the model. Loss, incorrect phases, spurious counts or a different coupling could also light the detector in hardware.
