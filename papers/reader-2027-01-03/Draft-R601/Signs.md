# Three comparisons for six histories

**R601 · A phase test for finite wavelengths · Numerical inputs and a conditional decision theorem**

[Finite solver](Finite.md) · [Harmonic expansion](Parity.md) · [Nonlinear launch](Launch.md) · [Sampling](Decision.md) · [Checks](signs.py) · [Transcript](signs.txt) · [Lean](Signs.lean)

## 1. A change of question

The [R600 test](../Draft-R600/Ratio.md) measures a precise ratio of magnitudes. What if the small displaced wave reverses direction as we change the imposed wavelength? Two independent formulations of the linearized evolution find such a reversal. The six zeros appear close together, spread between transverse wave numbers 1.20126 and 1.20765. These are estimates. Our detector needs only the signs at selected points. It makes no assumption about the number of roots in between.

Consider dimensionless horizontal periods $L,L$ and vertical period $\pi L$ in [the model](../Draft-R600/Room.md). Probe with $q=2\pi(u,v,0)/L$ and azimuth $\phi=\arg(u+iv)$ for integer indices $(u,v)$. Use the complex linear response assembled from real quadratures. For each input measure the central coefficient $P$ and one sideband at $q+4e_z$. Undo the known angular phase by multiplying the latter by $e^{2i\phi}$, giving $S$. The [rotation and reflection argument](Parity.md) makes both real in the chosen chart. The coordinates of the probes have to be supplied or measured.

The following are integer index pairs. Probe 0 is a reference. The signs in the second table apply to **both** rooms.

| Probe | L = 268 | L = 346 |
|---|---|---|
| 0 | (1, 0) | (13, 0) |
| 1 | (48, 18) | (5, 66) |
| 2 | (51, 6) | (65, 13) |
| 3 | (41, 31) | (7, 66) |
| 4 | (46, 23) | (53, 40) |
| 5 | (51, 7) | (47, −47) |

| Index $k$ | Bias | Signs for probes 1 to 5 | Smallest absolute shifted coefficient at 268, millionths |
|---|---|---|---:|
| 0 | −1 | + + + + + | 2.687 |
| 1 | −1/2 | + + + + − | 1.042 |
| 2 | −1/3 | + + + − − | 0.862 |
| 3 | 0 | + + − − − | 1.858 |
| 4 | 1/2 | + − − − − | 3.518 |
| 5 | 1 | − − − − − | 2.176 |

See [268 results](finite.txt) and [346 results](odd.txt). All central responses and both reference channels are positive in these tables. Each table is conditional on the stated six biases and the numerical calculation. These settings were selected after exploring the response. No experimental data went into them.

## 2. A rule independent of two sorts of gain

Write $p_j=u_j v_0 P_j$ and $s_j=u_j v_1 S_j$ for nonzero complex row gains $u_j$ and column gains $v_0,v_1$. The latter may include different central and sideband transfers. A common shift of vertical origin contributes the same phase to every sideband relative to its parent. Each drive can have its own strength and phase. The four coefficients give
$$
 C_j=\frac{s_jp_0}{p_js_0}=\frac{S_jP_0}{P_jS_0}.
$$
Hence only the sign of $`\mathrm{Re}\,C_j`$ is needed. Unknown positive multipliers on individual entries are also harmless for sign. An unknown phase on just one entry can flip the answer. A sensor with an arbitrary transfer depending jointly on input and output frequency needs additional calibration.

**Conditional theorem.** Assume the signs in section 1 and the stated transfer law. Ask whether comparison 3 is positive. If yes, ask 4, and ask 5 only when 4 is positive. If no, ask 2, and ask 1 only when 2 is negative. This returns $k$ because comparison $j$ is positive exactly for $k+j\le5$. A binary decision tree with two comparisons has at most four leaves. Three adaptive comparisons are therefore necessary and sufficient for these six possibilities. With a fixed subset of these five comparisons every cut is necessary, since one adjacent pair differs only there. This lower bound does not cover arbitrary measurements or a quantitative amplitude readout.

Obtaining a comparison takes two complex Fourier readings per new wave plus a shared reference pair. Repeated experiments, synchronized phases, a known orientation, sufficient spatial access and repeatable preparation are extra resources. In a single write with all probes present, adaptation can save analysis but need not save preparation.

## 3. Deterministic tolerances

Suppose each of the four complex readings differs from its ideal value by at most $\epsilon$ times that value's modulus. The disk of possible multipliers lies in a sector of half-angle $\arcsin\epsilon$ by tangency. Thus $4\arcsin\epsilon<\pi/2$ preserves the sign. This gives a sharp worst-case threshold $\sin(\pi/8)=0.38268343\ldots$ for the sign of this comparison. Tangent errors in opposite directions on the numerator and denominator attain the boundary. This statement concerns a worst-case complex **relative** error. A tiny sideband makes the absolute precision demanding.

The [Lean checks](Signs-log.txt) verify the gain cancellation, the tree and two lower bounds. They include a rational sufficient case at $3/8$. A multiplier $x+iy$ in that disk has $x>0$, $55y^2\le9x^2$ and $|y|\le0.41x$. Multiplying two such factors puts the absolute imaginary part below the real part. The product of two such pairs then has positive real part. Conjugating denominator factors preserves the sector.

For the printed numbers in normalized action units, each test side exceeds $`8.6\,10^{-7}`$ in magnitude. The other three factors exceed $`2.7\,10^{-5}`$. A uniform absolute error of $`8\,10^{-7}`$ after restoring the normalization is sufficient since $\arcsin(8/8.6)+3\arcsin(0.8/27)<\pi/2$. These are budgets against the tabulated model. Propagation error, imperfect preparation, finite amplitude, sensor error and drift must **share** the budget. A digit in a floating transcript does not bound these effects.


## 4. How a seventh history fools the test

Insert one extra stream bias $+1/12$ with identical initial aggregate pressures and the same material. This was an additional numerical challenge after choosing the probes. The [propagation](seventh.py) obtains **++−−−** in both rooms, which the tree reports as 0. The mistake is logical if the six candidates are treated as exhaustive. It persists with perfect sign readout.

More generally, if the six comparisons including the reference are strict at an interior bias, continuity keeps all those signs constant on an open interval of biases. The background and first variation depend continuously on the positive stream weights, and the density crossing is transverse. The same argument works at each point of a finite strictly decided adaptive path. Finitely many strict signs cannot identify an unknown continuous parameter exactly.

**An abstention rule.** In a full read, check all five signed cross ratios against the finite table. Require the sign pattern and keep a label only if *every* observed magnitude is within a factor $f=((1+e)/(1-e))^2$ of its model value. Return unresolved if zero or multiple labels qualify. This assumes common factorized gains including their magnitudes and at most $e$ relative error in each complex reading. The factor bounds all four error contributions. For $e=0.01$ even the two error neighborhoods cannot intersect if a single magnitude differs by more than $f^2<1.084$. Against label zero the largest disagreements for the extra gas are factors [2.045 and 1.607](seventh.txt). The other five labels are excluded by signs. This is a rejection of that particular impostor conditional on the numerical values. At any positive tolerance closer biases can still pass. The abstention check uses additional measurements beyond the tree.

## 5. One writing interval with several waves

In the 346 room all six horizontal $x$ indices are odd. Translation by 173 cells reverses all the input cosines. When the launch and evolution are translation equivariant and use the same starting section, uniqueness relates the two solutions at opposite amplitudes. Projection onto any target mode therefore gives exactly an odd function $Y(t)$ of the common drive scale $t$. The same holds after sampling on the full horizontal grid. [Launch](Launch.md) gives an exact local constraint branch including the induced change of the mean, which need not be odd. It is essential to use unchanged material labels to compare the two readings.

For an analytic measurement bounded by $B$ on the disk of radius $R$, set $F(t)=Y(t)/t$ with the continuous value at zero. Then
$$
 \left|\frac{4F(t/2)-F(t)}3-Y'(0)\right|
 \le \frac{B}{3R}\frac{(|t|/R)^4}{1-(|t|/R)^2}.
$$
The cubic coefficient cancels. For the remaining odd powers $t^{2j+1}$ the absolute multiplier is $(1-4^{1-j})/3\le1/3$. Apply Cauchy's estimate and sum. With absolute noise $\eta$ per raw reading the same formula incurs at most $3\eta/|t|$ additional error if phase and amplitude are calibrated between runs. This quantifies why ever weaker excitation by itself need not improve an experiment. Values of $B,R$ for a completed physical readout are unknown.

There is a second protection. For each finite multiset of input waves and their negatives, form the six signed multiplicities. Subtract the desired output frequency once. If the remaining vector of counts is nonzero, its dot products with the horizontal index lists must vanish modulo $L$ to alias into that output. Exact continuous mixing requires both dot products to vanish over the integers. [Exhaustion](signs.py) in increasing sum of absolute multiplicities gives first nonzero modular relations of length 9 and 14 at 268 and 346. Hence in the second room all generated terms of degree at most 12 at a target consist only of that target plus cancelling pairs. The length-14 example shifts by a whole sampling frequency. This counts possible products without asserting that their coefficients are nonzero. Terms with cancelling pairs include cubic self and cross effects. The argument needs translation-equivariant analytic dependence on the independent inputs. No assumption that the gas itself is linear is needed for this selection rule.

## 6. A finite separation result without a grid fit

The [analytic continuation](Parity.md) supplies a qualitative check independent of the fitted choice of sign probes. Let $P_b(r),S_b(r)$ be the two real coefficients. For each pair of biases the function $S_b P_c-S_c P_b$ is real analytic along the real wave-number line. Its value at the continued origin is nonzero by the [R600 ratio intervals](../Draft-R600/Ratio.md). Its zeros on a bounded closed interval are therefore finite. The same holds for $P_b,S_b$ and $S_b P_c+S_c P_b$. Take the finite union over the six labels and their pairs. Outside that exceptional set a single calibrated magnitude ratio distinguishes the six in exact arithmetic. Every open passband contains admissible finite transverse modes outside that set as the allowed even room sizes grow, since their union is dense. This gives existence without a useful gap. The numerical sign test addresses the different problem of comparing phases with unknown transfers.

