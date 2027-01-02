# One Hamiltonian for the six preparations

**R596 · Using volume as the clock**

[Classical control](Proper.md) · [Quantum evolution](Limit.md) · [Cost of a record](Cost.md) · [Code](tangent.py)

In [R595](../Draft-R595/Material.md) the reader supplies the expectation of its stress to a classical geometry. To ask what happens to the fluctuations, keep the same classical equations but change the quantization. Solve the homogeneous constraint before taking a quantum state. The initial trace of the expansion becomes a dependent variable. Forcing that trace to be identical for all internal energies would violate the constraint.

## 1. What is allowed to move?

Use the twisted homogeneous sector of [R594](../Draft-R594/Signal.md). Write $q_i=\log a_i$, $V=\exp(\sum q_i)$, $v=\log V$, $D=1/V$, $B_i=\dot q_i$, $\theta=\sum B_i$, $n_i=k\exp(2q_i)/V$ for $i=1,2$. The constants are $\kappa=1/3$, $k=2$, $b=45/64$, $m=999/1024$, $a_0=1/16$, $`\Omega=320\,000\,000`$, $`f=(D-3/8)_+^2`$. Use units with $`n_*M=1`$.

Take **twelve equal quartets**, weight $w=1/3$ per quartet. For representative $r$ use the offset $z_r$ from its launch plane, with conjugate longitudinal momentum per particle $p_r$. Its coframe components are $\cos(kz_r)+\sin(kz_r),\cos(kz_r)-\sin(kz_r),p_r$. Flip any even number of signs for its companions, changing the sign of the offset when reversing longitudinal momentum. This symmetry maintains zero momentum and cancels off-diagonal stress. The transverse coordinate momenta are conserved. As a result
$$
 E_r^2=1+e^{-2q_1}(1+\sin(2kz_r))+e^{-2q_2}(1-\sin(2kz_r))+e^{-2q_3}p_r^2 .
$$

The offsets describe translation of whole uniform streams with a rotating initial pattern. The reduced canonical one-form of each group is $`w p_r\,dz_r`$. After eliminating the conserved transverse momenta, reversing the longitudinal momentum also reverses the offset. Thus each companion has the same $`p_r\,dz_r`$. Use $`Q_r=\sqrt w\,z_r,\ P_r=\sqrt w\,p_r`$. We use the real cover for the offsets. This is a specific quantization of collective modes. It leaves out individual particles, torus winding sectors, perturbed stream profiles and inhomogeneous gravitational modes.

Initially all $q_i,z_r=0$. Set $p_r=+1$ for the first $6+6\beta$ groups and $-1$ for the rest, where $\beta=-1,-1/2,-1/3,0,1/2,1$. The two sign populations have weights $2(1\pm\beta)$. Even when a sign is absent the number of coordinates and the Hamiltonian stay the same.

## 2. The constraint and its expanding sheet

The diagonal gravitational kinetic Lagrangian per coordinate volume at unit lapse is $V(\sum B_i^2-\theta^2)/(2\kappa)$. The spatial scalar curvature is $-(n_1-n_2)^2/2$. Thus $p_i^g=V(B_i-\theta)/\kappa$ and the scalar constraint is
$$
 0=\frac{\kappa}{2V}\left(\sum_i(p_i^g)^2-\frac12(\sum_i p_i^g)^2\right)+W,\qquad
 W=\sum_r w E_r+b e^{-q_3}+m+a f+\frac{V(n_1-n_2)^2}{4\kappa}.
$$
Here $a$ is a possible average of the internal level coefficients. The mass term stays fixed for every $a$. The homogeneous matter pressure follows from differentiating its energy with respect to volume.

Let $U$ have orthonormal columns $(1,-1,0)/\sqrt2,(1,1,-2)/\sqrt6$. Write $q=v\mathbf1/3+U y$ and $p^g=P_v\mathbf1+U\pi$. The canonical one-form is $`P_v\,dv+\pi\cdot dy`$. Then
$$
 P_v=-\frac{2V\theta}{3\kappa},\qquad
 H(v,X,a)=-P_v=\sqrt{\frac23|\pi|^2+\frac{4V}{3\kappa}W},\quad
 X=(y,Q,\pi,P).
$$
Use $\pi(0)=U^T(3/4,-3/4,0)/\kappa$. At $a_0$ the initial mean expansion rate is $9/8$. At other $a$ it changes according to the positive root of $3(\theta/3)^2=(3/4)^2+\kappa(9+b+(a-a_0)25/64)$.

Substitution in the canonical action yields $X'=J H_X$ with prime denoting $d/dv$ and $J$ the standard symplectic matrix with positive upper-right identity. It also follows by implicit differentiation of the constraint, since its derivative with respect to $P_v$ is $\theta>0$. This reproduces proper-time evolution divided by $\theta$. In particular $\partial_{p_r}E_r$ and $-\partial_{z_r}E_r$ give the R594 gas equations in proper time. The derivative of $W$ in the two shape directions is the projected pressure and curvature force. The constraint recovers the trace. The expanding solution reaches $v_f=\log(8/3)$ by the positivity argument in R595.

**The useful identity** follows directly from the root.

```math
 H_a=\frac{2V f}{3\kappa H}=\frac f\theta,\qquad
 \int_0^{v_f} H_a(v,X(v),a)\,dv=\int_0^{t_f} f\,dt=S.
```

The phase that the classical calculation assigned to a material cell is the derivative of the joint generator integrated along the orbit. Differentiating the integral of $H$ *including* motion of $X$ would give a different expression. Pressure, constraint adjustment and the phase now come from the same function.

## 3. Response of that phase

Evaluate on each central orbit at $a_0$. Set $M=\partial X(v)/\partial X(0)$, $u=\partial_a X(v)$ at fixed initial reduced coordinates, and $h_v=M^T H_{Xa}$. Then
$$
 M'=JH_{XX}M,\quad u'=JH_{XX}u+JH_{Xa},\quad M(0)=I,\quad u(0)=0.
$$
Symmetry gives $M^TJM=J$ and $`u(v)=M(v)J\int_0^v h_s\,ds`$. Therefore

```math
 \ell=\nabla_{X(0)} S=\int_0^{v_f} h_v\,dv,\qquad
 K=\partial_a S=\int_0^{v_f} H_{aa}\,dv+
 \int_{v>s} h_v^T J h_s\,ds\,dv .
```

The second term includes motion of the gas and geometry. It reappears from noncommutation in [the quantum calculation](Limit.md). There is no fitted spring or environment coupling.

[Analytic gradient and Hessian integration](tangent.txt) checks each component against complex-step differentiation. The six actions agree with the earlier enclosures to within $10^{-15}$ in floating point. [Proper-time intervals](proper.txt) give independent bounds for the sensitivities. Holding the initial expansion fixed by changing the mass reverses the sign of $K$. That control describes a different material.

## 4. What has been assumed?

For total coordinate volume $V_0$ the reduced action has a prefactor $V_0$. With $`N=n_*V_0`$, $\Omega=M/\hbar$ and $`n_* M=1`$, its quantum of action per coordinate volume is $h=\hbar/V_0=1/(N\Omega)$. Varying $N$ at fixed density can enlarge a transverse torus period without changing the twist. This is a family of larger homogeneous systems. Subdividing a fixed amount of matter into arbitrarily many equally massive cells would violate the normalization.

Each copy contributes to the spatial average of $A$ and feels the same global volume. This **projection onto homogeneous modes** is the key physical limitation. It suppresses all stress variations at nonzero wave number, treats axial radiation by its conserved energy, fixes the gauge and expanding branch before quantization, and gives no apparatus for preparing the initial packet. This is a common reduced quantum dynamics. Its selection from observer axioms and its survival under local gravitational fluctuations remain open.
