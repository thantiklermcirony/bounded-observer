# How quiet can a detector be and still tell the worlds apart?

**Daniel John Murray · The Bounded Observer · R235 · Conditional quantum bound**

[Guide](README.md) · [The device](Device.md) · [Tests](force.py) · [Output](force.txt)

The classical sensor provides a loophole. Its mean energy can stay fixed while the response is made sharper and sharper. Does that make information free? In a prescribed quantum model one can bound another quantity, the fluctuations of the detector's generalized force conjugate to the inputs. The bound applies even with common control operations and memory.

## 1 · A bound for a controlled measurement

Use a finite quantum system with any included reference, memory and ancillary systems. Fix a common initial state, purified if necessary. Let the two external histories give Hamiltonians $H_0(t)$ and $H_1(t)$ in the same time and state coordinates. All operations must be included. A common control need not commute with the signal. Coherent control conditioned on a stored register is allowed, as are common unitary gates between smooth segments. There is no additional channel reporting the history. We work with piecewise smooth finite matrices. An infinite rotor extension needs the corresponding domain and finite-variance assumptions.

Set $`H_*=(H_0+H_1)/2`$ and $D=H_0-H_1$. Use $`\sigma_*(O)`$ for standard deviation in the state evolved by $`H_*`$ at that time. Define

```math
 \mathcal A=\frac1{\hbar}\int_{t_i}^{t_f}\sigma_*(D(t))\,dt .
```

For equal prior probabilities, every final decision has success probability

```math
 P_{\rm succ}\le \frac{1+\sin(\min\{\mathcal A,\pi/2\})}{2}.
```

**Proof.** If $U_j$ denotes the complete evolution and $`|\psi_*\rangle=U_*|\psi_{\rm in}\rangle`$, differentiate $`U_j^\dagger|\psi_*\rangle`$. Removing its phase component leaves speed $`\sigma_*(H_*-H_j)/\hbar=\sigma_*(D)/(2\hbar)`$. For normalized vectors the ray distance is $\arccos|\langle x,y\rangle|$. It is the minimum spherical distance between representatives over the phase, hence satisfies the triangle inequality. One can choose the phase of a differentiable path to make the velocity orthogonal to the state by integrating the imaginary inner product. Its length then bounds the endpoint ray distance. This is the usual [geometric quantum speed argument of Anandan and Aharonov](https://doi.org/10.1103/PhysRevLett.65.1697), with the angle normalized to $\pi/2$ for orthogonal rays.

The distance from either output to the midpoint output is therefore at most $\mathcal A/2$. Common gates cancel at the jump instants. The angle between the outputs is at most $`\min\{\mathcal A,\pi/2\}`$. For pure states the half trace norm of the projector difference is the sine of this angle, by diagonalizing in their two-dimensional span. Any two-outcome decision has success at most one half plus half this distance. Restriction to a subsystem or an unpurified input cannot improve the bound.

In particular, two unequal mean energies alone need not leave a usable record. A scalar Hamiltonian shift changes only an overall phase. If $`\sigma_*(D)=0`$ throughout the process the two outputs are identical as states.

## 2 · The price of the gravitating detector's signal

Use the [clock model](Device.md) on $1\le t\le T\le2$. Let the detector Hamiltonian depend on external amplitudes through

$$
 H(t;x_g,x_m)=H_c(t)+x_g^2 A_g(t)+x_m^2 A_m(t).
$$

The two worlds have $(x_g,x_m)=(Y,0)$ and $(0,Y)$ where $|Y|\le1/(2N)$. All envelopes, spatial weights, sensitivity and common control are included in the operators. For the coherent cells of the device paper, $A_j=B^2\sum_l c_l L_{j,l}/(4tQ_l)$. The midpoint Hamiltonian is exactly the one with equal shares $x_g=x_m=Y/\sqrt2$. Define the generalized forces at that midpoint, $F_j=-\partial H/\partial x_j$. Direct differentiation gives

$$
 D=Y^2(A_g-A_m)=-\frac{Y}{\sqrt2}(F_g-F_m).
$$

No measurement of this force is required in the protocol. Its fluctuation is a resource of the coupled state. For 75 percent success, the angle must be at least $\pi/6$. Hence

```math
 \int_1^T |Y|\,\sigma_*(F_g-F_m)\,dt\ \ge\ \frac{\pi\hbar}{3\sqrt2},
 \qquad
 \boxed{\displaystyle\int_1^T \sigma_*(F_g-F_m)\,dt\ \ge\ \frac{\sqrt2\,\pi}{3}\hbar N}.
```

This is independent of $B$. Turning up sensitivity in the classical model does not remove the required fluctuations in this quantum description. A bound on the integrated root mean square force difference would impose a largest resolvable $N$ for this channel. It is essential to use the standard deviation of the **difference**, including covariance, along the intermediate evolution.

The geometry component couples to transverse strain and the matter component to a scalar source. The formula concerns their conjugate forces in the normalization of this reduced Hamiltonian. It is not a local bound on the spacetime stress tensor or a prediction of gravitational backreaction. The latter needs equations for the geometry and the material field when sources fluctuate. Identical timing along the clock carriers is what allows the common time coordinate here.

## 3 · A version along the whole family of physical histories

Suppose instead the coupling is any differentiable function of those two amplitudes, with no separate path-dependent input. The common time and longitudinal clock observables are unchanged. Interpolate through the actual classical solutions $x_g=Y\cos\theta$, $x_m=Y\sin\theta$, $0\le\theta\le\pi/2$. This interpolation is used only to evaluate the family of possible detector Hamiltonians. For each value of $\theta$ let $\sigma_\theta$ refer to its own evolving state. Use the component $`F_{\rm tan}=-\sin\theta\,F_g+\cos\theta\,F_m`$.

Differentiating the evolution equation in $\theta$ by variation of constants gives

```math
 U_\theta(T)^\dagger\partial_\theta U_\theta(T)
 =-\frac{i}{\hbar}\int_1^T U_\theta(t)^\dagger(\partial_\theta H_\theta(t))U_\theta(t)\,dt .
```

Project away the initial ray and apply the triangle inequality to the integral on the state. Since $\partial_\theta H_\theta=-Y F_{\rm tan}$, the endpoint angle is bounded by

```math
 \frac1{\hbar}\int_0^{\pi/2}\int_1^T |Y(t)|\,\sigma_\theta(F_{\rm tan}(t))\,dt\,d\theta .
```

For at least 75 percent success some intermediate material share must therefore satisfy

```math
 \int_1^T\sigma_\theta(F_{\rm tan})\,dt\ \ge\ \tfrac23\hbar N .
```

This is weaker in localization than the midpoint formula, but it does not require a quadratic response. It allows explicit time-dependent controls common to each history. A direct measurement of rates such as $\dot Y$, another spatial gradient, different control channels, or a receiver altering the family of histories may violate the hypotheses. A theory identifying all admissible channels would be needed for a universal resource law.

## 4 · Check of the angular bound and what stays open

Take a qubit initially in the positive $X$ eigenstate and $A_g=\lambda Z$, $A_m=-\lambda Z$ with common control zero. For $\lambda\ge0$ the overlap of the two outputs is $\cos(2\lambda\int Y^2dt/\hbar)$ and $\mathcal A=2\lambda\int Y^2dt/\hbar$. The angular bound is attained up to $\pi/2$. The further replacement of $|Y|$ by its maximum in section 2 generally loses sharpness.

[The checks](force.py) also test noncommuting controls and a nonlinear interpolation. The theory predicts an information cost under a specified coupling. It does not prove that this cost destabilizes the world, that these forces are accessible to a material observer, or that clock accuracy follows solely from being finite. A decisive next test would compute the sourced metric and material fluctuations for a detector forced to carry this record.
