# Two wave fields suffice if the geometry can respond

**R50 · Classical Einstein evolution and a finite interval of charge transfer**  
[Constants and independent numerical evolution](check.py) · [Output](results.txt)

An expanding homogeneous metric can accommodate a charge wave without matching three directions. A sine and cosine on **one** axis already work. Their net momentum vanishes at every point. Their spatial stress is directional and drives the shear of the metric. We solve for that shear together with the waves.

For the specified range of initial shapes, velocities and energies, the signed excess in a chosen region ends with **opposite sign and at least 40% of its initial magnitude** by the time volume doubles. This includes a two-field solution, the earlier matched six-field solution and unequal powers along different axes. Stretching the first direction by a factor of four at fixed volume can instead keep the original sign. No test here assumes the observed universe is a torus.

## 1. The local equations and a regional reading

Use signature $-+++$, $c=\hbar=1$ and $G_{\mu\nu}+\Lambda g_{\mu\nu}=T_{\mu\nu}/(2K)$, with $K>0$, $\Lambda=3H_0^2$, $H_0>0$. Work on a torus with unit coordinate periods in proper time $\tau$,

```math
 ds^2=-d\tau^2+\sum_{i=1}^3 a_i^2\,dx_i^2,\qquad
 a_i=\ell_0 e^{\alpha+\beta_i},\qquad \sum_i\beta_i=0,\qquad
 V=\ell_0^3 e^{3\alpha},\qquad z=e^{-3\alpha}.
```

Here $\ell_0$ is the initial geometric mean length. Write $h=\dot\alpha/H_0$, $s_i=\dot\beta_i/H_0$ and $S=\sum_i s_i^2/6$. Dots denote proper-time derivatives. Primes below denote $d/d\alpha$.

Use a comoving fluid with proper number density $n=K H_0 z$, total charge $N=K H_0\ell_0^3$ and rest energy density $6KH_0^2(2z+z^2/2)$. Its pressure is $6KH_0^2 z^2/2$ by $p=n\rho_n-\rho$. Add a spatially uniform free scalar $\theta$ with Lagrangian $-F^2(\nabla\theta)^2/2$, $F^2=K/24$. Its conserved momentum is $k=F^2 V\dot\theta=Nx$ at a fixed mean fraction $x$. The scalar energy density and pressure are both $6KH_0^2\cdot2x^2z^2$. The fluid equations are satisfied by the comoving geodesic flow, conservation of $nV$ and spatial uniformity of pressure. Thus the squared expansion rate contributed by these sources and the vacuum in the absence of shear and waves is
$$
 h_m^2=1+2z+c_x z^2,\qquad c_x=\tfrac12+2x^2.
$$
These are the R49 matter assumptions with the two-current coefficient set to one. Integer charges are optional for this classical argument.

On each active axis add two independent free scalars with coefficient $F^2$,
$$
 \chi_{i,c}=A_i(\tau)\cos(2\pi x_i),\qquad
 \chi_{i,s}=A_i(\tau)\sin(2\pi x_i),\qquad
 \omega_i=\frac{2\pi}{a_i},\qquad
 \ddot A_i+3H_0h\dot A_i+\omega_i^2 A_i=0.
$$
Inactive pairs can be omitted. Periodic real lifts give zero-winding solutions for compact phases. These are exact local wave equations on the metric above. The damping uses the mean expansion because the kinetic term is proportional to $V$.

Let the measured current be $j_{\rm lab}^\mu=-F^2\nabla^\mu(\theta+\chi_{1,c})$ in physical charge units. This assignment of a material label to a specific pair is an input. The uniform scalar alone exhibits no transfer. Put $\Pi_i=F^2 V\dot A_i$. Then

```math
 V j_{\rm lab}^0=k+\Pi_1\cos(2\pi x_1),\quad
 \int Vj_{\rm lab}^0\cos(2\pi x_1)\,d^3x=\frac{\Pi_1}{2},\qquad
 Q_{\rm positive\ lobe}-Q_{\rm negative\ lobe}=\frac{2\Pi_1}{\pi}.
```

The lobes are fixed by the sign of the coordinate cosine. The charge difference changes by flux through the cuts, as follows directly from $\dot\Pi_1=-F^2 V\omega_1^2 A_1$. The total remains $k$. A comoving probe at the antinode $x_1=0$ could read the same sign from $j_{\rm lab}^0/n-x=\Pi_1/N$ given the reference fraction. Volume doubling corresponds to halving the local fluid density. These identities assume access to the currents and do not include a detector interaction.

## 2. Why the metric is consistent

Write the wave kinetic and gradient energies in units of $6KH_0^2$,
$$
 T_i=\frac{\dot A_i^2}{288 H_0^2},\qquad
 G_i=\frac{\omega_i^2 A_i^2}{288 H_0^2},\qquad
 T=\sum_i T_i,\quad G=\sum_i G_i .
$$
For each pair the mixed time-space products cancel pointwise. The normalized stress in an orthonormal frame has density $T+G$ and directional pressures $T-G+2G_i$. There are no off-diagonal stresses. The mean pressure is $T-G/3$. Unequal gradients generally require anisotropic expansion.

For this diagonal Bianchi I metric $`G_{00}=\sum_{i<j}H_iH_j`$ and $`R^i{}_i=\dot H_i+3H_0 h H_i`$ with $H_i=H_0(h+s_i)$ and no sum. Thus the time-time constraint and traceless spatial equations are
$$
 \boxed{h^2=h_m^2+T+G+S,\qquad
 s_i'=-3s_i+\frac{6G_i-2G}{h},\qquad \beta_i'=s_i/h .}
$$
All momentum constraints vanish. These are the usual Bianchi I shear equations with a specified scalar source. For general background conventions see [Bittencourt, Gomes and Klippert](https://arxiv.org/abs/1610.00020) and [Adam and collaborators, section 2](https://arxiv.org/abs/2411.08560).

**A cancellation controls the nonlinear system.** Define $D=T+G+S$. The oscillator equation and $\dot\omega_i=-H_i\omega_i$ imply
$$
 (T+G)'=-6T-2G-\frac2h\sum_i s_iG_i,\qquad
 S'=-6S+\frac2h\sum_i s_iG_i .
$$
The two exchange terms cancel exactly. Differentiating the constraint gives the remaining trace equation $h'=-(3z+3c_xz^2+3T+G+3S)/h$. In particular
$$
 D'=-2D-4(T+S),\qquad
 D_0 e^{-6\alpha}\le D\le D_0 e^{-2\alpha}.
$$
Here $D_0=D(0)$. On the expanding branch $h\ge1$. For finite $\alpha\ge0$ these bounds control velocities and shear, hence the shape variables and amplitudes by integration. The smooth ordinary differential equations thus continue on every finite positive interval. This gives a family solving the Einstein and matter equations before spatial averaging. It makes no stability claim for modes outside this family.

The shear source satisfies $|6G_i-2G|\le4D$. Integrating the shear equation and bounding $1/h$ by one gives
$$
 |s_i|\le |s_i(0)| e^{-3\alpha}+4D_0(e^{-2\alpha}-e^{-3\alpha}),
$$

```math
 \int_0^\alpha |\beta_i'|\,dt\le
 B_i(\alpha)=\frac{|s_i(0)|}{3}(1-e^{-3\alpha})
 +4D_0\left[\frac{1-e^{-2\alpha}}2-\frac{1-e^{-3\alpha}}3\right].
```

The integration variable $t$ here is log scale. This controls the path length of the shape change, including any reversals.

## 3. A finite range with guaranteed reversal

Set $\alpha_f=\log(2)/3$, $z_f=1/2$. Fix the initial mean length using

```math
 w=\frac{2\pi}{H_0\ell_0}=
 \frac{\pi}{\int_{2^{-1/3}}^1 (1+t^3)^{-1}\,dt}\simeq26.17703 .
```

This is the R49 calibration. It fixes $K/H_0^2=N(w/2\pi)^3$ when $N$ is given. The reference $h_c=1+z$ has integrated frequency
$`\int_0^{\alpha_f}\nu_c\,d\alpha=\pi`$, $\nu_c=w e^{-\alpha}/h_c$, by $t=e^{-\alpha}$. The actual geometry is evolved with the constraint above.

On the first axis introduce the two quadratures and a continuous phase of a nonzero wave,

```math
 X=\sqrt{F^2 V\omega_1}\, A_1=R\sin\vartheta,\qquad
 P=\Pi_1/\sqrt{F^2 V\omega_1}=R\cos\vartheta.
```

Differentiating them gives

```math
 \begin{aligned}
 X'&=dX+\nu P,\qquad P'=-\nu X-dP,\\
 \nu&=\omega_1/(H_0h),\qquad d=1-\beta_1'/2,\\
 \vartheta'&=\nu+d\sin(2\vartheta),\qquad R'/R=-d\cos(2\vartheta).
 \end{aligned}
```

The last two equalities are exact along the coupled solution. In particular $`\int_0^{\alpha_f}|d|\,d\alpha\le\alpha_f+B_1(\alpha_f)/2`$.

Assume trace-free initial shapes and shears and the bounds
$$
 |\beta_i(0)|\le0.15,\quad |s_i(0)|\le0.2,\quad
 0.4\le x\le0.6,\quad D_0\le0.05,\quad
 R(0)>0,\quad |\vartheta(0)|\le0.15 .
$$
The wave energies and starting phases on the other axes are arbitrary within this budget. Initially $h$ is fixed by the positive constraint. Dropping both transverse pairs is allowed. All axes expand on this interval since $|s_i|\le2\sqrt S$ by tracelessness and $h\ge1$.

Write $B=B_1(\alpha_f)$. The estimates give $B<0.0371$ and $|\beta_1|\le0.15+B$. By the constraint
$$
 \frac{h^2}{h_c^2}=1+\frac{(2x^2-1/2)z^2+D}{(1+z)^2}
 \in[0.955,1.07] .
$$
Indeed $z^2/(1+z)^2\le1/4$ and $z^{2/3}/(1+z)^2$ is largest at $z=1/2$ on this interval. Consequently
$$
 0.8<\nu/\nu_c=e^{-\beta_1}h_c/h<1.234,\quad
 |\vartheta_f-\pi|\le0.15+0.234\pi+\alpha_f+B/2<1.1351 .
$$
Finally the momentum scale $\sqrt{V\omega_1}$ grows by $e^{\alpha_f-(\beta_1(\alpha_f)-\beta_1(0))/2}$. Combining it with $R_f/R_0\ge e^{-\alpha_f-B/2}$ and $0<\cos\vartheta(0)\le1$ gives
$$
 \boxed{\displaystyle \frac{\Pi_1(\alpha_f)}{\Pi_1(0)}
 \le-e^{-B}\cos(1.1351)<-0.40 .}
$$

Both $j_{\rm lab}$ and its complement in the total fluid current are future timelike at every position iff $F^2 V\sqrt{\dot A_1^2+\omega_1^2 A_1^2}<\min(k,N-k)$. This follows by extremizing a linear combination of sine and cosine. Divided by $N$, the left side is $\sqrt{(T_1+G_1)/2}/z\le e^{2\alpha}\sqrt{D_0/2}<0.252$ throughout transfer. The interpretation as a positive local species fraction is thus consistent on this interval.

## 4. How much do the four omitted fields matter?

Use $N=10^{12}$, $x=1/2$, and zero initial shear and shape. Set $X(0)=0$, $P(0)=4/\sqrt3$ on the first axis. Compare two fully coupled classical solutions. In one use only this pair. In the other use the same quadratures in both additional pairs. By symmetry the latter remains exactly isotropic. It has the classical initial means of the R49 collective coordinates $\sqrt3 X,\sqrt3 P$. The initial normalized wave contribution per pair follows from $\omega_1(X^2+P^2)/2$ for its total energy,

```math
 D_*=\frac{4w}{9N}<1.423\cdot10^{-11}.
```

Here $w<32$ since the frequency integral exceeds $0.1$. The one-pair solution has $`D_0=D_*`$ and $`0\le\beta_1\le B<0.074D_*`$. The sign of $\beta_1$ follows from its nonnegative shear source $4G_1$. The matched solution has $`D_0=3D_*`$ and $B=0$ by symmetry, using zero in place of the general upper estimate.

To bound their difference, compare each with the same linear reference obtained by setting $d=1$, $\nu=\nu_c$ in the two quadrature equations. For both solutions,
$$
 0\le1-\nu/\nu_c\le B+0.141 D_0 .
$$
This uses $1-1/\sqrt{1+r}\le r/2$ for $r\ge0$ and $D/h_c^2<0.281D_0$ when $D_0>0$. The skew rotation part of the quadrature equation does not increase the Euclidean norm. Its symmetric part has norm $|d|$. Variation of constants therefore bounds the final quadrature discrepancy divided by initial norm by
$$
 e^{\alpha_f+B/2}\left[\pi(B+0.141D_0)+B/2\right].
$$
The coefficient functions are evaluated along the actual trajectory, so this comparison needs no linearization of Einstein's equations. Including the change in the final momentum scale gives a bound on the physical momentum error relative to $\Pi_1(0)$ of

```math
 e^{2\alpha_f}\left[e^{B/2}-1+e^B\{\pi(B+0.141D_0)+B/2\}\right].
```

The sum for the two solutions is below $4.7\cdot10^{-11}$. Thus deleting the four transverse fields in this test changes the final regional excess by less than that fraction of the launch value. The initial constrained mean expansion rates differ because the initial wave energies differ. No statement about deleting quantum modes or transferring the R49 quantum probability estimate follows.

## 5. A control that loses the reversal

Keep the one-pair test, the initial physical charge momentum and the initial volume fixed. Start instead with $\beta_1=\log4$, $\beta_2=\beta_3=-\log2$. All initial amplitudes vanish, so initial wave energy, mean expansion and shear are unchanged. The initial wavelength on the first axis is four times longer. The same upper estimate $`B<0.074D_*`$ applies. The subsequent shear increases $\beta_1$, and $h\ge h_c$. Hence $\nu\le\nu_c/4$ and
$$
 |\vartheta_f|\le\pi/4+\alpha_f+B/2,\qquad
 \Pi_1(\alpha_f)/\Pi_1(0)>0.52 .
$$
A mean volume and a launch rate alone cannot set the sign. The wavelength relative to the expansion history is essential.

## 6. Can the readings meet?

Take the range in section 3 and continue the same expanding solution. A comoving reader needs time to gather fresh records from different positions. The bounds above give, for every $\alpha\ge\alpha_f$,
$$
 |\beta_i|\le0.15+0.2/3+2D_0/3\le0.25,\qquad
 h^2\le 2+1.22/4+0.05<1.54^2 .
$$
Along any straight coordinate direction of unit Euclidean length, a causal signal can traverse at least the following coordinate length during one further unit of log scale, allowing steering or relays,

```math
 \frac{w}{2\pi}\int_{\alpha_f}^{\alpha_f+1}
 \frac{e^{-\alpha-0.25}}{1.54}\,d\alpha
 >\frac{0.77\cdot0.79\cdot0.63}{0.28\cdot1.54}
 >\sqrt3/2 .
```

Here $w/(2\pi)>1/0.28$ from the calibration integral, which is below $0.21/1.5$. The farthest coordinate separation on the unit torus is $\sqrt3/2$. Thus every point can signal a chosen reader by this finite time. For $D_0\le0.002$ the timelike bound from section 3 remains valid through this collection interval too. At larger amplitudes the continuation only needs the actual fluid and signed scalar fields. This estimate concerns causal paths. It does not supply information capacity, signal energy or the apparatus that stores and relays the readings. A torus enlarged by tiling many identical waves would require a new access analysis.

## 7. What is still special?

The sine and cosine within each active axis have exactly matched amplitudes. For a single unpaired standing wave $A\cos(2\pi x_1)$ the mixed stress is proportional to $-\omega_1 A\dot A\sin(2\pi x_1)\cos(2\pi x_1)$. Generically it violates the local momentum constraint of this diagonal Bianchi I metric. Even at a turning point its directional stress varies in space. An amplitude mismatch within a pair reintroduces these residuals.

More generally at a given time take equal-coefficient scalar lifts on the first coordinate harmonics, with field vector $\sum_i M_i(\cos 2\pi x_i,\sin 2\pi x_i)^T$ and no other anisotropic source. Vanishing off-diagonal stress requires $M_i^T M_j=0$ for $i\ne j$ because the sine-cosine arguments vary independently. Uniformity of the directional pressure differences forces $|M_i t_i|^2$ independent of its own argument for each $t_i=(-\sin 2\pi x_i,\cos 2\pi x_i)^T$. Thus $M_i^T M_i$ is a scalar multiple of the identity. Each active axis requires two real field directions on any slice with nonzero amplitude, with no requirement that the three axis powers agree. Two real directions suffice for a single active axis. This count is specific to these harmonics and the stated sources.

**The proved range is a family of exact nonlinear solutions with a homogeneous anisotropic metric.** General inhomogeneous perturbations, quantum geometry, localized readout backreaction, field orientation errors and disturbance by the observer remain open. Reversing the sign of the first pair's two fields together even leaves its stress unchanged, so the metric by itself cannot identify the charge sign.

## 8. Reproduction

Run `python check.py` without optimized mode. The script uses the standard library. It checks rational inequalities for the constants above, then evolves the trace equation independently of the constraint used to set the initial $h$. The numerical diagnostic halves the step from 256 to 512 steps. The [recorded output](results.txt) gives final signed ratios close to $-1.25976$ for both small-amplitude geometries, $-0.96589$ and $-1.08678$ in two higher-energy examples, and $+0.65691$ in the stretched control. These integrations are checks of the calculation. The inequalities in sections 2–6 carry the guarantees.
