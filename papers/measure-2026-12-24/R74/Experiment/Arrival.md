# From a moving cut to a recorded answer

**R74 · Daniel John Murray · Bounded Observer programme**  
[Experiment](README.md) · [Directed wires](../Wire/README.md) · [Comparison meter](../Meter/README.md) · [Sharp clock](../Sharp/README.md) · [Replay](arrival.py) · [Stored results](arrival_results.txt)

The apparatus can finish in different orders. Does that change the answer? In **80 numerical runs** the same launch produced the same final field values, clock readings, gravitational scales, carrier positions and three measured bins in each of four orders. All four candidate laws were classified correctly. Changing the order left the answer alone. Reversing the two scale inputs made the receiver reject every case.

This is an integration check of the finite model. It follows a chosen measurement branch through a legal sequence of clock moves. It separately evaluates the meter distributions on that branch and the probability of having a completed record for stationary and moving clocks. The clock moves below are not samples of a Schrödinger evolution.

## 1. Let the local clock choose each active diamond

Write $x=-m,\ldots,m$ along the open clock chain. The clock heights begin at $H_x=|x|-18$. Adjacent slopes are signs. Select a valley with both neighbors one higher and raise it by two. This exchanges $-+$ for $+-$. Repeating until no valley remains takes $m^2$ moves, since every exchange removes one of the initial $m^2$ inversions. The final height is $2m-18-|x|$.

Only a bounded central region carries this field experiment. Put $b_x=x\bmod 2$, $c_x=\max(b_x,18-|x|)$ and define

$$
h_x=\min(c_x,\max(b_x,H_x)).
$$

A move leaving $h_x$ unchanged has identity data action. For an active move the program checks that the old height is the lower field vertex and both neighbors are at $n=h_x+1$. It evaluates the [R73 diamond](../../R73/Record/README.md) on those three live vertices, checks the two clock and scale relations, and replaces the bottom vertex by the top at $n+1$. The two payloads cross to opposite sides. The code keeps one shared numerical value per matching pair of endpoints. The separate [wire calculation](../Wire/README.md) verifies the quantum encoding and matching of the two physical copies.

For either $m=18$ or $m=96$, exactly $18-n$ cells act at level $n=1,\ldots,17$. There are $153$ active cells in all. The other $171$ or $9063$ raises advance only the program. Each run checks the exact set of active cell coordinates and the final active cut with its tip at tick 18.

For reproducibility the script uses two fixed random seeds at each length to choose among the available valleys. The ranks below count **all** raises in the first order at each length.

| $m$ | First write | Receiver finished | Total moves |
|---:|---:|---:|---:|
| 18 | 283 | 324 | 324 |
| 96 | 390 | 860 | 9216 |

These ranks depend on the chosen orders. They have no interpretation as elapsed physical time.

## 2. Read one branch from the local geometry

The [traveling tags](../../R73/Record/Gate.md) select the write at $(9,8)$ and the read at $(17,0)$. The first turn is at $(8,8)$. For this replay choose its nearest angular bin $j$ of $J=65536$ with period $P=0.008$. Set $f=j/(4J)$. Lower the outgoing material-clock increment from $d$ to $d(1-f)$ with $d=1/73.5$. Each charged carrier takes extra cost $d(f-f^2/2)$. The local scale cost at the write is unchanged. Check both incoming and outgoing prices, total charge, positive clock steps and target normalization throughout.

At the later meeting the receiver has the angle at $(16,0)$ and the signed scale difference $G=F_{17,1}-F_{17,-1}$. The measurement input is the differential share $X=2\tanh(G/2)$. Its signed nearest bin $k$ has period $P_G=0.0005$. The late turn is rounded to bin $l$ at period $P$. **Only $k$ and $l$ go to the decoder.** In particular the first word is not supplied.

Use $K,H$ from [R73 equation (4)](../../R73/Record/README.md) and $z=\max(0,kP_G/J)$. Recover the early turn by

$$
\widehat\phi_8=4P\min\left(\frac14,\frac{2z}{K+\sqrt{K^2+4Hz}}\right).
$$

The comparison uses $(lP/J)/\widehat\phi_8$ and the four previously specified ratio intervals. A zero denominator or unmatched result is invalid. At $v=6,\alpha=1$ the output is

| True $q$ | First word $j$ | Signed $G$ | Scale bin $k$ | Late bin $l$ | Ratio | Report |
|---:|---:|---:|---:|---:|---:|---:|
| +1 | 37679 | +0.000086723130 | +11367 | 26419 | 0.7011582 | +1 |
| 0 | 34494 | +0.000079389220 | +10406 | 18826 | 0.5457606 | 0 |
| −1 | 31763 | +0.000073101182 | +9582 | 14180 | 0.4464089 | −1 |
| −2 | 29398 | +0.000067656200 | +8868 | 11091 | 0.3772635 | −2 |

The direct scale difference and both true turns agree with the printed precision of the independent [R73 full-ring calculation](../../R73/Record/ring_results.txt). The change from $G$ to $X$ is below $10^{-9}$ on the trials. The script also checks both calibration shifts $\pm2.4\times10^{-8}$, scale reconstruction error below $5\times10^{-7}$ and early turn reconstruction error below $3.8\times10^{-5}$. Each order is repeated at the four corners of the allowed speed and amplitude rectangle. These tests leave the interval guarantees to the analytic chapters.

## 3. How much probability belongs to this branch?

The nearest bin is a convenient specified outcome. Other nearby bins can produce the same correct report. For each central launch the script evaluates all 65,536 bins of each of the three conditional distributions. For residual half-phase $t=\pi(k/J-\mathrm{signal}/\mathrm{period})$ reduced to $[-\pi/2,\pi/2)$, the angular weights are proportional to

$$
\left[\frac{\sin(8192t)}{8192\sin t}\right]^{16}.
$$

The [two-occupation meter](../Meter/README.md) uses weights proportional to

$$
\left[T_{8025}(\beta\cos t)\frac{\sin(168t)}{\sin t}\right]^2,
\qquad\beta=\sec(\pi\cdot4.75\times10^{-7}/P_G).
$$

Use continuous values at zero. Since each amplitude polynomial has degree below $J$, summing its squared magnitude over the bins gives a normalization independent of the signal. The script compares each mass sum to the zero-input sum and checks outside-tolerance tails by summing the small terms directly. These floating-point checks are diagnostics. The rigorous tail estimates use the analytic inequalities in the meter chapters.

For the chosen early bin, the later two ready meters use the resulting branch data. Multiplying that first probability by the two conditional bin probabilities gives about **0.0055 to 0.0059** for the single listed triple. This number counts only one triple. The success criterion includes every triple giving the correct label.

## 4. Was the record already there on a uniformly sampled cut?

This question has an exact counting answer under the [sharp-source theorem](../Sharp/README.md). On a balanced string of $2m$ signs let $K_x$ count plus signs among the first $m+x$. Then $H_x=2K_x-x-18$. The write is complete at $H_8\ge10$ and the read at $H_0\ge18$. Both conditions reduce to $K_x\ge18$ at the corresponding location. Their probabilities are

$$
p_x=\frac{\sum_{k=18}^m\binom{m+x}{k}\binom{m-x}{m-k}}{\binom{2m}{m}},\qquad x=8,0 .
$$

Reading implies writing. The three probabilities are $1-p_8$ before writing, $p_8-p_0$ after writing alone and $p_0$ with the answer ready. At $m=18$ only one string is ready. At $m=96$ the fraction still before writing is about $2.22\times10^{-26}$ and the total unready fraction is about $2.82\times10^{-20}$. The script uses exact rational counts and prints rounded values. The stationary distribution, the order-dependent ranks and the conditional bin probabilities answer different questions.

## 5. Does a moving quantum clock already have the answer?

For the [moving clock](../Walk/README.md), start with the last $m$ slots occupied. Write $A$ for the real single-particle hopping matrix with adjacent entries $\sqrt{j(2m-j)}$. At elapsed time $\tau$ take the last $m$ columns of $\exp(-i\gamma\tau A)$ and call that matrix $W$. Let $W_x$ retain its first $m+x$ rows. The generating polynomial of the same count $K_x$ is

$$
\mathbb E[z^{K_x}]=\det(I+(z-1)W_x^\dagger W_x)
=\prod_{j=1}^m(1-p_j+zp_j)
$$

where $p_j$ are the squared singular values of $W_x$. To check the first identity, weight those rows by $z$ in one copy of $W$, take its product with $W^\dagger$ on the left, and expand the determinant in minors. Each occupied set contributes its squared amplitude from the antisymmetric product times one factor of $z$ for each occupied row in the prefix. The second identity follows by diagonalization. This gives the complete count distribution by multiplying degree-one polynomials. There is no assumption of independent occupations of the original slots.

Summing coefficients of degrees 18 and above gives write and read probabilities at that instant. All ready cuts carry the same completed result by directed propagation. A single observation of readiness has the same probability as this count event even after dressing by the data operations. Repeated monitoring could alter the state.

| $m$ | Fraction of transfer time $\tau/T$ | Written | Ready |
|---:|---:|---:|---:|
| 18 | 0.875 | 0.9966639 | 0.0000035 |
| 18 | 0.975 | 1.0000000 | 0.6066658 |
| 96 | 0.125 | 0.0060288 | 0.0000000 |
| 96 | 0.1875 | 1.0000000 | 0.8322375 |
| 96 | 0.250 | 1.0000000 | 1.0000000 |

Displayed zeros and ones are rounded. These fractions have different denominators. At the programmed rate cap $T_m=6\pi m/B$, so $3T_{96}/16=T_{18}$. At that common elapsed time the short clock has reached its unique final word with certainty and the longer clock has readiness about 0.83224. The longer clock's small fraction of transfer time alone gives no evidence of a faster physical measurement.

The script checks all count probabilities against full 20-state evolution at $m=3$ for eight times and four prefixes. At $m=18$ it separately checks the exact final-word expression $\sin^{648}(\gamma\tau)$. The large-clock estimates are floating-point diagnostics. The exact stationary count above is a different preparation.

Run **python -B arrival.py** with Python 3.10 or later, NumPy and the included R73 reference file. No dense clock state, continuum limit or experiment on a physical device is assumed.
