[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R106/Lab/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Two records can reveal a phase that neither shows alone

[R106](../README.md) · [Published experiment](https://doi.org/10.1103/PhysRevX.10.021055) · [Graph coordinates](../../../../papers/observation-2026-12-24/Inside-R106/Lab/figure4d.csv) · [Offline calculation](../../../../papers/observation-2026-12-24/Inside-R106/Lab/check.py) · [Results](../../../../papers/observation-2026-12-24/Inside-R106/Lab/results.txt)

In a superconducting device one qubit was read before another caught a pulse of sound. Keep either recorded answer on its own and it barely distinguishes two groups of phase settings. Compare the two answers and the chance of a correct guess rises from **50.20% to 57.53%** in a decision problem constructed from the published graph. Every plotted setting contributes. No outcome of the second qubit is discarded.

How much information about the original path escaped into an unseen field? This is a different question. Two explicit quantum models reproduce the same visible predictions within a declared tolerance of the graph. Each has **one hidden qubit**. An outside observer guessing the path from that qubit alone succeeds **50%** of the time in one model and **98.54%** in the other. The four outcome probabilities do not select between these models by themselves.

## 1. What the experiment did

[Bienfait et al., Figures 3–4](https://clelandlab.uchicago.edu/pdf/bienfait_eraser_PhysRevX_2020.pdf#page=5) used two superconducting qubits and a surface acoustic wave channel. The first qubit, Q1, released part of an excitation into the channel. The two alternatives were an excitation travelling as sound and one remaining in Q1. Detuning set a relative phase. A second acoustic pulse could mark the branch in which Q1 retained the excitation.

Without that marker, the authors reported a peak-to-peak change of 0.49 in Q1's excitation probability. With marking, the local fringe largely disappeared. Q1 was measured at 650 ns. In the erasure setting Q2 caught the marker, underwent a rotation and was read at 1.1 microseconds. Sorting earlier outcomes by this later result revealed opposite fringes. The two results must be brought together. No message travels back to Q1.

Separate three labels.

* **Path** asks which of the two intermediate alternatives was present in a branch calibration. A marker can carry information about this label.
* **Phase setting** is an external input to the interferometer. The binary decoding task below asks about its group.
* **Output** is the observed pair of ground or excited labels. In the erasure basis Q2's output is not a direct reading of the path. A bit written after recombination can report the interference result without copying an earlier path.

Loss of a local fringe can occur when a marker becomes correlated with the paths, even in reversible evolution. Uncontrolled phase noise can also wash it out. Ignoring the marker gives the marginal distribution. Access to a rotated marker record permits a different, joint measurement statistic. Neither a small marginal fringe nor a recovered conditional fringe alone proves where information went. See [Schwindt, Kwiat and Englert](https://doi.org/10.1103/PhysRevA.60.4285).

## 2. A decision problem using the full graph

[Figure 4(d)](https://clelandlab.uchicago.edu/pdf/bienfait_eraser_PhysRevX_2020.pdf#page=6) gives four output frequencies at each of 66 horizontal positions. Number the positions from left to right. Choose a fair bit. For the outer class select uniformly among rows 1–16 and 51–66. For the middle class select uniformly among rows 17–50. Give the reader one pair of outputs, with no position, acquisition order or control electronics. This is a retrospective comparison of plotted distributions. The experiment did not report a randomized guessing trial.

| Class | gg | ge | eg | ee |
|---|---:|---:|---:|---:|
| Outer | 0.32994 | 0.24703 | 0.17242 | 0.25061 |
| Middle | 0.25761 | 0.32122 | 0.24873 | 0.17243 |

The first letter refers to Q1. For two equally likely distributions $p,q$ the best success probability is $(1+\mathrm{TV}(p,q))/2$, where $\mathrm{TV}=\tfrac12\sum_y|p_y-q_y|$. Choose the class with larger probability at the observed outcome. Both equal outcomes favor the outer class and both unequal outcomes favor the middle. Thus **testing whether the answers match** attains the full pair optimum here.

| Allowed reading | Success from the plotted laws |
|---|---:|
| Q1 alone, best rule | 0.50093 |
| Q2 alone, best rule | 0.50199 |
| Equal versus unequal, both qubits | 0.57525 |

A narrower comparison of rows 1–4 and 63–66 against 30–37 gives 0.61489 for the pair and 0.50383 for the better single register. This changes the question and uses the same experiment.

### How much error removes the advantage?

Let $\Delta$ denote the advantage of the fixed equality rule over the best single-register rule. Suppose each class distribution can change by total variation at most $\epsilon$. Success for a fixed rule moves by at most $\epsilon$, as does the optimum over single-register rules. Hence the gap is at least $\Delta-2\epsilon$. For the full graph $\Delta=0.07326275$. At $\epsilon=0.012$ the gap is at least **0.04926**.

The bound is sharp here. Compare the equality rule with the original best single-register rule. In the outer distribution transfer $\epsilon$ probability from an outcome where only equality is correct to one where only the single-register rule is correct. Reverse the transfer in the middle distribution. The [calculation](../../../../papers/observation-2026-12-24/Inside-R106/Lab/check.py) checks nonnegativity and equality at the stated tolerance and at break-even, $\epsilon=\Delta/2\approx0.03663$. This is the threshold for the **fixed** rule. An optimized pair decoder could still do better.

Separately, let a fraction $f$ of each complete class be unreported trials with arbitrary output laws. For a four-outcome completion the worst gap is $(1-f)\Delta-f$, since those trials can score entirely for a competing rule. The script constructs the tie at $f=0.06826$ rounded. This does not estimate actual losses. It does not cover a class-dependent prior or extra information in a fifth outcome.

## 3. What a lost system could know

Here we add a physical hypothesis. The apparatus has balanced alternatives with orthogonal normalized full states $|a\rangle,|b\rangle$ after a common evolution. The setting changes only their relative phase. For every displayed row the full state can be represented as

$$
|\psi_\phi\rangle=(|a\rangle+e^{i\phi}|b\rangle)/\sqrt{2}.
$$

An initially mixed apparatus can include a purifying system. The two-qubit output is read with a fixed measurement on the accessible part. The hidden part $E$ is separate. These assumptions exclude an independent path-dependent change of the device with the phase setting, external setting readout and setting-dependent selection of trials.

Let $T$ be the recorded equality sign, +1 for equal and −1 for unequal. Let $M$ be any hidden binary path guess, +1 for branch $a$. Both are Hermitian contractions on separate systems. Its path advantage in the conventional normalization is

$$
D=\tfrac12(\langle a|M|a\rangle-\langle b|M|b\rangle),\qquad
P_{\rm path}=(1+D)/2 .
$$

The maximum separation of equality probabilities over phases is $|\langle a|T|b\rangle|$. This follows by expanding the probability using the effect $(1+T)/2$. The ordinary [Englert tradeoff](https://doi.org/10.1103/PhysRevLett.77.2154) has a convenient proof for this output. Adjoin a bookkeeping qubit to form $(|0\rangle|a\rangle+|1\rangle|b\rangle)/\sqrt2$. The observables $Z\otimes M$ and $X_\theta\otimes T$ anticommute because the path Pauli matrices anticommute and $M,T$ commute. Choose the equatorial angle $\theta$ so their expectations are $D$ and $|\langle a|T|b\rangle|$. Every real unit combination has square bounded by the identity. Therefore

$$
D^2+|\langle a|T|b\rangle|^2\le1.
$$

Rows 66 and 32 give an observed equality-probability span of 0.24319573. If **every row** is accurate within 0.012 total variation, the true span is at least 0.21919573. The best hidden path success is then below **0.98785**. This uses no calibration of the horizontal axis in radians. The simultaneous row assumption permits choosing the widest pair after reading the graph. It is stronger than bounding just the two class averages.

### Two indistinguishable models of the visible records

Is the upper bound remotely attainable? Use the same outcomes $y$ and fit a curve

$$
p_y(\phi)=t_y+c_y\cos\phi+s_y\sin\phi,\qquad
\sum_y t_y=1,\quad\sum_y c_y=\sum_y s_y=0.
$$

The [script](../../../../papers/observation-2026-12-24/Inside-R106/Lab/check.py) specifies rounded coefficients from a one-period harmonic fit to the plotted order. It steps around the unit circle using the rational half-angle tangent $4837/100000$ starting at phase zero. This supplies one possible phase progression, without identifying the actual detuning calibration. Exact rational arithmetic verifies a maximum total variation discrepancy below 0.01079 across all 66 rows and $`c_y^2+s_y^2<t_y^2`$.

For each outcome choose normalized vectors $u_y,v_y$ in the **same hidden two-dimensional space** with overlap $(c_y-i s_y)/t_y$. Set

$$
|a\rangle=\sum_y\sqrt{t_y}|y\rangle|u_y\rangle,\qquad
|b\rangle=\sum_y\sqrt{t_y}|y\rangle|v_y\rangle .
$$

The branches are orthogonal because the overlaps sum to zero with weights $t_y$. Reading $y$ gives exactly the fitted curve. Even separate path preparations give the same visible law $t_y$ in the two constructions. The hidden observer receives the qubit alone, without a copy of $y$. The difference of the two hidden density matrices is

```math
\rho_E^a-\rho_E^b=\sum_y t_y\big(|u_y\rangle\langle u_y|-|v_y\rangle\langle v_y|\big)
=\sum_y l_y\,\mathbf n_y\cdot\boldsymbol{\sigma},\qquad
l_y=\sqrt{t_y^2-c_y^2-s_y^2}.
```

Each summand is a traceless two-by-two matrix with eigenvalues $\pm l_y$. Rotating both vectors for a given $y$ by the same unitary preserves their overlap and lets us orient the unit vector $\mathbf n_y$ arbitrarily. These are fixed choices in preparing the two branches. No later access to the outcome is needed. The optimal binary path measurement projects onto the positive eigenspace of the difference. Its advantage $D$ is the length of the vector sum.

**Align** all four vectors. Then

$$
D=\sum_y\sqrt{t_y^2-c_y^2-s_y^2},\qquad P_{\rm path}\simeq0.985407 .
$$

**Cancel** the four vectors. Their lengths are about 0.28620, 0.28016, 0.20410 and 0.20036. The first pair can have resultant length 0.3, as can the last pair, by the triangle inequalities checked with outward rounding in the script. Aim the two resultants in opposite directions. The hidden states are identical and the external guess falls to 0.5. Continuous rotations attain all intermediate success rates. The visible probabilities are unchanged at **every** phase. Access to $y$ as well as the hidden qubit could change this conclusion, since the observer could then choose a different axis in each sector.

### Exact range for a specified harmonic curve

There is a general form of this obstruction. Assume pure orthogonal full branches, a rank-one projective readout on the visible register and access to **all** the remaining degrees of freedom as $E$, without the visible result. Fix the entire set of curves above with $t_y\ge\sqrt{c_y^2+s_y^2}$. Omit zero-probability outcomes. Put $L=\sum_y l_y$. Then the attainable range is

$$
\boxed{\max(0,2\max_y l_y-L)\le D\le L.}
$$

To prove necessity allow unnormalized branch vectors $a_y,b_y$ with unequal norms in each sector. Their squared norms add to $2t_y$ and their overlap is $c_y-i s_y$. Diagonalizing the difference of their two outer products on their span gives trace norm $2l_y$, including the collinear limit. The triangle and reverse triangle inequalities for the trace norm give both bounds, since $D$ is half the trace norm of the sum.

For sufficiency the equal-norm construction above works with just one hidden qubit. For lengths with current resultant interval $[u,v]$, appending length $l$ gives all lengths from $\max(0,u-l,l-v)$ to $v+l$ by varying the angle continuously. Induction gives exactly the boxed endpoints. Thus even complete output curves can leave the hidden record undecided. The numeric value 0.985407 is the maximum for the chosen fitted curve. The separate bound 0.98785 applies across curves satisfying the row tolerances and the phase-only hypothesis. The lower endpoint formula need not apply if the observer sees only a subsystem of the unobserved degrees of freedom.

These are compatible models for the displayed outcomes. They do not fit every independent calibration or the complete device dynamics. In particular, knowing how a field couples to a specific branch as in [Leak](../Leak/README.md) adds information that four output probabilities alone cannot supply.

The coherence bound assumes coherent phase encoding. A classical controller that knows the setting can also sample the four displayed probabilities and send an independent perfect path label elsewhere. The graph alone cannot exclude this broader model.

## 4. Evidence and reproduction

The [coordinates](../../../../papers/observation-2026-12-24/Inside-R106/Lab/figure4d.csv) were extracted from vector markers in the published figure. They are not original shots. The [supplement, section I](https://arxiv.org/pdf/2005.09311#page=10) describes calibration and the shortened Q1 readout. We retain the plotted laws without an additional readout correction. The authors report Q1 readout visibility of 81% in this setting. That number is not a bound on our total variation error.

The four ordinate columns are PDF points in the order gg, ge, eg, ee. The script subtracts 586.273 and divides by 69.919 using the probability ticks, then normalizes each row. The largest initial sum error is below 0.000029. This checks extraction consistency only. The paper offers the underlying datasets on request. **The 0.012 budget is a chosen sensitivity test**, with no confidence level inferred for this dataset.

For a future repeat with equal independent shot counts per row, reserve 0.001 for bounded systematic error and allow 0.011 for sampling. Total variation is the largest one-sided event deviation. A [Hoeffding bound](https://doi.org/10.1080/01621459.1963.10500830) over the 14 nontrivial subsets of four outcomes and $L$ distributions gives failure probability at most $`14L\exp(-2n\,0.011^2)`$ for at least $n$ shots per distribution. A conservative 95% design needs 818 shots per row for the two pooled classes, or 40,597 per row for all 66 simultaneous bounds. These calculations require fixed settings and analysis, independent shots and separately justified systematic control.

Run **python check.py** with Python 3.10 or later for an offline replay. To verify all extracted coordinates against the exact [article PDF](https://clelandlab.uchicago.edu/pdf/bienfait_eraser_PhysRevX_2020.pdf), use **python check.py --verify-pdf LOCAL_FILE** with pypdf 6.10.0. The script checks the file digest, probability ticks and marker centres. The optional verification reads a local file.

Figure data adapted from A. Bienfait, Y. P. Zhong, H.-S. Chang, M.-H. Chou, C. R. Conner, É. Dumur, J. Grebel, G. A. Peairs, R. G. Povey, K. J. Satzinger and A. N. Cleland, [Quantum Erasure Using Entangled Surface Acoustic Phonons, Physical Review X 10, 021055 (2020)](https://doi.org/10.1103/PhysRevX.10.021055), Figure 4(d), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Marker digitization, grouping, decision rules, sensitivity bounds and compatible models are the present analysis.
