# The reader can leave a sound record

**R597 · Longitudinal pressure modes on each fixed R595 geometry**

[Reproduction](sound.py) · [Numbers](sound.txt) · [Material action](../Draft-R595/Material.md) · [Homogeneous comparison](../Draft-R596/Readout.md)

A cell pushes its neighbors as the material expands. In the model below that push leaves a record even if the final pressure is zero. Increasing the room's length at fixed transverse area suppresses the contribution of any one oscillator. The number of oscillators in a fixed wave number band increases just as fast.

**Test result.** In one explicit quadratic sound model the error in naming one of two preparations with equal prior probabilities is above $0.001$ even if **all other internal levels** are reported to the remaining cell. This includes the four-bit strategy. A separate product-channel test with the R596 nonlinear evolution gives an error above $0.00055$. These are lower bounds for the tested measurements. They do not exclude using other cells coherently, measuring the sound, changing the preparation, or encoding the answer differently.

**Scope.** Keep the six evolving geometries of R595 fixed in the perturbation calculation. The background includes the reader. Its perturbations here do not source a perturbed metric. This isolates one material mechanism omitted by the homogeneous projection. We derive the quadratic acoustic terms from the action and then quantize just a chosen band. We do not have an error estimate replacing the nonlinear local medium and Einstein constraints with this model. All probabilities below are conditional on this choice.

## 1. Longitudinal response from the action

Write $D=1/(a_1a_2a_3)$ for the background density ratio, $c=3/8$, $`f(D)=(D-c)_+^2`$, $m=999/1024$, $a=1/16$ and $e=m+a f$. A comoving label $s$ moves to $z=s+\xi(t,s)$ at fixed transverse coordinates. The rotation of the transverse metric leaves the spatial determinant independent of $z$. The pullback current gives
$$
 \gamma^{-1}=\sqrt{1-a_3^2\dot\xi^2},\qquad D_{\rm local}=\frac{D\gamma^{-1}}{1+\partial_s\xi}.
$$
The material energy term per unit label volume in the Lagrangian is $-\gamma^{-1}[m+(a+\eta(s)) f(D_{\rm local})]$, since $`n_* M=1`$. The internal kinetic term follows the labels and has no explicit displacement dependence in these coordinates. The internal level coefficient commutes with the internal Hamiltonian. Its comoving offset $\eta$ is fixed in a spectral sector.

Count $\xi,\dot\xi,\partial_s\xi,\eta$ as first-order deviations. In addition to the uniform and linear internal energy, the quadratic terms are

```math
 {\cal L}_2=\tfrac12 A\dot\xi^2-\tfrac12 B(\partial_s\xi)^2+
 \Gamma\eta\,\partial_s\xi,\qquad
 \Gamma=D f',\quad A=a_3^2(e+a\Gamma),\quad B=a(2\Gamma+D^2 f'').
```

The linear strain term integrates to zero by periodicity. This expansion uses the density correction $D[(\partial_s\xi)^2-a_3^2\dot\xi^2/2]$ at second order. Transverse displacements are unsourced in this sector because the transverse coordinates are cyclic, the metric is block diagonal and the forcing has only a longitudinal gradient. The physical squared sound speed $a_3^2 B/A$ agrees with the fixed-composition value in R595. At cutoff $f'$ vanishes but $f''$ jumps. Use the active branch up to the crossing and the pressureless branch after it. For a smooth small perturbation, the displaced crossing has width of first order since $\dot D\ne0$. The integrand from $f$ within that strip is of second order, so it adds no boundary impulse to the second variation of the action.

The pressure perturbation is $\delta p=D(\Gamma\eta-B\partial_s\xi)$. In these coordinates the Euler equation becomes
$$
 \partial_t(A\dot\xi)=B\partial_s^2\xi-\Gamma\partial_s\eta .
$$
At launch a unit offset gives pressure coefficient $5/4$. For normalized cosine offset $\zeta\sqrt2\cos(qs)$ choose displacement $Q\sqrt2\sin(qs)$. For the sine offset use minus cosine displacement. Each pair then has Hamiltonian per unit coordinate volume
$$
 H_q=\frac{P^2}{2A}+\frac{q^2B}{2}Q^2-q\Gamma\zeta Q,\qquad P=A\dot Q .
$$
The homogeneous pressure offset $q=0$ exerts no longitudinal force.

Let $u,v$ be the free displacements from unit initial position and unit initial momentum respectively. For unit source and zero initial conditions denote the displacement by $r$ and momentum by $p$. Define integrals to time $t$ by

```math
 L_1=q\int\Gamma u\,dt,\qquad L_2=q\int\Gamma v\,dt,\qquad
 \chi=q\int\Gamma r\,dt .
```

Variation of constants gives $r=vL_1-uL_2$, $p=A(\dot v L_1-\dot u L_2)$. The script checks both and the unit Wronskian in phase space. At the cutoff $P$ is continuous and the free pressureless continuation keeps it fixed. The remaining energy in the coherent shift is $p^2\zeta^2/(2A_f)$. It differs from the accumulated work $`\zeta^2\int q\Gamma p/A\,dt`$ because $A$ and $B$ also vary. The energy derivative includes $-\dot A P^2/(2A^2)+q^2\dot B Q^2/2$, with the potential energy change at the switch included. All energy figures refer to coordinate volume and exclude zero-point motion.

## 2. Normalization and what the sound remembers

Take torus length $2\pi L$ with positive integer $L$ and fixed transverse area. Use $100L$ slices of equal width and $10^4$ cells per slice. This sets $N=N_1 L$ with $N_1=10^6$. The uniform coordinate cell density is fixed as the length grows. The initial ensemble has the R595 rational midpoint weights on the 31 levels. Each centered offset $x_i$ has mean zero and variance $\nu\simeq0.000602786$. We use the **projection** of the comoving offsets onto the transverse average and the longitudinal band $1\le q=n/L\le4$. The source components for the two real oscillators are

```math
 (\zeta_{q,c},\zeta_{q,s})=\frac{\sqrt2\,W_q}{N}
 \sum_i x_i(\cos qs_i,\sin qs_i),\qquad
 W_q=\frac{\sin(\pi q/100)}{\pi q/100},
```

where $s_i$ is the slice center. The sinc factor integrates the constant cell value across the slice. Distinct modes here lie below the grid folding frequency. Each component has variance $\nu W_q^2/N$. In particular the launch pressure coefficient due to the levels alone has standard deviation $`(5/4)\sqrt{\nu/N}\,W_q`$.

The normalized Hamiltonian has quantum of action $h=\hbar/V_0=1/(N\Omega)$ with $\Omega=M/\hbar=320000000$ as in [R596](../Draft-R596/Canonical.md). Take independent launch ground states of the unforced oscillators, a preparation assumption. The covariance of $(Q,P)$ is $`(h/2)\,\mathrm{diag}(1/Z_q,Z_q)`$ where
$$
 Z_q=q\sqrt{A(0)B(0)}=q\sqrt{(69/64)(9/32)} .
$$
Free evolution takes $Q$ to $uQ+vP$ in the interaction picture. The two-time commutator is scalar. The conditional unitary after factoring out free propagation is therefore
$$
 \exp[i\zeta(L_1 Q+L_2 P)/h]\exp[i\chi\zeta^2/(2h)].
$$
For example the second term follows by multiplying ordered displacements and using the retarded kernel $v(t)u(s)-u(t)v(s)$ in the integral for $r(t)$. When $x$ at the selected cell changes to $x'$, the squared source difference summed over the sine and cosine is $2W_q^2(x-x')^2/N^2$. The Gaussian overlap of the displacements therefore multiplies the magnitude of the conditional one-cell coherence by
$$
 e^{-C(x-x')^2},\qquad
 C=\frac{\Omega}{2N}\sum_q W_q^2 g_q,\qquad
 g_q=L_1^2/Z_q+Z_q L_2^2.
$$
This holds for **every** string of other levels. The accompanying phase on a cell at $s_0$, up to constants independent of $x$, is
$$
 \phi(x)=\frac{\Omega}{N}\sum_q W_q^2\chi_q
 \left(x^2+2x\sum_{i\ne0}x_i\cos(q(s_i-s_0))\right).
$$
A message can help remove the phase. It does not restore coherence lost to inaccessible sound. The acoustic states continue to have the same inner products under any subsequent common free propagation.

## 3. Six histories and a volume test

The direct integration in [sound.py](sound.py) checks the actions against R595 and computes the following estimates. The last column uses two orders of Gauss–Legendre quadrature for the continuum limit. These displayed digits are floating-point estimates. The inequalities below use separate rational bounds.

| Gas bias | $p_f$ for $q=4$ | $\chi_4$ | $C$ for $L=1$ | $C$ as $L$ grows |
|---:|---:|---:|---:|---:|
| −1 | 0.535960 | 0.0104574 | 54.7963 | 41.1371 |
| −1/2 | 0.535977 | 0.0104580 | 54.7997 | 41.1397 |
| −1/3 | 0.535982 | 0.0104581 | 54.8008 | 41.1405 |
| 0 | 0.535994 | 0.0104585 | 54.8031 | 41.1422 |
| 1/2 | 0.536011 | 0.0104591 | 54.8065 | 41.1448 |
| 1 | 0.536028 | 0.0104597 | 54.8101 | 41.1475 |

The limit is $\Omega/(2N_1)$ times $`\int_1^4 W_q^2 g_q\,dq`$ by continuous dependence on frequency. A fixed number of oscillators with bounded $q$ contributes only $O(1/N)$. In this band there are $3L+1$ positive frequencies. Increasing transverse area instead, at fixed density and length, dilutes the projection onto modes uniform across that area. No conclusion follows here for a three-dimensional bath, for increasingly sparse material or for a different microscopic cell profile.

## 4. A finite floor

The [R595 intervals](../Draft-R595/fluid.txt) put all write times below $T=0.404$. The longitudinal expansion $B_3$ remains positive. At zero its derivative in the R595 equation is positive because longitudinal Ricci is nonpositive, the reader and massive gas have positive stress trace and pressure is nonnegative. Hence $A\ge m$. Also $B\le B_0=9/32$ and $\theta\le\theta_0=27/8$ by Raychaudhuri. Thus $D\ge e^{-\theta_0t}$, so

```math
 \int_0^{t_f}\Gamma\,dt\ge\int_0^{\log(1/c)/\theta_0}
 2 e^{-\theta_0 t}(e^{-\theta_0t}-c)\,dt=(1-c)^2/\theta_0=25/216.
```

On every subinterval the free phase-space propagator has both diagonal entries between $b=1-16B_0 T^2/(2m)>0.62$ and one. Its upper-right entry lies between zero and the elapsed time divided by $m$. To see this, start with unit displacement and zero momentum. Until a first zero the displacement decreases and the momentum magnitude is at most $q^2B_0$ times elapsed time. A second integration excludes such a zero. Starting with unit momentum, apply the same argument to the decreasing momentum while the displacement grows at most linearly. This also gives $u(t)\ge1-q^2 B_0 t^2/(2m)$.

It follows that $L_1,p_f\ge q b(25/216)$. Since $W_q>0.997$, $Z_q/q<0.551$ and $7.5 L\le\sum_q q\le10L$, the coherence coefficient exceeds **11** in every case. With any diagonal phase correction and the full level string available, failure against the ideal one-cell waveform is at least
$$
 \mathbb E[1-e^{-11(x-x')^2}]\ge
 \frac{22\nu}{1+44\max |x|^2}>0.0116
$$
for independent draws $x,x'$. This is a waveform statement. A decision bound for arbitrary measurements needs the argument below.

The expected final kinetic energy of the coherent displacements per launch volume is $\sum_q \nu W_q^2 p_f(q)^2/(N A_f)$. From $|\dot a_3/a_3|\le\theta$ by the constraint, $a_3(t_f)^{-1}\ge c$. With $p_f\le q T(5/4)$ and $7.5L\le\sum q^2\le64L$, the mean is between $3\cdot10^{-12}$ and $1.1\cdot10^{-8}$ for all lengths. The $L=1$ estimates are near $1.71\cdot10^{-10}$. These are energies of the modeled shifts only. Small energy alone cannot justify ignoring their phase information.

## 5. A bound for every remaining one-cell measurement

Take the closest action pair $\beta=-1/2,-1/3$. Keep the conditional phase as well as the damping. The following argument allows the receiver to measure all other cells in the level basis and select **any** POVM on the remaining cell depending on the string. The string itself has the same probabilities in both cases. Measuring the other cells coherently or accessing sound modes is outside this comparison.

### Response estimates

For these histories the [interval checks](sound.txt) give
$$
 \int\Gamma<0.143,\qquad\int t\Gamma<0.0145,\qquad
 \int|\Delta\Gamma|<1.5\cdot10^{-6},\quad
 \int|\Delta B|<3.4\cdot10^{-7},\quad
 \int|\Delta(1/A)|<2.7\cdot10^{-5}.
$$
Use the active background continued up to $T$, the positive-part $\Gamma$, $A$ as above, and the auxiliary continuation $B=(2\Gamma+2D^2)/16$. The latter simply continues a positive spring after forcing ends. This does not alter $L_1,L_2,\chi$ because the outer integrands vanish after the cutoff. It is used solely to compare the two trajectories on a common time interval.

The script uses the R595 interval Taylor algorithm on 52 slabs of length $1/128$ through order ten. It subtracts the two density and inverse longitudinal scale Taylor polynomials coefficient by coefficient before interval evaluation. For upper bounds $d,w$ on $D,a_3^{-1}$ and differences $\delta_D,\delta_w$ on a slab it uses
$$
 g=(4d-2c)\delta_D,\quad
 |\Delta\Gamma|\le g,\quad
 |\Delta B|\le a(2g+4d\delta_D),\quad
 |\Delta(1/A)|\le \frac{2w\delta_w}{m}+\frac{a w^2}{m^2}(g+2(d-c)\delta_D).
$$
Here the computed $d$ exceeds $c$ on each slab. The positive part is Lipschitz across the junction. Integration over the entire last slab only enlarges the upper bounds.

Use $L_1/q\ge25/216-16 B_0 T(0.0145)/(2m)$, $L_1/q\le0.143$, $L_2/q\le0.0145/m$ to get $`22<C<63`$. Put $`P_*=4(0.143)`$, $`R_*=TP_*/m`$. These bound $|p|,|r|$ by the propagator estimates. The difference equation has forcing $`(\Delta(1/A)p,\ q\Delta\Gamma-q^2\Delta B\,r)`$ evaluated on the other solution. Hence

```math
 \sup|\Delta r|\le P_*\int|\Delta(1/A)|+
 (T/m)\left(4\int|\Delta\Gamma|+16R_*\int|\Delta B|\right).
```

Substitution in $`|\Delta\chi|\le4(R_*\int|\Delta\Gamma|+0.143\sup|\Delta r|)`$ gives $|\Delta\chi|<1.5\cdot10^{-5}$ throughout the band.

### Distinguishability

In a fixed spectator string write the phase difference between the two branches as $\omega x+s x^2+y x$, where $|\omega|=\Omega|\Delta S|$ and $s,y$ come from $\Delta\phi$. With $d_\chi=\sup|\Delta\chi|$ we have

```math
 |s|\le4\Omega d_\chi/N_1,\qquad
 \mathbb E y=0,\qquad
 \mathbb E y^2\le 2\Omega^2\nu\,4d_\chi^2/N_1 .
```

The variance bound uses independence of the offsets. In the sum of squared cosine kernels, include the omitted cell as another nonnegative term and then use discrete orthogonality. There are at most $4L$ frequencies. These estimates allow the optional addition of the R596 homogeneous **quadratic** coherence channel. It adds at most $504/N$ to each $C$ and at most $14/N$ to $|s|$ by the [R596 enclosures](../Draft-R596/bounds.txt). Its additional linear term has variance at most $4\cdot14^2\nu/N$. Even doubling the sum of the two variance bounds to allow correlation gives

```math
 |s|+\mathbb E y^2/2<1,\qquad 44<c_*=C_1+C_2<127 .
```

For a given spectator string the two remaining density matrices have diagonal entries $p_x$ and off-diagonal entries $\sqrt{p_xp_{x'}}$ multiplied by their respective phases and Gaussian damping. Their product trace uses $`e^{-c_*(x-x')^2}`$. Expand this as $`e^{-c_*x^2} e^{-c_*x'^2}\sum_{j\ge0}(2c_*xx')^j/j!`$. Each term in the trace is a nonnegative squared modulus times its coefficient. Keeping just $j=1$ and using Jensen over the strings gives

```math
 \mathbb E\,\mathrm{tr}(\rho_1\rho_2)\ \ge\
 2c_*\left|\sum_x p_x x e^{i\omega x}
   e^{-c_*x^2+isx^2}\mathbb E e^{iyx}\right|^2 .
```

The undamped numerator $|\sum p_x x e^{i\omega x}|$ exceeds $0.00789$ by the R595 interval sine routine. The change in magnitude is bounded by $`(c_*+1)\mathbb E|x|^3`$ by the triangle inequality and $|e^{iu}-1-iu|\le u^2/2$. The third absolute moment is below $0.000022$. Therefore the trace average is at least

```math
 2c_*[0.00789-0.000022(c_*+1)]^2>0.004 .
```

The bracket stays positive and the expression has no interior minimum on $[44,127]$.

For either decision effect $E$ split $\sqrt{\rho_1}\sqrt{\rho_2}$ using $E+(I-E)$. Hilbert–Schmidt submultiplicativity with one operator norm bounded by one gives
$$
 \sqrt{\mathrm{tr}(\rho_1\rho_2)}
 \le \sqrt{\mathrm{tr}(\rho_1 E)}+\sqrt{\mathrm{tr}(\rho_2(I-E))}.
$$
Choosing $E$ to report the second hypothesis shows that binary error at equal priors is at least a quarter of the trace overlap. This remains true after averaging over strings. Consequently **the pair error exceeds $0.001$**. The worst error across six labels is at least the binary error, since outputs can always be grouped into a binary decision.

### What can and cannot be combined

One further test composes the prescribed acoustic channel for each case with the [R596 nonlinear channel](../Draft-R596/Nonlinear.md). For each of the two inputs separately, append the same acoustic isometry to its nonlinear and tangent outputs. It preserves the R596 joint norm distance $<8/\sqrt N$. The tangent product obeys the preceding lower bound. The square root of the pair error is a norm on the equally weighted direct sum after applying the error effects. Thus the nonlinear product has pair error greater than $(\sqrt{0.001}-8/\sqrt N)^2>0.00055$ for all $N=10^6 L$. The numerical checks invoke the R596 norm estimate as an input.

This is a **conditional product-channel stress test**. The six acoustic propagators use corresponding prescribed backgrounds. Composing them in this way does not derive one joint inhomogeneous dynamics for superposed geometries. A treatment including metric perturbations, the associated constraint adjustment, nonlinear acoustic terms, spatial correlations and additional modes could change the bound. The conclusion is that even the full level-sum report cannot by itself guarantee the homogeneous performance once this type of material record is allowed.
