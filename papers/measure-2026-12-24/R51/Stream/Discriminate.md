# The same density, two different pressures

**R51 · A local test of a single perfect-fluid explanation**  
[Stream](README.md) · [Two histories](Two.md) · [Field and flux conventions](../Beams.md)

One monotone expansion history determines a curve of pressure versus density. A perfect fluid can be assigned that curve. The test below asks whether **one law** $p=p(\rho)$ works for both of the [two preparations](Two.md). A second test uses a directional stress at one event. Both assume the same Einstein equation and cosmological constant.

## Two exact solutions, initially blank

Take $w=26$, $N=299520000$, and $V=2400$ or $4800$. These give $\lambda=wV^2/(2N)=1/4$ and $1$. A single compact gauge charge unit $e=\sqrt{2\pi}/2400$ gives $e\Phi/(2\pi)=1,2$ for the respective magnetic fluxes $\Phi=\sqrt{2\pi}V$. This compares allowed initial sectors. It requires no transition between sectors.

Use $\bar\rho=\rho/(6K_gH_0^2)=h^2-1$ and $\bar p=p/(6K_gH_0^2)$ for all nongravitational sources, excluding the cosmological constant. With $x=1/b$ and $z=x^3$,
$$
\bar\rho=2z+z^2+(1/12+\lambda Q)x^4+uz,\qquad
\bar p=z^2+\tfrac13(1/12+\lambda Q)x^4.
$$
The clock and light cancel from the trace. The internal line energy has zero spatial pressure. Thus
$$
\bar\rho-3\bar p=2z(1-z)+uz .
$$
The lighter preparation starts at $h^2=13/3$, with $\bar\rho=10/3$ and $\bar p=10/9$. The heavier starts at $61/12>13/3$. At $s=\pi$ it has $x\le1-\pi/26<0.885$ since $x'=-h/26$ and $h\ge1$. Also $u\le\pi/8<0.4$. Consequently
$$
h^2(\pi)<(1+0.885^3)^2+(13/12)0.885^4+0.4\cdot0.885^3<13/3 .
$$
Its strictly decreasing $h^2$ crosses $13/3$ once. At that event $`0<z<1`$ and $u>0$. **The same density now has strictly smaller pressure.** By continuity the discrepancy persists on an interval of densities just below $10/3$, avoiding the launch front in either experiment.

In spatially flat homogeneous solutions this comparison uses the local expansion $H$ and its derivative along the fluid, $\dot H=-(\rho+p)/(4K_g)$. At equal $H$ the heavier history has less negative $\dot H$. Equivalently the Ricci scalar $\mathcal R=12H_0^2+(\rho-3p)/(2K_g)$ is larger. This excludes a single common barotropic law for the two total histories. A separate fitted curve for each one escapes that test.

## A directional test at fixed magnetic flux

Within either sector one can also ask how the stress responds at launch. Keep the metric, isotropic expansion, material and blank lines fixed. Multiply both traveling fields by $\sqrt{1+\eta}$ and replace only the parallel electric amplitude by $V\sqrt{1-4\eta}$, leaving its magnetic amplitude $V$ fixed. Take $-1<\eta<1/4$. This is a choice of initial data. Gauss and magnetic constraints still hold, the opposite fluxes cancel, and the two waves have zero mean magnetic field, so their flux sectors are unchanged.

Write $W=\omega_i^4 V^2/(2\pi)^3=2K_gH_0^2\lambda$ at launch. Each traveling energy is now $(1+\eta)W$ and the parallel energy is $(1-2\eta)W$. The sum and the Einstein energy and momentum constraints are unchanged. Using the spatial stresses of [the three fields](../Beams.md), the change in the principal pressures is
$$
(\Delta p_1,\Delta p_2,\Delta p_3)=(4,-2,-2)\eta W .
$$
The clock and material have no initial anisotropic stress. In a local orthonormal rest frame the spatial Ricci eigenvalues must therefore satisfy
$$
R_{\hat1\hat1}-R_{\hat2\hat2}=(p_1-p_2)/(2K_g)=6\eta\lambda H_0^2 .
$$
Any single perfect fluid with the same vanishing momentum density has equal spatial eigenvalues there. The trace-free response is accessible in principle from local curvature, independently of a background fit.

This last statement concerns the initial Einstein equation. The changed parallel field generally has $F_{\mu\nu}F^{\mu\nu}\ne0$, so the clock will be driven. No claim of subsequent undistorted propagation, a stable perturbation theory, or a way to change initial data instantaneously across the torus is needed. Neither test distinguishes this receiver from every multicomponent or imperfect fluid, or identifies the stored bits from gravity.
