[All studies](../../ORDER.md) · [Original source](../../collection/Flow/History.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Which parts of the early history does a later slice need?

[Guide](README.md) · [Evolution](../Departure/Evolution.md) · [Early limit](../Departure/Memory.md) · [Initial basis](../../collection/Flow/basis.py) · [Calculation](../../collection/Flow/history.py) · [Output](../../collection/Flow/history.txt)

**A late slice can encode much of the earlier evolution with seven correlated quantities.** In this example all seven are fixed by evolving just six wavenumbers from $Y_0=10^6$ to $Y=10600$, then interpolating with waves of six travel distances. No galaxy or microwave data enter this construction. At 30 test frequencies the largest change in three radiation responses near recombination is below **0.85%** of their respective peak amplitudes. At the eight frequencies of the galaxy comparison the change in late density and velocity power stays below **1.06%**. These comparisons are to the specified earlier calculation.

The remaining discrepancy mostly comes from discarding the higher angular moments of freely travelling radiation. A small error in a few radiation variables can still matter in a projected sky test. The result supplies a quantitative model of correlations that a later preparation would need. It uses an earlier history to obtain them and leaves their ultimate origin open.

## 1. Split the initial data without changing the constraints

Use the [adjusted variables, expansion and calibration of Chapter 35](../Departure/Evolution.md). The present spatial wavenumber is $b$ per ruler. Write $g_j,\nu_j,E_j$ for photon intensity, neutrino intensity and internal electric polarization in the normalized angular basis. At $Y=10600$ define

$$
 W_b=3BY,\quad W_g=4GY^2,\quad W_p=W_b+W_g,\quad
 W_c=3C_0Y,\quad W_n=4NY^2,\quad J=W_p+W_c+W_n,
$$
$$
 H=\sqrt{A/Y^2+CY+RY^2}.
$$

Here $C_0=C-B$ is the cold coefficient and $H$ in this note is the conformal expansion rate in ruler units. The weights are proportional to the species enthalpies. For unit initial $\zeta_L$ put

```math
 z_g=g_0-P,\quad z_b=\delta_b/3-P,\quad
 z_c=\delta_c/3-P,\quad z_n=\nu_0-P,\quad
 V_g=\sqrt3\,g_1,\quad V_n=\sqrt3\,\nu_1 .
```

Use $z_p=(W_g z_g+W_b z_b)/W_p$ and $V_p$ with the same weights, retaining both baryon and photon contributions even in imperfect tight coupling. Write $z,V$ for the averages of $p,c,n$ with weights $W_p,W_c,W_n$. Put $\epsilon_j=z_j-z$ and $v_j=V_j-V$. The seven numbers in [basis order](../../collection/Flow/basis.py) are

$$
 a(b)=(z,\ v_p,\ v_c,\ V,\ \epsilon_p,\ \epsilon_c,\ q),\qquad q=\nu_2.
$$

Differences of the $z_j$ measure relative number or entropy perturbations. The two omitted offsets follow from

$$
 v_n=-\frac{W_p v_p+W_c v_c}{W_n},\qquad
 \epsilon_n=-\frac{W_p\epsilon_p+W_c\epsilon_c}{W_n}.
$$

The adjusted momentum is $JV/2$. The energy constraint reduces to
$2b^2P+3J(P+z)+3HJV/b=0$. Thus **every** choice of the seven coefficients has the unique constrained potential

$$
 \boxed{P=-\frac{3J(z+HV/b)}{2b^2+3J}.} \tag{1}
$$

The momentum equation fixes $P'=JV/(2b)-HF$. The stress equation fixes $F$ from $P$ and the photon and neutrino quadrupoles as in [Evolution §3](../Departure/Evolution.md). A nonzero $V$ generally changes the local expansion. Holding it spatially constant while retaining arbitrary total momentum would violate this prescription.

To reconstruct, set $z_j=z+\epsilon_j$ and $V_j=V+v_j$. Use the plasma values for both photons and baryons, invert the definitions above, set $\nu_2=q$ and set all remaining perturbations to zero. In particular the reduced state has no independent marker displacement or rate. Applying the split again gives the same seven numbers. This is an exact linear projection on the constraint surface.

**What was removed?** The general constraint-compatible remainder is the plasma slip $V_g-V_b$, internal entropy $z_g-z_b$, photon moments $g_{j\ge2}$, polarization $E_{j\ge2}$, neutrino moments $\nu_{j\ge3}$ and the adjusted system's independent marker data $r,r'$. To restore a difference $s=V_g-V_b$, add $W_b s/W_p$ to the common plasma velocity for photons and subtract $W_g s/W_p$ for baryons. The same operation restores the entropy difference. This keeps both means fixed. Higher moments and marker data leave (1) intact, although their subsequent evolution can change the observed sky. This decomposition assumes the adjusted variables throughout.

## 2. Construct one coherent state from six earlier modes

Start with [the common motionless, isotropic seed](../Imprint/Seed.md) at $Y_0=10^6$. The evolution, including scattering and polarization, is [the earlier numerical system](../../collection/Departure/evolve.py). At the later slice the common curvature, compensated velocities, entropy differences and quadrupole are tied to one spatial input. The covariance at fixed frequency is proportional to $a(b)a(b)^t$ for a random input with one scalar amplitude. Treating the seven components as independent powers would erase these correlations.

For example, at $b=14$ in the direct history $V=0.01387$, yet $v_c=-0.92905$, $v_p=0.09011$. The total motion almost cancels while cold matter still moves substantially relative to the plasma. At $b=30$ the cold and plasma curvature offsets are $2.7333$ and $-0.7148$. A single common velocity or a single change in initial density cannot reproduce these states.

We use a short trigonometric interpolation of the state. Define

$$
 h(y)=\frac{2}{y(\sqrt{R+C/y}+\sqrt R)},\qquad
 \chi=h(Y)-h(Y_0)=0.272561618\ldots .
$$

This is the conformal light distance in rulers with $A$ omitted only in the distance used to set the interpolation grid. Put $m=6$, $b_{\max}=40$ and for $j=0,\ldots,m-1$ take

$$
 \theta_j=\frac{(j+1/2)\pi}{2m},\qquad
 b_j=b_{\max}\cos\theta_j,\qquad u_j=\chi\sin\theta_j .
$$

The squared frequencies are Chebyshev nodes in $[0,b_{\max}^2]$. The distances use the same set of fractions in reverse order. At the six $b_j$ integrate the original system without artificial angular damping up to $Y$ and extract $a(b_j)$. Determine the rows $A_j,C_j$ by solving two six-dimensional linear systems to interpolate

```math
 \begin{aligned}
 (z,\epsilon_p,\epsilon_c,q)(b)
    &=(1,0,0,0)+\sum_j[\cos(bu_j)-1] A_j,\\
 (v_p,v_c,V)(b)&=\sum_j\sin(bu_j) C_j .
 \end{aligned} \tag{2}
```

The parity keeps velocities odd and scalar loads even as functions of signed frequency. The formal value at zero preserves the common load. At $b>0$ equation (1) then closes the state. The [table](../../collection/Flow/history.txt) gives all distances and 42 real coefficients. They are simulation outputs, with no fitted sky parameters. The grid and six-function size were chosen to obtain an accurate approximation in this band. No assertion of uniqueness or of optimality among all possible functions is needed.

| Number of distances | Largest absolute error among the seven components |
|---:|---:|
| 3 | 1.35 |
| 4 | 0.479 |
| 5 | 0.0238 |
| 6 | 0.000228 |
| 7 | 0.0000243 |

The reference values use independent integrations at $b=1,2,\ldots,40$. Six is the smallest of these tested sizes below 0.001. The solution need not have exactly these six scales. The rule interpolates continuous frequency labels, as in [the previous sky calculation](../Departure/Evolution.md). On the sphere it is evaluated at $b=\sqrt{w n(n+2)}$ with $n\ge2$. This is a sampled accuracy check, without a uniform guarantee outside the sample or at larger frequencies.

## 3. What is local about this prescription?

The distances admit a physical interpretation. Let $K=\sqrt{-\Delta}$ on the spatial sphere in present ruler coordinates. For an input field $L_1=\delta\log L/3$, $\cos(uK)L_1$ solves the ordinary unit-speed wave equation at time $u$ with zero initial velocity. The longitudinal velocity with amplitude $\sin(ub)$ uses a gradient of $\sin(uK)L_1/K$ up to the directional convention, the wave solution with initial velocity $L_1$ and zero displacement. Both can depend only on $L_1$ within distance $u$. For example, integrating the wave energy over a ball shrinking at unit speed gives nonpositive boundary change because $`|\partial_t f\,\partial_n f|\le[(\partial_t f)^2+|\nabla f|^2]/2`$. Zero initial data in that ball give zero final field at the centre.

All $u_j$ are shorter than the actual travel distance even with the constant term restored. The actual distance is at least $\chi/\sqrt{1+A/(CY^3+RY^4)}$, whereas the largest fraction used is $\cos(\pi/24)$. This proves a finite range for the operators producing the scalar offsets and the longitudinal velocity vectors.

There is one normalization issue for the quadrupole. The trace-free spatial Hessian in the unit angular harmonic carries a denominator proportional to $b\sqrt{b^2-3w}$. For a prescription with a finite-range **tensor** response, multiply just the final scalar $q$ of (2) by $\sqrt{1-3w/b^2}$. The tensor then uses the trace-free Hessian of $(\cos(uK)-1)L_1/K^2$, up to a constant. This is local within the same distance since the operator equals $`-\int_0^u (u-t)\cos(tK)\,dt`$. The optional correction changes the seven coefficients by at most $5.0\cdot10^{-10}$ on the tested integers. The default scalar prescription in (2) is retained for comparison.

There are limits to the locality statement. It concerns operations on an already specified field. The common initial field may itself have long-range correlations. The elliptic constraint (1) still has to be solved, and undoing a spectral filter is a different operation. There is no proof here that a particular microscopic physical process implements the superposition (2).


## 4. Which parts have to be remembered?

Compare three signals at $y=1100$ on $b=1,\ldots,30$ with the continuously evolved earlier preparation, restarted after a numerical constraint correction. Use $g_0+F$, photon speed $V_g$, and the scattering quadrupole $\Pi=(g_2-\sqrt6 E_2)/10$. For each signal the error is the largest absolute difference over the grid divided by the largest absolute reference value in that channel. This avoids singular ratios at individual acoustic zeros. The three reference denominators are 0.642699, 0.751475 and 0.0341852.

| Initial state at $Y=10600$ | $g_0+F$ error | $V_g$ error | $\Pi$ error |
|---|---:|---:|---:|
| Reset the common seed at this later time | 52.13% | 70.05% | 97.46% |
| Exact seven components with $V$ removed | 22.79% | 32.19% | 42.48% |
| Remove both compensated velocities instead | 21.06% | 27.07% | 37.22% |
| Remove both relative entropy offsets instead | 22.95% | 30.69% | 42.84% |
| Set $z=1$ instead | 18.34% | 23.85% | 30.29% |
| Remove $\nu_2$ instead | 1.85% | 2.07% | 1.73% |
| Keep all seven exact projected components | 0.702% | 0.798% | 0.849% |
| Use the six-distance rule | 0.703% | 0.800% | 0.847% |
| Exact seven plus the actual $\nu_3$ | 0.291% | 0.370% | 0.411% |
| Exact seven plus every retained higher neutrino moment | 0.00040% | 0.00053% | 0.00075% |

Each removal is separate and includes the required potential change (1). “Exact seven” means applying the algebraic projection directly to the numerical history at that frequency. The removals test the importance of these particular correlations with the others held fixed. They do not exclude compensating changes to other fields.

The free-streaming tail gives the largest remaining error. At $Y$ its largest angular norm $\sqrt{\sum_{j\ge3}\nu_j^2}$ on the grid is 0.6752, compared with 0.00211 and 0.00129 for the discarded photon intensity and polarization tails. The largest photon-baryon velocity and entropy differences are 0.000151 and 0.000090. The marker coefficients are below $1.2\cdot10^{-10}$ for $r$ and $7.7\cdot10^{-10}$ for its conformal rate. Those last numbers describe coordinate amplitudes. Strain requires taking spatial derivatives. The directly evolved comparison includes the marker coupling. [The extended calculation](../../collection/Flow/transport.py) allows additional neutrino orders in the interpolated state.

## 5. Does it still produce the late motion?

Use the eight fiducial frequencies from 0.025 through 0.095 in $`h\,{\rm Mpc}^{-1}`$ and the same conversion to $b$ as [Departure](../Departure/Evolution.md). At $y=1.61$ compare the comoving matter density power and the powers of cold and baryon velocity divergence with the [archived $`Y_0=10^6`$ response](../../collection/Departure/motion.txt). This time take the **maximum fractional power error** over the eight nodes for each quantity, with no renormalization.

| Restart | Density | Cold velocity | Baryon velocity |
|---|---:|---:|---:|
| All fields restored | 0.00076% | 0.00076% | 0.00076% |
| Exact projection to seven | 1.046% | 1.046% | 1.046% |
| Six-distance rule | 1.050% | 1.050% | 1.051% |
| Exact seven plus all retained higher neutrino moments | 0.00076% | 0.00076% | 0.00076% |

The near equality of the three fractional changes is consistent with the [late growing response](../Selection/Attractor.md). This is a test of retaining the earlier evolution. [The survey test](Survey.md) asks a separate question about fitting measured galaxy data.

## 6. Reproduction and scope

Run `python history.py` with NumPy, SciPy and Numba. The calculation uses the local Chapter 35 code, opacity and motion table. The interpolation uses LSODA with relative tolerance $2\cdot10^{-7}$ and angular cutoff 20. A separate Radau integration at cutoff 28 and tolerance $2\cdot10^{-8}$ changes the six sample rows by at most 0.000016. The reference histories on the test grid use Radau at cutoff 20 and tolerance $2\cdot10^{-8}$. The input constraint residual normalized by $b^2+H^2$ is below $4.8\cdot10^{-7}$ on the 30-point grid. Restoring all fields around (1) changes no entry by more than $3.1\cdot10^{-7}$. The reconstructed normalized constraints are checked to $10^{-11}$.

After the restart the test uses the same upper-hierarchy damping as [Evolution §4](../Departure/Evolution.md) at cutoff 20. The acoustic snapshot uses LSODA at tolerance $2\cdot10^{-7}$. The late check uses tolerance $10^{-8}$ and switches to DOP853 at $y=1500$. These finite integrations and sampled maxima are numerical evidence. They do not certify a continuum error or replace the radiation transfer to observed angular bands.

**Physical content.** A common disturbance can leave different matter and radiation motions with little net momentum, different material loads, and directional structure in the freely travelling species. Six distances provide an economical representation of that calculated history. Its amplitude and spectrum still come from the earlier preparation. Reproducing the state at the later time supplies no independent explanation of why the universe selected that preparation.
