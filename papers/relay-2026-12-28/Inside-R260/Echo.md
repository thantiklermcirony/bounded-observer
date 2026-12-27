# Four stations can reject a purely radial support

**R260 · An operational test for transverse pressure**

[Guide](README.md) · [Support equations](Support.md) · [Run the calculation](echo.py) · [Results](echo.txt)

Four stationary observers along a radius can test a gravitational model without reconstructing the density profile. The comparison uses three echo delays, four clock rates and four sphere circumferences. The test has a direction. It can certify that positive transverse pressure is needed somewhere under the specified field equations. A negative reading is inconclusive.

## 1 · What each station measures

Assume a static spherically symmetric geometry, the usual metric propagation of light and the Einstein equations with $G=c=1$ and zero cosmological constant. All clocks use the same local standards. The probes have negligible effect or their effects are included in the source. Use the clock at the outer station to set the unit of Killing time. Write $\chi_i$ for the proper rate of clock $i$ relative to that unit. Read it by frequency transfer. Define $r_i$ by the great-circle circumference of the corresponding sphere divided by $2\pi$. Circumference calibration is an additional input.

For $i=0,1,2$, one half of the round-trip time from $i$ to $i+1$ after correcting for relay delay, divided by $\chi_i$, gives

$$
D_i=z_{i+1}-z_i,\qquad dz=ds/\chi .
$$

No remote synchronization is required in this static setting. An equivalent measurement differences the outer station's echo times to two reflectors. Use arbitrary common positive normalization constants in the logarithms

```math
A_i=\log(r_i/r_*),\qquad U_i=\log(r_i\chi_i/(r_*\chi_*)).
```

Compute one number

$$
\mathcal B =
\frac{U_3-U_2}{D_2}-\frac{U_1-U_0}{D_0}
 +\frac{(A_2-A_1)^2}{D_1}.
$$

It has units of inverse time. Changing the common clock unit rescales its magnitude by a positive factor. Changing the log origins cancels. The sign does not require any external energy calibration.

**Result.** If transverse pressure is nonpositive throughout the measured region, $\mathcal B\le0$. In particular, radial strings and pressureless loads have this property. The four stations must stay within that region. Crossing a hoop with its own transverse pressure changes the hypothesis.

## 2 · Derivation

Use $a=dr/ds$, $`P=r\,d\log\chi/ds`$, $v=a+P$ and $S=4\pi r^2 p_\perp$ from [Support](Support.md). The full [equilibrium equation including transverse stress](https://arxiv.org/pdf/1207.3342#page=3) is $`r\,dT/ds=(\mu-T)P-2aS`$. Differentiating as in that paper's conventions gives $`r\,dv/ds=2S-P^2`$. Hence the two functions of measured light time satisfy

$$
\frac{dA}{dz}=\frac{\chi a}{r},\qquad
\frac{dU}{dz}=\frac{\chi v}{r},\qquad
\boxed{\quad U''(z)+(A'(z))^2=8\pi\chi^2 p_\perp .\quad}
$$

The second derivative uses $(P-a)(P+a)-P^2=-a^2$. Here and below primes mean derivatives in $z$. A radial deadweight sheet can jump $a$ but leaves $v,r,\chi$ continuous. There is no impulse in $U'$ at such a junction.

For a smooth interval with nonpositive right-hand side, $U'$ is nonincreasing. For any constant $k$ the derivative of $U'+2kA-k^2 z$ is at most $-(A'-k)^2$. Compare its endpoints on the middle interval and choose $k=(A_2-A_1)/D_1$. The two outer secants bound the two middle endpoint derivatives. This proves the four-station claim. The [Lean theorem four_stations](Record.lean) formalizes this step from the differential inequality. Adding the smooth-interval inequalities extends it through finitely many radial sheets by continuity of $U'$ and $A$.

For a more quantitative statement take a weight $W$ rising linearly from zero to one on the first interval, one across the middle and falling linearly to zero on the last. Integration by parts gives

```math
\int W\,8\pi\chi^2p_\perp\,dz =
\frac{U_3-U_2}{D_2}-\frac{U_1-U_0}{D_0}
+\int W(A')^2 dz\ \ge\ \mathcal B .
```

The last inequality uses Cauchy–Schwarz on the middle interval. Thus a positive value bounds a weighted stress integral from below. The result applies to total stress in the assumed equations. It does not identify its microscopic source. A different propagation law, a moving station, nonstatic geometry or an omitted contribution to stress could invalidate the interpretation.

## 3 · A check with finite errors

Let all log-radius and log-rate readings have absolute errors at most $\epsilon$, and each delay error at most $\eta<\min_i D_i$ with $D_i$ now the recorded delays. To get a lower bound, subtract $4\epsilon$ from the last log-product difference and choose the smaller quotient at $D_2\pm\eta$. Add $4\epsilon$ to the first difference and subtract its larger quotient at $D_0\pm\eta$. Replace the last term by

$$
\frac{\max(0,|A_2-A_1|-2\epsilon)^2}{D_1+\eta}.
$$

This conservative calculation allows the same readings to appear multiple times. Use radii $(1.15,1.30,1.50,1.80)$ in a common length unit. The [replay](echo.txt) gives

| Background | Nominal bound | Lower bound with both errors 0.001 | Direct stress integral |
|---|---|---|---|
| Schwarzschild, mass 0.5 | −0.047038 | −0.065760 | 0 |
| Same interior plus a supported dust sheet | −0.042622 | −0.059864 | 0 |
| Extreme Reissner–Nordström, mass 1 | 0.229176 | 0.221545 | 0.251274 |

The supported sheet sits at 1.4 with proper mass 0.09, with pure radial strings above it. Each side has $a^2=w-C/r$ and $\chi=h a$ with constants chosen for continuity of the lapse and $v$. Echo delays follow by integrating $dz=dr/(h a^2)$ separately on each segment.

The charged comparison uses $\chi=a=1-1/r$ before outer normalization, $S=1/(2r^2)$ and $z=r+2\log(r-1)-1/(r-1)$ up to a constant. See [the extreme charged geometry and radial wave coordinate](https://arxiv.org/pdf/gr-qc/9603021#page=3). Here $U''=(2-r)(r-1)^2/r^5$ before normalization. Its positive sign within $`1<r<2`$ already contradicts concavity. This is a positive control on known equations. All three datasets are generated, with no astronomical measurements.
