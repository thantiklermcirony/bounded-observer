# Can two clock histories share one expanding geometry?

**Daniel John Murray · Bounded Observer · R179 · Gravity and the clock comparison**  
[Guide](README.md) · [Mode and source calculations](gravity.py) · [Replay output](gravity.txt)

Two equal clocks can trade energy in opposite orders and give precisely the same classical expansion history. Expansion also spoils a convenient way to compare them. If the designated clock starts at the same reading on both paths, it never returns to agreement at the same positive proper time in the freely expanding model below.

Three results separate the issues.

* A translation that would close the clock packets in flat space leaves a calculable residual in expansion. An exchange of the visible coordinates gives a different way to compare the paths.
* On the common classical geometry, an explicit six-mode quantum experiment retains a nonzero contrast loss even after allowing for expansion. The expansion error bound, energy and clock preparation are given separately.
* Once quantum stress is included in a specified finite semiclassical model, coupling the extra modes to just one clock destroys exact equality of the two geometries. An **additional exchange symmetry** can restore it. This requires a change to the matter model. It leaves a hidden exchange observable accessible in principle through a coherent visible comparison.

**For the autonomous number experiment see §8.** With a common finite projection and a scale factor driven by the state's own mean energy, the hit bounds of [Resonance](Resonance.md) survive if the initial Hubble rate is at most $7\cdot10^{-18}$ in that paper's units. This separate small-expansion estimate does not require the two candidate laws to predict identical metrics.

## 1. Exact classical equality and a failure of reunion

Use spatially flat Friedmann geometry $-dt^2+A(t)^2d\mathbf x^2$, $A(0)=1$, $H=\dot A/A>0$, and a fiducial comoving volume $M$. The two real homogeneous fields $T,X$ have identical canonical kinetic terms. The potential density is $\rho_\Lambda+\Omega^2(T-X)^2/4$ with $\rho_\Lambda\ge0$ and $\Omega>0$. The R177 constant corresponds to $\rho_\Lambda=1$ in its density units. Initially set the extra fields constant with zero derivatives, so their classical coupling to $T$ contributes no stress or force. The homogeneous action for the two clocks is

```math
 M\int dt\,A^3(\dot Y^2+\dot d^2-\Omega^2d^2-\rho_\Lambda),
 \qquad Y=(T+X)/2,\qquad d=(T-X)/2 .
```

In particular the time-dependent physical inertia of either original clock is $M A^3$. Treating $M$ as the inertia for all time would remove the effect being tested. The field and Einstein equations are

```math
 \begin{aligned}
 A^3\dot Y&=p_0,\qquad \ddot d+3H\dot d+\Omega^2d=0,\\
 \rho&=\rho_\Lambda+\dot Y^2+\dot d^2+\Omega^2 d^2,\qquad
 P=-\rho_\Lambda+\dot Y^2+\dot d^2-\Omega^2 d^2,\\
 H^2&=\frac{8\pi G_{\rm N}}3\rho,\qquad
 \dot H=-8\pi G_{\rm N}(\dot Y^2+\dot d^2).
 \end{aligned}                                                       \tag{1}
```

Choose $`0<a<p_0`$ and label the paths by $\pm$. Use $d_\pm(0)=\pm a/\Omega$ and $\dot d_\pm(0)=0$. Both clocks initially run at $p_0$. Set $T_\pm(0)=T_0$, which requires $Y_\pm(0)=T_0\mp a/\Omega$. These are different initial visible states because $X_\pm(0)=T_0\mp2a/\Omega$. The stress in (1) is even under $d\mapsto-d$ and invariant under a constant shift of $Y$. Uniqueness gives identical $A,H,\rho,P$ at all common times in this classical sector, including the cost $a^2$ of the relative displacement.

Write $x=\Omega t$, $h=H/\Omega$, $\eta=H(0)/\Omega$ and $d_\pm=\pm(a/\Omega)y(x)$, where a prime denotes $d/dx$. Then

```math
 \begin{aligned}
 y''+3h y'+y&=0,\qquad y(0)=1,\quad y'(0)=0,\\
 \dot T_\pm&=p_0 A^{-3}\pm a y',\\
 T_\pm&=T_0+\frac{p_0}{\Omega}\int_0^x A^{-3}\,dx
                 \ \pm\frac a\Omega(y-1).
 \end{aligned}                                                        \tag{2}
```

The flat rates are $p_0\mp a\sin x$. In expansion $(y^2+y'^2)'=-6h y'^2$. The integral loss is strictly positive for every $x>0$, since $y''(0)=-1$. Hence $y<1$ and $`T_+<T_-`$ at every positive common time. Choosing a different stopping time on each branch to match $T$ would separate the scale factors since $A$ is strictly increasing. With equal initial $Y$ instead, the two $T$ values can cross at a zero of $y$, but their initial readings differ and their rates at the crossing differ. This obstruction concerns unforced histories with the stated initial data.

## 2. The first return to equal rates

Put $y=r\cos\theta$, $y'=-r\sin\theta$, $\theta(0)=0$. The radial and angular equations are

$$
 (\log r)'=-3h\sin^2\theta,\qquad
 \theta'=1-3h\sin\theta\cos\theta .
$$

Assume $\eta<2/3$. Since $`0<h\le\eta`$, the angle increases. Let $`x_*`$ be the first positive maximum after a complete cycle, $\theta=2\pi$, and $`r_*=r(x_*)`$. Earlier half turns also give equal rates. Put $L=2\pi$, $L_+=L/(1-3\eta/2)$. We have $`x_*\le L_+`$. Also $h'\ge-3h^2$ by (1), hence $h\ge\eta/(1+3\eta x)$. Integrating in angle gives

```math
 \frac{3\pi\eta}{(1+3\eta L_+)(1+3\eta/2)}
 \le -\log r_*\le
 \frac{3\pi\eta}{1-3\eta/2}.                                         \tag{3}
```

There is only second-order delay in the return time,

```math
 0<x_*-L\le\frac{45\pi\eta^2}{4(1-3\eta/2)} .                       \tag{4}
```

Indeed write $q=3h\sin\theta\cos\theta$. Then $dx/d\theta-1=q+q^2/(1-q)$. The integral of $q$ is $`-\tfrac32\int\sin^2\theta\,dh`$, nonnegative and at most $`\tfrac32(h(0)-h(x_*))\le\tfrac92\eta^2 L_+`$. The remaining positive integral is at most $9\pi\eta^2/(4(1-3\eta/2))$. This proves (4).

Both clock rates remain positive through this turn if $p_0 e^{-3\eta L_+}>a$. At the turn they agree at $`p_0 A_*^{-3}`$, leaving the reading mismatch $`2a(1-r_*)/\Omega`$. In a classical solution a turning event can be marked by equality of the two rates with the appropriate count and sign of the relative displacement. This description does not supply a quantum trigger.

## 3. What recombination costs

First use the common classical metric as a background and quantize the two free visible coordinates without the extra field. The relative oscillator has initial inertia $2M$ and frequency $\Omega$. Prepare displaced copies of its initial ground packet. Prepare a common packet for $Y$ translated so the initial $T$ centers agree, with mean speed $p_0$. The relative displacement energy and classical action in oscillator units are

$$
 E_{\rm dis}=M a^2,\qquad N=\frac{M a^2}{\hbar\Omega}.
$$

The extra zero-point energy $\hbar\Omega/2$ and the spread energy of the mean coordinate do not enter the classical geometry of (1). Translation of the packet center changes neither. Without a path-dependent readout the relative packet overlap alone stays $e^{-2N}$ by unitarity. The two histories carry a large visible path record when $N$ is large.

**Undoing the initial position shifts.** At $`x_*`$ remove the initial path-dependent translations by their inverses. The mean packets now agree since the $Y$ Hamiltonian is translation invariant. In the initial dimensionless coordinates $`\sqrt{2M\Omega/\hbar}\,d`$ and $\Pi_d/\sqrt{2M\hbar\Omega}$, the relative centers have residual separation $`(2\sqrt{2N}(1-r_*),0)`$ up to sign. The linear canonical propagator of the relative mode has first column $`(r_*,0)^T`$ because the initially stationary displacement is again at rest. Pulling the displacement back to the initial vacuum therefore divides its first entry by $`r_*`$. The initial covariance is $I/2$, and the overlap of two such displaced vacua is the exponential of minus one quarter the squared separation. Thus the exact visible overlap in this prescription is

```math
 V_{\rm clocks}=\exp\left(-2N(1/r_*-1)^2\right).                       \tag{5}
```

For target $V_{\rm clocks}\ge v$ with $`0<v<1`$, a sufficient window from (3) is

$$
 \eta\le\frac{q_v}{3\pi+3q_v/2},\qquad
 q_v=\log\left(1+\sqrt{\frac{-\log v}{2N}}\right).
$$

The lower bound in (3) also gives an impossibility test by inserting it for $`-\log r_*`$ in (5). A large action can make a small positional error distinguishable. The density in the relative motion falls by $`r_*^2`$, while its total energy in the cell changes by the factor $`A_*^3 r_*^2`$. There is pressure work. Neither the pulse preparation nor inverse translations are thereby free.

**Using a symmetry instead.** Let $R_v$ implement $(T,X)\mapsto(X+2a/\Omega,T+2a/\Omega)$, with momenta exchanged. This maps the plus initial center to the minus initial center. Take the entire minus packet to be the transform of the plus packet, as holds for the translated even relative ground packets above. The free visible Hamiltonian commutes with $R_v$ at every scale factor. A path-controlled $R_v^{-1}$ on the minus output therefore aligns the complete visible states exactly at any common time. This option changes the observable through a swap and a translation. The uncorrected readings still differ. A real actuator would have to implement the controlled operation coherently and account for any work and its own record.

## 4. A finite quantum signal stable under expansion

Now propagate a hidden field on the exact classical histories (2), using their clock rates as prescribed coefficients. This step tests the change due to expansion alone. It omits quantum recoil and packet fluctuations in those rates. An eigenchannel of the R177 coupling has $K=1+B\dot T^2$, canonical Hamiltonian per unit-normalized real mode

$$
 H_k=\frac{\Pi^2}{2A^3 K}+\frac{A k^2 Q^2}{2}.
$$

Choose $Bp_0^2=1$, $k/\sqrt2=\Omega/2$ and set $\delta=a/p_0=1/5$. In the dimensionless initial vacuum quadratures the transfer matrix $S$ solves

```math
 S'=\tfrac12\begin{pmatrix}0&F\\-A&0\end{pmatrix}S,\qquad
 F=\frac{2A^{-3}}{1+(\dot T/p_0)^2},\qquad S(0)=I .
 \tag{6}
```

For the relative transfer $S_-^{-1}S_+$ let $\beta_{\rm rel}$ be its off-diagonal coefficient in the complex annihilation and creation basis. For a real matrix with entries $a_1,b_1,c_1,d_1$ in row order it is $(a_1-d_1+i(c_1+b_1))/2$. The modulus of the two vacuum output states' overlap for $g$ independent copies is

$$
 V_g=(1+|\beta_{\rm rel}|^2)^{-g/4}.                                 \tag{7}
$$

This follows by applying the inverse minus evolution to both states. For the relative squeezed vacuum, the even occupation amplitudes satisfy the recurrence from annihilation by a linear combination with coefficients $\alpha,\beta$ and $|\alpha|^2-|\beta|^2=1$. Their squared norm relative to the vacuum component is $\sum_{n\ge0}\binom{2n}{n}4^{-n}|\beta/\alpha|^{2n}=|\alpha|$. In particular the overlap is $|\alpha|^{-1/2}$ per mode. For $B=0$ the two hidden generators coincide at every common time, even though expansion can produce excitation on both. That comparison gives $V_g=1$.

### 4.1 A lower bound for the flat relative squeeze

At $A=1$, put $z=\delta\sin x$. The two values of $F-1$ in (6) are $e(x)\pm o(x)$ where

$$
 e=\frac{z^2/2-z^4/4}{1+z^4/4},\qquad o=\frac{z}{1+z^4/4}.
$$

Remove the free rotation of frequency $1/2$. The interaction generator is the conjugate of $(F-1)E_{12}/2$ by a rotation, with $E_{12}$ the matrix with only entry $12$ equal to one. The integrated operator norms of the even and odd parts on $[0,L]$ are bounded by $p=\pi\delta^2/4$ and $q=2\delta$. The free rotation cancels in the relative transfer.

Write the individual complex coefficients as $\alpha_e\pm\alpha_o,\ \beta_e\pm\beta_o$, by taking the half sum and difference of the path coefficients in this rotating frame. The odd part of the first-order term has zero diagonal because $`\int o\,dx=0`$. Its off-diagonal magnitude is

$$
 \frac14\left|\int_0^L o(x)e^{ix} dx\right|
 \ge \frac{\pi\delta}{4(1+\delta^4/4)}=:m .
$$

The bound follows from the sine component. The factors $1/4$ and $e^{ix}$ result from the complex change of quadratures and twice the free rotation angle. In the time-ordered exponential, grouping terms by the number of odd generators bounds all odd terms beyond first order by $E=e^p\sinh q-q$. Even terms beyond the identity are bounded by $D=e^p\cosh q-1$. Indeed the ordered integrals of the nonnegative norm bounds summed over all interleavings with $i$ even and $j$ odd factors are at most $p^i q^j/(i!j!)$.

Consequently $|\alpha_o|\le E$, $|\beta_e|\le D$, $|\beta_o|\ge m-E$ and $|\alpha_e|\ge\sqrt{1-E^2}$ by averaging the two symplectic normalizations. The relative coefficient is $2(\overline{\alpha_e}\beta_o-\overline{\alpha_o}\beta_e)$. Here $`E<m<1`$. We have

$$
 |\beta_{\rm flat}|\ge 2\left(\sqrt{1-E^2}(m-E)-ED\right)>0.260 .
 \tag{8}
$$

### 4.2 A bound for the entire change of geometry

In (2), $1\le A\le e^{\eta x}$ and $|y'|\le1$. Variation of constants about the unit-frequency oscillator gives
$`\|(y,y')-(\cos x,-\sin x)\|_2\le3\eta x`$.
Thus the rate divided by $p_0$ differs from its flat value by at most $3(1+\delta)\eta x$. The derivative magnitude of $u\mapsto(1+u^2)^{-1}$ is bounded by $\ell=9/(8\sqrt3)$. The integrated norm difference between the generators in (6) through $L$, plus the cost of the extra interval to $`x_*`$ compared to a stopped flat transfer, is bounded by

```math
 d_g=\frac{\eta L^2}{4}\max\{6(1+\ell(1+\delta)),e^{\eta L}\}
 +\frac{45\pi\eta^2}{8(1-3\eta/2)}\max\{2,e^{\eta L_+}\}.
```

For the first term use the maximum of the two off-diagonal magnitudes. For the second use (4) and $F\le2$. Remove the common reference rotation through $L$ and hold that reference fixed afterwards. Each path's curved and flat propagators, and their inverses, have norms at most $e^{p+q+d_g}$ in this frame. Duhamel's formula bounds the difference of either forward pair by $d_g e^{p+q+d_g}$ because the norm integrals before and after an insertion sum to at most $p+q+d_g$. The same bound holds for the inverse pair by reverse evolution. On composing the two transfers,

$$
 |\beta_{\rm rel}-\beta_{\rm flat}|\le 2d_g e^{2(p+q+d_g)} .            \tag{9}
$$

Here the complex quadrature transformation is unitary, so the norm bounds each entry. For $\eta=10^{-5}$ one gets $d_g<0.00106$ and $|\beta_{\rm rel}|>0.25$. For six real modes (7) gives $V_6<0.92$. A useful check is that the numerical flat and curved answers differ much less than this bound allows.

## 5. A simultaneous energy and time window

For the classical preparation the initial energy density, size and action obey

$$
 \eta^2=\frac{8\pi G_{\rm N}}{3\Omega^2}
        (\rho_\Lambda+p_0^2+a^2),\qquad
 N=\frac{M a^2}{\hbar\Omega}.
 \tag{10}
$$

Increasing the volume at fixed density can raise $N$ without lowering $H$. It also increases the sensitivity of (5). As an optional size requirement, suppose $M^{1/3}\Omega\le C$ and write $f_{\rm dis}=a^2/\rho(0)$. Then
$`N\,\hbar G_{\rm N}\Omega^2\le 3 C^3 f_{\rm dis}\eta^2/(8\pi)`$.
This is a cost of specifying a finite region. It is not an independent bound on nature.

Here is one realization of the dimensionless parameters, separate from any other numerical example in this project. Use a periodic cube with initial side $4\pi/(\sqrt2\Omega)$ and retain the first nonzero spatial shell of the extra field. There are three directions, each with a real sine and cosine mode. All have the required $k=\Omega/\sqrt2$. This is a specified truncation with the homogeneous hidden mode fixed. No limit removing the truncation is taken.

Take $\rho_\Lambda=p_0^2$, $a/p_0=1/5$, $N=10^4$ and $\eta=10^{-5}$. Equation (10) requires $p_0^2/(\hbar\Omega^4)\simeq356.33$ and $\hbar G_{\rm N}\Omega^2\simeq1.6421\cdot10^{-14}$. The side times $H(0)$ is below $9\cdot10^{-5}$. The displacement energy is $10^4\hbar\Omega$ and the initial six-oscillator ground energy is $3\hbar\Omega/2$. The latter is omitted from (1) in the prescribed-background test. Being small in this comparison does not make its stress exactly zero. Coherent preparation of the whole cube still needs an actual source, spatial coordination and time. The side even exceeds the distance a tensor signal travels in one drive cycle.

| Quantity | Analytic bound | Numerical propagation |
|---|---:|---:|
| Delay $`\Omega t_*-2\pi`$ | $<3.54\cdot10^{-9}$ | $1.4251\cdot10^{-9}$ |
| Relative center $`r_*`$ | $`0.9999057<r_*<0.9999059`$ | $0.9999057611$ |
| Visible overlap after inverse translations alone | $>0.9998$ | $0.99982236$ |
| Hidden six-mode overlap at $B p_0^2=1$ | $<0.92$ | $0.86731651$ |
| Hidden six-mode overlap at $B=0$ | $1$ | $1$ by identical generators |

These are [model calculations](gravity.txt). In a product approximation with a common reset device and no residual records, the visible and hidden overlap moduli multiply. This would leave a contrast gap greater than $0.079$ between the two preparations with the translation readout. The estimates separately control expansion and free packet translation. They do not bound errors made by replacing the two **operators** for the clock rates by classical functions or by treating the device as reset.

## 6. An obstruction from quantum stress

Here we test exact equality of the geometries under a different prescription. Keep the homogeneous metric and both visible fields classical. Use a finite isotropic collection of hidden quantum oscillators of one common coupling $B>0$ interacting only with $T$. Include their spatially averaged stresses and the corresponding correction to clock momentum, with no subtraction of ground-state terms. These are explicit semiclassical equations. No claim about a regulator-independent gravitational source follows.

Put $p=\dot T$, $v=\dot X$, $u=Bp^2$, $K=1+u$. Define $D=\langle\dot U^2\rangle$, $J=\langle|\nabla U|^2\rangle/A^2$ summed over the retained modes per physical normalization, and $w=B D$. A common positive weight of the quantum covariance can be included in both $D,J$. In a comoving orthonormal mode expansion, $D$ is the sum of canonical momentum variances divided by $M A^6 K^2$, and $J$ is the sum of $k^2$ times field variances divided by $M A^2$, for centered states. The clock and stress equations from varying the lapse, scale factor and clock are

```math
 \begin{aligned}
 q_T&=p(1+w),\qquad \dot q_T+3Hq_T=-\Omega^2 d,\qquad
 \dot v+3Hv=\Omega^2d,\\
 \rho&=\rho_\Lambda+(p^2+v^2)/2+\Omega^2d^2+
              ((1+3u)D+J)/2,\\
 P&=-\rho_\Lambda+(p^2+v^2)/2-\Omega^2d^2+K D/2-J/6 .
 \end{aligned}                                                        \tag{11}
```

The $1+3u$ factor is required because both velocities in the derivative coupling respond to the lapse. The $T$ velocity susceptibility at fixed canonical hidden momenta is
$\ell=1+w-4u w/K$.
Assume it is positive at the initial point. Start the two paths at equal $A=1$, $p=v=p_0$, $d=\pm a/\Omega$ and the same instantaneous hidden ground state. In this section unmarked values in initial derivative formulas are evaluated at launch. Write $\Delta F=F_+-F_-$ for a difference between the branches. The initial energy and pressure agree, so $H,\dot H$ agree, now including quantum energy.

**Claim.** For $w>0$ in this finite model the geometries separate, including at the resonant example's $u=1$. More explicitly,

$$
 \Delta\dot P=\frac{4a\Omega p_0 w(1-u)}{K\ell}.
 \qquad
 u=1\ \Longrightarrow\
 \Delta\ddot P=\frac{24a\Omega H p_0 w}{\ell}.
 \tag{12}
$$

To verify the claim, let $C_P$ denote the sum of the hidden canonical momentum variances and $C_Q$ the sum of the $k^2$-weighted field variances. In the initial ground state their first and second time derivatives vanish at launch. Indeed the two first derivatives of the individual variances are proportional to the symmetrized position-momentum covariance. That covariance vanishes and its first derivative vanishes by the instantaneous balance of the oscillator's kinetic and potential energies. The coefficients can vary in time without altering these two cancellations. Define $r_P=\dot C_P/C_P$, $r_Q=\dot C_Q/C_Q$. Then

$$
 \dot D=D(r_P-6H-4Bp\dot p/K),\qquad \dot J=J(r_Q-2H).
$$

Thus at launch
$\ell\dot p=-3Hp_0(1-w)-\Omega^2d$,
$\Delta\dot p=-2a\Omega/\ell$ and $\Delta\dot v=2a\Omega$.
Differentiating (11), using the clock equations, gives

$$
 \dot P=-3H(p^2+v^2+D)+HJ/3
 -2\Omega^2d(p-v)-2p w\frac{1-u}{K}\dot p
 +\tfrac12(1-u)D r_P-Jr_Q/6 .
$$

The first formula in (12) follows. At $u=1$ the mean of the two initial values of $\dot p$ equals the mean of $\dot v$, both $-3Hp_0$. Also $\ell=1-w$, and $\Delta(2p_0\dot p+2p_0\dot v+\dot D)=0$. In one further derivative of $\dot P$ all differences cancel except the derivative of $(1-u)/K$ in the fourth term, giving $`2w\,\Delta((\dot p)^2)`$, the second formula in (12).

The homogeneous equations conserve energy in the form $\dot\rho=-3H(\rho+P)$ by substitution of the oscillator and clock equations. Equivalently this follows from the homogeneous lapse constraint and time evolution. Hence if the first expression in (12) is nonzero, then $\Delta\ddot H=-4\pi G_{\rm N}\Delta\dot P\ne0$. At $u=1$ instead $\Delta H^{(3)}=-4\pi G_{\rm N}\Delta\ddot P\ne0$. Thus adding these quantum stresses while retaining **exactly** the same geometry on the two paths is inconsistent. This result depends on the specified states, one-sided coupling and finite stress convention. A nonzero difference of classical geometries gives no quantum gravitational decoherence rate by itself.

## 7. Restoring equal geometry by a larger symmetry

A useful alternative changes one input. Give $X$ its own independent copy of the extra modes, with matching action, spectrum and coupling. Thus the derivative terms are proportional to

$$
 \big(g^{-1}(dT,dU_T)\big)^2+\big(g^{-1}(dX,dU_X)\big)^2 .
$$

Let $R_h$ exchange the two copies and $R_v$ be the shifted clock exchange of §3. The combined transformation $R_vR_h$ is a symmetry of the full classical action, including the metric sector. The two quantum stresses in (11) now have exchange partners. For an exchange-symmetric initial hidden state and a regulator respecting the symmetry, the two semiclassical solutions are exchanged by uniqueness, with exactly the same geometry throughout their regular interval. This costs a second hidden sector. It is a counterexample to the idea that a path record must entail a difference in the **total** stress.

There is also an exact Hilbert-space implication whenever a joint unitary evolution with this symmetry exists. Include any gravity degrees of freedom as spectators of the exchange and require an exchange-compatible comparison time. Suppose the initial minus state is obtained from the plus state by $R_vR_h$, which requires only $R_v$ on a symmetric initial hidden product. The final states satisfy $|\Psi_-\rangle=R_v R_h|\Psi_+\rangle$. All gravity-only probabilities and reduced states then coincide, independently of entanglement. If the visible operation $R_v^{-1}$ is available conditionally on the minus path, the interference amplitude after this alignment is

```math
 \langle\Psi_+|R_h|\Psi_+\rangle
       =1-2\,\Pr_{\Psi_+}(R_h=-1).
 \tag{13}
```

No operation on the hidden field is required in that readout. The observable is the expectation of exchange, and one measures the modulus if no relative phase convention is controlled. Equality of gravitational marginal states is insufficient to force this modulus to one.

In the prescribed common-background calculation the plus path prepares the two hidden outputs in opposite orders from the two rates. Its hidden state is the product of the two six-mode outputs. The expectation of exchange therefore equals $V_6^2$. The unrounded bound of (8)–(9) gives $V_6^2<0.83$ for the parameters of §5. The numerical value is $0.75223793$. If a joint pure output were within norm $\varepsilon$ of this product with the other degrees of freedom factored out, the error in (13) would be at most $2\varepsilon$, by unitarity of $R_h$. No such approximation estimate for quantized gravity is assumed or established here.

Within the **classical background plus finite quantum expectations** prescription one may multiply both copies' covariance sources by a common small weight. At zero weight the oscillator transfer is the prescribed test. Near zero the momentum equations solve smoothly for the two velocities at fixed canonical data by their nonsingular derivative at zero weight. The expanding Friedmann root is regular, and the finite covariance equations depend smoothly on the weight. On the compact cycle continuous dependence preserves a strict gap in the two oscillator-output overlaps for sufficiently small positive weights. The return turn persists because $`y''(x_*)=-r_*\ne0`$. This is an assertion about conditional transfer functions with symmetric expectation sources. Semiclassical branch evolution alone does not construct a joint coherent state of gravity and both paths.

**Remaining physical requirements.** A visible swap alone need not commute with the interactions. Its implementation, timing, energy and record erasure require additional dynamics. The calculations above do not establish that a gravitationally constrained observer can prepare the required superposition, control the spatial modes and execute that operation. They identify which classical equality holds, how it can fail once stress is counted, and the extra symmetry under which the obstruction disappears.

## 8. A separate bound for the autonomous number experiment

There is also a way to let a scale factor respond to the **quantum** drive and keep the statistical inequalities of [Resonance §§3–6](Resonance.md). It costs a finite projection and a very small initial Hubble rate. It uses the single-quantum launch and position gate of that paper, separately from the displaced histories of §§1–7. The geometry need not be identical between candidate laws.

Use the units, notation $M=10^8$, $P_C$, $p,q$, $\lambda=M^{-1/2}$, $k_i$, $\Omega$, and the two four-mode candidates of Resonance. In this section $p,q$ are the canonical relative momentum and coordinate. Set $z=\log A$, $v_0=P_T/M$, $g(v)=\tfrac12\sum_i P_i^2/(1+b_i v^2)$ and $Z=\frac12\sum_iP_i^2$ with **all four** modes included. The Hamiltonian from the homogeneous volume and spatial gradient factors is

$$
 \mathcal H_z=e^{-3z}\left(\frac{P_C^2}{4M}+\frac{p^2}{2}\right)
     +e^{3z}\frac{\Omega^2 q^2}{2}
     +e^z\sum_i\frac{k_i^2 Q_i^2}{2}+R_z .
$$

For the approximate law $R_z=e^{-3z}g(e^{-3z}v_0)$. For the supremum version the same rescaling follows by changing the trial velocity to $e^{-3z}w$,

$$
 R_z=e^{-3z}\sup_w\left[g(e^{-3z}w)-M(w-v_0)^2/2\right].
$$

Here the full functions of momentum are formed **before** projection. On $z\ge0$, both obey a pointwise estimate
$|R_z-R_0|\le(9/2)z Z$.
Indeed $g\le Z$ and $|v g'(v)|\le Z/2$. In the supremum the change of the bracket at fixed trial $w$ is at most $3z Z/2$ and the optimized bracket lies in $[0,Z]$.

Take a common, fixed finite oscillator subspace for both candidates. It includes the relative levels through five, tensored with the span of hidden oscillator products through total excitation five in each of the three bases, the free and the two moving bases of Resonance. Larger finite spaces of regular vectors of the same product form work too. Let $\Pi$ be the orthogonal projection. Keep the entire continuous center momentum interval $|P_C-2M|\le1$ after launch. The read of the center position uses the ordinary Fourier-space position measurement on the state embedded in the full center space. Use the original relative number basis at readout, with fixed launch normalization.

### 8.1 Consistent homogeneous feedback within the projection

As an explicit additional law set $\mathcal K_z=\Pi\mathcal H_z\Pi$ and use

$$
 i\dot\psi=\mathcal K_z\psi,\qquad
 \dot z=H=\sqrt{\frac{8\pi G_{\rm N}}3
 \left(\rho_\Lambda+\frac{e^{-3z}}M\langle\psi,\mathcal K_z\psi\rangle\right)} .
 \tag{14}
$$

Here time is proper time and $\hbar=1$. This is the expanding Friedmann constraint with spatially averaged quantum energy. It retains only the homogeneous volume degree of freedom. It drops shear, metric fluctuations and local stress inhomogeneity. It is not a solution of the full quantum constraints. Use the explicit common product preparation of Resonance §5. The projection contains it. The initial energy is below $M+7$ in the units of that paper. Choose $G_{\rm N}>0$ small enough for $H(0)\le7\cdot10^{-18}$ under either candidate, using the same nonnegative $\rho_\Lambda$.

The bounded projected operators are locally Lipschitz in $z$ uniformly on the center band. The right sides of (14) give an ordinary locally unique evolution with conserved norm, since the center kinetic energy also bounds the radicand away from zero on bounded $z$ intervals. To control its duration, the absolute logarithmic-scale derivative of the total Hamiltonian as a quadratic form is at most $9\mathcal H_z$. For the supremum, the maximizing $w$ lies between zero and $v_0$ since projection to that interval can only improve the trial value. Hence at a maximizer

$$
 e^{-3z} g(e^{-3z}w)\le R_z+e^{-3z}M v_0^2/2 .
$$

Use $|v g'(v)|\le2g(v)$. The absolute derivative of $R_z$ is at most $9R_z+6e^{-3z}M v_0^2/2$. This also holds for the approximate law. The last kinetic term $M v_0^2/2=P_T^2/(2M)$ is bounded by the sum of the two visible kinetic energies before the volume factor. Differentiation of the remaining terms costs at most three times their own value. The bounds hold for one-sided slopes at competing maximizers by testing the two optimizing values in the two nearby objectives. Equivalently integrate the almost-everywhere bound on the locally Lipschitz multiplier. Projection preserves the form comparisons.

The Schrödinger contribution to the derivative of $\langle\mathcal K_z\rangle$ cancels. Therefore $\langle\mathcal K_z\rangle\le e^{9z}\langle\mathcal K_0\rangle$ and $H\le H(0)e^{3z}$. Until $z=0.01$ this is below $8\cdot10^{-18}$. Even through $`t_{\max}=18\pi\,10^4`$ that upper bound gives $z\le8\cdot10^{-18}t_{\max}<0.01$, closing the estimate and extending the solution through the required read window.

### 8.2 Why the number test survives

Use the finite reference columns $J_{\rm col}=E+\lambda S$ of Resonance §3. They lie in the chosen projection because $V$ there changes relative occupation by at most one and hidden occupation by at most two. Hence the projected static residual is the projection of the same residual, with no increase of its norm. Include the three inactive hidden vacua in A. Their unperturbed energy is a common phase in that candidate. Keep the full center phase, since position is measured.

Subtract only the scalar $M(e^{-3z}-1)$ from the difference of generators. On the whole center band $|P_C^2/(4M)-M|\le 1+1/(4M)$. On any normalized reference-support vector the norms of $p^2,\Omega^2 q^2$ are at most 29 each, and those of $P_i^2,k_i^2 Q_i^2$ are at most 17 each. In fact applying either scaled ladder sum twice through level five costs at most $4\cdot7$ times its squared ladder coefficient, with coefficients squared bounded by $\Omega/2$ and $9/16$ respectively. These bounds apply in the candidate's own moving basis on the support of $J_{\rm col}$, without assuming the same occupation bound for the entire projected Hilbert space.

Use $1-e^{-3z}\le3z$, $e^{3z}-1\le4z$, $e^z-1\le2z$ and the estimate on $R_z$ for $0\le z\le0.01$. The resulting norm on those normalized vectors is bounded by

```math
 z\left(4+\frac{3\cdot29}2+\frac{4\cdot29}2+4\cdot17+
                      \frac94\,4\cdot17\right)=326.5 z .
```

Since $`\|J_{\rm col}\|\le1+1.34\lambda`$, the extra residual on the columns is below $330z$ for $z>0$. For the actual solution trajectory of (14) use its prescribed function $z(t)$ in the propagator comparison. This is legitimate even though the trajectory was obtained by feedback. There is no comparison of two nonlinear solutions by a putative common unitary. Along that one trajectory the projected Hamiltonian generates a unitary propagator and the Duhamel column proof of Resonance §3 applies. The extra norm error, up to a common phase, is bounded by

```math
 \int_0^{t_{\max}}330 z(t)\,dt
 \le165(8\cdot10^{-18})t_{\max}^2<0.000423 .
```

With the companion's static evolution bound $0.00746$, the combined evolution error remains below $0.008$. The same launch vector comparison and position-gate inequalities therefore retain the conditional hit bounds **above 0.92 for A and below 0.011 for B** on the stated detuning interval. This statement is for the explicit common product preparation and the projected feedback law (14). It supplies a sufficient slow-expansion window for the long experiment. It does not show that faster expansion fails. No convergence of the nonlinear feedback equation as the oscillator projection is removed is used or proved.

**Replay.** Run `python gravity.py` with Python 3 and assertions enabled. The [transcript](gravity.txt) evaluates the inequalities, compares two integration step sizes, checks symplectic determinants and the return event, and checks both pressure formulas with rational derivatives at three couplings. The latter checks use common initial $H,\dot H$ values since their common $\dot H$ cancels. The arithmetic for §8 checks the additional error budget. The numerical propagation is for the common classical background in §§1–5.
