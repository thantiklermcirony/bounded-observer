[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R123/Recoil/Stress.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Where the energy goes while the bit is being written

[Receiver](README.md) · [Quantum estimates](Estimates.md) · [Numerical checks](../../../../papers/records-2026-12-25/Inside-R123/Recoil/check.txt)

The calculation below keeps a particular order of approximation. First evaluate the expectation of the quantum field stress on the fixed-center solution, retaining the whole speed profile and the vacuum scalar. Next find the classical motion and stress needed to balance this force to leading order in inverse support mass. The displacement is of order $M^{-1}$. Its effect on the support **energy density** is of order one. Finally use the conserved difference between the two message histories as a retarded linearized gravitational source. This last step assumes that mean stress is an appropriate source.

## 1. Static field currents

Write $T(t,x)$ for the expectation of the free normal-ordered kinetic density of the two delayed species. The transformation rule in the [operator note](Estimates.md) applied for an infinitesimal flow gives
$$
 \partial_t T+v\partial_xT+2v'T=Cv''',\qquad C=1/(12\pi).
$$
The central term follows by expanding the inverse flow as $x-tv(x)$ to first order in $t$. Use

```math
 e=vT+\frac C2\,\frac{v'^2}{v},\qquad
 j=v^2T-C(vv''-v'^2/2),\qquad \Pi=v^3T.
```

For the other rails add their free stress with $v=1$. The integral of $e$ is the branch Hamiltonian. The derivative term in $j$ integrates to $3C\int v'^2/2$. This is the scalar in the heavy support's mechanical momentum. We obtain
$$
 \partial_t e+\partial_xj=0,\qquad
 \partial_tj+\partial_x\Pi=f,\qquad
 f=v^2v'T+C v^2 v''' .
$$
These equalities follow by differentiation. In particular the vacuum term is required in the energy current to cancel the derivative anomaly. The choice of $\Pi$ specifies one local division of stress between field and support. Adding a compact stress to one and subtracting it from the other changes the local force partition. The total impulse is unaffected. The present assignment has the transport flux $v^3T$ and gives a smooth localized reaction for smooth inputs.

The momentum balance agrees with the heavy-body limit. In the canonical convention the instantaneous force on the receiver from its translated velocity profile is $`\int v'T\,dx`$. The hidden term in mechanical momentum is the difference between integrated free momentum and integrated energy current. Its time derivative, by the transport equation, is

```math
 -\int(1+v^2)v'T\,dx-C\int v^2 v'''\,dx .
```

Adding the two yields $`-\int f\,dx`$. Thus the recoil in the moving Hamiltonian and the net force demanded by a symmetric stress tensor agree at leading order. This checks a local origin of the sign reversal.

## 2. A support with a finite sound speed

Condition on one center and take its station interval $I$ of length $w$, including the full region where $v\ne1$. For an elastic material line of initial mass per length $\mu=M/w$ use longitudinal displacement $\xi(t,x)$ with

```math
 \mu(\xi_{tt}-c_s^2\xi_{xx})=-f,\qquad
 \xi_x|_{\partial I}=0,\qquad 0<c_s<1.
```

For the difference between histories take zero initial displacement and velocity and use their force difference. For an absolute comparison one must also match the initial mechanical momentum. A real initial center wave has zero mean canonical momentum. The free field vacuum at the station still carries the initial current scalar $j_0=3C\int v'^2/2$. Thus the initial mean mechanical momentum is $-j_0$ to leading order. Choose uniform initial velocity $-j_0/M$ and zero displacement for this common background. Both the initial drift and the subsequent vacuum force cancel in the message comparison.

Local forcing and Neumann reflection give a causal retarded solution by the ordinary wave equation with even reflected source. The mean rest mass is positive, and the quadratic elastic energy is $\frac{\mu}{2}\int_I(\xi_t^2+c_s^2\xi_x^2)dx$. For bounded force and fixed duration, the one-dimensional characteristic formula bounds the strain and velocity by constants of order $1/M$. Work and elastic energy are then of order $1/M$. No rigid instantaneous transmission of the pressure is used.

Through order one after the rest term the support energy, momentum and pressure are the distributions
$$
 e_s=\mu\mathbf1_I-\partial_x(\mu\mathbf1_I\xi),\qquad
 j_s=\mu\mathbf1_I\xi_t,\qquad
 \Pi_s=-\mu c_s^2\mathbf1_I\xi_x .
$$
The endpoint delta terms in $e_s$ represent displaced faces. Without them the first energy moment would be incorrect. The field and support satisfy
$$
 \partial_t(e+e_s)+\partial_x(j+j_s)=0,\qquad
 \partial_t(j+j_s)+\partial_x(\Pi+\Pi_s)=0
$$
as distributions. The Neumann condition cancels the endpoint pressure terms. In the full theory the wall speed would feed back into the packet and the mechanical work would need to be included at the next order. This construction is for the leading response. It has the same center motion as the heavy quantum calculation, without adding a second moving body.

For a delayed pulse compared with its bypass, the force difference ends after passage because the difference in $T$ in the material then vanishes. The support retains no final momentum at this order. Its uniform displacement relative to the bypass is $E\delta/M$ in the active branch by the integrated current calculation. Every other Neumann mode after passage has frequency $n\pi c_s/w$ with $n\ge1$. Its displacement, velocity and stress perturbation average to zero in a period $2w/c_s$. The comparison subtracts the same vacuum evolution in each fixed branch. Taking the memory to start in the equal blank weights the delayed contribution by $1/2$. Averaging over the initial center distribution $|g(X)|^2$ smears the material profile by a fixed convolution and leaves the net first moment unchanged.

## 3. A weak-gravity consequence

This is an explicit embedding for testing stress conservation and a tidal signal. In flat spacetime multiply the line sources by a nonnegative smooth normalized compact transverse profile $\rho(y,z)$ shared by the rails and the support. Keep only $T^{00},T^{0x}=T^{x0},T^{xx}$ as above. No transverse components are needed for the four-divergence to vanish. This describes independent parallel elements in the stress calculation. It presupposes guidance of the quantum channel and does not derive transverse binding from a quantum field in three dimensions.

Take the **difference** between message histories, including the support stress. It vanishes before the front reaches the receiver, since the two free messages have identical incident energy densities. In Lorenz gauge and signature $(-,+,+,+)$, set

```math
 \Delta\bar h_{\mu\nu}(t,\mathbf x)=4G_{\rm N}
 \int \frac{\Delta T_{\mu\nu}(t-|\mathbf x-\mathbf y|,\mathbf y)}
 {|\mathbf x-\mathbf y|}\,d^3y.
```

This solves the linearized Einstein equation with retarded boundary conditions. The divergence vanishes by the two local balances. No effect of the message distinction can then occur outside the causal future of the receiver's interaction region. The common weak field of the original apparatus is subtracted. Require $G_{\rm N}M$ small compared with its physical size and use times short enough for treating its initial geometry and supports as given. Sending $M$ to infinity at fixed size and fixed nonzero gravity violates this approximation. The controlled quantity is the coefficient of $G_{\rm N}$ for fixed apparatus, followed by its leading heavy-mass term.

At sufficiently late times at a fixed exterior probe, the transient interaction stress is outside its past null cone. The continuing outgoing wave still enters the retarded integral far downstream. In this embedding it contributes no local linearized curvature there. To see this put $u=x'-t+R$, $R=|\mathbf x-\mathbf y|$ with source coordinate $x'$, transverse separation $r$, and $K=t+u-x$. For $t$ sufficiently large compared with the probe distance and all packet offsets, $K>0$ throughout the outgoing profiles, and
$$
 x'-x=\frac{K^2-r^2}{2K},\qquad R=\frac{K^2+r^2}{2K},
 \qquad dx'/R=du/K .
$$
The relevant source points are then beyond the apparatus. The outgoing part is proportional to $n_\mu n_\nu$ for a constant right-moving null vector, times a function only of $t-x$. Its trace vanishes and the perturbation is locally pure gauge by two differentiations along that null coordinate. The cancellation uses the co-propagating collimated profiles.

Now average the retarded support perturbation over one full acoustic period, after every point of the compact support is sampled beyond passage. This eliminates every oscillatory mode even though different points have different retarded times. Write $S(\mathbf y)$ for the unit-normalized initial support density including the center convolution, and

```math
 B(X)=\int \frac{S(\mathbf y)}{|\mathbf y-(X,0,0)|}\,d^3y,\qquad
 D=E\delta/2 .
```

Here $X$ denotes probe position relative to the initial mean body center. The time-averaged difference of the support energy densities is $-D\partial_x S$. Its Newtonian potential difference is $G_{\rm N}D B'(X)$. With the static sign convention $R_{0x0x}=\partial_x^2\Phi$ at linear order, the averaged tidal difference is
$$
 \boxed{\overline{\Delta R_{0x0x}}=G_{\rm N}D B'''(X)
        \sim -6G_{\rm N}D/X^4\quad (X\to+\infty).}
$$
For each mass element at axial distance $z>0$ behind the probe and transverse radius $r$, the differentiated kernel is $3z(3r^2-2z^2)/(z^2+r^2)^{7/2}$. The sign is strictly negative if $`z>\sqrt{3/2}\,r`$ across the support. The asymptotic statement takes a late enough viewing interval for each fixed distance. It compares curvature at the same background probe, not a ruler translated along with the receiver. A second apparatus or fiducial trajectory must be specified operationally.

The mean tide is an idealized prediction of this completion. Mechanical noise, stress fluctuations and the common static field could dominate it. The code tests the local anomalous identities and force balance numerically, and uses synthetic smooth profiles for the elastic and gravitational checks. The rounded packet certificate and the field algebra supply the quantum input separately. There is no experimental observation, estimate of detectability or claim that gravity is quantized here.
