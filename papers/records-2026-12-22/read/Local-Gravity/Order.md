[All studies](../../ORDER.md) · [Original source](../../collection/Local-Gravity/Order.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What changes when the reference stress gravitates?

[Guide](README.md) · [State differences](Excess.md) · [Classical propagation](../Clock-Tail/Curvature.md) · [Sign margins](../Clock-Tail/Turning.md)

**First semiclassical order in four spacetime dimensions.** Fix a Hadamard preparation and the renormalized local couplings. The stress and the force on the controllers then give a smooth source for a constrained linear Einstein and matter problem through time 8. There is a definite first correction to the clock difference. Even a finite local coupling invisible on the initial slice can shift that correction at order $\eta H^3$, where $\eta$ measures the size of field fluctuations. The classical signal is of order $H^3x^2$.

This is a calculation of coefficients. It supplies neither an exact semiclassical evolution nor a bound on higher orders. The higher derivative and initial state issues of the full problem are discussed by [Juárez-Aubry, Kay, Miramontes and Sudarsky](https://arxiv.org/abs/2205.11671).

## 1. Which preparation is being expanded?

Use signature $(-+++)$, $D_g=-\Box_g$, $Z=(T,\mathbf R)$, free comparison clock $S$ and quantum multiplet $U=(\psi,\chi_1,\chi_2,d)$ from [Excess](Excess.md). Put
$$
 P=D_g+A(Z),\qquad
 \tfrac12 U^\top A U=\tfrac12m^2|\boldsymbol\chi-m^{-2}\mathbf g(Z)\psi|^2.
$$
The idle species $d$ is free. Use normalized commutator scale $\eta$ and write the symmetric second moment on a given background as

```math
 \tfrac12\langle\{U_i(p),U_j(q)\}\rangle
 =u_i(p)u_j(q)+\eta\,C_{ij}(p,q),\qquad Pu=0.
```

Here $C$ is the symmetric covariance of a centred Hadamard state at unit commutator scale. For example, displace this state by a classical solution $u$, or mix the two displacements $\pm u$ equally. In the latter case the mean vanishes and the same formula holds. Propagation is in both arguments on the same geometry. The first term must follow changes in the geometry and the controllers.

Choose a smooth radial compact initial signal $u_\psi=xf(r)$ with $f=1$ through radius 24. Take all other field data for $u$ zero, including normal derivatives. Initially the spatial metric is Euclidean, $T=S=0$, $NT=1$, $NS=\sqrt2$, $\mathbf R=\mathbf y$, $N\mathbf R=0$ with future unit normal $N$. These are the classical data of [Turning](../Clock-Tail/Turning.md) with extra causal room. Work on compact subdomains inside the development, including the central tube through time 8. The homogeneous controllers and the absolute renormalized stress need not have compact support.

Specify the fluctuation state on the **leading** smooth globally hyperbolic background or a smooth globally hyperbolic extension. For existence see [Moretti, Murro and Volpe, Corollary 5.20](https://arxiv.org/pdf/2109.06685#page=50). Rotational averaging on a symmetric patch gives invariant two-point data, since the action of rotations preserves the equation and the Hadamard singularity. One can prepare data in a common smooth past with switches off. The choice is physical input. To interpret this coefficient as a derivative of a family, assume Hadamard preparations on the varied backgrounds with continuous subtracted coincidence jets in the required norms. Holding the entire singular kernel fixed as the metric varies would generally violate the Hadamard condition.

The selected modes in [Excess, section 3](Excess.md) require special care. A selected vacuum contributes $\eta(F\otimes F+B\otimes B)/2$. With $F$ of size $x/\sqrt\eta$ its own plateau variance is $x^2/2$. It cannot automatically be assigned to a bounded order-$`\eta`$ remainder. One must reorganize the leading data and check the complement as well. The displacement family here avoids that assumption.

## 2. A local prescription with balanced force

All sources in this section are evaluated on the leading solution. Subtract a geometrical Hadamard parametrix $\mathcal H_\ell$ at fixed length $\ell$ from $C$. Denote the remainder by $W$, using enough Hadamard terms for every displayed coincidence derivative. Brackets mean coincidence, with primed indices identified at the base point. Define

```math
\begin{aligned}
 M_{\mu\nu}&=\mathrm{tr}[\nabla_\mu\nabla_{\nu'}W],\\
 t_{\mu\nu}&=M_{\mu\nu}
 -\tfrac12 g_{\mu\nu}\big(M^\alpha{}_\alpha+\mathrm{tr}(A[W])\big)
 +\tfrac13 g_{\mu\nu}\mathrm{tr}[P_p W],\\
 F_a&=\tfrac12\mathrm{tr}(A_{,a}[W]).
\end{aligned} \tag{1}
```

This is an absolute source in a specified scheme. No physical reference state is subtracted. The last stress term accounts for the failure of the parametrix to solve the wave equation exactly. See [Moretti, Lemma 2.1 and Theorem 2.1](https://arxiv.org/pdf/gr-qc/0109048#page=7) for the scalar potential case.

Here is the check for the matrix potential. For a symmetric smooth remainder the divergence of the first two stress terms is
$$
 -F_a\nabla_\nu Z^a-\mathrm{tr}[\nabla_{\nu'} P_pW].
$$
This follows by differentiating coincidence in both slots and using $W(p,q)=W(q,p)^\top$. To evaluate the residual, let $\sigma$ be half the squared geodesic interval. On spacelike separation the singular expansion is
$$
 8\pi^2\mathcal H_\ell=\Delta^{1/2}I/\sigma+
 (V_0+V_1\sigma+\cdots)\log(\sigma/\ell^2)
$$
with van Vleck determinant $\Delta$. The transport equations cancel the pole and log terms. Through the first coincidence jet, applying $8\pi^2P_p$ leaves
$$
 -2\sigma^{;\mu}\nabla_\mu V_1-(\Box\sigma+2)V_1.
$$
Terms proportional to $\sigma$ have zero first jet. At coincidence $\Box\sigma=4$, its first derivative vanishes, and $[\nabla_{\nu'}\sigma^{;\mu}]=-\delta^\mu_\nu$. The two slot derivatives of $`\mathrm{tr}\,V_1`$ agree there by [bundle coefficient symmetry, Kamiński, Theorem 1](https://arxiv.org/pdf/1904.03708#page=2). Hence the traced residual for $8\pi^2\mathcal H_\ell$ is $-6\mathrm{tr}[V_1]$ and its primed derivative is $-2\nabla_\nu\mathrm{tr}[V_1]$. Since $C$ is a bisolution the same ratio holds for $W$. This proves
$$
 \boxed{\nabla^\mu t_{\mu\nu}=-F_a\nabla_\nu Z^a.} \tag{2}
$$
Only coefficient symmetry under interchange and transpose was used. Pointwise mass eigenvectors need not diagonalize the wave equation.

One can include finite local terms from a diffeomorphism invariant action $J[g,Z]$ by adding
$$
 t^J_{\mu\nu}=-\frac{2}{\sqrt{|g|}}\frac{\delta J}{\delta g^{\mu\nu}},
 \qquad F^J_a=-\frac{1}{\sqrt{|g|}}\frac{\delta J}{\delta Z^a}.
$$
Variation along compactly supported diffeomorphisms gives (2) for this pair. Fix these couplings together, including any terms in curvature, $`\mathrm{tr}\,A^2`$ or curvature times $`\mathrm{tr}\,A`$. The local structures occur in the [heat kernel coefficient, Vassilevich, equation 4.28](https://arxiv.org/pdf/hep-th/0306138#page=40). We allow controller dependence through $A$ only and keep $S$ free.

## 3. The first variation and the radial constraints

Write $g+\eta h$, $Z+\eta z$, $S+\eta s_1$, $u+\eta v$ through first order, unadorned fields denoting the leading solution. Let $\delta$ mean the coefficient of $\eta$ in classical expressions. With $T^{\rm cl}$ the entire canonical stress of $Z,S,u$ including $\tfrac12u^\top Au$, the equations are

```math
\begin{aligned}
 \delta G_{\mu\nu}-8\pi G\,\delta T^{\rm cl}_{\mu\nu}&=8\pi G\,t_{\mu\nu},\\
 P v&=-(\delta D_g)u-A_{,a}z^a u,\\
 D_g z^a&=-(\delta D_g)Z^a-v^\top A_{,a}u
 -\tfrac12 u^\top A_{,ab}u\,z^b-F_a,\\
 D_g s_1&=-(\delta D_g)S .
\end{aligned} \tag{3}
```

For any fixed scalar $b$,

```math
 (\delta D_g)b=h^{\mu\nu}\nabla_\mu\nabla_\nu b+
 (\nabla_\mu h^{\mu\nu}-\tfrac12\nabla^\nu h^\alpha{}_\alpha)\nabla_\nu b .
```

All changes in the classical stress, including its metric dependence, must be retained. A change in the fluctuation stress or force under this variation carries another factor of $\eta$. Thus even the fourth metric derivatives in local counterterms are known functions of the leading solution at this order.

Keep initial spatial metric, scalar positions, normal velocities, lapse one and shift zero fixed. Set $\rho=t(N,N)$ and $j=t(N,\partial_r)$ on the initial ball. This $j$ is the covariant mixed component. With positive expansion convention $K_{ij}=\tfrac12\mathcal L_N\gamma_{ij}$, angular eigenvalue $w$ and radial eigenvalue $a$, the constraints through first order read

```math
\begin{aligned}
 2(a-w)/r-2w'&=8\pi G\eta j,\\
 2w^2+4wa&=16\pi G(3+x^2 f'^2/2+\eta\rho).
\end{aligned}
```

The first line is $`D_jK^j{}_r-D_r\mathrm{tr}\,K`$. Set $H^2=8\pi G>0$. The expanding leading solution and its first variations are

```math
\begin{aligned}
 w_0^2&=H^2+\frac{8\pi G}{r^3}\int_0^r b^2 x^2 f'(b)^2/2\,db,\qquad
 a_0=w_0+rw_0',\\
 w_1&=\frac{4\pi G}{r^3w_0(r)}\int_0^r b^2
       \big[\rho(b)-b w_0(b)j(b)\big]\,db,\\
 a_1&=w_1+rw_1'+4\pi G r j .
\end{aligned} \tag{4}
```

Indeed substitution of the momentum equation into the Hamiltonian constraint produces the derivative of $r^3w^2$. Smooth rotation invariance makes $\rho$ even and $j$ odd at the centre, so $a_1-w_1=O(r^2)$. In particular $w_1(0)=4\pi G\rho(0)/(3H)$. Fixing the original expansion independently of the quantum density would generally violate the constraint.

Use common harmonic coordinates with the remaining initial gauge derivatives determined by harmonicity at each order. The reduced system (3) is a linear wave system on a smooth fixed slab. Its couplings outside the diagonal wave operators contain at most first derivatives of the variations. Standard [wave estimates and harmonic constraint propagation](https://link.springer.com/article/10.12942/lrr-2012-9) give a unique smooth response on the interior domain. Indeed the classical matter equations with added force $-\eta F_a$ give divergence $+\eta F_a\nabla_\nu Z^a$ through this order. Equation (2) cancels it, including the connection variation implicit in the classical divergence. The linearized Bianchi identity then gives a homogeneous gauge subsidiary equation with zero initial data by (4). The corrected $S/\sqrt2$ still equals harmonic time through first order.

## 4. Bound the change at the material event

Let $p$ have $Z(p)=(s,\mathbf y)$ with $6.5\le s\le7.5$, $|\mathbf y|\le1/4$. Write $Y=T-S/\sqrt2$. The variation of the reading is

```math
 Y_1(s,\mathbf y)=
 (z^T-s_1/\sqrt2)(p)-\partial_\mu Y(p)
  \big[(\partial Z)^{-1}\big]^\mu{}_a(p)\,z^a(p).
 \tag{5}
```

The last term moves the event to maintain both clock and rod labels. The same formula integrates against a fixed material weight.

Here are sufficient estimates with the expansion dependence visible. Take $\mathcal T,\mathcal F$ to bound $t,F$ on the causal slab and $\mathcal R,\mathcal J$ to bound $\rho,j$ on its initial ball. Smooth norms with spare derivatives suffice, for example $C^{12}$ in regular harmonic coordinates with $j$ measured as a spatial covector. Work inside the plateau. Define
$$
 B=H\mathcal R+H^2(\mathcal J+\mathcal T+\mathcal F).
$$
The radial formulas and the fixed-time wave energy estimate give
$$
 h=O(B),\qquad (z,s_1)=O(\mathcal F+B),\qquad v=O(|x|(\mathcal F+B))
$$
with several derivatives. To see the factors, divide $u,v$ by $x\ne0$ first. The matter system has bounded coefficients with sources controlled by $h,\partial h,F$. The metric initial derivatives are $O(H\mathcal R+H^2\mathcal J)$, and every matter source in the metric equation has a factor $8\pi G=H^2$. A joint energy estimate followed by the metric estimate gives the displayed powers. Constants can be uniform for small $H,x$ on the fixed slab. The four input norms themselves can depend strongly on the state and parameters.

There is a useful refinement. For $x^2\le H$,

```math
 \boxed{\displaystyle
 \frac{8\pi Y_1(s,\mathbf y)}{H^3}
 =-\int (s+\tau) F_T\,dV_g
 +O\!\left((H+x^2/H)\mathcal F+\frac{x^2 B}{H^3}\right).} \tag{6}
```

The integral uses the leading geometry and harmonic time $\tau$. To verify it, subtract the last two clock equations of (3). The source $-F_T$ and the variation of the classical potential force are confined to the two original compact windows. The latter variation is $O(x^2(\mathcal F+B))$. The additional source $-(\delta D_g)Y$ can extend across the slab and is $O(x^2B)$ because $Y=O(x^2)$ globally there. Bound this last term directly by a wave estimate.

For the compact sources only, [Curvature, sections 2–3](../Clock-Tail/Curvature.md) compares propagation with the homogeneous metric up to $O(H^2x^2)$ times the smooth source norm. In that metric the observation is strictly timelike to the entire source. The direct cone misses, and at slope $\sqrt2$ the interior kernel in volume measure is $H^3(s+\tau)/(8\pi)+O(H^4+H^3x^2)$. The same comparison with one spare derivative gives $\partial Y=O(x^2(H^3+H^2x^2))$ on the receiver tube. This bounds the event shift in (5) and proves (6). No support restriction was placed on the quantum stress itself.

For the **truncated** prediction the sign is secure if
$$
 \eta\sup |8\pi Y_1/H^3|<0.001 x^2
$$
in the [strict classical regime](../Clock-Tail/Turning.md). With uniformly bounded input norms a sufficient asymptotic hierarchy is $\eta=o(\min(x^2,H^2))$ and $x^2/H\to0$. For a given state one could instead evaluate (3)–(5) with validated error bounds. Hadamard regularity ensures smoothness on compact sets and supplies no state-independent numerical upper bound on these norms.

## 5. A coupling that changes the first clock coefficient

Consider the finite local action contribution

```math
 J_c=-c\int L(Z)\,dV_g,\qquad
 L=\mathrm{tr}\,A^2-2m^4=2|\mathbf g|^2+|\mathbf g|^4/m^4 .
```

The constant fixes this addition to zero when the apparatus is off. It gives $t^c=-c Lg$ and $F^c_a=cL_{,a}$, so both initial corrections in (4) vanish for this change. Applying (6) to the difference of two first-order solutions gives

```math
 \boxed{\displaystyle
 \frac{8\pi(Y_{1,c}-Y_{1,0})}{H^3}
 =c\int L(t,\mathbf y)\,dt\,d^3y+O\big(|c|(H+x^2/H)\big).}
```

Indeed $B=O(H^2|c|)$ for this change. Replace the controllers and volume in the integral of (6) by their flat values with error $O(|c|(H+x^2))$, then integrate $`-(s+t)c\,\partial_t L`$ by parts. The integral of $L$ is strictly positive for either nontrivial design.

For example, suppose the four source norms in section 4 stay bounded for the baseline scheme. Along $x^2=o(H^2)$ and $\eta=\lambda x^2$ with fixed $\lambda>0$, (6) bounds the baseline truncated reading after multiplication by $8\pi/(H^3x^2)$. The change in this normalized reading tends to $\lambda c\int L$. Fixed finite choices of opposite, sufficiently large $c$ can therefore give opposite signs in the truncation even with the same initial gravitational data and the same fluctuation state.

This sensitivity identifies a coupling to calibrate. Once renormalized couplings are matched, a change of subtraction convention with compensating changes in those couplings is physically equivalent. No uniform control of the omitted orders along the example path has been established, so this argument cannot certify a reversal in the full nonlinear evolution.
