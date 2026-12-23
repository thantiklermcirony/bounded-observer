# Three fields suffice, and why two cannot

**R51 · A local rank bound and four classical examples**  
[Action](Action.md) · [Recorder](Writes.md) · [Lean algebra](Capture.lean) · [Numerical checks](capture.py)

## 1. Count what the stress can conceal

Suppose all the material is at rest, has scalar pressure, and there is no other source of momentum or of anisotropic stress. Suppose a nonzero radiation sector consists of $m$ independent Maxwell fields with positive kinetic coefficients. Absorb the square roots of the coefficients into the electric and magnetic fields in a local orthonormal frame. These assumptions are restrictive. They hold on the solution below.

Make the complex matrix $Z$ with columns $E_a+iB_a$. The real part of $ZZ^\dagger$ is $\sum_a(E_aE_a^T+B_aB_a^T)$. The imaginary part is antisymmetric and vanishes exactly when $\sum_a E_a\times B_a=0$. Thus for energy density $\rho>0$ the simultaneous vanishing of net flux and anisotropic stress is equivalent to
$$
 ZZ^\dagger=\frac{2\rho}{3}I_3 .
$$
The factor follows by taking the trace. The right side has rank three. Hence $m\ge3$. At equality the rescaled matrix is unitary. This is a pointwise statement. Spacetime-dependent unitary rotations need not satisfy the Maxwell equations. The [Lean rank proof](Capture.lean) starts at this normalized Gram identity.

A comoving universe with other anisotropic sources, one with shear, or a theory with different matter is outside the count. The proof assumes three spatial dimensions. It does not derive them. It counts independent field sectors, not quanta or beams in a single electromagnetic field.

## 2. A minimal solution of the propagation equations

Use the conformal normalization of [the action](Action.md). In the matched regime $E_s=-\nabla\times B$, $B_s=\nabla\times E$. Choose three independent fields, each with $|E|=|B|=V$.

1. A coded left-moving wave with $E=V(0,p_y,p_z)(s+x_1)$ and $B=\mathbf e_1\times E$.
2. A right-moving wave with $E=V(0,\cos(s-x_1),\sin(s-x_1))$ and $B=-\mathbf e_1\times E$.
3. A constant parallel pair $E=B=V\mathbf e_1$.

The first notation means that the two functions $p_y,p_z$ are evaluated at $s+x_1$. Their squares sum to one. All divergence and propagation equations follow directly. The first two waves have opposite energy flux and spatial stress $V^2\mathrm{diag}(1,0,0)$ each. The parallel field has zero flux and spatial stress $V^2\mathrm{diag}(-1,1,1)$. After summing, the conformal energy and three pressures are $(3,1,1,1)QV^2$. This works with arbitrary incident transverse polarization at constant intensity. In particular changing the orientation of the second beam costs nothing in this calculation.

The third field has $F_{\mu\nu}F^{\mu\nu}=0$ but $E\cdot B\ne0$, so it is not a null wave. Its constant magnetic flux is essential to this example. In angular coordinates the unscaled flux through a transverse two-torus is $\sqrt{2\pi}V$. Use a fixed classical flux sector. If using a compact gauge group, choose its charge unit $e$ so $e\sqrt{2\pi}V\in2\pi\mathbb Z$. A single globally periodic potential for this third field is impossible. A noncompact spatially flat universe gives a local alternative with a fiducial integration volume.

## 3. Encode two signs without changing the stress

Let $d,e$ in this paragraph denote two independent signs. On the period $[-0.51,2\pi-0.51]$ in the coordinate $t=s+x_1$ place four pulses of length 1.32 starting at
$$
 (-0.51,\ 1.79,\ 3.11,\ 4.43)
$$
with respective signs $a_j=(d,e,-e,-d)$ and indices $j=0,\ldots,3$.

With local phase $v$ inside pulse $j$ set $p_y=a_j\sin\theta(v)$ and $p_z=(-1)^j\cos\theta(v)$. Let $S(t)=10t^3-15t^4+6t^5$ on $[0,1]$. Rise from $\theta=0$ to $\pi/2$ as $(\pi/2)S(v/0.01)$ on the first 0.01 and hold until 1.31. Use $\pi-\theta(1.32-v)$ on the final ramp. In each unused gap rotate from its starting pole through angle $\pi S(t)$ over the first half with $t$ rescaled to that half. On the second half take the antipode of the first. The two gaps start at opposite poles. The resulting profile has two continuous derivatives, norm one and zero mean. Equal and opposite signed areas cancel in $p_y$, and each pulse is antisymmetric in $p_z$.

For fixed $d$ all changes with $e$ are confined initially to $[1.79,4.43]$ modulo $2\pi$. The entire initial ball of radius 0.8 is unchanged. The same holds for the explicit histories inside $|x|\le0.5$, $0\le s\le0.3$. At the receiver the signed component is exactly $d V$ throughout that window and $e V$ on $2.3\le s\le2.6$. The other preparations have the same scale and the same material energy at every point and time. Hence even perfect metric data added to the early local history leave the later bit unpredictable above one half for fair independent bits. This statement assumes no other input carrying the hidden label.

The source of the later information is an incoming field. No observer has created the bit by measuring. The example gives an explicit distinction between reconstructing geometry and reconstructing the rest of the local physical state. For prior work on geometric ambiguity of Maxwell fields in a different system see [Torre, The Spacetime Geometry of a Null Electromagnetic Field](https://arxiv.org/abs/1308.2323).
