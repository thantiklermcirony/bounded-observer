# A finite internal clock with an explicit error and energy budget

[Program](README.md) · [Large-cutoff estimates](forecast.txt) · [Improved bounds](check.txt) · [Numerical method](finite.py)

Use the clock angle $\phi$ on a circle of circumference $2\pi$ with normalized Haar measure, and $p=-i\partial_\phi$. Throughout this note time is $z=2\Omega\Delta\alpha$, $T=\pi/2$ and $`0<w<1/2`$. Prepare two packets of controls centered at **angles** $T,2T$, each of width $w$. For each of the four gates $U$ in a packet, the potential in its consecutive slot of length $\ell=w/4$ is
$$
 V(\phi)=\pi(I-U)/(2\ell).
$$
It vanishes elsewhere. Every gate is a Hermitian involution, so $`0\le V\le V_* I`$ with $`V_*=4\pi/w`$. Without drift the exponential of one slot is its gate.

Let $P$ project onto modes $-L,\ldots,L$ and $Q=I-P$. On that finite space take
$$
 G_L=L+p+h+PVP .
$$
It is positive and static. The shift $L$ contributes to the expansion energy. Angles and packets are properties of the Hamiltonian. There is no external switching during a run. The initial clock phase and a range of final volumes must still be supplied.

## Pulse and angle errors

At fixed signal subtract the scalar part of $h$, leaving $A=\nu X_M$ with $|\nu|\le6$. Compare first with the full circle, where $p$ translates the angle uniformly. Along a path starting at $\delta$ the body sees $A+V(\delta+z)$. This follows by substituting the translated coordinate in the Schrödinger equation. The path has constant internal norm. The rectangular windows require only piecewise integration.

For $\delta=0$, comparing the evolutions across one packet with the controls alone costs at most $6w$ in operator norm by Duhamel's inequality. Replacing that result by the instantaneous gate product at the center with two free half intervals costs at most another $6w$. Both packets cost at most $24w$.

A tighter bound uses the frame of the accumulated control product. The instantaneous reference has drift $A$ before the center and the fully conjugated $A$ after the center. The last two gates of each packet commute with $X_M$, so the drift agrees on the second half. During the first gate, at offset $u\in[0,\ell]$ the difference is bounded by $2|\nu|\sin(\pi u/(2\ell))$ using the two spectral projections of the gate. In the second slot use $2|\nu|$. Integration costs at most $4|\nu|\ell/\pi+2|\nu|\ell$ per packet, or $(6+12/\pi)w$ overall.

Prepare the normalized clock coefficients
$$
 \chi_n=\cos(\pi n/(2R_c+2))/\sqrt{R_c+1}\quad (|n|\le R_c\le L)
$$
and zero otherwise. They form the first eigenvector of the finite path with adjacent entries $1/2$. Hence $\mathbb E\cos\delta=\cos(\pi/(2R_c+2))$. For $\delta\in[-\pi,\pi]$, $\delta^2\le\pi^2(1-\cos\delta)/2$, so its rms is bounded by $\sigma=\pi^2/(4(R_c+1))$.

At $3T$, if $`|\delta|<a_0=T-w/2`$, both packets occur completely and no others occur. Only the initial and final free durations change. The norm difference is at most $12|\delta|$. For other angles use 2, with probability at most $\sigma^2/a_0^2$. The integrated norm error is at most $12\sigma+2\sigma/a_0$. To read only memory and discrepancy at **any** time in $[2.5T,4T]$, use $a=T/2-w/2$ in place of $a_0$. This covers both edges and the next circle passage. Free propagation preserves these two signs during that whole interval. The phase residual needs the specified final reading at $3T$.

## Finite cutoff

Let $\psi_s$ be the full wave function after time $s$ with scalar phases removed. Conservation of $`\|(p+A+V)\psi_s\|`$ gives

```math
 \|Q\psi_s\|\le\|p\psi_s\|/(L+1)\le (R_c+12+2V_*)/(L+1).
```

The full generator is the momentum plus bounded matrix multiplication, so its domain is the momentum domain. Project the equation for the full state to compare with the finite evolution. Only $PVQ$ couples across the cutoff. Duhamel integration through time $t$, plus the final omitted tail, costs at most $`(1+t V_*)(R_c+12+2V_*)/(L+1)`$. This gives the simple bound in [forecast.py](forecast.py) by adding the pulse and angle errors and squaring. A unit vector with norm distance $u$ from a deterministic target subspace has error probability at most $u^2$.

### Refinement using the duration of overlap with the two packets

Write $d=L+1$, $`V_*=v`$, $D=\sqrt{\sigma^2+w^2/12}$ and $C=R_c(R_c+12+v)$. Use $(a,\tau)=(a_0,3T)$ for a complete reading and $(T/2-w/2,4T)$ for the two-sign interval. A sharper bound on the cutoff contribution is
$$
 (1+\tau v/2)\frac C{d^2}+
 \frac{12+v\sigma(1/a_0+1/a)+(v/2)[\tau(12+v\sigma/a_0)+v\sqrt{8\pi wD}]}{d}.
$$

For the proof, let $U_s$ be full propagation and $r_s$ the norm of the state restricted to the packet arcs. Subtracting $vI/2$ from the potential proves $`\|PVQ\|\le v/2`$. The same centering in the preceding momentum estimate applied to $p\psi_0$ gives $`\|QU_s p\psi_0\|\le C/d`$. Now use
$$
 p\psi_s=U_s p\psi_0+U_s(A+V)\psi_0-(A+V)\psi_s.
$$
Projecting by $Q$ and dividing by $d$ gives $`\|Q\psi_s\|\le C/d^2+[12+v(r_0+r_s)]/d`$. The endpoints have $r_0\le\sigma/a_0$ and $r_t\le\sigma/a$. No derivative of the discontinuous potential was taken.

By translation $`\int_0^{2\pi}r_s^2\,ds=2w`$. With $b(s)$ the circular distance to the nearest packet center, $`\int_0^{2\pi} b(s)^2 r_s^2\,ds\le2w D^2`$. Indeed for each starting angle integrate the squared displacement from a center over a slot offset uniform on the packet. The cross term integrates to zero and the offset second moment is $w^2/12$. The nearest center can only decrease that distance. Cauchy–Schwarz with weight $1+b^2/D^2$ and $`\int(1+b^2/D^2)^{-1}\,ds\le2\pi D`$ then gives $`\int_0^{2\pi}r_s\,ds\le\sqrt{8\pi wD}`$. Substituting in the projected Duhamel estimate proves the refinement.

For $w=0.001,R_c=2000,L=10^9$ the total error probability using the sharper bounds is below $0.000745$ at the full reading and below $0.000845$ for the two signs throughout the interval. With $w=0.0001,R_c=20000,L=10^{11}$ both are below $0.00000846$. These are sufficient analytic bounds evaluated numerically. Neither large device was simulated. The first already costs at least $10^{18}/199$ times the initial free density in this design because the mean exceeds $L$. The smaller [simulations](README.md) establish numerical examples outside the useful range of the bound. The finite device can recur.

## Numerical audit

[finite.py](finite.py) applies the exact rectangular Fourier coefficients up to floating point by padded Toeplitz convolution. It centers the spectrum and uses the Chebyshev expansion of the exponential with Bessel coefficients. The chosen finite series checks norm and first moment. These checks alone do not enclose the error. [check.py](check.py) independently integrates the Fourier matrix elements in the magnitude basis and diagonalizes the dense 152-dimensional Hamiltonian for all 24 source, pulse and repair choices. The largest absolute difference in outcome probabilities, mean and variance was below $10^{-9}$. [sham.py](sham.py) checks the matched control and its analytic moments. This exercise establishes neither implementation in hardware nor stability under all preparation errors.
