# An expanding three-dimensional room can keep a quantum record

**R600 · Main conditional theorem · Local research draft**

[Launch and propagation](Transverse.md) · [Common decoder](Coherent.md) · [Finite fields](Projection.md) · [One-dimensional comparison](../Draft-R599/Infrared.md) · [Reproduction](README.md)

## 1. The result

An observer writes a quantum phase in an expanding material. The material and other gravitating matter respond to one another. Allow the observer to encode its logical levels in any arrangement with the right total, including superpositions, and to recover jointly after writing. The unknown input is one of six fixed classical gas backgrounds. The desired output includes correlations with an inaccessible reference. The same encoder and decoder must work on all six. No observations of the field environment and no controls during the write are allowed.

Let $L$ tend to infinity through even integers. There are $M=L^3$ blocks of 500 cells, $N=500M$ original cells in all. Keep local cell size and all 31 levels fixed. Write $L_N$ for the minimum worst-case loss in squared overlap with the ideal referenced state, as in [Rate](../Draft-R598/Rate.md), with the nominal population weights. Under the projected canonical dynamics specified below,
$$
 \boxed{0.6039 < \liminf N L_N\le \limsup N L_N<\infty.}
$$
This is the same inverse-volume power that would be available if there were only one homogeneous packet. Every nonzero long wave in three dimensions is allowed in the retained band. A mode may become arbitrarily strong in the infrared. Its effect need not commute with that of another mode. We do not determine the upper constant or a useful size at which the asymptotic regime begins.

The comparison is to the [precise one-direction experiment](../Draft-R599/Infrared.md), where all nonzero spatial modes made recovery fail asymptotically. There is no contradiction. Here a transverse section contains $L^2$ original cells. The room widens with its length. In both experiments the write and readout use the same reference criterion and the single-cell alphabet. Changing the number of accessible field modes or changing the spectrum changes the experiment. In particular the 2D recovery problem is open.

**Matched one-dimensional control.** The positive filter below has a zero at the last sampled frequency. Simply reusing the unfiltered lower bound of R599 on the same word would be invalid. Instead take any integer word $w$ on the line and set $`w'_i=w_i+w_{i+1}`$ cyclically. Its total is $2n$. With sampled angle $|\theta|\le\pi$,
$$
 |1+e^{i\theta}|=2\sin((\pi-|\theta|)/2)
 \le \pi(1-|\theta|/\pi).
$$
Thus the new axial dephasing form on $w$ dominates $1/\pi^2$ times the old one on $w'$, including the missing endpoint where both contributions vanish. This is an inequality on real word differences, so the Gaussian factorization remains valid. The R599 prefix measurement now sees the integer slope of $2n$ and has coefficient $7\cdot10^{-18}/\pi^2$. The doubled offsets are distinct modulo the number of axial cells as soon as the number of axial cells exceeds 40000. The same proof gives the **same limiting loss** $1-\sum p_n^2$ with the positive filter. This controls the change of filter at both ends of the comparison. This extends to a fixed transverse section of any finite integer area $A$ in cell units. First sum the words in each plane. These sums are integers. The independent axial factor sees these sums with the exponent divided by $A$, as in [Slice](Slice.md). Use the same adjacent-plane pairing. Nonaxial modes cannot undo the information available from that factor. For $N_z$ planes the error bound for identifying the total from the mathematical dilation is now at most

```math
 \min\!\left(1,\frac{124}{N_z}\exp\!\left(\frac{\pi^4 A}{2\gamma}\right)\right),
 \qquad \gamma=7\cdot10^{-18}.
```

It still tends to zero for $A=o(\log N_z)$ in the specified model. The constant makes this an asymptotic obstruction only. The astronomical onset bound and the breakdown of the perturbative interpretation in one dimension still apply.

## 2. Specification of the experiment

**Geometry and normalization.** Use the [R595 expanding solutions](../Draft-R595/Material.md). Choose equivalent material volume units with transverse area one and axial pitch $\delta=2\pi/1000$ per reference cell. One block is $1$ by $1$ by $\pi$. The periodic box has periods $L,L,\pi L$. Block centers are $(i,j,\pi k)$. The 500 cell centers along a block are at signed integer offsets times $\delta$, using a periodic convention at the edge. The rotation at the centers is the same after every block. With the normalized initial volume measure, a single cell has weight $1/N$. Fix one initial material element per cell, $`n_*\delta=1`$ in these units with $`n_* M_{\rm mass}=1`$. This fixes the particle count used for the action. The effective canonical parameter is $h=1/(\Omega N)$ with $\Omega=320000000$. An offset of one letter $n$ at one cell couples with strength $`h_*n`$ where $`h_*=17.56406/3200000`$. The ideal total phase on gas $j$ is $`-\Omega S_j h_* n`$.

**What is filtered.** Embed the cell levels as piecewise constant functions on this box. Filter their coupling by the real multiplier

```math
 F(k)=(1-|k_x|/\pi)_+(1-|k_y|/\pi)_+(1-|k_z|/500)_+.
```

Use its adjoint, the same filter followed by cell averages, on reception. This specifies the pressure profile operator and the observable together. Each factor is a periodic Fejér average. On an axis with $m$ original cells the frequency index $j$ has weight $`(1-|j|/K)_+`$ for $K=m/2$. For even $m$ its kernel in normalized measure is $K^{-1}|\sum_{a=0}^{K-1} e^{ia\theta}|^2$ by counting pairs with given difference. It is nonnegative with integral one. For the fixed-width comparison above, an odd transverse count $m\ge 3$ gives the convex combination of the kernels of orders $r=\lfloor K\rfloor$ and $r+1$ with weights chosen so that $1/K=\lambda/r+(1-\lambda)/(r+1)$. Indeed the multipliers agree by interpolation for $|j|\le r$ and are zero above $r$. A one-cell direction retains only the constant. Consequently every word stays within the convex hull of the original letters. Its material coefficient remains strictly between zero and $1/8$. The uniform total is unchanged. The map from Euclidean norm on cell values to the normalized field norm has operator norm at most $N^{-1/2}$ before any alphabet factor, by integrating the piecewise constant function and using $|F|\le1$. This fixed resolution is part of the model. The kernel extends across the torus. A local mechanism for realizing it is an additional requirement.

**Failed sharp-cutoff control.** A sharp rectangular truncation is also an $L^2$ contraction but can violate the pressure range. For $L$ divisible by four repeat $10000,10000,-10000,-10000$ along one horizontal axis, constant in the other directions. Only the fundamental of the square wave survives the cutoff. Its amplitude is $40000/\pi$. At a trough $`1/16-h_*40000/\pi<0`$. The original cells are all allowed and the total is zero. [The check](coherent.py) preserves this counterexample. The positive filter fixes the pointwise coefficient problem. It does not establish nonlinear stability of the resulting medium.

**Canonical variations.** For chains of nonzero transverse momentum use the TT launch, material clocks, stream labels and linearized evolution in [Transverse](Transverse.md). Keep the full chain in axial harmonics during the evolution. Use isotropic vacuum covariance $hI/2$ in the stated independent canonical chart. Section 3 below needs only the finitely many smeared displacement observables. [Projection](Projection.md) gives a finite realization of their noise including a uniform regularity estimate. On all chains with zero transverse wave vector use exactly the paired axial R597 variables and normalization for every nonconstant scalar mode and independent R596 variables at zero. This also fixes the exceptional chain without dividing by zero. This is a preparation convention. Scalar axial pressures preserve the paired symmetries and the coframe equations separate by axial wave number. The nonconstant axial pressure columns agree with R597. At zero the volume gauge and the trace prescription are those of R596.

Use the R596 tangent packet or its [uncut homogeneous evolution](../Draft-R596/Limit.md) independently of the nonconstant channel. The spatial responses are evaluated on each central trajectory. This is an assumed composition. It discards higher variations, including mixing of the uniform and nonuniform sectors. It treats the six histories as classical alternatives. It does not define a quantum theory of arbitrary superpositions of geometries.

## 3. From the material response to quantum noise

Use real volume-normalized variables in a pair of conjugate chains. For nonconstant, projected sources write $P$ for the real map from dimensionless word units to pressure coefficients including the factor $`h_*`$. Write $\ell$ for the row operator from free initial data to accumulated proper-time action and $K_a$ for the derivative with respect to the advected pressure coefficient. Pair sources and actions with the normalized volume inner product. The source-dependent part of the interaction unitary in the quadratic canonical model is

```math
 U(y)=\exp\left[-\frac{i}{2h} y^T P^* \mathrm{sym}(K_a)P y\right]
       \exp\left[-\frac{i}{h}\langle Py,\ell\widehat X\rangle\right].
```

The uniform phase has been removed. This is the vector-source version of [the ordered interaction](../Draft-R596/Limit.md). To check the ordering directly, use the canonical commutators and the [pairing identity](Transverse.md) $`\ell J\ell^*=K_a-K_a^*`$. Differentiation gives

```math
 ih\, U^\dagger dU=\langle P\,dy,\ell\widehat X+K_a Py\rangle .
```

The symmetric part comes from the scalar phase. Half the skew difference comes from the displacement. This is the integrated coefficient derivative of the material Hamiltonian in the interaction frame, and $U(0)=I$ fixes the solution. This use of the Hamiltonian assumes the source-independent initial phase connection specified in Transverse.

For the Gram convention in [Coherent](Coherent.md), the displacement columns and scalar phase thus have

```math
 D=\frac1{2h}P^*\ell\ell^*P,\quad
 R=\frac1{2h}P^*(K_a-K_a^*)P,\quad
 B=-\frac1{2h}P^*\mathrm{sym}(K_a)P .
```

In particular $D+iR$ is positive, since the canonical expression uses $I+iJ$. A product of two diverging response rows would give a poor bound on $R$. The source derivative replaces that product by a bounded difference. This step would need rechecking if one cut the free initial harmonics off independently.

**Block spectra.** For each lattice character $p\in[-\pi,\pi)^3$, the corresponding chain has $q=(p_x,p_y,p_z/\pi)$ and harmonics $q_z+2m$. In the retained pressure band only boundedly many $m$ occur. The linearized map preserves the chain by periodicity and transverse translation invariance. Restrict its input to translates of one fixed finite motif per block. The norm of this restricted $P$ is at most $`h_*\|\delta_b\|_2/\sqrt N`$ where $\delta_b$ is the difference string. The factor $N$ then cancels the one in $1/h$. By [Transverse, section 4](Transverse.md), $\ell$ on these rows is bounded by $C(1+1/|q|)$, while $K_a$ on the projected pressure columns is bounded. With the separate bounded zero prescription, the compressed matrices obey exactly the spectral hypotheses of Coherent, including the singular upper envelope.

The scalar multiplier of $B$ is a bounded Riemann-integrable function of $p$, continuous in the interiors of the fixed band pieces away from zero by the convergent evolution and constraint series. Possible jumps on the cut faces and an exceptional value at zero do not affect this conclusion. Each nonconstant self-inverse matrix entry tends to zero. Its Fourier sum has an alternating sign in at least one index, and the two subgrids give equal limiting integrals. The background and the weighted stream set are invariant under the three proper half-turns about coordinate axes. In the rotating frame the signs of two stream momentum components change, preserving their triple product. The projected box, isotropic launch norm, paired constraints and symmetric motif below respect these operations. Thus $D,R,B$ have precisely the two-axis reversal symmetries used in Coherent. Full inversion would in general change the stream preparation.

## 4. Using only the original letters

At axial offsets $-1,0,1$ inside each block use the two words $A=(6626,1220,6626)$ and $A'=(6622,1229,6622)$ on even axial blocks, and $-A',-A$ on odd blocks. All other entries are the centered blank, which is an available letter. The level string of block $x$ is
$$
 \chi_x c+\delta_b t_x,\quad c=(6624,1224.5,6624),\quad
 \delta_b=(-4,9,-4),\quad \chi_x=(-1)^{x_3}.
$$
The half-integers occur only in this algebraic decomposition. Every written level belongs to [the original spectrum](../Draft-R595/spectrum.py). Since $\sum_x\chi_x=0$ and $\sum\delta_b=1$, the total is $k-M/2=n$. Use the uniform coherent superposition of all bit arrangements with that population.

The carrier $\chi c$ has no transverse dependence. Its axial lines are the odd integers $l$ with $|l|<500$. It therefore couples in the cross phase only to the bit component of the same block character. The common displacement drops out on tracing the field, with no extra skew phase here. For an axial scalar source the coframe dynamics commutes with translation and the combined axial and transverse reflection. Hence its response is a real even Fourier multiplier, so its skew part vanishes. At any nonzero axial wave number the transverse coordinate momenta of the pressured solution stay fixed by the two Killing translations. Paired streams with opposite transverse momenta remain paired. The transverse block and longitudinal equations therefore reduce to [R597](../Draft-R597/Spatial.md), including the launch change $`\delta B_z=25\,\delta a/432`$.

Write $W_l=(1-l/500)\mathrm{sinc}(\pi l/1000)$ with $\mathrm{sinc}(u)=\sin(u)/u$ and $z_l=\cos(2\pi l/1000)$. Fourier expansion, including both signs, gives the alternating linear angle

```math
 q_j=\frac{4h_*^2}{500}
 \sum_{l=1,3,\dots,499} W_l^2(9-8z_l)(13248z_l+1224.5)\Lambda_{j,l}.
```

The final two factors in parentheses are the centered transforms of the difference and mean strings. The 500 comes from the number of slices per block. The factor four combines two signs with the quadratic cross term. [angles.py](angles.py) evaluates the odd lines using [R599's Taylor enclosures](../Draft-R599/Transfer.md) under the same binary64 assumptions. [The six intervals](angles.txt) give
$$
 |q_j-27.709714|<0.001888 .
$$
One known alternating rotation suffices. The first pair of endpoints per line in the transcript records the failed sharp profile for comparison. Use the second pair for this result. No measurement of the gas is needed. [coherent.py](coherent.py) independently tests the normalization on six artificial response profiles.

## 5. Optimal rate and physical access

Apply [the noncommuting recovery theorem](Coherent.md). Its spatial root error is bounded by $C\sqrt{\mathbb E n^2/M}$ for the fixed alphabet. The homogeneous correction adds $O(1/\sqrt N)$ in the [R598 reference bound](../Draft-R598/Rate.md) because the mean shift remains $`h_* n/N`$ on every branch. Conversely the inaccessible homogeneous factor depends only on that total. The same projected-vector argument of Rate and [R596 coefficients](../Draft-R596/bounds.txt) give the lower limit $`2\cdot501\,\mathrm{Var}(h_*n)>.6039`$ for every exactly calibrated code with the nominal weights. The two estimates give the stated result.

A centralized recovery also costs time. If only $a$ of $M$ blocks can influence a readout and the rest have no independent link, the discarded occupation count has the same hypergeometric law as in [Control](../Draft-R599/Control.md). The channel leaves the words intact. That paper's affinity bound therefore forces $a/M$ bounded away from zero for any target $C/N$ with fixed $C$. A past cone reaching only coordinate radius $o(L)$ cannot cover that many blocks. On these homogeneous backgrounds the least directional scale is bounded below by a positive multiple of $t^{2/3}$ at late times, using the axial estimate of Control and the bounded transverse distortion explained in [Slice](Slice.md). The coordinate distance available by time $t$ is $O(1+t^{1/3})$. Thus single-event access to this record at the stated rate requires at least order $L^3$ proper time. This lower bound does not supply a physical decoder. Ideal coherent operations and storage remain major inputs.

## 6. What the theorem leaves out

The result connects a specific material calculation to a common decoder. It uses a fixed bandwidth, the chosen chart and clock, independent preparation of the homogeneous state, and a quadratic channel for inhomogeneities. In particular the carrier itself perturbs the material. Higher variations need not stay small on the accuracy scale $1/N$. The [two nonlinear readings](../Draft-R599/Mix.md) demonstrate why such terms cannot be discarded on physical grounds merely because they are small at each cell. The existence of a finite representation of the noise also does not specify the hardware or energy required to prepare it. The theorem does not derive the Einstein equations, the spatial dimension, the pressure law or the spectrum of matter from observer axioms.
