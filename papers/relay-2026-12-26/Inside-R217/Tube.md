# What a finite moving laboratory can still read

**Daniel John Murray · The Bounded Observer · R217 · Analytical draft for review**

[Guide](README.md) · [Operational theorem](Budget.md) · [Steady profiles](Steady.md) · [Observation channels](Channels.md)

The question here concerns **arbitrary solutions** observed on finite intervals. Shapes can change, several temporal frequencies can be present and the energy need not be minimal. We prove two estimates that compete as a laboratory approaches one wave front while remaining strictly inside another. They require no mixing lower bound and no special attraction. A pointwise detector or the measurement of arbitrary derivatives is outside this paper.

## 1 · System and units

Work on a flat translation space with a common lab time and three spatial coordinates. For $j=1,\ldots,N$, take a complex field (equivalently an internal pair) with equation

$$
 (\partial_t+\alpha_j\cdot\nabla)^2\phi_j-G_j:D_X^2\phi_j+
 \nabla_j V(\Phi)=0.
$$

Here $G_j$ is a constant positive definite quadratic form on spatial covectors and $\alpha_j$ is a constant velocity. No common spatial propagation norm or law for changing clocks is assumed. Any auxiliary coordinate norm used to bound a laboratory gives the same boundedness class. Internal norms and the normalization of the fields are supplied.

Assume a translation-invariant real potential with $V(0)=0$, $\nabla V(0)=0$, and $V(\Phi)\ge c|\Phi|^2$ for fixed $c>0$. For the spectral estimate assume

$$
 \nabla V(\Phi)=M\Phi+\mathcal N(\Phi),\qquad
 |\mathcal N(\Phi)|\le C|\Phi|^2 ,
$$

with a fixed Hermitian vacuum mass matrix $M$ acting on the $N$ complex components. The pair of real coordinates has the same wave operator in each component. For existence and the positive construction in [Budget](Budget.md) we use smooth potentials with bounded Hessian, smooth near the vacuum. These satisfy the remainder condition by Taylor's theorem near zero and the linear bound at large amplitude. The estimate itself uses only the equation and energy bounds on the trial. The potentials in [Binding](Binding.md) are examples.

Let $U$ be the nonempty intersection of the open velocity ellipsoids. Take $b\in U$, write $\xi=X-bt$ and put $\psi_j(t,\xi)=\phi_j(t,bt+\xi)$. Set

$$
 w_j=b-\alpha_j,\quad \delta_j=1-w_j^TG_j^{-1}w_j,\qquad H_j=G_j-w_jw_j^T>0 .
$$

In these coordinates the equations and the conserved moving energy are

```math
\begin{aligned}
 \psi_{j,tt}-2w_j\cdot\nabla\psi_{j,t}-H_j:D^2\psi_j+\nabla_j V(\Psi)&=0,\\
 F=\tfrac12\sum_j\int (|\psi_{j,t}|^2+|\nabla\psi_j|_{H_j}^2)+\int V(\Psi) .&
\end{aligned}
```

Spatial integrals have measure $d^3\xi$. Conservation follows by multiplying by the moving time derivatives and integrating, since the extra first-order term is a spatial divergence. In the original coordinates this is $E-b\cdot P$ with translation momentum $P_j=-\sum_i\int(\partial_t+\alpha_i\cdot\nabla)\phi_i\cdot\partial_j\phi_i$, using the real pairing. We take compact smooth data first and extend by the energy estimate. The free equations reduce to ordinary waves by translation and a fixed linear coordinate change per field. The globally Lipschitz force gives the standard short-interval contraction and continuation on finite intervals in $H^1\times L^2$.

Consider velocities approaching $`b_*\in\partial U`$ with one field, denoted $s$, approaching its front, $a=\delta_s\to0$, and another field, denoted $f$, staying strictly interior, $\delta_f\ge\rho>0$. All constants below can be chosen on a sufficiently small fixed neighbourhood of $`b_*`$. Other fields may also approach their fronts. Use duration $T>0$ and total allowance $TF\le A$. The allowance includes the whole field energy on the spatial slice, even outside the reading room. The zero-energy case is trivial.

## 2 · Short windows and the two-way signal condition

In a test requiring a round trip using field $s$ alone, the possible sampling region lies between events $(0,0)$ and $(T,bT)$. This is a specified access protocol. It does not forbid faster relays in the field equations. In that field's coordinates let $Y=G_s^{-1/2}\xi$ and $v=G_s^{-1/2}w_s$, so $|v|^2=1-a$. At time $t$ the two cone inequalities are

$$
 |Y+tv|^2\le t^2,\qquad |Y-(T-t)v|^2\le(T-t)^2.
$$

Weight by $T-t$ and $t$ respectively and add. Then

$$
 |Y|^2\le a t(T-t)\le aT^2/4.
$$

In particular the transverse radius relative to $v$ is at most $`r=\sqrt a\,T/2`$. In the $Y$ coordinates the gradient cost has coefficients $a,1,1$ in longitudinal and transverse directions. Write them as $z,y$. At each time,

```math
 \int_{|y|\le r}|\psi_s|^2\,dz\,d^2y
 \le C r\int\|\psi_s(z,\cdot)\|_4^2\,dz
 \le C' r\|\psi_s\|_2\|\nabla_y\psi_s\|_2\le C''r F.
```

For the middle step one can bound $|g|^2$ on each transverse line by $2\int |g||\partial_jg|$, multiply the two line bounds, integrate and use Cauchy–Schwarz. The fixed Jacobian of the spatial change is absorbed into the constants. Thus the squared field signal available inside this diamond satisfies

```math
 \boxed{S_s=\int_{\mathrm{diamond}_s}|\psi_s|^2\,dt\,d^3\xi\le C A\sqrt a\,T.} \tag{1}
```

This estimate allows strong initial concentration with no bound on the unweighted longitudinal derivative. It accounts for the transverse cost even when longitudinal contraction is cheap.

## 3 · Long windows in a bounded room

For the component $f$ impose only that its observation region lies in $[0,T]\times B$ in moving coordinates, where $|B|\le V_0$ independently of the velocity and trial. No round trip restriction on this component is used in the upper bound. The room can translate with the apparatus. Its shape, location relative to the centre and orientation may vary between trials. The spatial footprint over one trial is what is bounded.

**Estimate.** For $T\ge1$ in fixed units,

$$
 \boxed{S_f=\int_0^T\int_B|\psi_f|^2\le C A(1+A)T^{-2/(20N+1)} .} \tag{2}
$$

The exponent is a sufficient bound. For a steady profile [a sharper calculation](Steady.md) works even without a finite room. Here no temporal periodicity is needed.

**Window and Fourier equation.** Use a fixed smooth $\chi$ equal to one on $[0,1]$ and supported inside $(-1,2)$. Use the global source-free evolution of the same data also outside the readout interval. Put $\chi_T(t)=\chi(t/T)$ and $u=\chi_T\Psi/\sqrt F$. This extension introduces no new preparation and costs only a fixed factor in the estimates. Use the unitary space-time Fourier transform with derivative symbols $i\nu,ik$. The bounds uniform in $b$ are

```math
 \|\widehat u\|_2^2+\|\nu\,\widehat u\|_2^2+
 \||k|\widehat u_f\|_2^2\le CT .
```

Only the interior component uses full spatial derivative control, from $H_f\ge c_0 I$ in the moving chart. Discarding its frequencies with $|\nu|>K$ or $|k|>K$ for $K\ge1$ therefore costs at most $CT/K^2$ in squared norm. The Fourier equation for all components is

```math
 L(\nu,k)\widehat u=\widehat R,\qquad
 L=M+\mathrm{diag}_j\big(-\nu^2+2\nu w_j\cdot k+k^TH_j k\big).
```

Before Fourier transformation the right side is

$$
 R_j=\frac{-\chi_T\mathcal N_j(\Psi)+
 2\chi_T'\psi_{j,t}+\chi_T''\psi_j-2\chi_T'w_j\cdot\nabla\psi_j}{\sqrt F}.
$$

At each time $`\|\mathcal N(\Psi)\|_{L^1_\xi}\le C F`$. Its spatial transform is bounded by $CF$ pointwise. Integrate over $|k|\le K$ and use time Plancherel. In the last commutator put the derivative on the Fourier multiplier so that it costs at most $K$, even for a field at its boundary. This gives

```math
 T^{-1}\int_{|k|\le K}|\widehat R|^2\,d\nu\,d^3k
 \le C\big(FK^3+K^2/T^2\big). \tag{3}
```

**Near a characteristic surface.** Choose a unit covector $e$ outside the kernels of all limiting $`H_j(b_*)`$. Each is positive definite or loses just one direction. Such an $e$ exists since a finite union of lines cannot cover three-space. In a neighbourhood, $\prod_j e^T H_j e\ge d_0>0$. For fixed $\nu$ and the two coordinates perpendicular to $e$, $\det L$ is a polynomial of degree $2N$ in the last coordinate with this leading coefficient. If its absolute value is at most $\sigma$, that coordinate must lie within $(\sigma/d_0)^{1/(2N)}$ of the real part of at least one root, by factoring over the complex numbers. At each $\nu$ the near set inside $|k|\le K$ has spatial frequency volume at most

$$
 C K^2 \sigma^{1/(2N)} .
$$

Apply Cauchy–Schwarz to the inverse spatial transform on this set. The pointwise squared result at a given $\nu$ costs at most this volume times the squared spatial frequency norm, up to the Fourier normalization. Integrate over $B$ and use Plancherel in time. This costs at most $C V_0 T K^2\sigma^{1/(2N)}$. No gap between linear frequency branches, angular separation of fronts or eigenvector regularity is needed.

**Away from that set.** On the remaining low-frequency box the inverse matrix has norm at most $C K^{2N-2}/\sigma$, by the adjugate formula. Apply (3) and use the whole-space bound. Recombine the three pieces using $|x+y+z|^2\le3(|x|^2+|y|^2+|z|^2)$. Restoring the energy normalization gives

$$
 \frac{S_f}{TF}\le C\left[
 K^{-2}+V_0 K^2\sigma^{1/(2N)}
 +K^{4N-4}\sigma^{-2}(FK^3+K^2/T^2)\right]. \tag{4}
$$

Choose $\sigma=K^{-8N}$ and $K=T^{1/(20N+1)}$. The last term becomes $F K^{20N-1}+K^{20N-2}/T^2$. Since $F\le A/T$ and $T\ge1$, this proves (2). The constants include the fixed room volume. All Fourier estimates apply first to smooth fields, then to finite-energy solutions by approximation or the distributional window equation and Plancherel on the indicated bands.

## 4 · No choice of deadline avoids both

Write $d=20N+1$ and $`T_*=a^{-d/(2(d+2))}`$. For $`T\le T_*`$ use (1). For $`T>T_*`$ use (2). Thus

```math
 \boxed{\min(S_s,S_f)\le C A(1+A)\,a^{1/(20N+3)} .} \tag{5}
```

For **two different histories** with the same duration and room constraints and each satisfying the budget, the *same* component is small in both because the split depends only on the velocity and the duration. The squared norm of the difference in that component is at most four times the bound. If the apparatus presents a different schedule or a separate timing cue depending on the hidden bit, there is another observation channel.

Instead of supplying a round-trip protocol, one may impose $F\le C\sqrt a$ independently of $T$. This holds, for example, for bounded charge and moving cost no larger than a fixed multiple of the linear threshold times the charge in the mixed pair. Then for a short interval the interior field itself has $S_f\le C T\sqrt a$ by the mass bound. The same split gives vanishing interior signal in a fixed room with no round-trip assumption. In this version the additional energy restriction replaces that assumption.

The estimate is asymmetric because a single exposed field suffices to make short windows expensive and one interior field suffices to make long windows expensive. It leaves open a single combined detector reading whichever component is strongest. It also leaves open a growing footprint, unlimited measurement gain, and interventions or external sources during the trial. None is ruled out by the calculation.

## 5 · Letting the room grow

The room need not have a fixed volume. Suppose its footprint in the moving spatial coordinates has volume at most $C_0 T^\beta$ when $T\ge1$, with $0\le\beta<1/(4N)$. Only the near-characteristic term in (4) contains this volume. Put

$$
 \sigma=K^{-8N}T^{-2N\beta},\qquad
 K=T^{(1-4N\beta)/(20N+1)} .
$$

The near contribution is again at most a constant times $K^{-2}$. The far term is bounded by

$$
 T^{4N\beta}(A K^{20N-1}/T+K^{20N-2}/T^2)
 \le (1+A)K^{-2}.
$$

Consequently (2) holds with exponent $p=2(1-4N\beta)/(20N+1)$. Splitting the deadlines at $T=a^{-1/(2+2p)}$ gives (5) with exponent $(1-4N\beta)/(20N+3-8N\beta)$. We have no converse at the endpoint $\beta=1/(4N)$. It is a limitation of this particular bound.

## 6 · Connection to the formal proof

[Relay.lean](Relay.lean) checks the scalar cancellation in the two cone inequalities and the combination of the low, high and small-determinant terms. One can take a single cutoff $K\ge1$ in (4) for all $T\ge K^{20N+1}$. Choose $\sigma=K^{-8N}$ and use $n=20N-2$ in the Lean statements. For shorter times use (1) with $\sqrt a K^{n+5}\le1$. The two squared distances can be divided by a fixed common positive constant depending on the law, room and cap, increasing the coefficient of the fast energy term to cover both preparations. For example take $F$ there to be the larger energy and $V$ an upper bound on the room coefficient. The scale is independent of $K$ and the plan. [Access.lean](Access.lean) then contradicts any fixed positive lower bound using a sufficiently large $K$. Here the Fourier estimates and positive construction are hypotheses of the formal implication.
