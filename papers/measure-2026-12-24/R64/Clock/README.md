# Use the volume as a clock

**R64 · Reduced dynamics of a homogeneous gravitating reader**  
[Classical reference](../../R63/Memory/README.md) · [Quadratic return model](../../R63/Echo/README.md) · [Checks](check.py) · [Transcript](results.txt) · [Lean](Clock.lean) · [Compiler log](Lean-log.txt)

The expanding solution crosses each volume between launch and doubling once. This makes it possible to compare different memory branches at the same physical stretch of the material, even if their elapsed proper times differ. The price is a square root involving the kinetic and potential energies of **all three** remaining canonical pairs. A memory-dependent term inside that root affects the rate of the clock as well as the equations of motion.

Below we derive the common classical symbol. We give a finite-region Weyl quantization and, separately, an optional global spectral square root with explicit restrictions. The two orderings need not give the same evolution. A signal estimate for one does not transfer automatically to the other.

## 1. Keep the lapse until the constraint is obtained

Use $c=8\pi G=1$ with zero cosmological constant. On a marked three-torus of coordinate volume $\mathcal V$, take

```math
 ds^2=-N^2d\lambda^2+\sum_{i=1}^3 e^{2\ell_i}(dx^i)^2,
 \qquad dt=N\,d\lambda,\qquad N>0.
```

All initial stretches are one. Set
$$
 V=e^{\ell_1+\ell_2+\ell_3},\quad
 u=\ell_1-\ell_2,\quad r=\ell_3-(\ell_1+\ell_2)/2,\qquad
 (X,Y,Z)=V^{4/3}(e^{-u+2r/3},e^{u+2r/3},e^{-4r/3}).
$$
Thus $X=V^2e^{-2\ell_1}$ and cyclically. The wave-map metric is $d\sigma^2+f(\sigma)^2d\chi^2+d\chi_2^2+d\chi_3^2$ with $f=\cosh,1,\cos$ for $K=-1,0,1$. Keep $\sigma$ homogeneous and the three angle fields equal to $k x^i$ in their respective directions. Their periods must fit the torus, for example $k$ times each coordinate period must belong to $2\pi\mathbb Z$. The momenta of the winding fields vanish. Their divergence equations hold because all coefficients are spatially constant. There is no momentum flux or off-diagonal stress.

For $1\le V\le2$, write
$$
 s=V-1,\quad F=(2-V)^3,\quad Q=3u^2/4+r^2,\quad
 L=1/16,\quad M=15/16,\quad k=\epsilon,
$$
$$
 E=M+F[L(1+Q)+s^2\beta\epsilon^4(3u/4-r/2)],
 \qquad E_j=E+B_j(V,u,r).
$$
These are energies **per unit initial volume**. The prescribed branch response $B_j$ is a smooth strain energy with no momentum dependence. We assume a fixed diagonal memory basis and homogeneous material. A spatially confined cell with inhomogeneous gravitational stress is outside this reduction. A special choice is
$$
 B_j=\alpha_j w(V)u/V,\quad
 \alpha_j=jL v_c/\mathcal V=j\Omega h,\qquad
 h=\hbar_{\rm eff}/\mathcal V,\quad \Omega=Lv_c/\hbar_{\rm eff}.
 \tag{1}
$$
Here $v_c/\mathcal V$ specifies how much of the homogeneous load contributes to the read. The original interaction uses $w=VF$. A signed weight is a different material law. The stress in branch $j$ uses $p_{ij}=-\partial_{\ell_i}E_j/V$. In particular an engineered dependence on $V$ carries pressure. Replacing $E_j$ by the mean over levels before reduction would be a different prescription.

Use a dot in this paragraph for $d/d\lambda$. The flat-slice gravitational kinetic term per initial volume after removing the time boundary derivative is $V[\sum_i\dot\ell_i^2-(\sum_i\dot\ell_i)^2]/(2N)$. This also follows from the diagonal curvature formula by integrating the second time derivatives by parts. Inserting the strain variables, the total Lagrangian per initial volume is
$$
 \mathscr L_j=-\frac{\dot V^2}{3NV}
 +\frac V N\left(\frac{\dot u^2}4+\frac{\dot r^2}3+\frac{\dot\sigma^2}2\right)
 -\frac{Nk^2}{2V}(Xf^2+Y+Z)-N E_j .
$$
Define $W=dV/dt$, $d\tau=dt/V$, and primes from now on as $d/d\tau$. The canonical momenta **per initial volume** are
$$
 p_V=-2W/(3V),\qquad p_u=u'/2,\qquad p_r=2r'/3,\qquad P=\sigma'.
$$
The canonical action is $`\mathcal V\int[p_V\,dV+p\cdot dq-N\mathscr C_j\,d\lambda]`$ for $q=(u,r,\sigma)$, $p=(p_u,p_r,P)$ and
$$
 \mathscr C_j=\frac1V\left(D_j-\frac34 V^2p_V^2\right),\qquad
 D_j=p_u^2+\frac34p_r^2+\frac12P^2+\frac{k^2}2(Xf^2+Y+Z)+VE_j .
$$
Varying the lapse imposes $\mathscr C_j=0$, or $W^2=3D_j$. Variation of $V$ still supplies its conjugate equation. On the expanding branch $p_V<0$ the reduced action is $`\mathcal V\int[p\cdot dq-\mathscr H_j\,dV]`$ with

```math
 \boxed{\mathscr H_j=-p_V=\frac{2}{\sqrt3\,V}\sqrt{D_j}} .
 \tag{2}
```

This use of $V$ is valid only where $D_j>0$ and the expanding branch persists. A compact tube separated from the turning set suffices for a local calculation.

## 2. Signs, source terms and clock calibration

For a derivative in a remaining phase-space coordinate or parameter at fixed $V$,
$$
 \partial\mathscr H_j=\frac{\partial D_j}{VW},\qquad
 W=\sqrt{3D_j},\qquad \frac{d\tau}{dV}=\frac1{VW}.
 \tag{3}
$$
Set $A=k^2X f^2$, $B=k^2Y$, $C=k^2Z$, $U=2p_u$, $H=3p_r/2$. Hamilton's equations, rewritten in $\tau$, are

```math
 \begin{aligned}
 u'&=U,\quad r'=H,\quad \sigma'=P,\quad V'=VW,\\
 U'&=A-B-2V\partial_u E_j,\\
 H'&=C-(A+B)/2-\tfrac32V\partial_r E_j,\qquad
 P'=-k^2X f\,\partial_\sigma f,\\
 W'&=A+B+C+\tfrac32 V(E_j+V\partial_V E_j).
 \end{aligned}
```

The last identity follows by differentiating $W^2=3D_j$ and using $`\{D_j,\mathscr H_j\}=0`$ at fixed volume. This recovers the earlier pressure equations. In (1) the extra contributions to $U',W'$ are $-2\alpha_j w$ and $(3/2)V\alpha_j w_V u$. For a vector coupling $`VB_j=\alpha\,d_j(V)\cdot(u,r)`$ the kicks in $(U',H')$ are $-\alpha(2d_{j1},3d_{j2}/2)$. They are not equal-mass Cartesian momenta in these coordinates.

For example the cyclic permutation of axes sends $(u,r)$ to $(-u/2-r,3u/4-r/2)$. Its cotangent lift sends $(p_u,p_r)$ to $(-p_u/2-3p_r/4,p_u-p_r/2)$. Both $Q$ and the shear kinetic term are invariant. With $f=1$ and $\beta=0$ an exact permutation of the branch couplings therefore relates the respective reduced Hamiltonians. Symmetry alone does not imply equal final wave packets after tracing out the motion.

### Proper time and what can bias it

Along a classical solution,
$$
 t(2)-t(1)=\int_1^2\frac{dV}{\sqrt{3D_j}} .
$$
One independent check is to add a constant rest density per initial volume $\mu$ to $E_j$. Then $\partial_\mu\mathscr H_j=1/W$ at $\mu=0$. A cyclic canonical clock with momentum $\mu$ would advance in proper time by Hamilton's equation. A nonzero loading changes the solution. Likewise $\partial_{\alpha_j}\mathscr H_j=wu/(VW)$ in (1). The derivative of the on-shell action per initial volume at **fixed configuration endpoints and fixed volumes** is $`-\int wu\,d\tau`$. For moving endpoints include $`[p\cdot\partial_{\alpha_j}q]_1^2`$. Dropping this term in a comparison of displaced packets can give a wrong phase.

An explicit bound measures the error of inserting a common clock by hand. For two values $D,\tilde D\ge d>0$ at the same $V$,

```math
 |(3D)^{-1/2}-(3\tilde D)^{-1/2}|
 \le\frac{|D-\tilde D|}{2\sqrt3\,d^{3/2}} .
```

Integrating against $|wu|/V$ bounds just the rate error at the given trajectory. Changes to the trajectory require their own estimate. A monotone relabeling of volume, such as $\log V$, only rescales (2) by the Jacobian. The proper time of another branch is not generally such a common relabeling.

## 3. A reduced quantum model

Use $`\mathbb C^3\otimes L^2(\mathbb R^3,du\,dr\,d\sigma)`$ and $p=-ih\nabla_q$. The factor $h=\hbar_{\rm eff}/\mathcal V$ follows from the overall action, even when the active load is a small fraction of the torus. The memory sectors are orthogonal. Each evolves by $`ih\partial_V\psi_j=\widehat{\mathscr H}_j(V)\psi_j`$. Quantization follows classical reduction here. The real-line continuation of $\cos^2\sigma$ in the potential is a choice for the reduced degree of freedom. Near the equator the chart is regular. A global quantization of maps into a sphere would have to address the polar coordinate singularities and identifications.

**Finite-region law.** Take a real smooth symbol agreeing with (2) on the phase-space tube under study and cut it off smoothly inside $D_j>0$. Use Weyl quantization with kernel

```math
 (2\pi h)^{-3}\int e^{i(q-y)\cdot p/h}\,
 \mathscr H^{\rm cut}_j(V,(q+y)/2,p)\,d^3p .
```

For compact phase-space support it is a bounded self-adjoint operator at each fixed $h>0$ by the square-integrable kernel identity. Smooth volume dependence on a common compact set gives norm-continuous generators and a unitary propagator by the integral equation. This law needs no assumption of global positivity of the unmodified symbol. Its agreement with (2) on the tube is a statement about the symbol. Control of propagation and of the effect of tails requires separate estimates.

**Ordering matters.** Even on test states where all expressions exist, imposing $`(-ih\partial_V+\widehat{\mathscr H}_j)\psi=0`$ gives

```math
 [(-ih\partial_V)^2-\widehat{\mathscr H}_j^2]\psi
 = ih(\partial_V\widehat{\mathscr H}_j)\psi .
```

A naive second-order constraint has no such term. Also the Weyl quantization of a square root need not equal the spectral square root of the quantized radicand. Neither a unique ordering nor a unique quantum choice of time follows from this minisuperspace construction.

## 4. An optional global square root and its limitation

This section concerns an independent law for **one explicit example**. It supplies no propagation estimate for the cutoff Weyl model. Take $0\le\epsilon\le1$, $|\beta|\le1$, $|\alpha_j|\le1/32$ in (1) and allow permutation of the axes in $u$ in the last term. Use the signed weight of the [quadratic return experiment](../../R63/Echo/README.md), with the following definitions on $1\le V\le2$,

```math
 z=s^4(1-s)^4(s-c_*),\quad c_*\in[0.46,0.47],\quad
 D_0=3V^3(M+LF),\qquad
 w=D_0 z_{VV}+\tfrac12(D_0)_V z_V+3LVF z .
```

Here $D_0$ denotes the squared background $V'$ used to program the weight. It differs from the radicand $D_j$. The weight is a prescribed function of volume. One does not compute it anew using the unknown branch history.

### A lower bound on all of configuration space

Write $w=(2-V)^2 R(s)$. The [exact polynomial check](check.py) establishes
$$
 (1-s)R(s)^2<90 V^2,\qquad w^2\le90V^2F .
$$
It checks the two endpoint centers by rational Bernstein coefficients on subdivided intervals. For degree $n$, the conversion of powers $s^k$ to Bernstein coefficients at index $i$ gives $\binom ik/\binom nk$ for $k\le i$ and zero otherwise. Half-interval subdivision uses repeated averaging. Positivity of all coefficients implies positivity on each interval by the nonnegative partition of unity. Convexity of $R^2$ in the center extends the bound between endpoints.

Put $y=\sqrt{FQ}$. Since $|3u/4-r/2|\le\sqrt Q$, $|u|\le2\sqrt{Q/3}$ also after permutation, and $\max Fs^4<1/100$, the two linear terms in $E_j$ together have magnitude at most
$$
 (1/10+\sqrt{120}/32)y < (4/9)y\quad(y>0).
$$
At zero both vanish. Completing the square gives
$$
 E_j\ge\frac{15}{16}+\frac{y^2}{16}-\frac49y
 \ge\frac1{16}+\frac{FQ}{256}.
 \tag{4}
$$
This is a bound on the homogenized law. It does not establish positivity of every possible localized realization.

The restriction has content. Use the rounded center $0.46179258$, $\alpha_j=1/16$, $\beta=0$, $K=0$, $k=\epsilon=10^{-200}$, $V=49/25$, $u=-700$, $r=0$ and zero momenta. Direct rational evaluation gives $VE_j<-1.52$. The winding term is bounded above by $2(3^{700}+2)10^{-400}$, so $D_j<-1$. This is far outside the near-isotropic calculation. A localized smooth test function in a region of negative potential has negative quadratic form for sufficiently small $h$ because its kinetic cost scales as $h^2$. One cannot simply take a positive global square root at unrestricted load.

### Unitary evolution, including the last volume

Let $\mathcal D(V)$ be the Friedrichs operator of the radicand on one branch. On compactly supported smooth states it has kinetic term $-h^2(\partial_u^2+3\partial_r^2/4+\partial_\sigma^2/2)$ and the multiplication potential in $D_j$. Use

```math
 \mathcal H(V)=2\mathcal D(V)^{1/2}/(\sqrt3\,V).
```

Here is a direct evolution argument addressing the disappearance of confinement at $V=2$.

* At each volume the closed form is positive by (4). On compact subintervals of $[1,2)$ the form domain is common. It consists of $H^1$ states with finite expectations of $Q$ and the nonnegative winding potential with $V^{4/3}$ removed. This follows from (4), the quadratic upper bound on the material terms and cutoff followed by local smoothing. This domain is the operator domain of $\mathcal H$.
* On these subintervals $|\partial_V\mathcal D|\le C\mathcal D$ in forms. Moreover the **upper** bound $\partial_V\mathcal D\le C_+\mathcal D$ holds uniformly up to two. In the material derivative the quadratic term is $L\partial_V(VF)Q\le-2L(2-V)^2Q$ and the linear coefficients are $O(2-V)$ since $\partial_V w=O(2-V)$. Completing the square leaves a bounded upper remainder. The winding derivative is at most $4/3$ times the winding potential. Integrate these form inequalities to compare successive volumes by exponential factors.
* Approximate by freezing $\mathcal H$ at the left endpoint of each interval and multiplying the resulting unitaries. A frozen step preserves its own $\mathcal D$ expectation. At the next endpoint the upper comparison multiplies that expectation by at most $\exp(C_+\Delta V)$. Thus states starting in the common domain have a uniform forward bound on the norm of the acting Hamiltonian. On compact interior subintervals the corresponding reverse bound holds too.
* For completeness, on an interior subinterval the forms of $\mathcal H(V)$ at nearby volumes also differ by relative $O(|\Delta V|)$. Positive square roots preserve form order by the scalar integral $`\sqrt x=\pi^{-1}\int_0^\infty t^{-1/2}x/(x+t)\,dt`$ and the reversed order of positive resolvents, which follows by maximizing $`2\mathrm{Re}\,\langle y,x\rangle-\langle x,(\mathcal D+t)x\rangle`$ over form vectors $x$. Polarization therefore bounds the mixed form difference on vectors of bounded energy by $C|\Delta V|$. For two frozen evolutions of the same initial vector the derivative of their overlap has magnitude at most $C$ times the sum of the mesh widths divided by $h$. Integrating gives a uniform strong Cauchy limit. Reverse evolution gives the inverse there. Testing against compact smooth vectors gives the Schrödinger equation by passage to the limit. Indeed the frozen generators applied to a fixed test vector converge weakly by the form comparison and their uniform norm bound. Lower semicontinuity retains the energy bound, so domain initial states solve the equation in the integral sense and uniqueness follows by differentiating the norm of the difference.
* As the final volume approaches two the forward energy bound makes the evolved domain vectors uniformly Lipschitz in volume, at fixed $h$. The adjoints applied to a **fixed** compact smooth vector $\varphi$ also have a Lipschitz bound $`\sup_{V<2}\|\mathcal H(V)\varphi\|/h`$, finite by the direct form formula. This follows either on each frozen step or by testing the equation. Density gives strong limits for both the unitaries and their adjoints, so the endpoint map is onto. No common domain at two is required.

In this spectral ordering a constant additional rest term has the exact derivative $`\partial_\mu\mathcal H|_0=(3\mathcal D)^{-1/2}`$ since the change to the radicand is $V\mu I$. Thus if $\mathcal U_\mu(V,1)$ denotes evolution with that term, its proper-time response is

```math
 ih\,\mathcal U_0(2,1)^\dagger\partial_\mu\mathcal U_\mu(2,1)|_0
 =\int_1^2\mathcal U_0(V,1)^\dagger(3\mathcal D(V))^{-1/2}\mathcal U_0(V,1)\,dV .
```

The derivative follows by the bounded perturbation integral equation, since (4) gives a uniform spectral gap and a uniformly bounded second derivative in $\mu$ near zero. A strain-dependent term need not commute with the kinetic energy, so the same scalar differentiation rule cannot be assumed for it.

## Reproduction and scope

Run `python -B check.py` for the exact coefficient bounds, the negative example and a separate floating-point comparison with the three zero-bias R63 rows. It uses the reduced Hamiltonian, with the earlier $w=VF$ for the accumulated integral. [Results](results.txt). Run `lean -DwarningAsError=true Clock.lean` with Mathlib for eight algebraic statements covering the kinetic identity, Legendre transform, root sign, derivative conversion, time response, forces, permutation and coercivity. [Axiom log](Lean-log.txt). The operator construction and field equations are written arguments.

These quantizations retain three homogeneous pairs after the volume reduction. They omit spatial perturbations, localized interactions and the other gravitational degrees of freedom. No common proper-time read, universal echo cancellation or equivalence to a quantization of the unreduced Einstein constraints follows from (2).
