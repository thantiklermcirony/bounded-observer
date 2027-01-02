# A local curvature reading of the hidden sign

**R594 · A scalar inverse and an independent coupled evolution**

[Nonlinear Taylor solver](evolution.py) · [Exact output](evolution.txt) · [Two-plane comparison](Cross.md) · [Homogeneous blind spot](../Draft-R593/Moments.md)

For the tetrahedral gas, a small region with a **linear gradient of expansion shear** suffices. Within the family below, a curvature measurement at one event determines both the speed and the preference for one tetrahedron over its opposite, relative to the shear. The decoder does not need a labelled spatial frame, particle mass, source strength or beam calibration. It needs a specified family of initial states and exact local derivatives. A curvature derivative is an ideal limit of nearby readings.

## 1. An explicit comparison

Use synchronous time with metric $dt^2-h_{ij}dx^i dx^j$ and $G=\kappa T$. At time zero set
$$
 h=I,\qquad B=\tfrac12h^{-1}\dot h=H I+s z A,\qquad A_{xy}=A_{yx}=1
$$
with other entries of $A$ zero. Work in a neighborhood of $z=0$. The shear is transverse and trace free. Add a unit-mass resting stream with initial density
$$
 \rho_r(z)=\frac{3H^2-s^2 z^2}{\kappa}-\rho_g .
$$
This satisfies the scalar constraint. Choose parameters giving strictly positive resting density at the centre, and restrict to a small patch. The zero total momentum and zero divergence of the shear satisfy the momentum constraint. A global linear profile with this positive density would be impossible. A smooth bounded shear with the same local profile also works with the corresponding resting density.

Use unit-mass gas particles at momenta $p_i=\epsilon_i=\pm1$ with weights $(1+\beta \epsilon_x\epsilon_y\epsilon_z)/2$, $|\beta|\le1$. Each has energy 2 and the total gas density is 8. Set $\kappa=1/3$ and $H=1$. At the central event the pressure is isotropic, $G_{00}=3$, and the Ricci scalar is $R=-1$ for every bias. Write $C^2=C_{abcd}C^{abcd}$ for the signed contraction of the Weyl tensor. In these units the exact result is
$$
 C^2=-16s^2,\qquad
 J=\Box R-\frac18 C^2+\frac{77}{24}=\frac{s\beta}{3},\qquad
 \boxed{\frac{12J}{\sqrt{-C^2}}=\mathrm{sgn}(s)\beta}\quad(s\ne0).
$$
The sign is relative. Reversing both the shear gradient and the gas gives the same scalar. The invariant uses at most four derivatives of the metric. For a change of length units in this particular normalization divide $\Box R$ and $C^2$ by $R^2$ before applying the numerical formula.

At $s=3/5$ the biases $-1,-1/2,0,1/2,1$ give $J=-1/5,-1/10,0,1/10,1/5$. An absolute error below $1/20$ in $J$ resolves this fixed menu given the calibration. At $s=0$ the five readings coincide, and the ratio is undefined. The experiment uses a spatially structured geometry with a compensating source. It does not contradict the no-go result for a homogeneous room.

## 2. Decoding without knowing the speed, density or gradient

Allow particles of one unknown mass $m>0$, momenta $p_i=q\epsilon_i$ with $q>0$, and weights $c(1+\beta\epsilon_x\epsilon_y\epsilon_z)/2$. Keep $H>0$. Write $E=\sqrt{m^2+3q^2}$, $X=q^2/E^2$ and $\rho_g=4cE$. At the centre the mixed Einstein tensor has timelike eigenvalue $K=3H^2$ and three spacelike eigenvalues $-P$ with $P=\kappa\rho_g X$. Let $U$ be its future unit timelike eigenvector. The gradient of $R$ is temporal at the event. Let $R_1=U^a\nabla_a R$ and $R_2=U^aU^b\nabla_a\nabla_b R$. These are the first two proper-time derivatives along the normal geodesic.

Form the following quantities solely from the geometry.
$$
 H=\sqrt{K/3},\quad b=\frac{R_1}{3H},\quad
 X=\frac{b-K+4P}{3P},
$$
$$
 R_{2,0}=-\frac32(K+P)b+K[-3K+(17-33X+27X^2)P].
$$
Then
$$
 \boxed{\mathrm{sgn}(s)\beta=
 \frac{R_2-R_{2,0}}{P(1-3X)\sqrt{X}\sqrt{-C^2}} .}
$$
This version uses the normal time derivatives, avoiding spatial differencing of the scalar. The algebraic curvature still requires a tidal measurement. The decoder loses sensitivity as $P$, $|s|$, $X$ or $1-3X$ approaches zero with the other factors bounded. A null gas has no massive trace response of this kind.

**Proof.** At the central point the unperturbed isotropic expansion gives $R=-K+3P$, $\dot K=-3H(K+P)$, $\dot H=-(K+P)/2$, $\dot P=-H(5-3X)P$ and $\dot X=-2HX(1-3X)$. These follow from the freely streaming energy $\sqrt{m^2+3q^2/a^2}$ and particle dilution $a^{-3}$, with $a(0)=1$. Hence $R_1=3H[K-(4-3X)P]$. Differentiating once more in the homogeneous reference gives $R_{2,0}$ above. At the central point the metric, its first two time derivatives and the volume factor through that order agree with the reference, by the initially flat spatial metric, isotropic stress and vanishing shear there.

The difference comes from phase-space transport. Let $\mu$ be the coordinate number distribution of the gas at $t=0$. Its initial time derivative vanishes. The canonical Hamiltonian is $E_h=\sqrt{m^2+p^Th^{-1}p}$. Differentiating the collisionless transport equation gives, at the event,
$$
 \partial_t^2 f=-\frac{2s p_xp_y}{E}\partial_{p_z}\mu.
$$
Here $E$ in momentum derivatives means $\sqrt{m^2+|p|^2}$ before evaluation on the support. The term in $R$ from the gas is $`-\kappa m^2(\det h)^{-1/2}\int f/E_h\,dp`$. Integration by parts yields

```math
 R_2-R_{2,0}=4\kappa s m^2\int\frac{p_xp_yp_z}{E^4}\,d\mu
 =4sP(1-3X)\sqrt X\,\beta .
```

The resting particles follow the normal geodesics. Their spatial variation contributes to $\Box R$ through $\partial_z^2 R=2s^2$, while their proper time response at the centre agrees with the reference.

The electric Weyl tensor vanishes at the event by spatial flatness, isotropic expansion and isotropic pressure there. The mixed Codazzi block $R_{0ijk}=\partial_j B_{ki}-\partial_k B_{ji}$ gives magnetic eigenvalues $s,-s,0$ up to overall sign, so $C^2=-16s^2$. Equivalently contract the whole Riemann tensor as in the solver. Combining these equations proves the second box. In the first example $R_1=5/2$, $R_{2,0}=-257/24$ and $\Box R=R_2+3HR_1-2s^2$, giving the first box.

## 3. Independent mixed-derivative test with gravity active

The [solver](evolution.py) uses rational bivariate Taylor arithmetic in $t,z$ to evolve the metric through total degree eight. It includes all six spatial metric components, even for data without common transverse principal axes. For each cold stream, $p_x,p_y$ are constant and $w$ is the coordinate number density. With $L=h^{-1}$, $D=(\det h)^{-1/2}$, use

```math
 \dot p_z=-\partial_z E_h,\qquad
 \dot w=-\partial_z(w(Lp)_z/E_h).
```

The first derivative on the right includes the spatial dependence of $p_z$, hence both advection and gravitational force. The source is $\rho=D\sum wE_h$, $S=D\sum wpp^T/E_h$. For $F=\dot h/2$ evolve
$$
 \dot F=-\mathrm{Ric}(h)-\mathrm{tr}(LF)F+2FLF+
 \kappa\left[S+\tfrac12(\rho-\mathrm{tr}(LS))h\right].
$$
The coefficients are obtained successively in time. Each spatial derivative consumes one spatial degree. The scalar and momentum constraints and all components of $G-\kappa T$ are checked through total degree six. The two curvature derivatives are taken **after** solving for the metric. The formula under test never enters the evolution. Exact finite jets establish no radius of accuracy at a chosen nonzero time.

For a separate family $B=HI+sAz^N/N!$, $A$ transverse symmetric and trace free, choose the resting density by replacing $s^2 z^2$ above with half the trace of the squared shear. Let $v=p/E$, $Q=v^TAv$ and $`0\le a<N`$. The transverse prediction tested is

```math
 \partial_t^{a+1}\partial_z^{N-a}(G_{ij}/\kappa)
 =s(-1)^a(a+1)\sum wE\,Q v_i v_j v_z^a .
```

For indices involving $z$ the check adds

```math
 s(-1)^{a-1}\sum wE\,Q(\delta_{iz}v_j+\delta_{jz}v_i)
 \sum_{\ell=a-1,a-3,\ldots\ge0}v_z^\ell
```

with the whole correction zero at $a=0$. All **108** mixed components agreed in four evolutions. These include the two opposite tetrahedra, a mixed-speed gas and a zero-momentum three-stream triangle with a pair of null streams. In the last case all 18 tested components were nonzero, and the quadratic density correction at spatial degree six enters the verified range.

The same solver checked **15** linear-shear preparations, including a negative gradient and the no-gradient control. Three additional geometries with changed mass, density, expansion, bias and gradient gave the exact recovered pairs
$$
 (X,\mathrm{sgn}(s)\beta)=
 (16/49,2/3),\quad (16/169,-5/8),\quad (64/2401,-1/7).
$$
This is a model-specific inverse. Unknown extra matter, a different speed mixture or a changed shear profile can alter it. Realizing the preparation and recording these exact derivatives with finite apparatus are separate questions.
