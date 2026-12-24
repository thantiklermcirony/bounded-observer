[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R105/Source/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Keep the count before dividing

[R105](../README.md) · [Calculation](../../../../papers/observation-2026-12-24/Inside-R105/Source/check.py) · [Numerical results](../../../../papers/observation-2026-12-24/Inside-R105/Source/results.txt)

Dividing optical cycles by rest cycles discards the duration of the measurement. **Keep the number of rest cycles between scalar marks.** This separates the two histories below without an upper bound on the gravitating apparatus energy or a known time of minimum volume. If only ratios survive and their log calibration has unknown slope, even an entire smooth ratio history on a finite interval can be copied by an expanding Einstein model with a positive, stable, subluminal extra source.

## 1. The same two standards

Use a flat homogeneous cell. The separately conserved scalar clock has $D=P^2/2>0$, density $D/V^2$ and dimensionless mark $x$ satisfying $\dot x=2\sqrt{\gamma D}/V$. Dots use the proper time of the candidate metric. The two positive conserved actions $N,J$ contribute energy $mN+kJV^{-1/3}$. The corresponding phases advance at $m$ and $kV^{-1/3}$. Thus

$$
F(V)=1+aV+dV^{2/3},\quad a=mN/D,\quad d=kJ/D,\qquad
\rho_{\rm base}=DF(V)/V^2.
$$

Over a scalar window $I$, the ratio of phase increments is

```math
r_I=\frac{k}{m}\frac{\int_I V^{2/3}\,dx}{\int_I V\,dx}.
```

Allow the reported ratio to be multiplied by $\exp(A+\lambda x_I)$ at its centre. This represents uncertainty in the output calibration. Actual drift of a Hamiltonian frequency would also change the energy model.

**E** is flat Einstein evolution with total density $\rho_{\rm base}+\rho_s$, where any additional density $\rho_s$ is nonnegative and does not alter the clock and phase equations. **B** is the prescribed zero-tail homogeneous turning law of R104 with the base sources alone. Assume a smooth join without waiting at $V_b$ with $\rho_{\rm base}(V_b)=\rho_c$. Write $\ell=\log V$ in fixed units and use primes for $x$ derivatives. Then

$$
\ell_E'^2=F+V^2\rho_s/D,\qquad
\ell_B'^2=F(1-y),\quad y=DF/(V^2\rho_c).
$$

B is a rival instrument and expansion law. R104's failure of a particular local gravity extension remains. A passive change of variables acting on all instruments gives identical records.

## 2. A test with no load bound

Use the **same three windows as R104 Volume**, each of scalar width $w$ with starts separated by $h$. Save the unwrapped rest cycle counts before forming the ratios

```math
n_i=\frac{m}{4\pi\sqrt{\gamma D}}\int_{x_i}^{x_i+w} V\,dx.
```

An unknown common positive conversion cancels. In E, $\ell'$ has fixed sign and magnitude at least one. Compare the integrands point by point after translation by $h$. Every adjacent pair must satisfy

$$
\log(n_{i+1}/n_i)\ge h\quad\text{throughout expansion},\qquad
\log(n_{i+1}/n_i)\le-h\quad\text{throughout contraction}.
$$

This uses positivity alone. No equation of state or small-window expansion enters. Optical cycles alone have the same bounds with $2h/3$. For adjoining intervals of unequal lengths $h_i$, compare $n_i/h_i$ at equal fractional positions within each interval and replace $h$ by $\min(h_i,h_{i+1})$.

In B, $V$ is even about the turn and strictly increasing with distance from it, by integrating the same autonomous equation on each side. Integrating over a window of fixed width gives a value increasing with distance of the midpoint from the turn. Its derivative is the difference of endpoint values. If the turn is anywhere within $h/2$ of the middle window centre, then $n_1\le n_0$ and $n_1\le n_2$. This rules out either E orientation. Scan a longer record for the two failed inequalities. The nearest sampled centre must have a neighbour on each side. The window width can be much smaller than the spacing. Choosing $w=h$ counts every cycle between successive scalar marks and improves resolution. Without coverage of that region a null result can be inconclusive. For an asymmetric contraction and expansion, two full intervals on each side suffice by monotonicity alone.

With absolute log error at most $\epsilon$ on each count, reject expanding E when any observed adjacent log change is below $h-2\epsilon$. Reject contracting E when any is above $-h+2\epsilon$. Both rejections are guaranteed for the B triple if $`4\epsilon<h`$. The test needs a reliable cycle register. An unknown affine drift applied to the **counts themselves** can tilt the slopes. With its absolute slope bounded by $b$, replace the guaranteed margin $h$ by $(1-2b)h$ when allowing drift in either hypothesis.

### If only ratios survive but drift is bounded

For $`w<h`$ the integrated ratio is a positive weighted average of $(k/m)V^{-1/3}$. In expanding E the true adjacent log ratio change is therefore at most $-(h-w)/3$, by comparing nearest endpoints. In contracting E it is at least $(h-w)/3$.

If $\ell_E''\ge0$ these bounds improve to $\mp h/3$ even for adjoining windows. This extra condition follows from separate energy conservation and total pressure no greater than total density, by differentiating $\ell_E'^2=V^2\rho/D$. In expansion put $U(x)=V(x+h)/V(x)$. It is nondecreasing and at least $e^h$. With brackets denoting averages on the earlier window weighted by the subscript,

$$
\frac{r_{i+1}}{r_i}=\frac{\langle U^{2/3}\rangle_{V^{2/3}}}{\langle U\rangle_V}
\le e^{-h/3}\frac{\langle U\rangle_{V^{2/3}}}{\langle U\rangle_V}
\le e^{-h/3}.
$$

The final inequality uses nonnegative covariance of $U$ and $V^{1/3}$ under the first weighting. Reflect time for contraction.

In B the equal-width ratio is largest at the window nearest the turn. To see this, slide a window to the right of the turn, allowing its left edge to overlap the other side. Its endpoint volumes satisfy $V_+>V_-$ and $V_+$ is maximal. The numerator and denominator integrals have derivative ratio $`(V_+^{2/3}-V_-^{2/3})/(V_+-V_-)<V_+^{-1/3}`$, below their current ratio. Hence their quotient decreases. Reflection gives the other side.

Writing $g$ for the E lower bound on magnitude, either $(h-w)/3$ or $h/3$, the two hypotheses are separated whenever $`4\epsilon+2|\lambda|_{\max}h<g`$ for a triple covering the turn as above. Here $\epsilon$ bounds the error of each log ratio and $`|\lambda|_{\max}`$ bounds the calibration slope in either model.

### A limit on resolution

Take an interior window flanked by two others at spacing $h$. In B put $s=\log(V/V_b)\ge0$. Since $F(V)/F(V_b)\le e^s$, we have $y\le e^{-s}$ and

$$
s'^2\ge aV_b(e^s-1).
$$

From each interior point there is at least $h$ of scalar time available in the outward direction. Separating variables gives

$$
h\le\int_s^\infty\frac{du}{\sqrt{aV_b(e^u-1)}}
=\frac{2\arcsin(e^{-s/2})}{\sqrt{aV_b}}
\le\frac{\pi}{\sqrt{aV}} .
$$

The last inequality uses $\arcsin t\le\pi t/2$ on $[0,1]$. Consequently

```math
\boxed{n_{\rm interior}\le\frac{\pi\sqrt D\,w}{4 N\sqrt\gamma\,h^2}.}
```

Raising the rest frequency also gravitates and shortens the available scalar record. For absolute cycle error at most $q$, the uniform log-error guarantee above requires counts exceeding $q/(1-e^{-h/4})$. If this exceeds the ceiling, that particular guarantee is unavailable. Direct interval tests may still succeed. No lower limit on $N$ or quantum resolution law has been assumed.

## 3. Why three ratios can fail when calibration drifts

Suppose the raw counts are discarded. Even **without** an extra source, E with the two standards can fit any three positive readings at equally spaced marks with $r_-r_+/r_0^2<1$, allowing an unknown affine log gain. Use equal finite window widths smaller than the spacing.

The expanding solution has finite future scalar endpoint $`x_*`$ because $\int^\infty d\ell/\sqrt F$ converges. Slide the triple from the remote past toward this endpoint. Early on $V$ is asymptotically exponential in $x$, so the ratio statistic tends to one. As the last window approaches $`x_*`$, $`V\sim4/[a(x_*-x)^2]`$ and its integrated ratio tends to zero. The other two stay positive and finite. Continuity supplies the desired statistic before the endpoint. The remaining three log differences are affine, so the gain fits them exactly. All sampled densities are finite. A bound on gain slope or source energy can exclude this construction.

## 4. A causal source can also copy the shape between marks

Take any smooth target $s(x)=\log V_B$ with $s''>0$ on a compact interval. This includes the stated B model because

$$
s''=aV_B/2+dV_B^{2/3}/3+y(1+dV_B^{2/3}/3)>0.
$$

Choose $L=s+C+Kx$ for the expanding E log volume, with $K$ large and $C=-K(1+\max x)$ so $V=e^L$ is uniformly small. Instantaneous optical ratios agree everywhere after gain $\exp[(C+Kx)/3]$. The same positive $a,d$ are retained. Define

$$
U=L',\quad H=U^2-F(V),\quad Z=L''-aV/2-dV^{2/3}/3,\qquad
\rho_s=\frac{D}{V^2}H,\quad p_s=\frac{D}{V^2}(H-2Z).
$$

The E constraint holds by construction and $\rho_s'=-U(\rho_s+p_s)$. Since $H/K^2\to1$, $Z\to s''$ and $Z'$ stays bounded uniformly, for sufficiently large finite $K$ we get $`0<p_s<\rho_s`$, strictly decreasing density and

$$
0<1-\frac{dp_s}{d\rho_s}
=\frac{2UZ-Z'}{U(H-Z)}<1.
$$

Since $V$ is strictly increasing, both density and pressure are functions of $V$ alone. This defines one barotropic source on the sampled interval. For an explicit matter interpretation take a conserved positive number density $\nu\propto1/V$ and set $e(\nu)=\rho_s$. Then $p_s=\nu e_\nu-e$, $e_\nu>0$ and $\nu e_{\nu\nu}/e_\nu=dp_s/d\rho_s\in(0,1)$. The shift scalar with Lagrangian $\nu u-e(\nu)$, eliminating $\nu$ by $u=e_\nu$ at timelike $`u=\sqrt{-\partial_\mu\chi\,\partial^\mu\chi}`$, has positive kinetic and gradient coefficients $1/e_{\nu\nu}$ and $\nu/u$. Its sound speed squared equals the derivative above in light-speed units. This proves local stability of the principal terms along the sampled trajectory. No global solution or stability under every perturbation is claimed.

**Finite windows.** Fix any finite separated set of centres and then take sufficiently narrow windows. At centre $i$ the residual log ratio after gain tends to zero with width. Add three times that residual to $L$ on that window, smoothly tapering to zero before any other window. Its ratio changes by exactly the required factor. With fixed disjoint taper supports, the changes and their first three derivatives tend uniformly to zero. The strict source inequalities therefore survive when the source is reconstructed from the adjusted $L$. One function suffices for the complete chosen record. This construction does not match the retained cycle counts.

## 5. Numerical replay

Run **python check.py** with NumPy. The [results](../../../../papers/observation-2026-12-24/Inside-R105/Source/results.txt) use $V_b=\gamma=N=1$, $D=10^6$, $a=d=1/2$, $m=k$, five marks from $-0.78$ to $0.82$ at spacing 0.4 and ratio half-width 0.002. The turn at zero lies inside an interval. The calibrated three-ratio fit uses just the two standards. The five-ratio fit adds the source with $K=4,C=-5$. The added source density reaches about $8.94\times10^7 D$ in the chosen volume units. Its sampled squared sound speed runs from 0.462 to 0.924.

At the five narrow windows the B instrument accumulates less than 0.3 cycles apiece. Counting continuously between adjacent marks instead, the four B interval counts are **20.87, 16.51, 16.72, 21.64** cycles. Even an absolute error of one cycle per interval satisfies the uniform guarantee. A second true count fitting the same reading could be two cycles below the B count. Using the smallest B count minus two gives a conservative log allowance below 0.072 for either history, within the 0.1 threshold. See the [finite counter](../Counter/README.md) for a way to retain the two middle counts. These are synthetic phase integrals. The ratio fits assume ideal precision, including where a narrow window covers much less than one cycle. The calculation does not supply a counter, a storage mechanism or an implementation of those tiny readings.
