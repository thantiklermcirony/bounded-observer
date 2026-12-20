# What wave amplitudes add to an expansion history

[Pause theorem](SkyPause.md) · [One merger](SirenData.md) · [Exact pair](SkyWaves.py) · [Output](SkyWaves.txt) · [Rolle step](SkyRecord.lean) · [Crossing tides](TideHistory.md)

In metric $f(R)$ gravity a few calibrated wave amplitudes can supply what the expansion misses. We take a continuous expansion history and a constant spatial curvature parameter as inputs. A finite list of redshifts alone cannot replace them.

## 1. Two laws with identical geometry and different dust densities

**[F] Perfect geometric observations always determine the normalized dust content.** In a flat example choose time units so that $a=t^2$ on $1/2\le t\le1$. Thus $H=2/t$ and $R=36/t^2$. For dust take

```math
 \rho=24d\,t^{-6},\qquad F=f_R=Ct^4+B/t-d/t^4,\qquad B=1-C+d.
```

The homogeneous part of the second equation of [SkyPause](SkyPause.md) maps $t^m$ to $(m-4)(m+1)t^{m-2}$. With $t=6/\sqrt R$ the first equation fixes

$$
 f(R)=-36Ct^2+24Bt^{-3}-12dt^{-6}.
$$

Differentiation gives $F$, and $F(1)=1$ in the time parametrization.

| Model | $d$ | $C$ | $\rho(1)$ | $F(1/2)$ |
|---|---:|---:|---:|---:|
| A | $1/100$ | 0 | $6/25$ | $93/50$ |
| B | $1/200$ | $28/775$ | $3/25$ | $93/50$ |

For both choices $`4C+32d<B`$, so $t^2\dot F<0$ throughout. Hence $F>0$, $f_{RR}>0$ and $F-R f_{RR}=3Ct^4+B/(2t)+d/t^4>0$. These signs do not establish astrophysical viability. The example specifies the laws only on this interval. The expansion history, redshift drift and geometric luminosity distances agree identically, along with one relative response comparing the endpoints. The present dust density differs by a factor of two in the common normalization. The two responses differ at every intermediate epoch as the next result implies.

## 2. A finite number of response values

Assume the load in (1) of [SkyPause](SkyPause.md) is a combination of $m$ known shapes $s_i=a^{-n_i}$ with distinct real $n_i>0$ and unknown constant coefficients. Separately conserved fluids with constant equation of state above minus one have this form. Vacuum energy is fixed by convention. There is at least one solution with $F>0$ and total $S\ge0$ on the compact expanding interval. All candidates have the same clock calibration, scale factor and spatial curvature.

**[P] Any $m+2$ distinct values of $F$ fix the response and all $m$ coefficients on this history.** Values known up to one shared multiplier determine the result up to that multiplier. This theorem needs neither monotone $R$ nor a sign for $\dot H$. It asserts uniqueness conditional on existence. A reconstructed response must still be a single-valued smooth function of $R$ with consistent $f$.

**Proof.** Put $p=1/a$ and $L(Y)=(p\dot Y)^{\cdot}+2pDY$, with $D=\dot H-K/a^2$. We have $L(F)=-pS$. A positive solution $h$ of $L(h)=0$ exists throughout the interval. Set $h=Fv$ and solve

$$
 (pF^2\dot v)^{\cdot}=pSFv
$$

with $v=1$ and $\dot v=0$ at the left endpoint. Until a first zero the flux on the left is nondecreasing, so $v$ cannot drop below one. Linear ODE existence on the compact interval completes this step.

Let $Y$ be the difference of two candidate responses after removing a common calibration. Then

$$
 [p h^2 (Y/h)^{\cdot}]^{\cdot}=-p h\sum_{i=1}^m \delta_i a^{-n_i}. \tag{1}
$$

If $Y$ vanishes at the sampled points, Rolle's theorem twice gives at least $m$ distinct zeros of the right side. A nonzero sum of $m$ distinct powers of $a$ has at most $m-1$ distinct zeros. Divide by one power, differentiate with respect to $\log a$ and apply Rolle inductively to the remaining terms. Thus every $\delta_i$ vanishes. Now the flux is constant and two zeros of $Y/h$ force it and $Y$ to vanish. The first field equation fixes $f$ as before. [SkyRecord.lean](SkyRecord.lean) checks the two Rolle steps for one shape. The remaining argument is on paper.

For one unknown load amplitude, two matching samples are insufficient by section 1, and any third suffices. If one of the three is a local normalization, **two additional ratios** suffice. When the observed ratios include an unknown constant instrument gain, three nonlocal samples determine the response shape by proportionality. An arbitrary gain function destroys this inference.

## 3. How large is the price of finite precision?

For one positive shape $s$, transform time to $x$ by $\dot x=1/(ph^2)>0$. Put $y=Y/h$. Equation (1) becomes $y_{xx}=-\delta W$ with $W=p^2 h^3 s>0$. At $`x_1<x_2<x_3`$ set $l=x_2-x_1$ and $r=x_3-x_2$. Then

```math
 y_2-\frac{r y_1+l y_3}{l+r}=\delta \int_{x_1}^{x_3} G(x)W(x)\,dx,
```

where $G=r(x-x_1)/(l+r)$ on the left of $x_2$ and $G=l(x_3-x)/(l+r)$ on the right. Integrating twice proves the identity. The triangle has area $lr/2$. If $|y_i|\le\epsilon$ at all three points, then

```math
 |\delta|\le\frac{4\epsilon}{lr\,\min W}.
```

Alternating errors attain the estimate for constant $W$. The bound deteriorates as the time intervals shrink. The error here bounds the **difference** of two candidate responses divided by $h$ with a common exact background. Two independent error budgets may have to be added. One can construct $h$ directly by solving the homogeneous equation and checking positivity. Variations in the recovered expansion history change the kernel and need separate bounds.

[SkyWaves.py](SkyWaves.py) computes the exact worst-case propagation from three sample errors to the present density on the history in section 1. In those units the inverse uses a three-row matrix on $t^4,t^{-1},-t^{-4}$. Once the endpoints are fixed we can choose an intermediate epoch to minimize the worst amplification on a specified grid.

## 4. What can supply such a reading?

For high-frequency tensor waves with a calibrated source and detector, no relevant extra polarization or conversion, and unscreened endpoints tracking the cosmological $F$, [geometric optics](https://arxiv.org/abs/1912.06117) gives

$$
 \left(\frac{d_L^{\rm EM}}{d_L^{\rm GW}}\right)^2=\frac{F(z)}{F(0)} .
$$

The [measurement check](SirenData.md) uses GW170817 and its host as a sensitivity benchmark for the earlier pair of skies. [Endpoint screening](https://arxiv.org/abs/1906.12333) can erase the entire signal. The theorem requires the actual response ratio, wherever it comes from. Different absolute luminosities or source waveforms can prevent its extraction.

**[H] Consistency test.** With an independently constrained expansion, spatial curvature and calibrated dust-only load shape, use the local normalization and two unscreened response ratios to solve the linear system. Predict another ratio before inspecting it. Failure outside the propagated intervals for geometry, sources, calibration and measurement rejects the joint assumptions. Agreement does not eliminate terms invisible in this geometry. [A crossing of waves](TideHistory.md) illustrates that limitation.
