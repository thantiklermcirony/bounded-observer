# When an energy offset gravitates

**Daniel John Murray · The Bounded Observer · R190 · Composition and source calibration**

[Guide](README.md) · [Rational checks](source.py) · [R186 matter model](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-25/Inside-R186/Main.md)

Can gravity expose the extra allowance that lets one clock imitate another? It matters **where the allowance enters the equations**.

* Adding the same term to a clock Hamiltonian and its target energy leaves a constraint unchanged. This works after joining cells and for arbitrary lapse.
* Adding a constant to the R189 **rescaled matter load** with no compensation has the stress of radiation in this model. A proper rest energy and a cosmological term have different stresses.
* In a specified expanding homogeneous cell, five binary clocks determine the total radiation coefficient even with unknown dust, curvature, vacuum energy and a common unknown rate factor. Four such phases cannot in general recover all five parameters.
* The five readings still cannot assign radiation to a particular hidden device without an independent comparison. The identification theorem assumes one reduced dynamical law. Using it to decide that very law would be circular.

These are mathematical results for a supplied model. No cosmological observations enter.

## 1. The distinction survives a change of lapse

Write a constraint as $C=h+M-E I$. For any scalar $b$, setting $h'=h+bI$ and $E'=E+b$ leaves $C$ unchanged as an operator. For finitely many cells this works separately inside every $C_i$, hence inside $\sum_i N_i C_i$ for **any** lapses $N_i$. Couplings or a common reference respecting the substitution make no difference. The cancellation also holds for a configuration-dependent pair of opposite terms if they cancel in the action before variation and in the same ordering after quantization. One cannot add just one of them to a stress tensor and call that a change of notation.

For instance a physical cell of $N$ identical constituents can use a paired shift $b_N=Nb_1$. This assignment is consistent under every split or union since $b_{N+M}=b_N+b_M$. Conversely that composition condition implies this form for positive integer counts. Requiring extensivity leaves the coefficient $b_1$ free. If instead one compares different nonadditive amounts *without* the matched term, one has changed the model.

A paired change also leaves $E-\inf\sigma(h)$ invariant. Thus it **cannot** turn a calibrated 3.75 allowance above the true floor into 5. The issue is how to certify that floor in the first place. A different extension of the spectrum outside the tested sector can change it. Stress measurements on a sector with identical total action do not supply the missing information.

## 2. A genuine change of source

Adopt the number-current matter law of R186. Write $`x=(n_*/n)^{1/3}>0`$ with proper number density $n$, fixed count $N$, reference volume $`V_*=N/n_*`$ and physical volume $`V_*x^3`$. For an added homogeneous **proper** energy $U(x)$, differentiation at fixed conserved count gives

```math
 \Delta\rho=\frac{U(x)}{V_* x^3},\qquad
 \Delta p=-\frac{U'(x)}{3 V_* x^2}.
```

This is the same pressure relation as $p=n\partial_n\rho-\rho$. The restricted fluid assumption and its use of a conserved current are important. See [Brown on variational perfect fluids](https://arxiv.org/abs/gr-qc/9304026) for context.

| Additional proper energy | Density dependence | Pressure |
|---|---|---|
| $`V_*\rho_* b/x`$ | $`\rho_* b/x^4`$ | $\Delta\rho/3$ |
| $`V_*\rho_* b`$ | $`\rho_* b/x^3`$ | $0$ |
| $`V_*\rho_* b x^3`$ | $`\rho_* b`$ | $-\Delta\rho$ |

Here $`\rho_*>0`$ fixes the energy units. Use $\kappa=8\pi G/3$ and the R186 homogeneous constraint with an allowed curvature term,

```math
 C_{\rm proper}=-\frac{\kappa p_x^2}{4V_*x}
 +\frac{V_*\rho_*}{x}\left[R(x)I+D(x)\right],\qquad
 R(x)=r_0+r_1 x+r_2 x^2+r_4 x^4.
```

$r_0$ is radiation, $r_1$ dust, $r_4$ vacuum and $r_2$ a signed curvature coefficient. For example $`r_2=-K/(\kappa\rho_*)`$ produces $-K/x^2$ in the proper-time squared expansion rate via Hamilton's equation and the constraint. Curvature is kept out of the material pressure. $D(x)$ contains the clock activations.

Put $`\alpha=2V_*\sqrt{\rho_*/\kappa}/\hbar`$ and $P_x=p_x/\hbar$. Multiply the classical constraint by $`\alpha x/(2V_*\rho_*)`$. It becomes

$$
 -\frac{P_x^2}{2\alpha}+\frac{\alpha}{2}\left[R(x)I+D(x)\right]=0 .
$$

This is the normalization of the R189 density comparison with $A=\alpha$. A genuine extra constant $B I$ **in its load alone** means $b=2B/\alpha$ in the first row of the table. A constant proper rest energy belongs to the second row. A compensated shift belongs to none. The distinction is fixed by the proper action, even when a different lapse makes the formulas look alike. We do not assume quantum equivalence under arbitrary lapse rescalings.

For fixed nonzero $b$ in the first row no shift of the cosmological term cancels its density on an interval of $x$. Even at one density the two pressures differ. An additional hidden radiation component can cancel it exactly. The next result identifies the combined radiation coefficient using the clocks themselves.

## 3. Five clocks in one cell

Solve the displayed constraint for $-P_x$ on the expanding branch and quantize that root by positive spectral calculus. This is the **first-order reduced prescription**. For varying loads it need not solve a second-order wave equation. Take

$$
 32\le\alpha\le33,\qquad 1\le R(x)\le5/4\quad(1\le x\le162),
 \qquad 1\le r_0\le5/4,\qquad r_1,r_4\ge0.
$$

These are design bounds. The common gain is unknown within that range. The normalization of the activations relative to the matter unit is known. Use five distinguishable internal bits of one composite homogeneous mode. They need not occupy different spatial sites. Access to them is an added assumption beyond an occupation count of indistinguishable constituents.

For $j=0,1,2,3,4$ put $\ell_j=3^j$, $I_j=[\ell_j,2\ell_j]$, $`D_*=1/40`$ and

$$
 b_0(u)=[4u(1-u)]^3 \quad(0\le u\le1),\quad b_0=0\text{ otherwise},
$$

```math
 d_j(x)=D_j b_0((x-\ell_j)/\ell_j),\qquad
 D_j=\begin{cases}D_* & j\text{ even},\\D_*/4 & j\text{ odd},\end{cases}
 \qquad
 D(x)=\sum_j d_j(x)|1\rangle_j\langle1| .
```

Prepare all five bits in equal plus superpositions before the first window. At most one activation is nonzero. The exact generator $\alpha\sqrt{RI+D}$ therefore reduces in each window to a common scalar and one active projector. All clock energy, including its contribution to the rate, has been included. At the end the state factorizes up to a scalar phase. The two amplitudes of bit $j$ are proportional to $(1,e^{-i\phi_j})$, with

$$
 \phi_j=\alpha\int_{I_j}\left(\sqrt{R+d_j}-\sqrt R\right)dx. \tag{1}
$$

Read the four-outcome effects $(I\pm X)/4,(I\pm Y)/4$ on each bit after the last window. These positive effects sum to the identity. They give probabilities $(1\pm\cos\phi_j)/4,(1\mp\sin\phi_j)/4$. The bit gaps then vanish, so the records no longer rotate relative to each other. The preparation, phase axes, readout and repeatable launches are supplied. The theorem uses **probability distributions**, not five outcomes from one realization.

**Stress check.** At a frozen normalized internal state write $m=r_0+r_1x+r_4x^4+\langle D\rangle$. The density is $`\rho_*m/x^4`$ and pressure is $`\rho_*(m-xm')/(3x^4)`$. As $|b_0'|\le4$, $|b_0''|\le24$ and $x/\ell_j\le2$ on a pulse, the numerator $4m-4xm'+x^2m''$ of the differential pressure response is at least $`4-128D_*>0`$. Its denominator $3(4m-xm')$ exceeds it by at least $`8-104D_*>0`$. The vacuum term cancels from both estimates and dust contributes nonnegatively. This checks the frozen response within the stated matter model.

**No phase ambiguity within range.** Write $`B_h=\int_0^1 b_0^h\,du=4^{3h}[(3h)!]^2/(6h+1)!`$, so $B_1=16/35$, $B_2=1024/3003$. Since $1\le\sqrt{R+d_j}\le7/6$, rationalizing (1) places the phase in a known interval of width at most

```math
 (33-32\cdot6/7)\,81D_* B_1/2<3<\pi.
```

The two quadratures thus identify the unwrapped phase even when it exceeds a full turn. Two candidate marginal distributions at total variation distance $\eta$ have $|\Delta\phi|\le2\pi\eta$, by bounding the sum of absolute sine and cosine differences below by the chord length and using $\sin u\ge2u/\pi$ on $[0,\pi/2]$.

## 4. The inverse theorem

**The five final marginal distributions uniquely determine $\alpha,r_0,r_1,r_2,r_4$ in the specified class.** There is no independent measurement of expansion speed in the proof.

Compare two candidates $(\alpha,R)$ and $(\alpha',S)$, relabelling if necessary to make $s=\alpha'/\alpha\le1$. Put $k=s^2$. In each window abbreviate $d=d_j$, and define

$$
 F_R=\sqrt{R+d}+\sqrt R,\qquad F_S=\sqrt{S+d}+\sqrt S,
$$
$$
 L_0=\sqrt S+s\sqrt R,\quad L_1=\sqrt{S+d}+s\sqrt{R+d},\quad
 W=\frac{d}{F_RF_S}\left(\frac1{L_0}+\frac1{L_1}\right),\quad
 \beta=\frac{L_0}{L_0+L_1}.
$$

The phase difference is exactly

```math
 \phi_j-\phi'_j
 =\alpha\int_{I_j} W\,[S-kR+(1-k)\beta d]\,dx . \tag{2}
```

Indeed the original integrand difference divided by $\alpha$ is $d(F_S-sF_R)/(F_RF_S)$. Rationalize the two terms in $F_S-sF_R$ separately. This retains a common positive weight for the whole unknown polynomial.

The bounds on the roots imply

$$
 \frac{6}{13}\le\beta\le\frac12,\qquad
 \frac{(6/7)^3}{2(1+s)}d\le W\le\frac{d}{2(1+s)} .
$$

Let $`v_j=\int W\beta d\,dx/\int W\,dx`$ on that interval. Then

$$
 \frac{6}{13}(6/7)^3\frac{B_2}{B_1}D_j\le v_j\le D_j/2.
$$

Thus the even windows have $`v_j>0.216D_*`$ and the odd windows $`v_j\le0.125D_*`$. This separation survives the unknown backgrounds and unknown gain.

If the probabilities agree, (2) and the weighted mean value theorem give an interior point $\xi_j$ of every interval with

$$
 kR(\xi_j)-S(\xi_j)=(1-k)v_j .
$$

For $k<1$ the polynomial $`(kR-S)/(1-k)-0.17D_*`$ alternates in sign at the five ordered points. It would have four distinct positive roots. A nonzero polynomial in $1,x,x^2,x^4$ cannot have four positive roots. In degree four their sum would have to vanish because the cubic coefficient is zero. The lower degrees cannot supply four roots either. The alternating signs exclude the zero polynomial. Hence $k=1$. Now $R-S$ vanishes in every window, proving equality of all coefficients.

**Why five?** In this class four disjoint positive gap windows cannot generally identify all the parameters. At an interior point the Jacobian of four phases with respect to the four coefficients has rows given by integrals of $(1,x,x^2,x^4)$ against weights strictly negative inside the windows. This follows from differentiating (1) in $R$. A vector in its kernel would give a polynomial with a positive root in each disjoint window. The same argument proves invertibility. The implicit function theorem permits a small change in gain to be cancelled by changes in the four coefficients. This establishes minimality for these scalar phase readings at an interior point. A different control or additional observable could change the count.

## 5. Stability and a numerical contrast

Let $\eta$ bound the total variation distance in **each** of the five marginals between two candidates. Equation (2) still supplies interior points satisfying

$$
 |kR(\xi_j)-S(\xi_j)-(1-k)v_j|\le146\eta .
$$

In fact $`\alpha\int W\,dx`$ is at least $`32(6/7)^3(3/4)D_* B_1/4`$, since $`\ell_jD_j\ge3D_*/4`$. Divide the phase error by this bound. If $`(1-k)(0.216-0.125)D_*>292\eta`$, the same alternating-sign argument applies with a threshold midway between the two limits. Therefore

$$
 1-k\le129000\eta .
$$

For any polynomial $P$ in the stated four-dimensional space, its constant term can be recovered from the first four interior points by

```math
 P(0)=\sum_{j=0}^3 w_jP(\xi_j),\qquad
 w_j=\left(1-\frac{\xi_j}{\sum_{i=0}^3\xi_i}\right)
 \prod_{\substack{0\le i\le3\\ i\ne j}}
 \frac{-\xi_i}{\xi_j-\xi_i}.
```

Interpolate the four values by a cubic and add a multiple of $\prod_i(x-\xi_i)$ to cancel its cubic coefficient. Evaluating at zero gives the formula. For $`i<j`$ each absolute product factor is bounded by $2/(3^{j-i}-2)$, and for $i>j$ by $3^{i-j}/(3^{i-j}-2)$. Summing these product bounds gives $13.64<14$. Apply the formula to $P=kR-S$ and use $r_0\le5/4$ to obtain

```math
 |r_0-r'_0|\le14(146\eta+(1-k)D_*/2)+(1-k)5/4
 \le186000\eta .
```

This conservative inverse bound is weak. Uniqueness of perfect data does not imply useful precision with modest counts. The points $\xi_j$ serve in the proof only. To estimate parameters one fits the five known integrals directly or retains the full parameter region consistent with the observed error intervals.

A fixed comparison is easier. Take $\alpha=32$, $R=1$ and $S=(33/32)^2$, keeping all other coefficients zero. This adds $65/1024$ in radiation units. The last window gives a phase difference between 0.44284 and 0.44285 radians, hence a marginal total variation distance above 0.07. [The calculation](source.py) brackets both phases with degree six and seven partial sums of the alternating binomial series for the square root, integrating powers of $b_0$ exactly. The expansion variable lies in $[0,1/40]$ and the term magnitudes decrease. These are predicted model distributions.

## 6. What can actually be calibrated?

Consider a matched family with a known carrier fraction $f$, a common radiation background $r_{\rm bg}$ and an additional proper energy $`V_*\rho_* f b/x`$. The source law must hold while the fraction changes and all relevant settings stay in range. The inverse theorem measures $r_0(f)=r_{\rm bg}+fb$ in units of the specified gap scale. Two different fractions recover

$$
 b=\frac{r_0(f_2)-r_0(f_1)}{f_2-f_1}.
$$

Unknown dust, curvature, vacuum and common gain may each vary between these runs within the bounds. The two radiation backgrounds **must** be matched. If both radiation coefficients have error at most $\delta$, the inferred $b$ has error at most $2\delta/|f_2-f_1|$. A common change of units in $`\rho_*`$ and the reference gap cannot be disentangled without independent metrology.

Conversely a hidden change $r_{\rm bg}(f)\mapsto r_{\rm bg}(f)-f\zeta$ combined with $b\mapsto b+\zeta$ leaves every total source identical. Small $\zeta$ can preserve positivity of both components. This degeneracy persists for arbitrary pulses in this family. A paired clock and shell shift from section 1 needs no hidden radiation at all.

The result addresses a specific ambiguity in the R189 budget test. A *material* mechanism for an extra allowance can be constrained if its stress and the reference preparation are independently fixed. A postulated spectral floor, or a change of how the same total energy is divided between clock and reference, cannot be established this way. The pulse schedule here uses its own gain range and its own homogeneous first-order dynamics. It has not been composed with the second-order density detector, and it does not certify that detector's incident energy window. What is identified is a total source under explicit assumptions.
