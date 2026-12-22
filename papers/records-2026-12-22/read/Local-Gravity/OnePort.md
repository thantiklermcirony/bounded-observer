[All studies](../../ORDER.md) · [Original source](../../collection/Local-Gravity/OnePort.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# One readout, four preparations and a test that cancels common noise

[Guide](README.md) · [Quantum response](Linear.md) · [Pulse derivation](Ramsey.md) · [Linear alternative](Receiver.md) · [Independent calculation](../../collection/Local-Gravity/checks.txt)

**The practical question.** Can we distinguish a clock driven by quadratic field terms from a receiver that simply carries the input wave? Squaring that wave downstream can reproduce the first prediction. The [two-port test](Reversal.md) works under a specified Gaussian model. Here we expose only one raw port and make the same two phase measurements in either theory. No Gaussian model for common additive noise is required.

## 1. Lock the port before testing

Let $X$ be the normalized reading at a fixed port. Its units and the allowed transfer from the calibrated input are set independently of the four test groups. A register measures one phase of its characteristic function at frequency two,
$$
 p_j(\varphi)=\frac{1+\mathrm{Re}(e^{-i\varphi}\chi_j)}{2},
 \qquad \chi_j=\mathbb E_j e^{2iX}.
$$
This is a binary measurement on each preparation. [Ramsey](Ramsey.md) obtains this limit for a time-dependent interaction with the sourced clock coefficient. [Receiver](Receiver.md) gives the direct wave alternative by a linear register phase. The test assumes an accessible port with this phase response. If an inaccessible device has already squared its input, that device is outside the linear alternative.

| Group | Signal preparation | Register phase |
|---|---|---|
| 1 | Number state one | $\varphi=\tfrac52\arctan(2)-1$ |
| c | Fresh fair coin selecting zero or two | $\varphi$ |
| + | Vacuum displaced in $Q$ by $a=\pi/4$ | $\varphi-\pi/2$ |
| − | Vacuum displaced by $-a$ | $\varphi-\pi/2$ |

The minus and plus displacements have equal energy. The middle and coin groups have equal first and second moments. The two pairs need not have the same energy as each other. Use common complementary preparations, with no access to a preparation flag. The idle matching of [Excess](Excess.md) can be used provided the port gets no idle information. Define the differences
$$
 C=p_1(\varphi)-p_c(\varphi),\qquad
 D=p_+(\varphi-\pi/2)-p_-(\varphi-\pi/2).
$$
The displacement and phase here differ from the earlier two-port example. In this test there is **no downstream squaring in the analysis**. Only the four binary counts enter.

## 2. The linear alternative has a fixed relation

Suppose $X=gQ+Z$ with one real gain $g$ and independent additive noise with the same law at the port for every group. Independence may also be realized by commuting operators on product factors. Write $F=\mathbb E e^{2iZ}$. It may be complex or zero. Common offsets, arbitrary common phase noise and a common visibility factor can be absorbed in $F$. Both measured register phases must refer to the same characteristic function. Phase-dependent errors need separate control.

For $Q$ of vacuum variance $1/2$, the number-state characteristic functions at frequency $2g$ are $e^{-g^2}$ times $1,1-2g^2,1-4g^2+2g^4$ respectively. Integrating the three densities in [Record](Record.md) gives these polynomials. Displacements multiply the vacuum result by $e^{\pm2iga}$. Consequently
$$
 \chi_1-\chi_c=-g^4 e^{-g^2}F,\qquad
 \chi_+-\chi_-=2i\sin(\pi g/2)e^{-g^2}F.
$$
Advancing the analysis factor by $i$ on the second pair yields
$$
 \boxed{D=r(g)C,\qquad r(g)=2\sin(\pi g/2)/g^4,\quad g\ne0.} \tag{1}
$$
This is an equality even when $C=0$. At unit gain the direct wave requires $D=2C$. No estimate of $F$ is used. With positive calibrated gain $0.9\le g\le1.1$, one has $r(g)>1.3$ because $\sin(\pi g/2)\ge1-(\pi/20)^2/2>0.98$ and $g^4\le1.1^4$. This gain interval is an example of an independently checked tolerance, not a consequence of the wave equation.

**Optional matching across all four inputs.** In the number groups give the idle mode occupation $2-n$. In either displacement group use independent zero-mean random displacements of the idle vacuum with position and momentum variances $2-a^2,2$ and zero covariance. The uncentred excess second moments of the signal there are $(a^2,0)$. Hence the sum of the signal and idle excesses is $(2,2)$ for all four groups. Their identical mode shapes give the same initial total stress pointwise under the [difference law](Excess.md). The idle mode must remain invisible to the tested receiver. This only matches expectation sources, not all stress fluctuations.

## 3. The clock alternative separates the two differences

For the parity-invariant clock, the distributions for the two displaced inputs coincide by [Reversal, section 1](Reversal.md). This gives $D=0$ even with common noise. The normalized limiting response $X=Q^2-1/2$ with the ideal register has

```math
 \boxed{C=\frac{3}{2\,5^{5/4}}=0.200622091\ldots,\qquad D=0.} \tag{2}
```

Here $C$ is the original [Ramsey phase contrast](Ramsey.md). If the same independent additive noise acts on that limiting output, $C$ is multiplied by $`\mathrm{Re}\, F`$ at the chosen phase. A weak or lost contrast can make the comparison inconclusive. Equation (1) survives an unknown common $F$. Equation (2) gives the **ideal** size under the second model. The parity prediction alone does not give a positive lower bound on $C$.

A measured positive $C$ with $D$ sufficiently close to zero challenges this class of direct receivers. Conversely, a credible nonzero $D$ challenges the symmetry or the isolation of the clock. Both mechanisms can fail. Any even transducer, including a linear sensor with a hidden squaring stage, can pass the symmetry test. These conditions do not identify gravity uniquely.

## 4. A fixed decision with calibration uncertainty

Take $N=700$ independent trials in each group, a total of 2,800. Randomize order, mask the source setting from the receiver, redraw the coin for each mixture trial and retain all outcomes. Fix the port, positive gain interval, phases, displacement and stopping rule in advance. This is a proposed design, not a registered experiment. It concerns statistical error conditional on the calibrations and stationarity.

Write $\widehat C,\widehat D$ for the two differences of observed click fractions. For the **direct linear null** with the specified gain interval reject when

```math
 \boxed{\min\{\widehat C,\ \widehat C-\widehat D/1.3\}>0.105.} \tag{3}
```

Indeed the left side is the minimum of $\widehat C-u\widehat D$ over $0\le u\le 1/1.3$. For any fixed true gain in range, $u=1/r(g)$ is in this interval and the mean of that particular statistic is zero under (1). Rejection implies that statistic exceeds the cutoff. The sum of squared individual trial ranges is $2(1+u^2)/N$. Hoeffding's inequality bounds false rejection by
$$
 \exp[-N(0.105)^2/(1+1/1.3^2)]<0.008 .
$$
There is no gain scan penalty in this one-sided test because rejection requires all gains to fail. Under the ideal clock alternative, both endpoint statistics have mean $C$ in (2). Put $b=C-0.105$. The union bound with the two respective ranges gives power at least
$$
 1-\exp(-Nb^2)-\exp[-Nb^2/(1+1/1.3^2)]>0.98.
$$
This is a lower bound, not an estimate from simulated trials. It applies to the ideal alternative. For a lower bound $`C_*>0.105`$ with $D=0$ one can substitute $`C_*`$ instead. The formula can become uninformative if the apparatus is noisy.

## 5. Reproduce or challenge the comparison

The [interactive count calculator](../../collection/Local-Gravity/index.html#one-port) implements (3) without rounding. With counts $x_1,x_c,x_+,x_-$ put $A=x_1-x_c$ and $B=x_+-x_-$. At 700 trials per group reject the specified linear null if and only if $A\ge74$ and $13A-10B\ge956$. This follows from $700(0.105)=73.5$ and $13(73.5)=955.5$. The decision is one-sided and limited to the direct null. A separate two-sided parity analysis or decision across multiple possible protocols would need its own error allocation.

Before any claimed physical inference, check the calibrated ports separately using independent injected shifts, phase reversal, a blocked signal, an intentionally linear channel and a known nonlinear detector. Fix exclusions before running. Mask phases from the source and source identities from the detector. Check for switching transients correlated with group labels. The detector may record both phase settings in different trials within each preparation for a drift check, but do not count such extra trials as part of the fixed test above. A more conservative option is to reserve a separate calibration run.

A fixed gain outside its declared range, input-dependent noise, idle leakage, differential loss or a phase change between settings can break (1). A bound of $\epsilon$ on each of the four absolute systematic probability errors permits a bias up to $2\epsilon(1+1/1.3)$ in the statistic. To keep the stated null bound in that case raise the cutoff by at least this amount and recalculate power. Correlated trials require another sampling analysis.

The [direct numerical integration](../../collection/Local-Gravity/checks.py) evaluates each click probability on its own at three gains with a point mass at zero, a fixed offset, an asymmetric three-point distribution and a symmetric two-point distribution. The [recorded results](../../collection/Local-Gravity/checks.txt) include cases in which the contrast changes sign. Agreement is a check on signs and factors. No physical noise samples or register observations enter the calculation.
