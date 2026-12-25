[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R128/Test/Triangle.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Break the imitation by reusing three loads

**Daniel John Murray · R128 · 25 December 2026 · Conditional extension**

[The original imitation](README.md) · [Stationary cell](../Cell/README.md) · [Code](../../../../papers/signal-2026-12-25/Inside-R128/Test/triangle.py) · [Replay](../../../../papers/signal-2026-12-25/Inside-R128/Test/triangle.txt) · [Lean](../../../../papers/signal-2026-12-25/Inside-R128/Test/Triangle.lean) · [Dependencies](../../../../papers/signal-2026-12-25/Inside-R128/Test/Triangle-log.txt)

The first experiment fails if the load gains drift a little between backgrounds. We can remove even large changes in individual gains if the same loads can be reused in four measurements at each setting. This moves the trust requirement to a specific feature of the apparatus.

## Four readings

Use three nonzero load magnitudes $a,b,c$. Here the letters denote gains, separate from the scale coordinate of the cell. At each background recover four positive rotation rates from four nine-count ladders. Assume the same phase branch and bounded corrections as in the [worked comparison](README.md). Write the leading readings as
$$
 m_{AB}=k ab,\quad m_{AC}=k ac,\quad m_{BC}=k bc,\quad m_C=v c .
$$
The first three use pairs. The fourth is a weaker single-load measurement. Within a setting use the same gain whenever a letter reappears, including when B changes role. The gains can differ freely **between** settings within the domain of the apparatus. Readout offsets, phases and contrasts can differ between all four ladders.

$$
 R=\frac{m_{AC}m_{BC}}{m_{AB}m_C^2}=\frac{k}{v^2}.
$$

For a local wavenumber $P F(u+z)$ the pairs give $k=J|F''(u)|$ to leading order and the weak slot gives $v=|F'(u)|/\sqrt2$. This assumes no extra load-dependent phase on the weak slot and known relative profile integrals up to a common constant across settings. Thus $R=2J |F''|/(F')^2$. For $F=2\sqrt{2u}$ this is $J/\sqrt{2u}$. For **any** $F=A\log(B+Cu)+D$ with nonzero $A,C$ and positive argument it is the constant $2J/|A|$. Even unknown spacing of the sampled backgrounds cannot turn a constant into a changing ratio.

Conversely, on a connected interval with smooth $F$ and nonzero slope and curvature, a constant positive ratio forces the derivative of $1/F'$ to be a nonzero constant, since the curvature has fixed sign. Integration gives the logarithmic family. Two different ratios can rule it out. Two equal ratios cannot establish it. A linear addition to $F$ changes the weak reading and this classification. Other responses, including other powers, can pass a two-setting test.

## Where the fourth measurement comes from

For the first three [cell](../Cell/README.md) experiments put the first letter in the counted source and the second in the meter. Restrict all gains to at most $1/4$. In the fourth, replace the first echo by an ordinary unit-width pulse at 258 with $K=n c Z$, and the second echo by its negation at $L-3$. Leave the rest of both echo intervals empty. Now $`\|K\|\le2`$. Eleven ordinary slots cost less than the earlier joint budget for nine gates and two echoes, both in phase error and total variation. The ideal weak action is $\exp(-incZ/\sqrt u)$, which gives the required magnitude. The same trigonometric inference and stationary error bound apply. The tested source label is supplied to this calibration slot, never inferred in it.

The cell allows these programmed controls. It does not force the weaker version of C to track its stronger version, or B to behave identically when moved between source and meter. Checking that transfer is the outstanding physical calibration. Ruling out a response assumes that the rival induces the same class of harmonic records with its stated derivative law and residual bounds. No complete dynamical rival is eliminated without that premise.

## End-to-end synthetic check

Use the same preparation, imperfect memory flip and stationary precision as the [first test](README.md). Change the gains from $(0.19,0.25,0.22)$ at $u=1$ to $(0.24,0.22,0.25)$ at $u=2$. The [script](../../../../papers/signal-2026-12-25/Inside-R128/Test/triangle.py) forms 72 ideal lamp probabilities, runs the interval search on all eight ladders and bounds each ratio by division of opposite positive endpoints. Each probability budget $\eta$ covers one explanation relative to observations. We use $2\eta+10^{-6}$ around rounded ideal centres to cover competing fits.

| Budget per probability | Ratio at 1 | Ratio at 2 | Additional per-angle factor tested |
|---:|---:|---:|---:|
| 0.0005 | 14.309 to 14.629 | 9.847 to 10.636 | 1.030 |
| 0.0010 | 14.157 to 14.791 | 9.490 to 11.066 | 1.024 |
| 0.0030 | 13.577 to 15.479 | 8.240 to 13.104 | 1.003 |

Even if each rival angle has a further independent multiplier between $1/D$ and $D$, its ratio moves by at most a factor $D^5$. Two intervals therefore still exclude every common value when the first lower bound exceeds $D^{10}$ times the second upper bound. The code certifies all three strict inequalities with unrounded rational bounds. At the coarsest precision a conservative 95% independent sampling design would still cost 32,075,712 trials. The displayed ratios come from invented data, with no physical trials.

## Exact failure when the weak reading floats

Let a rival choose any positive $k,v$. Permit an unknown multiplier $d$ on the weak slot in each setting. For any positive observations take
$$
 c=\sqrt{\frac{m_{AC}m_{BC}}{k m_{AB}}},\quad
 a=\frac{m_{AC}}{k c},\quad b=\frac{m_{BC}}{k c},\quad
 d=\frac{m_C}{v c}.
$$
All four readings then match exactly. This algebra allows unrestricted positive gains. Independent physical bounds on them can further constrain it. With fixed cross-calibration the three pair readings already determine $c^2$ at any candidate $k$. Testing the fourth is exactly the squared equality in **Triangle.matching**. This identifies where a separate standard or a new experiment is required. The return controls and time-independent stationary preparation remain costs in both designs.
