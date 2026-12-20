# What crosses a boundary

[Four-page illustrated guide](What-Crosses-a-Boundary.pdf) · [Face sums and proof](FaceMap.md) · [Measuring loops](FaceGeometry.md) · [Stream](FaceStream.md) · [Formal algebra](Registers.lean) · [Checks](corners.txt)

**Follow-up.** [Two neighbours](ROOMS.md) tests full access to the control memory with a different comparison. [Wave evolution](WAVES.md) identifies a failure of the original stencil as an unrestricted time update. This paper uses its local identities.

A room can hold the same number of people at every count while a queue keeps moving through it. When equal numbers enter and leave, even a perfect history of the count misses the traffic. The physics question is which other readings can change when the record an observer keeps stays the same.

## 1. The quantity and the traffic

**[P]** In the [half-left stream](FaceStream.md), group three sites together. At each tick half stays and half moves one place left. Prepare each group with either $(1,1/4,1/4)$ or $(0,3/4,3/4)$. Both groups always average $1/2$. The difference between their outward flows, divided by the group size and measured over successive three-tick intervals, is
$$
\Delta J_n=\frac{3}{16}\left(-\frac18\right)^n.
$$
The two histories of means are identical for all time. The currents differ at every finite interval. Conservation determines **differences between neighbouring currents**, leaving a common flow invisible.

For $q\ge2$ sites and $q$ ticks on a line or a ring with at least two groups, exactly $q$ consecutive full reports of means suffice in the worst case to predict future means in the [old format](RESOLUTION.md). Keeping each group's initial mean and integrated outward flow instead requires exactly $q-1$ consecutive complete intervals to predict **both** readings. This saves one interval of history. Each report is richer. A rolling implementation still uses $q$ real numbers per group. Neither result applies to every possible stream.

## 2. A single-scale test of a proposed field law

Take changes from one uniform reference. Each material reading $T$ is a symmetric four-by-four table. Its rows describe density and flow across cuts in time and three spatial directions. Let $G$ be an independently specified geometric reading in the [released first-order model](Box.md). Use $D=\mathrm{diag}(-1,1,1,1)$ and put $U=DTD$, $W=DGD$. The sign convention makes conservation ordinary forward divergence in each column. No radial distance enters the grouping. The four axes, time sign, discrete translations and first-order equations are supplied structure.

Group $q$ ticks and $q$ steps in each direction. Sum each row on its own lower face. Write $B$ for these sums. They conserve exactly. Different rows sample different events, so the collected rows may not form a symmetric matrix. For geometry, [stacks of perimeter loops](FaceGeometry.md) compute the same face sums after normalization and conversion of signs. This defines the reading within the model. A symmetric double scan can detect an additional mixed moment. In one periodic example every aligned traction vanishes point by point while the second scan gives $1/16$.

**[H] Face cancellation.** Whenever a permitted change leaves all material face totals unchanged, all the corresponding geometric face totals stay unchanged too.
$$
BU=0\quad\Longrightarrow\quad BW=0.
$$
A device that computes its answer exclusively from the stored face totals must do this. It remains a physical hypothesis for an independent measurement of geometry. Finite capacity alone gives no reason for that device to discard the same information.

**[P] Conditional conclusion.** Suppose one translation-invariant deterministic response reads only the material table in a finite window of radius $R$ in each coordinate. Subtract its uniform output. Assume symmetric conserved outputs for the symmetric conserved preparations used. Allow the signed test family below. Set $q=12(R+2)$. Under these conditions and boundedness of one diagonal calibration on a real interval of nonzero length, the following statements are equivalent.

* Face cancellation holds on the specified probes around one intersection of a fixed grid.
* On every conserved fine input the change satisfies $G(x)=\kappa T(x)$ for a single real number $\kappa$.

The implication from the second statement follows by addition. For the other direction the [proof](FaceMap.md) uses three separated packets that can carry the same four-component load around one square of cells. Their responses add by locality. Two opposite loads and three loads adding to zero force a common additive response. Comparing six squares around a cube ties the different orientations together. Additional packets cancel a chosen patch's face sums. Differences of eight placements recover a single row at the centre. Fifteen placements cover all four rows. Symmetry identifies one scalar function and a single calibration gives linearity. Only the input probes move. The grid remains fixed.

The proof replaces the requirement in [the previous argument](Coarse.md) that the same law apply before and after reprocessing whole tables. It introduces a particular face record, many local tests and access to their preparations. The two grouping operations are distinct. The value and sign of $\kappa$, a uniform offset and physical applicability do not follow. The error bound in [the finite integer proof](FaceMap.md) uses the stated unrestricted packet family and exact conservation. It is not an experimental error budget.

## 3. Restricting the tests to finite geometric disturbances

**A failed shortcut.** Conservation does not guarantee that a compact input table is the Einstein tensor of a compact step change. Take $U=u_{02}u_{02}^{\mathsf T}\delta$ with $u_{ij}=e_i\Delta_j-e_j\Delta_i$ as in [the face proof](FaceMap.md). Sum after multiplying by $(-1)^{x_0+x_1}$. In that alternating reading $T_{22}-T_{33}=4$. At the resulting difference vector $(-2,-2,0,0)$ the [geometric formula](FaceGeometry.md) forces equality of those entries. This rules out compact steps and an even-periodic step solution for the corresponding periodic fold. Applying a finite-window rule directly to obtain the steps from arbitrary tables would run into this obstruction for nonzero coupling.

**[P] A replacement.** The real conditional result in section 2 still holds when the required null probes are restricted to tables of the form $U=D\mathcal E(h)D$ for compact symmetric steps $h$, where $\mathcal E$ is the given linear Einstein operator. This is a restriction on the **shapes of the input changes**. The measured output remains a separate response. We do not assign it the generating step field.

Here is the modification of the proof. For each square in directions $i,j$, write $s_a=D_{aa}$. In the two other directions use an interior slot as before. All entries below are step impulses at the same chosen transverse slot. Unspecified components are zero. Each choice generates the same four-edge circulation as its counterpart in the original proof.

| Load | Position in $(i,j)$ | Nonzero step entries |
| --- | --- | --- |
| $e_i$ | $(0,1)$ | $h_{rr}=s_i s_j s_r$ for one $r\ne i,j$ |
| $e_j$ | $(1,0)$ | $h_{rr}=-s_i s_j s_r$ for one $r\ne i,j$ |
| $e_k$, $k\ne i,j$ | $(0,1)$ | $h_{ik}=h_{ki}=-s_i s_j s_k$ |

To verify this table, sum over the two transverse directions. All transverse differences vanish because support stays inside the slot's cells. Write $p_a=\Delta_a$ and set the two transverse $p$'s to zero in the geometric formula. For $h_{rr}$ the signed $i,j$ block is

```math
s_i s_j s_r
\begin{pmatrix}p_j^2&-p_i p_j\\-p_i p_j&p_i^2\end{pmatrix} h_{rr}.
```

For $h_{ik}=h_{ki}$ the active entries in column $k$ are $s_i s_j s_k(-p_j^2,p_i p_j)^{\mathsf T}h_{ik}$. The other active row entries vanish in this case. Transverse normal faces see no change. Summing across the two cuts now gives the claimed loads. The support in a transverse coordinate is within $[h-2,h]$ at slot offset $h$. In the separation argument this increases the forbidden span to at most $6R+6$, still less than $6R+12$. The slots and all the cube comparisons remain available.

For each target window use [open-box reconstruction](Box.md) to match $T$ there. Retaining the step field on the window and its two forward layers gives a compact geometric input supported on a box of side $2R+5$. The exterior can change. Decompose this new patch's actual totals into squares and cancel them using the geometric impulses above. Sums, shifts and multiples stay in the compact geometric image. The target window and its response have not changed. This supplies every local comparison used in the real proof. No bound on step size uniform in $R$ follows. The explicit integer cost estimate of the earlier extension is not needed or transferred here.

## 4. What we prepared and what could fail

[Exact checker](corners.py) · [Integer transcript](corners.txt) · [Independent loop calculation](FaceGeometry.txt) · [Stream ranks](FaceStream.txt)

For $R=1$ and $q=36$, the 16 cells around a corner have 32 shared faces and 24 squares, with 17 independent cycles per column. The check uses all 24 orientation and column choices, six three-packet cancellations, sixteen cube comparisons, eleven central patterns at fifteen offsets each and two timing patterns. It runs once using bare conserved packets and once using compact geometric steps. The latter uses doubled diagonal basis inputs to keep steps integral. The two suites sample the argument. They do not exhaust its hypotheses.

| Input family | Histories | Range of lane counts | Nontrivial local swaps reversed |
| --- | ---: | ---: | ---: |
| Conserved packets | 213 | 3,984 to 4,240 | 9,212 |
| Compact step changes | 213 | 3,904 to 4,368 | 31,607 |

**How signed changes fit positive populations.** Use the [reversible lanes](fronts.py) with the matrix $N$ from that file. Encode a physical integer change $T$ by applying the label function to $NTN^{\mathsf T}$ about a common positive background. Substitution gives a flux change of $16T$. For any finite collection of bounded integer histories the increments are bounded, so a large enough common background and finite lane capacity suffice. After streaming, the incoming state at a site and the desired next state have the same four charges by signed conservation. A prepared local transposition exchanges those states and fixes the others. It is its own inverse. Reverse the transpositions and then the stream to recover the preceding state.

This uses a prepared command at each changed event. A finite schedule can be recorded on rotating local tapes with blank commands outside the run. The calculation checks the swaps and reverse stream, with baseline 4,096 and capacity 8,191. It assumes that command records neither add a varying measured charge nor influence the response separately. It establishes controlled inputs. It does not derive that freedom from an undriven gas, or measure actual gravity.

**A test that loses.** Compare $W(x)=U(x)$ and $W(x)=U(x-e_0)$. Both preserve symmetry and conservation and agree on every constant. Start with the geometric $e_0$ packet in plane $0,1$ and move it one tick earlier. The input has zero face sums. The immediate response gives zero. A lag restores the original square with four changes of magnitude one. Both responses have compact geometric realizations on this preparation. The two rules therefore disagree even under the restriction in section 3.

For a physical test, specify a time origin, spatial registration, independent timing reference, response radius, baseline, flux calibration, detector corrections and joint uncertainty **before** comparing. Measure the two sets of faces independently. A resolved geometric change on a verified null input rejects the joint face hypothesis and calibration, subject to the stated preparation assumptions. If input cancellation is only approximate, a justified bound on leakage is needed. A timing offset of the meter itself could imitate the lag. See the [paired timing test](FRONTS.md). No physical tick scale, detector or laboratory data are supplied here.

## 5. What is formal

[Registers.lean](Registers.lean) checks five statements including the algebra of the three slots, the extraction from signed cancellation lists, the common rate and the implication for the earlier ruler equation with its explicit clock, reference, continuity and positivity assumptions. Its final theorem applies to the actual tables after the reference convention is matched. The signed lists in the proof are obtained by taking the eight differences of the corrected face experiments, using oddness for negative coefficients. The spatial constructions, the passage to a compact window, the perimeter identities, the stream result and the error estimate are written mathematics. [Compilation and axioms](Proof-audit.txt) · [Reproduction instructions](README.md).

The unresolved question is why independently measured geometry would forget exactly the changes erased by the material face totals. A successful answer would also have to explain the allowed inputs and the clocks that define the material table. The result here is conditional and first order.
