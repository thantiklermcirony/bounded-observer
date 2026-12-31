# What a real twelve-edge test can tell us about an unseen record

**Bounded Observer R527 · Retrospective analysis and a conditional theorem**  
[Reproduction script](evidence.py) · [Numerical transcript](evidence.txt)

A reader who knows every correlation in a plane can still be missing exactly the information needed to decide what someone outside the experiment could learn. We can bound that ambiguity sharply for two qubits. First we check how well a planar model predicts actual measurements left out of its fit.

## 1. Which observations are available?

Tan and colleagues conducted a chained Bell experiment on trapped beryllium ions. We use their twelve setting pairs with six inputs on each side. The settings were chosen in blocks of 100. They used fluorescence measurements to decide whether a trial qualified. They reported that results varied with position in a block. [Published paper](https://doi.org/10.1103/PhysRevLett.118.130403) · [Open manuscript, equations 7–11 and supplemental pages 7–10](https://arxiv.org/pdf/1612.01618)

We transcribed the *all trials* portion of [Table III, page 9](https://arxiv.org/pdf/1612.01618#page=9) and reduced each row to its trial total and number of failures. For rows 1–11 a failure is BB or DD. For row 12 it is BD or DB. Every total equals the sum of the four cells. Across 136,007 retained trials there were 3,580 failures. The sum of the twelve row failure rates is **0.31470084**, agreeing with the reported 0.315 in [Figure 8](https://arxiv.org/pdf/1612.01618#page=10). The corresponding signed sum is **11.37059832**. The score weights settings equally even when their trial totals differ.

**Source discrepancy.** In the separate 50th-trial portion of that arXiv table the printed row totals sum to 1,363, while the outcomes sum to 1,361 as given in the article. Rows 1, 5, 7 and 12 differ by one count each. We do not correct those entries or use those columns for inference. The all-trials aggregate includes the central trials. We have not independently reconstructed the experiment's memory-robust analysis.

## 2. Predict three unused Alice settings

Index rows by $r=0,\ldots,11$. In coordinates adapted to the nominal measurement phases put

$$
a_r=(2\lfloor r/2\rfloor+1)\pi/12,\qquad b_r=2\lfloor(r+1)/2\rfloor\pi/12,\qquad u(x)=(\cos x,\sin x)^\top .
$$

Here $b$ reverses Bob's phase convention and extends his final angle from zero to $\pi$ to absorb the changed closing sign. The overall outcome reversal is absorbed into the matrix. If each device realizes the stated planar directions on a stable two-qubit source with binary spin readout, the signed correlation has the form

$$
y_r=1-2p_r=u(a_r)^\top M u(b_r)
$$

where $p_r$ is the failure probability. This uses only four entries of a correlation matrix. It does not require choosing a pure state or a preferred direction outside the two planes.

Fit $M$ by ordinary least squares to the equally weighted row correlations for printed rows 1, 2, 5, 6, 9 and 10. These are the odd-numbered Alice settings. Predict the remaining six rows, with all three even-numbered Alice settings excluded from calibration. Exchange the two groups and repeat. Both design matrices have rank four. This is retrospective cross-validation. The table was public and visible before the analysis. No prospective blinding is claimed.

| Fit on odd Alice settings | Forecast | Observed |
|---|---:|---:|
| Failure rate, row 3 | 2.9465% | 2.9264% |
| Row 4 | 2.2456% | 2.1156% |
| Row 7 | 2.9170% | 2.8626% |
| Row 8 | 2.2518% | 2.2804% |
| Row 11 | 2.9867% | 3.1430% |
| Row 12 | 2.3091% | 2.4854% |
| Sum of six signed correlations | 5.68687 | 5.68373 |

The first fit uses 68,564 retained trials and predicts rows with 67,443 trials. Its mean absolute error in failure probability is 0.0943 percentage points. The reverse fit gives 0.1431 percentage points.

**A simpler competitor survives.** Fit one common rate, or one rate for each orientation of the adjacent settings, by the same least squares procedure. Summing held-out binary log scores over both folds, the two-rate model exceeds the one-rate model by 30.816 natural log units and exceeds the full planar model by **1.272**. The two-rate model can describe a relative phase offset with reduced contrast. The experiment shows a repeatable orientation difference but offers little reason here to prefer four parameters over two. These are descriptive scores. We do not treat the trials in a block as independent evidence for a likelihood ratio.

A separate linear program asks how far *all twelve observed rates* are from a single planar model. It minimizes the largest absolute residual. The minimum change is 0.14882 percentage points. The fitted matrix is a contraction, and the script checks the primal and dual values. This is a discrepancy of empirical frequencies, with sampling error and device variation unresolved.

## 3. Two physically different completions of one measured plane

Here is what even an exact correlation fit could leave undecided. Assume calibrated spin measurements on an otherwise arbitrary two-qubit density operator. Only the correlations in the plane are fixed. No marginal or other tomography constraints are imposed. Use local orthogonal changes of coordinates within the planes to write $M=\mathrm{diag}(h,g)$ with $1\ge h\ge g\ge0$. Each extends to proper three-dimensional coordinates by choosing the sign of the normal. Use coordinate order $Z,X,Y$.

Let $F_L(a,b)=a S_L(b/a)$ for $a\ge b\ge0$, with value zero at $a=0$, using the R526 spin optimum. The following spin-score statement is conditional on that result. The outside-guessing statement below is independent of the R526 optimization.

**Sharp range for the best spin score over all compatible states.**

$$
F_L(h,g)\ \le\ \max_{\text{spin settings}}\mathrm{score}\ \le\ F_L(1,h).
$$

For binary measurements allowing a constant answer take the maximum of each endpoint with $L-2$.

The lower bound follows by staying in the measured plane. To see the upper bound, let $s_1\ge s_2\ge s_3$ be the full singular values. Some unit vector in Bob's plane maps into Alice's plane, since killing one normal component is one homogeneous condition in two unknowns. Thus $s_3\le h$. The products of the matched Pauli operators along the first two singular directions commute and have means $s_1,s_2$. Their product is a signed Pauli product along the remaining directions. For two commuting signs $P,Q$, positivity of $(I-P)(I-Q)$ gives $s_1+s_2\le1+\langle PQ\rangle\le1+s_3$. Also $s_1\le1$.

For the optimal planar strategy write its spin score as $s_1 A+s_2 B$. Reflections and axis exchange let us take $A\ge B\ge0$ since they can only improve the value if signs or order were wrong. Then

$$
s_1(A-B)+(s_1+s_2)B\le A+hB\le F_L(1,h).
$$

For explicit witnesses put $c=g/h$, $d=\sqrt{1-c^2}$, taking $c=1$ at $h=0$. Use zero local Bloch vectors and the following full correlation matrices,

```math
T_-=\begin{pmatrix}h&0&0\\0&g&0\\0&0&-hg\end{pmatrix},
\qquad
T_+=\begin{pmatrix}h&0&0\\0&g&hd\\0&d&-c\end{pmatrix}.
```

The first is a mixture of the four Bell states labelled by their commuting $ZZ,XX$ eigenvalues $i,j=\pm1$, with probabilities $p_{ij}=(1+ih)(1+jg)/4$. The second is a Bob rotation of $\mathrm{diag}(h,h,-1)$, itself a mixture of two Bell states with $ij=1$. The two leading singular values are respectively $(h,g)$ and $(1,h)$. Both bounds are therefore attained. Mixing the witnesses fills all intermediate optimum values by continuity. These two states give identical joint outcome tables at **every** pair of in-plane spin settings, even if their zero marginals are also recorded.

**Sharp range for an outside prediction.** Give an ideal outside observer the entire purification apart from the two qubits, together with the identity of Alice's chosen planar direction $n=(n_z,n_x)$. Keep Bob's outcome private. Let $D$ be twice the observer's best probability of guessing Alice's result minus one. Put $n_\perp=(-n_x,n_z)$. Then

```math
0\le D\le \sqrt{1-\|M^\top n_\perp\|^2}.
```

The **same two states** attain these endpoints in reverse order, for every Alice direction simultaneously. The stronger possible spin optimum can coexist with no external predictive advantage. Inferring the existence of an outside record from a deficit in one score alone is unwarranted.

For the upper bound take Alice's spin on $n$ times the outside guess observable and her spin on $n_\perp$ times Bob's spin aligned with $M^\top n_\perp$ (arbitrary if zero). Choose a binary projective guess, extending freely on any tied subspace. The two products are anticommuting signs. Their means $`D,\|M^\top n_\perp\|`$ have sum of squares at most one, by squaring any real linear combination. For $T_+$, Alice's normal spin has a perfect partner on Bob's full sphere. Using this normal in place of $n_\perp$ forces $D=0$ throughout Alice's plane.

For $T_-$, in a canonical purification the difference of the two subnormalized states of the outside observer is the transpose of $`\sqrt\rho\,(n\cdot\sigma\otimes I)\sqrt\rho`$. Projecting onto its positive and negative eigenspaces gives $D$ equal to the trace norm. In the Bell basis split as $(++,--)$ and $(+-, -+)$ the matrix before transpose has zero diagonal blocks and off-diagonal block

```math
B=
\begin{pmatrix}
n_z\sqrt{p_{++}p_{+-}} & n_x\sqrt{p_{++}p_{-+}}\\
-n_x\sqrt{p_{--}p_{+-}} & n_z\sqrt{p_{--}p_{-+}}
\end{pmatrix}.
```

Here the singlet is $(|01\rangle-|10\rangle)/\sqrt2$. Thus $`D=2\|B\|_1`$. Since $`\|B\|_1^2=\mathrm{Tr}(BB^\dagger)+2|\det B|`$, substitution gives $D^2=n_z^2(1-g^2)+n_x^2(1-h^2)$, exactly the upper bound. Continuity along the mixture again gives every intermediate value for a fixed target. The two ranges are separate statements. Their Cartesian product need not be attainable.

## 4. Applying the bounds, with assumptions visible

Treat the first calibration fit as if it were the true planar matrix. Its singular values are **0.98240684** and **0.98079149**. The possible best twelve-edge spin scores then span **11.37785 to 11.49251**. For the first nominal Alice direction the ideal outside guessing chance spans **50% to 59.42%**. The upper bound across all planar directions is **59.75%**. These conditional calculations treat sampling error as zero. The measured settings were not optimized for this matrix. The empirical signed sum of 11.37060 below the range of *optima* is consistent with that distinction.

**Sensitivity to counting noise.** Suppose, additionally, that each training row has independent Bernoulli trials at a fixed probability and its sample size can be treated as fixed independently of outcomes. Form six exact binomial intervals sharing a 5% error budget equally. Transform the resulting box of correlations by the same least squares map. For a matrix $M$ in this image,

$$
g\ge\frac{\mathrm{Tr} M-\sqrt{(M_{11}-M_{22})^2+(M_{12}+M_{21})^2}}{2}.
$$

Indeed the right side is the smaller eigenvalue of its symmetric part, a lower bound on $`\|M v\|`$ for each unit $v$ by Cauchy–Schwarz. Its concavity makes the 64 corners sufficient for its minimum. The resulting simultaneous lower limit on $g$ is approximately 0.96703, giving an outside guessing cap of about 62.74% for any in-plane Alice axis under those assumptions. Block dependence, trial-dependent heralding, imperfect calibration, extra levels or leakage can invalidate this inference. We have no basis to advertise this as a memory-robust experimental bound.

**What this checks.** The data test the transfer of a planar correlation law across held-out settings. The spin maximum itself was never scanned in three directions, and the orientations do not resolve even the small in-plane anisotropy against the simpler two-rate account. We found no independent full state tomography for this specific run. The separate [three-setting photonic study by Zhang and colleagues](https://d-nb.info/1371651205/34) uses different preparations and coincidence measurements. Its data cannot complete this ion matrix.

One additional measurement pair would distinguish the two exact witnesses when $h>0$. Measure Alice's normal against Bob's direction $(0,d,-c)$ in the fitted singular coordinates. The predicted correlation is **one** for $T_+$ and **$g^2$** for $T_-$. A general state could lie outside this two-witness family. For a sharp experimental test, record independently calibrated three-axis correlations on one sample, freeze the predicted maximizing settings and test those and equal angles on new randomized trials. Release the complete block sequence, actual axes, herald information, missing records and detector calibration. Such a test could check the optimized score and bound outside knowledge conditional on the model. It would still require a separate argument to show that boundedness selects quantum mechanics.

**Replay.** Run [evidence.py](evidence.py) with Python, NumPy and SciPy for the [transcript](evidence.txt). No network or external files are required. In addition to the measured counts, it tests 67 synthetic witness pairs at 51 angles each. These checks and paper arguments have not been formalized in Lean.
