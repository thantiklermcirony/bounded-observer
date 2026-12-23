# Checking the signal, switch and noise

[Writer](../Writer.md) · [Volume](../Volume.md) · [Probe](../Probe.md) · [Mass controls](../Mass.md) · [Code](check.py) · [Transcript](results.txt)

## From the outgoing quantity back to the launch

The [exhibit](../Demo/README.md) evolves both fields forward using a spatial finite difference. The second computation in this folder evolves a **linear functional backward** with a Fourier discretization. It checks the same smooth nominal pulses. It also returns the functional norm governing the outgoing Gaussian variance.

Let $y=\sqrt t(S-M)$ and start the final functional for $P_S-P_M$ on $(y,y')$ with coefficients $(-1/(2\sqrt T),\sqrt T)$, spatially constant. A time step in the forward scheme is a half impulse of the negative potential $1/(4t^2)+2\lambda$, the exact free massless rotation for the Fourier modes, then a second half impulse. Pull the functional back in reverse order with the transpose of each factor. If its launch coefficients are $(q,r)$, the positive sign mean of $P_M$ is $-\tfrac12\int rh$. The independent sum and difference sectors give its squared scaled dual norm
$$
 \tfrac12\left(\tfrac54+\sum_n (|\widehat q_n|^2/\omega_n+
                                      \omega_n|\widehat r_n|^2)\right).
$$
The vacuum variance multiplies this by $\eta/2$. The trace approaches a mean of about 0.002874 and norm 1.137. Neither grid is used to justify the rigorous lower signal or upper error bound.

## Two computations of the probe integral

A second representation of [the probe noise integral](../Probe.md) gives an enclosure. In the Fourier convention $e^{-2\pi i p\cdot x}$, write

```math
 \frac1{2\pi |p|}=\frac1{2\pi\sqrt\pi}\int_0^\infty u^{-1/2}e^{-u|p|^2}\,du .
```

The inverse Gaussian transform is $(\pi/u)^{3/2}\exp(-\pi^2|x|^2/u)$. Integrating gives the kernel $1/(2\pi^2|x|^2)$. The singularity is locally integrable in three dimensions. Apply this to the two cube indicators, separating their positive self and cross terms. Each difference of unit interval coordinates has triangular density. Thus

```math
 I_D=\frac1{\pi^2}\int_0^\infty K_0(s)^2[K_0(s)-K_4(s)]\,ds,\qquad
 K_d(s)=\int_{-1}^{1}(1-|x|)e^{-s(x+d)^2}dx .
```

A twice-integrated Gaussian $F_s$ yields $K_d=F_s(d+1)-2F_s(d)+F_s(d-1)$, with

```math
 F_s(z)=\frac{\sqrt\pi\,z}{2\sqrt s}\mathrm{erf}(\sqrt s\,z)
            +\frac{e^{-s z^2}}{2s}.
```

Each of the two products is decreasing, so endpoint rectangles enclose them separately. The code uses 128 equal subdivisions in each dyadic interval from $2^{-20}$ through $2^{44}$ and Arb arithmetic. Bound the missing first interval by its length and use $K_0^3\le(\pi/s)^{3/2}$ in the last tail. This gives **$`0.562792<I_D<0.566048`$**. Direct three-dimensional frequency sums at three resolutions provide a separate numerical diagnostic. The [probe error guarantee](../Probe.md) uses the looser elementary upper bound for simplicity.

## Further checks

The script uses rational and interval arithmetic for the first-gate constants, the conditional variance inequality and Gaussian tail estimates. The final symbolic checks substitute four pairs of solutions into the mass-control equation, verify the initial data and Wronskian, and test two directions on a rotating solution. These supplement the general analytical derivation.

[Signal.lean](Signal.lean) · [Axiom report](Lean-log.txt). Eight Lean statements cover the contraction margin, integrated source floor given the gate bounds, operator and variance inequalities, the two-cube subtraction and probe margin, and identities in the mode estimates. The PDE, Fock space construction, asymptotic local algebra, noise integral and energy accounting are written arguments.
