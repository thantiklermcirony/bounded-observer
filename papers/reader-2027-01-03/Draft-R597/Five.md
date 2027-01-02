# Five sites, one record

**R597 · A short spatial code that cancels the selected pressure response**

[What fails for an isolated cell](Band.md) · [Lean proof](FilterFive.lean) · [Rational bounds](protect.py) · [Output](protect.txt) · [Why this stops short of perfect protection](Gap.md)

The gas signal is spatially uniform in the material frame. A pressure wave changes sign from place to place. Put **one quantum record** into several places with carefully chosen signs. One copy of the uniform signal survives. At a selected wavelength the wave cannot distinguish any of the internal level alternatives.

## 1. Encode before the write

Use the same $N=10^6 r$ cells, cell spacing $2\pi/1000$, 31 symmetric levels and coupled wave band $2\le l<2.001$ of [Band](Band.md). Compare to the single-active-site control with all other levels fixed to the central offset zero. Place the following five roles along the axis.

| Offset in slices | 0 | 50 | 100 | 150 | 200 |
|---|---:|---:|---:|---:|---:|
| Centered internal level | $x$ | $-x$ | $x$ | $-x$ | $x$ |

Prepare the superposition of these strings with amplitudes $\sqrt{p_x}$, leaving all remaining slices at the central level. Each sign choice is in the original spectrum and the sum is exactly $x$. This is a basis isometry. It can be inverted after the write by controlled permutations of the four auxiliary 31-level systems, leaving the selected cell and four fixed auxiliaries. Each control value can swap zero with the appropriate signed level. No physical readout of the auxiliary levels is allowed before reversal. That would reveal $x$ and destroy the interference. No arbitrary input state is cloned.

The operation prepares a correlated state and requires a coherent recovery across a fixed span $0.4\pi$. Placing the cells and coordinating the gates are new resources. The only promised equality with the single-site control is the **total generator** on each basis alternative. The written records have identical linear signal and identical homogeneous evolution. The spatial source is different.

## 2. Why exactly these positions?

For $z=\exp(2\pi i l/1000)$ the multiplier of the single-site amplitude in a Fourier mode is
$$
 P(z)=1-z^{50}+z^{100}-z^{150}+z^{200},\qquad
 (1+z^{50})P(z)=1+z^{250}.
$$
At zero frequency $P(1)=1$. At $l=2$, $z$ is a primitive 500th root of unity, $z^{250}=-1$ and $z^{50}\ne-1$. Hence $P(z)=0$. In fact the polynomial is the cyclotomic polynomial of order 500. A nonzero rational polynomial vanishing there is divisible by its minimal polynomial, which has degree $\varphi(500)=200$. Shift the leftmost occupied position to zero. **No shorter grid span** with rational coefficients can achieve this exact zero while retaining nonzero signal. [Lean](FilterFive.lean) checks the order, cancellation and degree lower bound.

Five is also the smallest count for coefficients in $`\{0,\pm1\}`$ summing to one. The count must be odd. One cannot cancel. For three, absorb negative signs into a shift of 250. Three unit vectors summing to zero would have ratios of exact order three, impossible among 500th roots. The count argument is on paper. The span result does not optimize nonuniform positions, complex coefficients or suppression at unrelated wavelengths.

## 3. Finite bandwidth

Throughout the entire band,
$$
 |1+z^{250}|\le250(2\pi/1000)(0.001)<0.001571,\qquad
 |1+z^{50}|=2\cos(25\arg z)>1.9 .
$$
Thus $|P(z)|<0.00083$. The common slice profile has magnitude at most one. In the tangent calculation a real amplitude bound $\epsilon$ gives
$$
 D\le504/N+12\epsilon^2,\qquad
 |B|\le51041/N+0.944\epsilon^2 ,
$$
where $D$ is the dephasing coefficient and $B$ the residual phase coefficient multiplying $x^2$. Both contributions are quadratic because the entire source is proportional to the logical $x$ and the response is quadratic in that source. There is no phase-correction message in this test.

As in [R596](../Draft-R596/Cost.md) the failure against the ideal waveform is at most $2\nu D+\mathrm{Var}(x^2)B^2$ in the quadratic model. The scalar mean shift $x/N$ satisfies the moment bounds of the nonlinear homogeneous proof. In that comparison the level strings are orthogonal and the first two moments of the mean displacement are bounded using the same or smaller variances. No independence among the five signs is needed. Using [the tighter estimate](Local.md#3-tightening-the-finite-nonlinear-comparison) and the nominal polar measurement, the second model in Band obeys
$$
 P_{\mathrm{wrong}}\le
 \left[\sqrt{2\nu D+\mathrm{Var}(x^2)B^2}
       +4.2/\sqrt N+3\cdot10^{-12}\right]^2 .
$$
At one million cells this is **below 25 errors per million** for every label. With the same comparison assumptions even the best single-site measurement in the unencoded control has worst error **above 441 per million**. The bounds are separated by a factor greater than 17. The five-site construction spends four ancillary sites, and assumes an ideal joint operation. The calculation does not bound every method of using five sites.

Two robustness checks give the scale of the result.

* A shift of each active source centroid by at most 0.001 in model coordinates, with its profile preserved, adds at most $5(2.001)(0.001)$ to the amplitude bound. The upper error at $N=10^6$ is then below 33 per million. This is a perturbation of the coupling locations only.
* For perfect placement, multiplying the response by $P(z^7)$ uses 25 distinct active positions with alternating products of signs, ending at offset 1600. The second denominator exceeds one since its central magnitude is $2\cos(3\pi/10)$ and the perturbation is bounded by $350(2\pi/1000)(0.001)$. This gives limiting upper bounds below $10^{-8}$ for five positions and $1.3\cdot10^{-12}$ for 25. The longer code has a larger physical span and requires more coherent control.

## 4. Where the design breaks

At $l=10$ one has $z^{50}=-1$ and $P(z)=5$. A disturbance there is **amplified**. An environment that can resolve the local levels separately can destroy the entire logical record by measuring any one of the five sites. The calculation deliberately isolates a band with a known response. It gives an experiment to distinguish coherent coupling to a shared spatial mode from a sum of independent local disturbances, assuming the packet, coupling and readout can be prepared. It supplies no empirical evidence for the proposed spacetime dynamics.

[The finite alphabet bound](Gap.md) asks whether a bigger grid and a cleverer pattern could make the loss vanish in a fixed band forever.
