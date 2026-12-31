# When the same records reveal the clock and the source

**Daniel John Murray · Bounded Observer · R479 · 31 December 2026 · Research draft**

[Try three signs](Three.html) · [Verification guide](README.md) · [Combinatorial proof](Circuits.md) · [Finite experiment](Seven.md)

## Abstract

An unknown time can erase the distinction between two physical inputs. We give an exact condition under which the same observation recovers both the input and the temporal relations among the devices. The model is the [finite walk of R477](../Draft-R477/Main.md). Its dynamics, the form of the hidden times and the available preparations are assumptions.

For any finite allocation of readers, the limiting data determine every integer clock relation that fits the allocation. If a bank has two readers or there is at least one nontrivial relation, the data also determine the unknown static input, or its mixing probability across independent trials. Otherwise all input information is lost. This classification holds for a product preparation with a fixed local four-outcome readout. It also bounds arbitrary joint experiments on the displays. The construction uses no programmed relative delays and no calibration input.

A separate finite test uses one ordinary sign at each of three banks and the same three preparations on every trial. Under a specified promise its product distinguishes seven cases. Six million independent repetitions suffice for a failure probability below one in 50,000. These are model calculations and synthetic experiments.

## 1. The question and the assumptions

The [previous study](../Draft-R478/Main.md) identified which arrangements let a reader distinguish two fixed inputs at zero added delay. Its reconstruction experiment used a **known** positive input and **controlled** delays. Can the observer dispense with both?

Retain the step $W$, launch vertex zero, route $v$ and display-only access of [R478](../Draft-R478/Main.md). There is one stationary basis label $\sigma=\pm1$ shared by the devices in a trial. Its probability of being positive is $\pi\in[0,1]$, independent of all counts. Endpoints include a fixed unknown source. Repeated launches with a random source use independent draws of that source, common within a trial.

Each of $s$ labelled banks has room for $m_j$ replicas. The ages of all devices in bank $j$ are $r_j\cdot T$, with a nonzero row of nonnegative integers $r_j$. The counters $T$ are independent and uniform on consecutive nonnegative integer intervals. No counter is visible. All interval lengths tend to infinity, with arbitrary starts. There are finitely many devices per trial, with the same local step. Conditional on the common source the device evolutions factor. Replicas used in the constructive readout are independently prepared at their specified ages.

Define

```math
 K_m=\left\{d\in\mathbb Z^s:\ |d_j|\le m_j,\quad \sum_j d_jr_j=0\right\}.
```

This is a finite part of an integer kernel. The truncation need not be a group.

**Classification.** Two such models with the same bank labels and capacities have identical limiting display laws for every admissible experiment precisely when

```math
 K_m=K'_m\qquad\text{and}\qquad
 \left(\pi=\pi'\quad\text{or}\quad(K_m=\{0\}\ \text{and all }m_j\le1)\right).
```

One fixed product experiment already separates all the other cases. Equality concerns probability laws for repeated runs. In particular it does not say that one observed list of signs identifies either input or rates.

## 2. Why nothing more survives

Expand the reduced display channel of every replica in its [ten angle coordinates](../Draft-R477/Angles.md). Every frequency is zero or a signed sum of two coordinate units. For a given term let $H_j$ be the sum of its frequency vectors in bank $j$. Independence modulo a full turn implies that this term survives time averaging exactly when each column of $H$ is an integer relation among the rows.

For every sign assignment $x$ on the angle coordinates the vector with entries $H_j\cdot x/2$ is integral and lies within the capacities. Each replica contributes at most one in magnitude. Sign assignments span, so the survival rule is equivalent to membership in $K_m$ for all these vectors. The [projection argument](Circuits.md) applies to the channel before any input or final measurement is contracted, including a passive reference. This proves sufficiency of equal kernels and equal priors.

When $`K_m=\{0\}`$ and every $m_j\le1$, all $H_j$ vanish and each individual frequency must be zero. [R477](../Draft-R477/Time.md) proves the zero-frequency channel is the same for both signs. This proves the remaining equality case.

**Why the second condition is needed.** Let there be one bank with two readers. Its rate is nonzero, so $`K_m=\{0\}`$. Yet two readers at exactly the same age can compare scores. Their opposite frequencies cancel *within* the bank without producing any nonzero relation *between* banks. A criterion based only on $`K_m\ne\{0\}`$ would miss this example.

## 3. The readout

Use the positive spin eigenstate $u$ on both display branches. The launch is a product. Put the first display at $Z_a=+1$, the second at $X_b=+1$. In the ordered flip basis $(-,+)$ of the first display let $X,Y$ denote the two transverse Pauli matrices. The four effects

```math
 E_{y,z}=(I+(yX+zY)/\sqrt2)/4,\qquad y,z\in\{-1,1\}
```

give one outcome pair per device. The conditional means of the two entries are $F/\sqrt2,G/\sqrt2$, the real and imaginary parts of the branch overlap divided by $\sqrt2$. Each product below uses at most one entry per device. Alternatively one can choose which quadrature to read on different trials. The latter option can use ordinary signs by transferring the phase choice to the launch.

The [reconstruction proof](Circuits.md) recovers $K_m$ in increasing order of replica profiles. At a profile $n$ first exhaust the relations generated by sums of smaller ones. Next exclude profiles where a smaller relation has the required parity. In each remaining case the central frequency and every signed sum of leaf frequencies have to saturate that profile, or there is no surviving term. Flipping one leaf at a time forces a single common leaf. The resulting products distinguish absence from presence and identify the relative signs of the coefficients. The two tests are required even if the raw moments are known exactly.

For either source and any order $M\ge2$, write $a_{\sigma,k}$ for the real even coefficients of $F$, and $i b_{\sigma,k}$ for the imaginary odd coefficients of $G$. At a newly detected profile the all-first-entry moment, multiplied by $2^{M/2}$, is
$$
 S_M(\sigma)=\sum_k a_{\sigma,k}^M.
$$
Replacing a pair of factors in distinct banks by the second entry gives a signed version of $Q_M(\sigma)=\sum_k b_{\sigma,k}^2 a_{\sigma,k}^{M-2}$. Both $S_M$ and $Q_M$ are positive for either source. Thus an unknown mixture preserves the orientation test. This identifies the entire bounded relation set even before the prior is known.

## 4. Separating the sources at every order

Here is what the signs add beyond the relations. In the product preparation above the [outward interval calculation](joint.py) gives the following rational bounds.

| Source | Coefficients $a_{\sigma,k}$ | Second moment |
|---|---|---:|
| $+$ | All positive and below $0.221$ | Below $0.174$ |
| $-$ | All positive, at least four above $0.221$ | Between $0.2046$ and $0.2047$ |

For $M\ge2$ bound the positive-source sum by taking out $M-2$ powers of its largest allowed coefficient. For the negative source keep just four terms. The result is

```math
 S_M(-)-S_M(+) >
 (4\cdot0.221^2-0.174)\,0.221^{M-2}
 > 0.021\,0.221^{M-2}.
```

[Joint.lean](Joint.lean) proves the implication for all orders, conditional on the coefficient bounds. The finite spectral enclosures are checked separately by integer arithmetic.

If some bank has two replicas, use just that pair. Opposite frequencies survive inside this bank and the scaled moment is $S_2$. Otherwise, when the kernel is nontrivial, take a nonzero relation of least total absolute value. Its profile cannot be a sum of smaller relations and it passes the parity test, so Section 3 applies. For either choice the observable scaled moment $D_M$ gives
$$
 D_M=\pi S_M(+)+(1-\pi)S_M(-),\qquad
 \pi=\frac{S_M(-)-D_M}{S_M(-)-S_M(+)}.
$$
This proves the converse of the classification. The denominator can be small. A precise frequency of positive sources can be expensive to estimate.

## 5. What this changes

Take only two banks with rates $2T$ and $3T$. One reader per bank gives no information. Three in the first and two in the second are necessary and sufficient to distinguish their long-run timing law from independent clocks. The equality is $3(2T)=2(3T)$. A pair in either bank can already reveal the source. Learning the source can cost less than identifying the clock law.

More generally, allowing arbitrary allocation, the smallest total number of devices distinguishing different clock kernels at the same source law is the minimum $\ell^1$ size of a relation present in just one kernel. This follows immediately by varying the capacities in the classification. [An alternative proof](Orientation.md) uses an orthogonal-spin preparation and a positive source. It explains when one fixed binary launch per bank suffices. Its reconstruction by primitive support relations requires unrestricted replication or an a priori search bound. A fixed budget calls for [the full profile algorithm](Circuits.md).

Two finite experiments put a price on the result.

* [Three devices, seven outcomes to distinguish](Seven.md) uses one ordinary sign on each bank. One trial yields only a binary product. Repetitions can identify which bank is the sum and the fixed source, or report independent clocks with no source decision. The calculation covers wide finite windows under an explicit promise on the clocks.
* [A faster timing test](Triple.md) assumes a positive source and a sum bank, and uses more readers at once. With an exact sum it needs 16,128 signs in 224 trials for the same error target. It tolerates a small timing slip at higher cost. A constructed larger slip reverses the mean ordering.

The long-window classification does not give a uniform finite experiment for unbounded rates. A high rate can nearly repeat the same phases over any fixed finite window. Absolute units, the number of redundant counters and a spatial metric remain undetermined. The apparatus still presumes matched physical steps, identifiable banks, control of relative phases and a stable shared source. A subsequent task is to replace that source by an interacting system and determine when these observations survive the disturbance caused by reading.

[All review materials](README.md) · [Interval results](joint.txt) · [Full motion and synthetic runs](experiment.txt)
