# Two measurements that put the question on a physical scale

**R169 · Published inputs, new calculations and their limitations**

[Overview](README.md) · [Glass arithmetic](glass.py) · [Sky arithmetic](sky.py) · [Reproduction](Checks.md)

The test in [Energy](Energy.md) would be of little use if it simply declared a common geometry everywhere. Here we ask what can be extracted from two published measurements using much less information than the full theorem needs. One tests waves in a material. The other compares light with a gravitational signal. Neither dataset supplies the full internal trace, the moving cost conditions or the background variations of the [joint study](Joint.md).

## 1. A known split in two real materials

At fixed scattering geometry in an isotropic medium the Brillouin frequency shift is proportional to acoustic phase speed. We use the central shifts and displayed plus/minus values from Figures 4 and 5 in [Kim and colleagues, *Shear Brillouin light scattering microscope*](https://pmc.ncbi.nlm.nih.gov/articles/PMC4741352/). Their Table 1 also reports estimated velocities. We use the shifts directly to cancel the common optical factor, assuming that factor is shared by the polarization measurements.

| Material | Longitudinal GHz | Shear GHz | Ratio from centres | Ratio over displayed ranges |
| --- | ---: | ---: | ---: | ---: |
| Fused quartz | 26.03 ± 0.15 | 15.90 ± 0.11 | 1.63711 | 1.61649–1.65801 |
| Borosilicate glass | 24.47 ± 0.11 | 14.73 ± 0.13 | 1.66124 | 1.63930–1.68356 |

The last column uses opposite extremes. It is a sensitivity calculation, with no assumed confidence coverage. Even from the closest ends, one would have to shrink the larger shift and enlarge the smaller by a common fraction of at least 23.56% or 24.22%, respectively, to make them coincide.

**Derived diagnostic.** For one longitudinal mode and two equally weighted degenerate shear polarizations, set $r=f_L/f_T$. The normalized variance of squared speeds in that acoustic model is

$$
\mathcal D=\frac{\mathrm{Var}(c^2)}{\mathrm{mean}(c^2)^2}
=\frac{2(r^2-1)^2}{(r^2+2)^2}.
$$

[Exact rational arithmetic](glass.txt) gives 0.25775 for the fused quartz and 0.27337 for the borosilicate. Both remain above 0.24 over the ranges used. In a nondispersive model with these modes, no other limiting excitations and a maximal spherical velocity family of radius $c_T$, the determinant ratio in [Cost](Cost.md) is $r^2$. That additional interpretation depends on the model. The paper measured acoustic peaks and linewidths, with nonzero damping. It did not measure a thermal velocity envelope, infinite-frequency characteristics or the ideal Hamiltonian of this project.

This is a positive control for detecting unequal phase speeds. There is no conflict with a common fundamental spacetime. Slow collective modes in matter need not share the fastest microscopic characteristic speed.

## 2. One astronomical path

We use the measured lag $1.74\pm0.05$ seconds between GW170817 and GRB 170817A. The original analysis in [Abbott and collaborators, Section 4.1](https://arxiv.org/pdf/1710.05834#page=6) used 26 Mpc, the low end of its reported 90% distance interval, and compared intrinsic delays of zero and ten seconds. The source discusses longer delays and dependence on the emission mechanism. We reproduce the scale of that calculation using those inputs.

Take a constant-path, constant-speed approximation with reference travel time $T=D/c$. The distance conversion uses the [IAU parsec definition](https://arxiv.org/pdf/1510.06262#page=4) rounded in the code. Let $a$ be the photon arrival delay and $s$ the intrinsic emission delay expressed in the timing convention of this approximation. Then

$$
a-s=T-\frac{T}{r},\qquad r=\frac{c_{\rm GW}}{c_{\rm light}},
\qquad r-1=\frac{a-s}{T-(a-s)}.
$$

[The numerical interval](sky.txt), using $1.69\le a\le1.79$ and $0\le s\le10$, is approximately

$$
-3.106\times10^{-15}\ \le r-1\le\ 6.689\times10^{-16}.
$$

The digits reproduce the arithmetic. They carry no extra experimental precision. With equal weights on these two effective speeds the relative variance $((r^2-1)/(r^2+1))^2$ is below $10^{-29}$ under that model. This restates the same timing constraint, adding no statistical evidence. For an assumed intrinsic lag of 100 seconds the central fraction is about $-3.67\times10^{-14}$. The travel distance is itself inferred using gravitational-wave modelling. We have not reanalysed the raw event, fitted cosmology, or bounded differential path effects and frequency dependence independently.

## 3. Can several such measurements determine the whole sky?

In a homogeneous reciprocal model without a relative drift, let the squared travel times to displacement $x$ be $x^T A x$ and $x^T B x$ for positive definite forms. This is an additional model for ray times. A direction of arrival need not coincide with a phase normal. Unknown source delays and time variation must first be addressed.

For **exact** comparisons, three independent axis displacements and their three pair sums suffice to show $A=B$ in three spatial dimensions. The six contractions recover every entry by polarization. Five arbitrary settings can miss a nonzero symmetric perturbation because that space has dimension six. Taking its amplitude small preserves positive definiteness. This obstruction concerns plain travel times. The three directions in [Envelope](Envelope.md) use stronger information about nearby settings.

For **finite** accuracy, first choose the probes orthonormal in the independently calibrated reference $A$. If each tested squared time ratio differs from one by at most $\epsilon$, the diagonal discrepancies have magnitude at most $\epsilon$, and the pair sums bound each off-diagonal by $2\epsilon$. The maximum absolute row sum is at most $5\epsilon$. The same bound therefore holds in all directions.

If that calibration is missing, even six very precise comparisons need not settle the issue. Set $w=(1,-1,1)$, $P=ww^T/3$, $A=I-P+\delta P$, $B=I-P+4\delta P$. Both are positive definite. In the original basis and its pair sums the maximum fractional discrepancy for $\delta=10^{-18}$ is below $6.1\times10^{-18}$. Along $w$ the squared time ratio is four. [The exact program](sky.py) also checks 625 displacements in one plane missing a normal-direction split.

This is the practical cost of treating an uncalibrated drawing as orthonormal. The result says how to design a comparison if a common reference chart can be built. A single astronomical event cannot supply it. Any stronger empirical claim must address frequency range, emission history, sky coverage, path dependence, the condition of the settings and which modes are actually observed.
