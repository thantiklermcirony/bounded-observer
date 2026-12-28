# Can a reader ride with the wave?

**R354 · One fixed evolution that writes a record, restores the surface and has a measurable memory cost**

[Surface](Surface.md) · [Original pulse](Motion.md) · [Full matrix simulation](reader.py) · [Report](reader.txt)

The first experiment has an intervention at a precise time. Here the experimenter only prepares and checks. The observer is a physical register. The design assumes reversible control, ports, a route and a clock. We derive the consequences of that apparatus.

## 1. Writing during motion

Supply $2L$ two-state clock tags and a register of $L$ address slots with $k$ ports each. Attach a pointer to each chosen link. All tags, slots and pointers start at zero. If $j$ tags are occupied the position is $x=\min(j,2L-j)$. At that position the slots on the first $x$ links tell **which** copy of the surface has changed its marker there. An uncrossed or restored link has all its markers in the initial configuration, and its slot is an internal port instead. These are bases for the two sides of one physical cell.

Specify a unitary map $G_{j+1}$ to go from stage $j$ to stage $j+1$.

* On the outward half, apply the $k$-port Fourier matrix $F_k$ on the next slot. Its first column is uniform. Each possible output changes exactly the one indicated marker and moves the source forward.
* On the inward half, visit the last crossed link. Apply a controlled unitary $V_a$ to its pointer given changed layer $a$, then apply $F_k^\dagger$ to the slot. Every output places the marker back and moves the source backward. A nonzero port can keep information even on a fully restored link.

The reverse of each elementary transition is allowed. At every nonzero matrix element, changes in the summed deficits coincide with those of the source in **every** region. The identification of stages with physical positions and markers constrains the model space.

For a set $S$ of occupied tags, any unused tag $i$ can join. Write $S+i$ for the enlarged set. The single time-independent Hamiltonian is

$$
H=g\sum_{S,i\notin S}\big( |S+i\rangle\langle S|\otimes G_{|S|+1}
+ |S\rangle\langle S+i|\otimes G_{|S|+1}^\dagger\big).
$$

Define $W_0=I$, $W_j=G_j\cdots G_1$ and $D=\sum_S|S\rangle\langle S|\otimes W_{|S|}$. Direct multiplication gives

$$
H=D\left(g\sum_i X_i\otimes I\right)D^\dagger
$$

where $X_i$ flips one clock tag. Every clock amplitude acquires exactly the corresponding $W_j$ on memory. At $\tau=\pi/(2g)$ all tags are occupied with final operation $W_{2L}$ up to sign. At $2\tau$ all registers, including all records, return to their initial states. Reading at the end still requires timing. It needs no intervention at the turnaround. There is **no** intermediate time with certain position at the far end. Amplitude there belongs to $j=L$ and the clock has a binomial distribution.

The norm is $2Lg$, so at fixed norm $B$ this round trip costs $\pi L/B$. Restricting to equal sums at each $j$ gives a line with $2L+1$ stages and couplings $g\sqrt{(j+1)(2L-j)}$. This is engineered coherent transfer, with the [usual spin chain mechanism](https://arxiv.org/abs/quant-ph/0309131). Testing the stage may be global in hardware. It gives no microscopic speed law for nature.

## 2. The question to ask at the end

The signal is back at the origin with certainty, the surface is restored and all clock tags are full. Ask **are all the internal ports back at zero?** Ignore the pointers. For one link the amplitude in that port is the vector $k^{-1}\sum_a V_a|0\rangle$. The outgoing column and incoming row each contribute $1/\sqrt k$. Distinct independent links multiply these probabilities. Thus the [probabilities of the earlier experiment](Motion.md) recur for this different question and design. For $k=2$ and four inspected links they are

| Record | Source back | Ports zero |
|---|---:|---:|
| Aggregate change | 1 | 1 |
| One planar direction per link | 1 | $81/256$ |
| Full layer label per link | 1 | $1/16$ |

The sum record can mark that a scheduled crossing happened. It cannot distinguish the alternative histories here. A blank aggregate pointer always flipped at a scheduled crossing is indistinguishable in this run from a genuine check of the sum. A calibration with missing signals would require an enlarged space. Protecting a readable result beyond a full cycle also needs more apparatus.

[Direct calculations](reader.txt) propagate the full sparse Hamiltonian from the blank state for 16 cases with up to 4,096 basis states. They check all midpoint tag probabilities, all final pointer probabilities, the all-zero port probability and complete recurrence. They use no scheduled gate applications during propagation.

## 3. Can the observer actually walk the loop?

The simulation couples locally to a changed marker. A single route makes this a proxy for the **change** in the loop reading. Here is a slower written construction for actual parallel transport on the given family. Insert extra clock stages just before undoing a chosen link. Hold position and markers unchanged at these stages. Select one copy and one fixed survey convention from [Surface](Surface.md). Traverse its ordered loop of faces, rotating a planar pointer by the chart transition each time. A fixed choice of oriented frame in every face suffices. Follow the circuit by the inverse baseline rotation. The net operation is the relative turn. If the underlying frame at the start is needed, start away from the moving cell in a face common to the alternatives.

The loop traverses the same unaffected cells in order. The part through the changed cell can use a controlled choice of the finite sequence for that patch, padded with identity operations to the longer length. Both alternatives exit at the same boundary point on the same next face. The path state can be encoded by the stage and current cell setting, leaving no extra final path label. Every additional gate is unitary and preserves both source and degrees. For the excluding survey the longer loop has $6W+1$ steps in width $W$. The few operations for a reference rotation and control must also be budgeted. This is a construction with designed couplings and a known reference. It does not derive microscopic control, accurate inertial frames or a cost-free global route lookup.

With $J$ stages of travel and measurement combined (count transitions), replace $2L$ by $J$ everywhere in the clock proof. The probability is unchanged, while at norm $B$ the time rises to $\pi J/(2B)$. A distant observer therefore need not be granted instantaneous access to the integrated curvature.

## 4. What does a return tell us about an arbitrary reader?

For $q=k^h>1$ equally weighted histories under inspection let the final detector vectors $r_a$ be unit vectors. Joint detectors and branch-dependent phases are allowed. The other links are untouched. Let $P$ be the all-zero port probability and $s$ the success probability for guessing the complete word from the detector, calibrated on equiprobable word inputs. Coherent propagation still gives $`P=\|\sum_a r_a/q\|^2`$. The exact upper boundary is

$$
s\le \frac{\big(\sqrt P+\sqrt{(q-1)(1-P)}\big)^2}{q}.
$$

This belongs to the family of [multipath discrimination and interference bounds of Bagan and colleagues](https://arxiv.org/abs/1708.03968). Here the interference test uses one particular port. We give the short argument, including destructive phases.

Write $\mu=\sum_a r_a/q$ and $z_a=r_a-\mu$. For a measurement with positive operators $E_a$ summing to identity, $\sqrt{qs}$ is the norm of the direct sum of $E_a^{1/2}r_a$. The part from $\mu$ has norm $\sqrt P$. Set $`A=\sum_a\|E_a^{1/2}z_a\|^2`$. Since $\sum_a z_a=0$, the squared norm for each $a$ is at most $`(q-1)\sum_{b\ne a}\|E_a^{1/2}z_b\|^2`$. Summing gives $A\le(q-1)(q(1-P)-A)$. The triangle inequality proves the bound.

For equality let $e_a$ be the standard basis, $u=\sum_a e_a/\sqrt q$ and

```math
r_a=\sqrt P\,u+\sqrt{\frac{q(1-P)}{q-1}}(e_a-u/\sqrt q).
```

These vectors are unit, average to $`\sqrt P\,u`$ and attain the displayed success by reading in the standard basis. One can prepare each by a controlled unitary before the ports recombine. Thus the bound is tight for joint access. At $P=1$ no reader beats chance. At $P=1/q$ a perfect record is possible. Yet phases alone, with all vectors parallel up to phase, can produce any $P$ in the interval from zero to one while conveying no information. For example continuously move from equal phases to the $q$ roots of unity. **A failed return cannot certify that anyone learned anything.** The detector needs its own check.
