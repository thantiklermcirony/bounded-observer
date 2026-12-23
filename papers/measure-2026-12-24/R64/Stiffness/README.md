# A return that survives longitudinal compression

**R64 · A material test for [the three-path design](../Return.md)**  
[Interval calculation](check.py) · [Transcript](results.txt)

The large drive in the main example has negative longitudinal stiffness near the end. Simply turning it down cures that failure on the designed curve but leaves an instability under arbitrarily small bias. Giving the return profile two more powers of the remaining volume gap repairs both tests. The price is a larger volume for the same quantum phase.

Use the notation of [Return §§2–5](../Return.md). Write $\delta=2-V$, $s=V-1$ and replace the profile and its weight everywhere by

```math
 H_s=s^4\delta^q,\qquad z=H_s(s-c_*).
```

Recompute the bias center, the positive adjustment $t$ and the phase calibration $\gamma$ with this weight. Rebuild the potential $C_j$ including its Hessian. The inverse-design argument only needs the endpoint zeros through third order, the symmetry and the integral conditions. Both profiles below meet these conditions. These are alternatives to the original calibration.

| Profile | Amplitude $a$ | $1/\gamma$ approximately | Result |
|---|---|---:|---|
| $q=4$ | $1/32$ | $`15\,955\,893`$ | Fails even on the reference |
| $q=4$ | $1/4096$ | $`2\,042\,364\,870`$ | Passes on the reference, fails for some biased histories |
| $q=6$ | $1/4096$ | $`13\,294\,651\,581`$ | Passes throughout a tube containing all the specified classical histories |

## 1. What is tested

Assume a first-gradient elastic interpretation of the diagonal material energy per initial volume
$$
 E=M+L\delta^3(1+3|x|^2/2)+C_j(V,x)/V+
       \tfrac32\beta\epsilon^4\delta^3s^2 x_1.
$$
Treat the winding fields separately. Test one principal log stretch $\ell_i$ at fixed other stretches and memory level. Set $T_i=e_i-\mathbf1/3$ in the trace-free plane, with $e_i$ the standard coordinate vector. Then
$$
 D_i=\partial_{\ell_i}=V\partial_V+T_i\cdot\nabla_x,\qquad
 \rho=E/V,\quad p_i=-D_iE/V,\quad
 c_i^2=\frac{D_i p_i}{D_i\rho}
      =\frac{N_i}{E-D_iE},\qquad N_i=(D_i^2-D_i)E .
$$
For a decoupled longitudinal displacement $\xi$ along that direction, the principal part of momentum conservation is $(\rho+p_i)\xi_{tt}+(D_i p_i)\xi_{ii}=0$ in the local rest frame. This gives the stated squared speed. With polarization mixing it is only a directional test of stiffness against inertia. Negative stiffness obstructs a positive elastic quadratic form. Passing does not test the other polarizations, oblique directions, nonlinear well-posedness or any microscopic implementation.

For **both** smaller drives the bounds are
$$
 E>0.937,\quad E-D_i E>0.937,\quad
 N_i\ge 0.49\delta,\qquad 0.41\delta\le c_i^2<0.47
$$
for $1\le V\le2$, $0\le\epsilon\le1/8$, $|\beta|\le1$, all three levels and directions. For $q=4$ these bounds are at $`x=x_*=n_j z`$, evaluating even the bias term there. For $q=6$ they hold whenever $`\max_i|x_i-x_{*,i}|\le10^{-4}`$. The squared speed reaches zero at doubling. This is no claim of strict hyperbolicity there.

## 2. Why the first two designs fail

For $q=4$ put $`A=1-c_*`$ and $R_e=R_\epsilon(2)$. In this section the star denotes the flat unbiased path. In the region where the radial cutoff is one,
$$
 z=A\delta^4+O(\delta^5),\quad C_j^0=O(\delta^6),\quad
 C_j^1=-12 A R_e^2 n_j\delta^2+O(\delta^3),\quad C_j^2=O(\delta^4).
$$
These follow by inserting $d/d\tau_\epsilon=R_\epsilon\partial_V$ in the inverse design. Take volume derivatives at **fixed shape**, then substitute $`x_*`$. In $N_i=V^2 E_{VV}+2V E_{VT_i}+E_{T_iT_i}-E_{T_i}$ the dominant correction comes from the mixed derivative. Thus

```math
 N_i(V,x_*)=[24L+48 A R_e^2 n_{ji}]\delta+O(\delta^2).
```

At $\epsilon=0$, $R_e^2=22.5$. The component $n_{ji}=-1/32$ gives coefficient below $-16$ at every level. For a displaced shape, **exactly at doubling**,
$$
 N_i(2,x)=-48 A R_e^2 n_j\cdot x .
$$
This last identity still holds in the presence of the bias. Consequently no open tube around the smaller fourth-order path can pass the test everywhere.

In fact a permitted bias can drive a classical history into the bad region. Fix $K=0$ and a nonzero $\beta$. Vary the parameter $\beta\epsilon^4$ about zero and take the limiting variational equation at $\epsilon=0$. Put $e=n_j/|n_j|$. In the longitudinal shear transformation of Return §5, the additional force on the normalized momentum is $`-b_0 b\, e\cdot T_1`$ per unit parameter, since the potential perturbation in reference time is $`b\,x_1`$, $b=\tfrac32 V\delta^3s^2$. Here $b_0$ is the positive dilation of §5. The scalar mode decouples at zero strength. Smooth dependence and identity of the transformation at the ends give

```math
 n_j\cdot x(2)=-\beta\epsilon^4 l_j
 \int_0^{T} k(T,\tau)b_0 b\,d\tau +o(\epsilon^4),
```

where $k$ is the unit-velocity kernel of $\ddot Y+3V L\delta^3Y=0$ at zero strength. It is positive for every positive lag up to $T<0.35$. While positive it is concave and at most the lag, so its derivative is at least $1-(3/16)T^2/2>0$. Choose $\beta l_j<0$. Then $N_i(2,x(2))<0$ for sufficiently small positive $\epsilon$, also on a preceding interval by continuity. The vanishing stiffness margin makes an appeal to continuity alone on the original path insufficient.

For $q=6$, $C_j^1=O(\delta^4)$ and $C_j^2=O(\delta^6)$. Thus $N_i(2,x)=0$ throughout the inner region. The finite interval certificate below checks the entire approach to this endpoint.

## 3. The sixth-order tube contains the actual classical centers

Here is a quantitative check for $K=-1,0,1$ and the whole bias range. Use a radial cutoff equal to one for $`|x-x_*|\le0.0002`$ and zero at and beyond $0.0004$. Write $\mathcal D=\tfrac12(|p|^2+P^2)+U$ for the actual radicand including all potentials. Compare to the flat unbiased solution at the **same** $V$. Put

```math
 Z=|x-x_*|+|p-p_*|,\qquad
 d\lambda=\frac{dV}{V\sqrt{3(0.937)V}},\qquad
 \alpha=\sqrt{0.937 V/\mathcal D}.
```

The duration in $\lambda$ is below $0.35$. Until a first exit at $Z=10^{-4}$, $|P|=1.1\epsilon$ or $|\sigma|=0.4\epsilon$, both clock ratios $`\alpha,\alpha_*`$ are at most one by the energy bound and nonnegative winding energy. In this time the velocities are $\alpha(p,P)$ and the forces $-\alpha(U_x,U_\sigma)$. Take $\epsilon>0$ since zero is exact.

The script bounds $`|x_*|<0.000002`$, $`|p_*|<0.005`$, $`|\nabla_x U_{\rm flat}(V,x_*)|=|\dot p_*|<0.009`$ and $`\|C_j^2\|<0.1`$. Here flat means unbiased too. Throughout the tube $V^{4/3}e^{-2x_i}<2.53$. For $|\sigma|\le0.05$, $|f_K f_K'|\le1.01|\sigma|$ and $|f_K^2-1|\le1.01\sigma^2$ by the elementary trigonometric and hyperbolic series. Hence $|U_\sigma|<1.05\epsilon^3$, $|P-\epsilon|<0.37\epsilon^3$ and $|\sigma|\le0.385\epsilon$. The flat shape Hessian norm is at most $3/16+2(2.53)/64+0.1<0.4$. The extra shape gradient from curvature costs at most $2.53(1.01)(0.4)^2\epsilon^4$ and from bias at most $3\max_s s^2(1-s)^3\epsilon^4$. Together they cost below $0.53\epsilon^4$.

Consequently

```math
 |\mathcal D-D_\epsilon|\le0.02 Z+0.61\epsilon^4,\qquad
 |\alpha-\alpha_*|\le0.011 Z+0.33\epsilon^4 .
```

The scalar kinetic difference costs at most $1.05(0.37)\epsilon^4$, the winding correction at most $2.53(1.01)(0.4)^2\epsilon^4/2$ and the bias at most $0.104|x_1|\epsilon^4$. The remaining shape and momentum gradients are each below $0.01$. For the second inequality use the derivative bound $1/(2\cdot0.937)$ for the ratio as a function of the radicand. Subtracting the two shape systems now gives the upper derivative bound
$$
 \frac{d^+Z}{d\lambda}\le1.01 Z+0.54\epsilon^4,\qquad
 Z\le0.54(0.35)e^{1.01(0.35)}\epsilon^4<0.27\epsilon^4<10^{-4}.
$$
This excludes every first exit. It controls classical centers, without confining a quantum state of nonzero width to a hard tube.

## 4. Reproduction and certification

Run `python -B check.py` with python-flint 0.9.0 and assertions enabled. The [transcript](results.txt) gives outward bounds, not extrema. The first calculation repeats the [moment method](../Cycle/check.py) for each power. It integrates Taylor coefficients through order 16 with an interval order-17 remainder on 128 boxes. Since $H_s\le1/256$ for both powers, the same exponential remainder and derivative tests apply. Certified signs enclose the exact root $t$. The displayed decimals are not substitutes for the exact calibration.

The stiffness calculation uses 128 closed volume boxes and the entire interval for $\epsilon^2$ at once. Series in $V$ at fixed $x$ evaluate the needed derivatives. The constant shape components range over the reference enclosure plus any allowed displacement. Plane identities use $x\cdot T_i=x_i$, $e\cdot T_i=n_{ji}/|n_j|$ and $|T_i|^2=2/3$. Cycling the branch is equivalent to cycling the bias coordinate and tested axis, all of which are enclosed. The radial cutoff equals one at every tested point since $`\sqrt3\,10^{-4}<0.0002`$. The script also checks $|C_j|<1/4$ on its entire possible support before applying the cutoff.

Away from two divide $N_i$ by $\delta$ directly. In the last box enclose $-\partial_V N_i$ at fixed $x$ and add $N_i(2,x)/\delta$ by the mean value theorem. For $q=4$ this last term on the reference is $`-48 A R_e^2|n_j|^2 s^4\delta^3(s-c_*)`$. For $q=6$ it vanishes. This removes the zero analytically. The positive lower bound for the ratio and the separate upper bound for $c_i^2$ give the inequalities in §1.
