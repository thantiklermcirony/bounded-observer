[All studies](../../ORDER.md) · [Original source](../../collection/Clock-Tail/Exact.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Integer check of the inspection interval

[Guide](README.md) · [Sign argument](Turning.md) · [Calculation](../../collection/Clock-Tail/exact.py) · [Integer arithmetic](../../collection/Clock-Tail/fixed.py) · [Replay](../../collection/Clock-Tail/exact.txt)

The integer calculation gives the following closed enclosures for the flat unit plateau. It uses the source inequalities and mode argument in [Turning, sections 3 and 4](Turning.md), including the interaction contribution to $I$. The two arithmetic implementations share those analytic assumptions.

| Probe mass | $E_0$ | $I$ | $I/E_0-1.5$ |
|---|---|---|---|
| $1/2$ | 0.00649315 to 0.00756551 | 0.06970319 to 0.07907242 | 7.71328370 to 10.67782125 |
| $2/3$ | 0.00263472 to 0.00280832 | 0.01751743 to 0.01942473 | 4.73769014 to 5.87259747 |

For every $6.5\le s\le7.5$, the lighter coefficient $I-(s+1.5)E_0$ is at least $0.00161360$. The heavier coefficient is at most $-0.00165303$. These are margins for the **limiting coefficients**. The small-parameter conditions in Turning still apply.

## Replay

Run `python -B exact.py` here with NumPy and assertions enabled. Each window has 700 panels, with 250 on each ramp. There are 300 shells below radius 0.9 and 250 through the outer transition. Every endpoint lies on the grid $1/D$, $D=10^8$. The program keeps 52 modes with the same Parseval bound on the rest. It rounds each force box midpoint down to the grid and takes the greater distance to either endpoint. It multiplies the template, residual and mode amplitudes by eight for intermediate calculations and divides the norms by eight before computing energies. In the log each mode, tail and residual entry is an upper endpoint. The last two entries on each such row bracket the corresponding final energy.

## Check the rounding

An interval stores integer endpoints in units of $1/D$. Rational inputs use integer division, rounded down for lower endpoints and up for upper endpoints. Products use all four corners. Division checks a positive denominator and takes the extremal quotient according to the sign of the numerator. A nonnegative radicand with grid endpoint $a$ uses the integer square root of $D\max(a,0)$, adding one grid unit on the upper side.

For matrices $X,Y$ with lower endpoints $L,R$, widths $A,B$ and entrywise magnitude bound $`Y_*`$,

```math
 |XY-LR|\le A Y_*+|L| B.
```

This follows by expanding $(X-L)Y+L(Y-R)$. All three products are accumulated before rescaling. Python integer checks bound each dot product and their combined absolute sum by the inner dimension times the sum of the respective products of maximum magnitudes. Similar checks cover elementwise operations and prefix sums. The limit is $2^{63}-1$ in magnitude on signed 64-bit arrays. Midpoint sums are bounded by $2D$. The frequency is computed as $2\sqrt{(k/2)^2+m^2/4}$ to keep squares in range.

Machin's identity for $\pi$ uses alternating arctangent sums through ten and eleven terms. Trigonometric arguments are shifted by integer multiples of $\pi/2$, checking $|u|\le0.8$. Sine through degree 15 and cosine through degree 14 have error at most $0.8^{16}/16!<1/D$. For the smooth step, clamp its exponent $z=1/x-1/(1-x)$ to $[-48,48]$ after clipping $x$ to $[1/64,63/64]$. This changes the step by at most $e^{-48}<1/D$, including on the constant extensions. Evaluate $\exp(-|z|/64)$ through degree 14 with remainder at most $(3/4)^{15}/15!<1/D$, then square six times. When the exponent interval straddles zero use the logistic derivative bound $1/4$.

The replay uses integer arithmetic for the bounds, including printed decimals. It depends on correct Python and NumPy integer operations and the stated analytic estimates. The implementation has no formal verification.
