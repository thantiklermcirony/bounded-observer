# Reading the clock with both species totals fixed

**R49 · A charge-conserving phase experiment and its cost**  
[Current action](../Current.md) · [Simulation](check.py) · [Output](results.txt)

Can the clock read its own phase if every allowed operation preserves the amount of each species? In one homogeneous pair of currents the phase is inaccessible. **A finite second system can make the difference observable**, provided its interaction energy distinguishes the two systems. This condition is essential. Applying exactly the same nonlinear density to the combined populations erases the signal completely.

The construction below keeps every branch in the same total charge sector. Four count probabilities determine a second phase difference. Twice that difference approaches the coefficient governing the earlier signed spin correlation, while the fraction of material used as a reference tends to zero. The reference energy enters the expansion generator throughout. The calculation assumes extra tagged copies, coherent exchange controls, known endpoints and a final occupation measurement.

## 1. Which spin observables exist?

For homogeneous compact phases $\ell_i$ of period $2\pi$ the integrated current term is $\sum_i N_i\dot\ell_i$. With periodic wavefunctions the conjugate momenta are integers. Use the original charge lattice even if a change of phase coordinates is skew. A compact scalar by itself also allows negative momenta. Selecting $N_0+N_1=N$, $`N_1=k\in\{0,\ldots,N\}`$ gives $N+1$ basis vectors. Identifying these with normalized symmetric weight states gives a representation of a spin of size $N/2$. No distinguishable tensor factors follow from the count alone. Positivity of both densities is problematic at the two endpoints. The instrument below stays strictly inside the positive range.

Take $N=KH_0 V_i$, $z=V_i/V$, $x=k/N$ and $q=z(x-1/2)$. With the positive root as generator in $\alpha=-\log z/3$, the single-sample spectrum is
$$
 R_k=12N h(z,x)/z,\qquad
 h^2=1+2z+z^2\left[(x+1/2)^2+\eta(x-1/2)^2\right].
$$
The choice of ordering and branch is an assumption. On this space the spin raising matrix has elements $\sqrt{(k+1)(N-k)}$. A bare phase translation has unit elements before truncation. Both change $k$, and neither commutes with the two species totals. The normalized spin ladder, its binomial input and the transverse measurement require additional structure.

If all effects commute with $k$, they commute with every $R_k$ and cannot read the phase accumulated at fixed volumes. Dephasing in $k$ leaves all such probabilities unchanged. For sharp $k$ there is just a scalar phase. More generally, even with a reference and huge degeneracy, a generator that depends **only** on fixed global totals acts as a scalar throughout their joint sector. This concerns relative phases at specified volumes. It leaves open measuring expansion rates and other observables dependent on population.

The distinction between a relative observable and an assumed absolute phase is familiar in quantum reference theory. See [Loveridge, Miyadera and Busch](https://arxiv.org/abs/1703.10434) and [Gour and Spekkens](https://arxiv.org/abs/0711.0043). Here both the charge constraint and the contribution of the reference to the common square root matter.

## 2. The coefficient to test

Let $`\Phi(x)=4\int_{z_f}^1 h_x(z,x)\,dz/z^2`$, $0\le z_f<1$. Zero is a limit. For the hypothetical balanced spin product and the rotated axes of R48, the signed correlation satisfies
$$
 s_\eta=\lim_{N\to\infty}N T_{yz}
 =\tfrac12\Phi'(1/2)
 =\frac4{1+z_f}-\frac1{(1+z_f)^2}-\frac74
       +2\eta\log\frac2{1+z_f}.
$$
Indeed the two-site formula is $2T_{yz}=\mathbb E[\sin(\delta_{J+1}-\theta)-\sin(\delta_J-\theta)]$ for $\theta=\Phi(1/2)$, $J\sim\mathrm{Bin}(N-2,1/2)$ and $\delta_j$ the cell average of $\Phi$ on $[j/N,(j+1)/N]$. The two arguments tend to zero in probability. Their difference times $N$ averages $\Phi'$ on shrinking neighbourhoods of $1/2$ in probability, with a uniform bound by smoothness. The sine slope tends to one. Differentiating $h$ at balance and integrating gives the displayed value.

Our instrument measures the same **curvature coefficient** in the limit. It does not prepare the unreferenced spin product or certify its pair entanglement. In fact tracing out the reference will leave the sample diagonal. Take $0<\eta\le1$ for the two-current models. We include $\eta=0$ as a boundary comparison for the spectrum. The number of particles, phase gates and readout axes below are independent of $\eta$.

## 3. An internal reference with positive load

Choose even $N\ge10$ and $m=\lfloor\sqrt N/2\rfloor$. Besides the sample include $2m$ distinguishable reference slots in the same proper volume. Each slot is an independent copy of the same two-current material with three units of population. Its ordered counts are either $(2,1)$ or $(1,2)$. **The density is a sum over copies of the nonlinear law** $f(z,q)=2z+(z+q)^2+\eta q^2$. All copies contribute to one geometry. No mutual energy is included except during the specified gates. The slot labels and this absence of cross terms are physical assumptions. They would need independent calibration.

For $j=-m,\ldots,m$ define the state $|j\rangle$ with sample counts $(N/2-j,N/2+j)$, the first $m+j$ slots in $(2,1)$, and the other $m-j$ in $(1,2)$. Thus
$$
 Q_0=Q_1=N/2+3m
$$
on every branch. Neighbouring states exchange one unit of each species in opposite directions. The slot fractions never leave the positive regime. The sample fraction also stays interior since $6m\le N$. Here $z$ continues to measure sample density. The total density in these units is $(1+6m/N)z$.

For each slot $z_r=3z/N$ and $q_r=\pm z/(2N)$. Summing the laws before taking the root gives, with $v=j/N$,

```math
 \begin{aligned}
 A(z)&=(1+z)^2+12mz/N+(37+\eta)m z^2/(2N^2),\\
 \beta&=1-3/N,\qquad c=1+\eta,\\
 h_j^2&=A(z)+2\beta z^2v+c z^2v^2,\qquad R_j=12Nh_j/z .
 \end{aligned}
```

For example the slot squares together contribute $[(37+\eta)m/2-6j]z^2/N^2$. The linear term in $j$ changes the phase slope. The slot energy is positive even as its fraction of the total decreases. The common root is used once, after summation.

## 4. Four readings and no species phase from outside

Start in the occupation state $|0\rangle$ just defined. For either $j=m$ or $j=-m$ work on the ordered pair $|0\rangle,|j\rangle$. Use the matrix

```math
 U_\chi=\frac1{\sqrt2}
 \begin{pmatrix}1&e^{i\chi}\\e^{-i\chi}&-1\end{pmatrix}
```

with identity elsewhere. Both labels have the same $Q_0,Q_1$ so the gate is invariant under both global phase rotations. Its off-diagonal term is an exchange of $m$ units between the sample and the selected slots. The requisite partial isometry can also be written as the ordered product of the elementary number transitions $|r\pm1\rangle\langle r|$ along that path. These are products of opposite phase translations selected by count projectors. The latter implementation would need its own timing and energy analysis. We use the direct transition in section 6.

Split with $U_0$, propagate from sample density 1 to $z_f$, then apply $U_\chi$ and ask whether the reference slots returned to the label $|0\rangle$. The ideal relative action and the return probability are

```math
 F_j=4N\int_{z_f}^1\frac{h_j-h_0}{z^2}\,dz,\qquad
 p_{j,\chi}=\frac{1+\cos(F_j-\chi)}{2}.
```

All inputs and final questions are number labels. With fresh preparations for $\chi=0,\pi/2$ obtain
$$
 u_j=(2p_{j,0}-1)+i(2p_{j,\pi/2}-1)=e^{iF_j},
 \qquad u_m u_{-m}=e^{i\Delta},\quad \Delta=F_m+F_{-m}.
$$
One may apply the known angle by a diagonal count phase. Unknown constant basis phases shared by preparation and analysis cancel. Even a common phase linear in $j$ in the accumulated action cancels in the product. Uncontrolled drift between the two operations or independent phase errors across runs do not generally cancel. Calibration of the neutral exchange interaction and timing still matter. No allowed operation needs a superposition of *global* charge sectors. If conservation is instead imposed on every copy separately during the gates, the exchange is forbidden and the obstruction of section 1 returns.

## 5. Finite separation and the limiting coefficient

Set $a=m/N$, $h(v)=\sqrt{A+2\beta z^2 v+c z^2v^2}$. Its exact curvature is
$$
 \frac{\partial_v^2h}{z^2}=\frac{cA-\beta^2z^2}{h(v)^3}>0 .
$$
It is at most $c/h(v)$ by differentiating the square. For $|v|\le a$ we have $\sqrt{1+2z}\le h(v)\le1+2z$. For the lower bound use the nonnegative individual quadratic energies, linearly interpolating the two slot types. For the upper bound the linear coefficient is $2+12m/N\le4$, and the quadratic coefficient is at most $2.5+25m/N^2<4$ from the individual terms.

The centered second difference identity now gives

```math
 \begin{aligned}
 s_{N,m}
 &=\frac{N\Delta}{2m^2}\\
 &=2\int_{z_f}^1\int_{-1}^1(1-|r|)
 \frac{cA-\beta^2z^2}{h(ar)^3}\,dr\,dz
 \ \longrightarrow\ s_\eta .
 \end{aligned}
```

The identity follows by integrating the second derivative twice on the two sides of zero. The limit follows by uniform convergence since $a\to0$, $A\to(1+z)^2$ and $\beta\to1$. In particular $m^2/N\to1/4$ gives $\Delta\to s_\eta/2$. At every size,
$$
 0<\Delta\le \frac{4m^2}N c\int_{z_f}^1\frac{dz}{\sqrt{1+2z}}
 \le2(\sqrt3-1)<\pi/2.
$$
There is no wrapping ambiguity in the product even if each single arm winds.

Differentiating the loaded actions with respect to the unknown coefficient gives
$$
 \partial_\eta\Delta=\frac{2m^2}N\int_{z_f}^1
 \left[\left(1+\frac1{2m}\right)
     \left(\frac1{h_m}+\frac1{h_{-m}}\right)-\frac1{m h_0}\right]dz .
$$
Here $h_0=\sqrt A\ge1+z$. The bracket is at least $3/(1+2z)-1/(1+z)\ge1/2$, using $m\ge1$. Since $m^2/N\ge1/16$, we have a stable inverse,
$$
 \boxed{\displaystyle
 \Delta(\eta')-\Delta(\eta)\ge\frac{m^2}{N}(1-z_f)(\eta'-\eta)
 \ge\frac{1-z_f}{16}(\eta'-\eta),\quad \eta'\ge\eta .}
$$
Choosing a separation of order $\sqrt N$ makes the second difference measurable at fixed precision. A one-unit separation instead gives an order $1/N$ phase for this curvature. This argument uses growing coherent transfers and growing numbers of slots.

For a numerical illustration at $z_f=1/4$, all values below are phases in radians.

| Sample $N$ | Transfer $m$ | $\Delta$ at $\eta=0$ | $\Delta$ at $\eta=1$ | $\eta=1$ after combining the reference slots into one separate fluid |
|---:|---:|---:|---:|---:|
| 16 | 2 | 0.377207 | 0.780613 | 1.578560 |
| 64 | 4 | 0.388379 | 0.822807 | 1.705874 |
| 1,024 | 16 | 0.399867 | 0.860313 | 1.790781 |
| Limit | — | 0.405000 | 0.875004 | 1.815011 |

## 6. A finite drive in the same expansion constraint

The following example prices the two ideal gates in a reduced model. It still assumes selective operators and a prescribed schedule. Take $`0<z_f<1`$, $\alpha_f=-\log(z_f)/3$ and use windows $[0,w]$, $[\alpha_f-w,\alpha_f]$, where $2w<\alpha_f$. During a window put
$$
 \Pi=(I-U_\chi)/2,\quad
 M/H_0=(1+z)\pi\Pi/w,\qquad
 R=\frac{12N}{z}\sqrt{\mathrm{diag}(h_j^2)+\frac{zM}{6NH_0}} .
$$
Here $M$ is added proper energy. $\Pi$ is a projection and the pulse is positive. The first gate has $\chi=0$. The factor $1+z$ is a known reference profile independent of $\eta$. The schedule acts only on the selected pair. The added term in $R^2$ is $24KV M$. The generator remains in the same joint charge sector.

For the comparison use $T=(12N/z)(1+z)I+M/[H_0(1+z)]$. Its evolution over the window is $U_\chi$ times a scalar phase. In the selected block

```math
 \|\mathrm{diag}(h_j^2)-(1+z)^2 I\|\le17mz/N
```

by the formula in section 3, $N\ge10$, $6m\le N$. Both $R$ and $T$ are at least $12N/z$ times the identity. For positive matrices above a common floor $b$, the identity

```math
 R-T=\int_0^\infty e^{-rR}(R^2-T^2)e^{-rT}\,dr
```

follows by differentiating the sandwiched difference and yields a norm bound $`\|R^2-T^2\|/(2b)`$. Thus

```math
 \|R-T\|\le102m+\frac{\pi^2}{24Nw^2}.
```

This step allows noncommuting drive and matter. Variation of constants bounds the state error in each window by $w$ times this quantity. Comparing back to the ideal full-interval phase also costs at most $102mw$ per window for omitted free evolution relative to the scalar, by the same estimate with $M=0$. Both comparisons together give a per-run vector error, up to global phase, at most
$$
 \epsilon=408mw+\frac{\pi^2}{12Nw}.
$$
For $w=N^{-3/4}$ this tends to zero. At $N=10^{24}$ and $z_f=1/4$ it is below $0.000205$. Each probability differs by at most $\epsilon$. Since the two exact driven quadratures for a given arm can have different terminal unitaries, their assembled complex estimate need not lie in the unit disk. **Project each estimated $u_j$ to the closed unit disk** before multiplying. This cannot increase its distance from the ideal phase. The product error is at most $4\sqrt2\epsilon$, below $0.001159$ here. The ideal chord between $\eta=0$ and $1$ is at least $2(1-z_f)m^2/(\pi N)>0.119$ in this illustration. The bound charges the drive energy in the root. It does not supply the pulse source, spatial locality or an energy-conserving controller.

For $L$ independent repeats per setting, the four averages of signed count results deviate from their driven means by at most $e$ except with probability at most $8\exp(-Le^2/2)$. This follows by exponential Markov applied to independent signs, whose centered log moment generating functions are bounded by the squared argument divided by two because their tilted variances are at most one. The projected product error is then at most $2\sqrt2(e+2\epsilon)$. Fitting the closest ideal product at known $N,z_f$ gives an error in $\eta$ of at most $\pi N/[m^2(1-z_f)]$ times that product error, by the chord inequality on an arc shorter than $\pi$. These bounds omit timing, reference and material calibration errors.

## 7. A test that the sound measurement can miss

The [sound calculation](../Sound.md) exhibits an extra signed current with additional coflow density $\gamma(t+\kappa q)^2$. Assume the same extra term in every copy. Hold its original charge at zero **in each copy** during preparation and both exchange gates. Our controls can do that by acting trivially on this degree of freedom. In the homogeneous model the coefficient measured by the phase experiment is now $\eta_{\rm eff}=\eta+\gamma\kappa^2$. The added contribution vanishes on the balanced classical background. The sound response to the stated energy source is unchanged when the decoupled extra mode starts undisturbed.

For definiteness choose $\eta=1$, $\gamma=1/4$, $\kappa=2$. The shift in the charge of the decoupled field is then the whole integer difference of species counts, even in a slot with odd total count. The effective coefficient is two. The same inverse applies through two. Indeed the quadratic coefficient of $h_j^2$ is at most $2.75+26m/N^2<4$, the window deviation still obeys $17mz/N$, and the angle bound becomes $3(\sqrt3-1)<\pi$. Thus the product remains unambiguous.

At $z_f=1/2$ the unmodified and hidden-current predictions for $\Delta$ are respectively **0.492319 and 0.756480 radians** at $N=64$ in the ideal-gate calculation. Their limiting values are **0.523793 and 0.811475**. The difference in the limits is $\log(4/3)$. A mismatch between acoustic and phase inference would test the assumed set of active charges. It would not uniquely identify the extra field. If instead one constrained the transformed charge $t+\kappa q$ to zero throughout, the added effect would vanish. Which charge the exchange device preserves is a physical specification.

## 8. Controls that break the inference

* **Dephase the two charge arrangements after splitting.** The ideal return probability is then $1/2$ for both analysis angles. The reference keeps a distinguishable record until coherent reversal. Tracing it out before the joint readout has the same cost to the sample coherence.
* **Combine only the reference slots.** Treat them as one other copy with $z_R=6mz/N$ and $q_R=-jz/N$. Then replace $A$ by $(1+z)^2+12mz/N+36m^2z^2/N^2$, $\beta$ by $1-6m/N$, and $c$ by $2(1+\eta)$. Even though the reference fraction still vanishes, $s_{N,m}$ now tends to $s_\eta+2(1+\eta)\log[2/(1+z_f)]$. A small total energy can have an appreciable second derivative with respect to redistribution.
* **Pool all material.** Evaluate the nonlinear law on the combined currents. Now $q_{\rm total}=0$ and $h=1+(1+6m/N)z$ in every branch. The entire free phase signal vanishes. This is precisely the fixed-total obstruction.

The [replay](check.py) verifies the integer and rational load identities, reconstructs the product from four count probabilities using independent action quadrature, and checks the pointwise root estimates. It does not simulate a microscopic control device. The proposed comparison needs **independently verified separate response laws**. Assigning the reference a convenient energy after seeing the data would remove the inference.
