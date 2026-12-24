[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R126/Device/Switches.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Same individual pulses, three different outcomes

**Daniel John Murray · R126 · 25 December 2026 · Research draft**

[Original apparatus](README.md) · [Packet bound](../Packet/README.md) · [Calculations](../../../../papers/records-2026-12-25/Inside-R126/Device/switches.py) · [Results](../../../../papers/records-2026-12-25/Inside-R126/Device/switches.txt) · [Witness inequalities](../../../../papers/records-2026-12-25/Inside-R126/Device/Rank.lean)

Change just the relative timing or orientation of two energy profiles. Each side sees the same distribution of signed pulse strengths in every schedule. If the bank holds thirteen zeros then its centered count is $j=5$. The predicted meter labels are **5, −5 and 0**. This tests a mixed response without comparing two different banks.

## 1. A matched comparison

Use the same $P,\epsilon,\lambda$ and bump $b$ as in the original device. Give four consecutive slots of width 15 on $[4,64]$ a common unit bump stretched to each slot. Put $x=2\epsilon j/8$ and $y=\lambda\ell$. The fractional energy shift $z$ on each slot is the bump times $x$ and $y$ with the signs shown.

| Schedule | Bank | Meter | Ideal meter label |
|---|---|---|---:|
| Together | + − 0 0 | + − 0 0 | $j$ |
| Reversed | + − 0 0 | − + 0 0 | $-j$ |
| Separated | + − 0 0 | 0 0 + − | $0$ |

Here the ordinary analysis, copying and completion slots after the echo are all translated forward by four scale units. They occupy $[68,78]$. This leaves an interval for examining the state before readout. The last bank memory now accepts seventeen labels. The carrier, preparation and late comparison are unchanged. The bank gain is doubled relative to the original sixty-unit experiment to compensate for the halved exposure. It stays fixed across these three schedules.

Let $R(t)=\Phi(t)/2$ using the original phase function. In the three cases the accumulated forward phases above background are respectively
$$
 R(x+y),\qquad R(x-y),\qquad R(x)+R(y).
$$
The reference phases $R(x)$ and $R(y)$ are identical across schedules because $R$ is even. Correct them separately. The first two mixed phases now have leading values $\mp 2\pi j\ell/17$ by the original calibration. The third is exactly zero in forward propagation. The separated cancellation holds for **any memoryless local function of the additive load**, since at most one of the two loads is nonzero at any instant. Reflection and dispersion in the full dynamics require the following separate error bound.

The same positive-volume proof applies with $\delta'=2\epsilon+8\lambda<3.47\times10^{-6}$, derivative bounds $12\delta'/15$ and $120\delta'/225$, and $J_2/2$ for one pair. For separated pulses use $x^2+y^2\le(\delta')^2$ for the two delay estimates combined. The integrated absolute shift before completion stays below 0.001. The phase bound is below $5.34\times10^{-10}$. The [rational replay](../../../../papers/records-2026-12-25/Inside-R126/Device/switches.py) keeps total state error below $5\times10^{-9}$ for all three programs. It also checks the pressure inequalities. The exterior scattering numbers for the original wider pulses are not needed here.

## 2. How many quantum levels actually participate?

Choose one computational word $|j\rangle$ for each centered count, for example all zeros first followed by ones. Prepare their uniform coherent superposition in the bank. This is a stronger preparation requirement than a classical count. The meter starts independently uniform. At $T=46$ the comparison packet is centered at $1+46\sqrt2$, with its entire support between 64 and 68. The same norm bound holds at this time because all echo shifts have finished and no analyzer has begun. Even without measuring the outputs, the exact modeled state of the bank and meter is within trace distance $5\times10^{-9}$ of the ideal reduced state. This follows by partial trace of the pure state comparison. A time-independent external phase is irrelevant.

In the first two schedules, after local phase corrections, a negative Fourier transform on the meter and, for the reversed schedule, a local reversal of its labels, the ideal state is
$$
 |\Omega_d\rangle=d^{-1/2}\sum_{j}|j,j\rangle,\qquad d=17.
$$
This follows from the finite geometric sum. The separated case instead gives the product of a uniform bank vector and meter label zero. Turning a classical word distribution into a coherent superposition is essential to the dimension test.

Use the established two-basis criterion of [Morelli, Huber and Tavakoli](https://arxiv.org/abs/2304.04274). Define $S$ as the probability of equal computational labels plus the probability of equal labels in the Fourier basis on the bank and its conjugate on the meter, measured in separate preparations. Count a missing report as a failed match. Each program uses a fixed pair of local analysis settings, folded into the two ordinary analysis slots. Predictions for the ideal cases are $2,2,2/17$.

**Why this measures dimension.** Write $P_Z,P_X$ for the two matching projectors. Every computational matching vector has inner product $1/d$ with every conjugate Fourier matching vector. The normalized sum of the matching vectors in either basis is $\Omega_d$. Thus $P_ZP_X=P_XP_Z=|\Omega_d\rangle\langle\Omega_d|$, so $P_Z+P_X\le I+|\Omega_d\rangle\langle\Omega_d|$. A normalized product vector has overlap at most $1/\sqrt d$ with $\Omega_d$ by Cauchy–Schwarz. A sum of $r$ orthogonal Schmidt terms of squared coefficients summing to one has squared overlap at most $r/d$. Convexity gives
$$
 S\le 1+r/d
$$
for every mixture of pure states of Schmidt rank at most $r$. The test can be extended by zero outside the calibrated subspace. A value above $33/17$ excludes every such mixture with $r\le16$.

In the model, the trace bound before analysis lowers the ideal two-basis sum by at most $10^{-8}$. For the complete final apparatus each matching result is individually certain in the ideal aligned and reversed programs. The sum including misses is therefore at least $2-5\times10^{-17}$ in either program. These estimates serve different purposes. In a real experiment, the witness needs a common state across settings and independently calibrated local measurements. State or analyzer dependence on the setting, cross-coupling during analysis, incomplete detection or selecting favorable clock ticks could defeat this inference. The claim about the exact state here refers to the mathematical model at the specified conditional time.

## 3. A useful way for this to fail

The numerical replay fixes both local phase corrections at their nominal values and drifts the bank scale. In the forward approximation, increasing that gain by 1% produces $S\approx1.97507$, still above the full-dimension threshold. At 2% the score is about 1.90249, sufficient for at least 16 levels. This is a loss of certification, not proof that the state lost a level. These are simulated scores, without a sampling uncertainty model.

The control rules out a meter responding solely to its own pulse histogram with no knowledge of the bank. A direct nonlinear interaction programmed to turn on during overlap can produce the same signal. So can a quantum simulator with the same effective generator. The test is informative only with independent constraints on the physical couplings. This result does not identify gravity uniquely.
