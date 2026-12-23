# A four-count comparison with the wave and the controls included

**R49 · How to distinguish two stipulated dynamics**  
[Clock preparation](Reference/README.md) · [Wave bound](Wave.md) · [Algebra](Wave/Transport.lean) · [Quantitative checks](contrast.py) · [Output](contrast-results.txt)

If a clock's composition affects expansion, can one separate that effect from a nonlinear material clock running on a common prescribed expansion? A single clock trajectory might fit either law. Compare matched preparations symmetrically displaced in composition. Under a specified common calibration **the gap between the two predictions has a limit independent of the unknown second composition derivative of the material energy.** This is a difference between two models. It is not a unique signature of quantum gravity.

## 1. Two laws with the same calibration

Take the sample and reference slots of the [charge-conserving experiment](Reference/README.md). At fixed sample density $z$ both descriptions assign the same proper energy to each state. Their time variable is the same log scale. Denote the normalized expansion at the center by $h_0(z)$ and that calculated with the changed proper energy by $h_j(z)$ for displacement $j$. The two free generators without a wave, up to a common scalar, are
$$
 R_j=\frac{12N}z h_j,\qquad
 T_j=\frac{12N}z\left[h_0+\frac{h_j^2-h_0^2}{2h_0}\right].
$$
$R$ solves the homogeneous constraint with the altered matter. $T$ lets the proper matter energy difference advance at the one common rate $H_0 h_0$, including the reference load for the central state. Thus it is tangent to the root as a function of the squared rate. It is a controlled comparator. It would not in general solve the Einstein constraint for the other branches.

With $m>0$ let $\Delta$ be the sum of the two relative phases at $j=m,-m$ versus the center, from $z=1$ down to $l>0$. For each law use two analysis settings per arm and multiply the two complex amplitudes inferred from the four count probabilities. This gives $e^{i\Delta}$ in the ideal free-phase limit. The exact unwrapped gap is

```math
 \boxed{\displaystyle
 \Delta_T-\Delta_R
 =2N\int_l^1
 \frac{(h_m-h_0)^2+(h_{-m}-h_0)^2}{h_0 z^2}\,dz .}
```

Indeed $h_0+(h_j^2-h_0^2)/(2h_0)-h_j=(h_j-h_0)^2/(2h_0)$, and $d\alpha=-dz/(3z)$. This is strictly positive if any rate changes on an interval. For a comparison from counts alone the angle must also be distinguishable modulo $2\pi$.

Suppose $m/\sqrt N\to d>0$ and the rates at fractional displacement $v=j/N$ converge smoothly to $h(z,x_0+v)$ near balance, with a uniform positive floor. Uniform convergence of the first derivatives suffices. Write $w_c=f_q(z,0)$ for the normalized internal frequency and $h=h(z,x_0)$. Then $h_x=zw_c/(2h)$. Dividing each difference by $m/N$ and taking the limit gives

```math
 \boxed{\displaystyle \lim(\Delta_T-\Delta_R)=d^2\int_l^1\frac{w_c^2}{h^3}\,dz .}
```

The inputs are the expansion and the signed clock rate along one balanced trajectory. The quadratic response to composition affects both absolute phases. It cancels from their difference. Replacing the material law between the two calculations, allowing unknown collective interactions, or allowing a reference with a nonvanishing change of the first derivative defeats this inference. To **identify** a law from a measured absolute phase, calibrate the missing curvature independently, for example by [the two-current sound response](Sound.md). A single measured phase is not the difference of two observable universes.

## 2. A specified finite test

Take $\eta=1$, $l=1/2$, even $N=10^{24}$, $m=5\cdot10^{11}$. Use the independent slots, each with three units. With $v=j/N$,
$$
 h_j^2=A+2\beta z^2v+2z^2v^2,\quad
 A=(1+z)^2+12mz/N+19mz^2/N^2,\quad \beta=1-3/N .
$$
Here $h_0=\sqrt A$. At this size $1+z\le h_j\le 1+z+10^{-11}$ on all three branches, since the change of squared rate is between zero and $17m/N$. The linear term disappears from $\Delta_T$, giving $\Delta_T=2\int_l^1 dz/h_0$. For the gap put $a=m/N$. Rationalizing gives the positive integrand
$$
 2z^2\left[\frac{(\beta+a)^2}{h_0(h_m+h_0)^2}+
            \frac{(\beta-a)^2}{h_0(h_{-m}+h_0)^2}\right].
$$
It lies between $(1-10^{-10})$ and $(1+10^{-10})$ times $z^2/(1+z)^3$, by the preceding rate bounds. Thus the two central phases and the gap in radians are
$$
 \Delta_T\simeq0.57536414,\qquad
 \Delta_R\simeq0.52379318,\qquad
 \Delta_T-\Delta_R\simeq\log(4/3)-17/72=0.05157096\ldots .
$$
In particular the complex predictions are separated by more than $0.0515$. This uses $2\sin(t/2)\ge t-t^3/24$ for the small positive gap. The [rational test](contrast.py) encloses the log by a convergent series. At the charge and wavelength choices here $K/H_0^2$ must be set accordingly, or the earlier box must be enlarged with the same wavelength in a higher mode. The latter option can put parts of the box outside one observer's horizon.

## 3. One bound with the wave and finite drives

Re-use the dimensionless oscillator $E=M/H_0$ of [Wave](Wave.md) with its coherent input and frequency, no initial sign measurement. The component fields are separate from the reference slots. Let $h_c=1+z$. Use windows of log width $\delta=10^{-19}$ just inside the two endpoints. On the chosen pair use positive drive $G=h_c\pi\Pi/\delta$ with $\Pi=(I-U_\chi)/2$ as in the reference experiment. Outside the windows $G=0$. The charge-conserving operators act on the occupation labels. All generators below are in log scale. With $H^2=\mathrm{diag}(h_j^2)$ on the two branches, the full choices are
$$
 R_{\rm all}=\frac{12N}z\sqrt{H^2+\frac z{6N}(G+E)},\qquad
 T_{\rm all}=\frac{12N}z\left[h_0 I+\frac{H^2-h_0^2 I}{2h_0}\right]
                 +\frac{G+E}{h_0}.
$$
Wave energy commutes with the other entries at a given time. The drive need not commute with the matter matrix. For the oscillator cutoffs of [Wave](Wave.md), each number level now carries a finite Hermitian block. It still commutes with every oscillator number weight. The same moment estimates hold piecewise across both windows.

**Cost of the wave for $R$.** Compare with $R_{\rm drive}$ omitting $E$, tensored with the independent wave generator $E/h_c$ added to it. At each time diagonalize $H^2+zG/(6N)$, whose eigenvalues $b^2$ satisfy
$$
 b\ge1,\quad |b^2-h_c^2|\le17m/N+\mathbf1_{\rm windows}\pi/(3N\delta).
$$
Thus $|1/b-1/h_c|\le |b^2-h_c^2|/2$. The [spectral remainder](Wave.md) at $h=b$ gives a further $zE^2/(24N)$. Use Duhamel on the **reference** product of driven state and independent wave. The norm bounds $1500$ and $4\cdot10^6$ from the Gaussian propagation apply without any assumption about the driven state. Integrating over the full interval of length below $0.232$ gives
$$
 \epsilon_{\rm wave}\le
 1500\left(\frac{0.232\cdot17m}{2N}+\frac{\pi}{3N}\right)
 +\frac{0.232\cdot4\cdot10^6}{24N}<1.49\cdot10^{-9}.
$$
For $T$ the wave factors exactly, since $E/h_0$ is independent of the branch even during the windows.

**Cost of the two drives.** For $R_{\rm drive}$ use the matrix square-root estimate of [the finite reference calculation](Reference/README.md). It gives per-run norm error at most $408m\delta+\pi^2/(12N\delta)$ from replacing the finite controls by ideal ones and restoring the omitted free intervals. This includes their positive energy. For $T$ the free-generator deviation from the center during each pulse is at most $102m$ since $|h_j^2-h_0^2|\le17mz/N$. Replacing $G/h_0$ by $\pi\Pi/\delta$ costs at most $17\pi m/(2N\delta)$ in generator norm. Including both pulses and omitted intervals costs at most $408m\delta+17\pi m/N$.

Combining the bounds gives less than $0.000029$ in vector error per run for either model, up to a phase and a common unobserved wave. Each probability changes by at most this amount. Project each inferred complex arm into the closed unit disk and multiply. The complex-product error is below $4\sqrt2\cdot0.000029<0.000165$ by the triangle inequality. Projection is nonexpansive and the target lies in that disk. The finite errors leave disjoint predictions.

## 4. A falsification rule and its price

Use four independently repeated settings with 400,000 trials per setting. In each, form the mean of the signed indicator of return. Under independent bounded outcomes the probability that any mean differs from its driven expectation by more than $0.006$ is at most $8\exp[-400000(0.006)^2/2]<0.006$. The complex product then incurs at most $2\sqrt2\cdot0.006$ additional error. Declare an ideal law compatible if its complex prediction lies within $0.0172$ of the result, and reject both stipulated models if neither qualifies. The two disks are disjoint. The bound has no allowance for unknown preparation, calibration or memory error.

This is a quantitative design in a reduced theory. A single observed universe does not supply a million independent copies. The selected gates transfer half a trillion units coherently, use a prescribed global time window and require a prepared phase calibration. The equations charge the drives for energy. They do not construct the controller or permit instantaneous communication. The test is a benchmark for a smaller emulator and for ruling out interpretations of a signal from a known apparatus. A matched ordinary interaction could reproduce the measured phases.
