# A transverse signal speed forces particle production in the axial model

**Daniel John Murray · The Bounded Observer · R242 · Six-leg calculation and a conditional exclusion**

[Guide](README.md) · [Independent diagrams](production.py) · [Replay](production.txt)

Send two material disturbances toward one another. Hold one label fixed and try both labels for the other. Look for two outgoing signal quanta even though neither incoming disturbance was a signal. In the model below a positive speed floor for all transverse signal polarizations forces this process in at least one trial. For the partial determinant it occurs with orthogonal incoming labels. The result extends to unequal speeds and unknown interactions. It uses the ability of the signals to travel **across** the material to bound the outcome of a collision **along** it.

One different experiment has an exact cancellation. A particular output of a signal–material collision vanishes at leading order precisely when the transverse signal and material shear speeds agree, among the partial determinant candidates with positive transverse stiffness. That gives a physical interpretation of one candidate value for the coupling. The two-material experiment still produces signals there.

These are statements about a specified flat low-energy sector. Neither an observed particle count nor a requirement that nature avoid production is assumed.

## 1 · Premises

Use signature $+---$. Write $M_{ij}=-\partial X_i\cdot\partial X_j$, $C_{\alpha\beta}=\partial\psi_\alpha\cdot\partial\psi_\beta$, $J_{i\alpha}=\partial X_i\cdot\partial\psi_\alpha$, and $b=\sqrt{\det M}$. There are two material fields and two signals. Take a local first-gradient action $L(M,C,J)$ with three continuous derivatives near the vacuum. Across an open range of strains require

```math
 L(M,0,0)=-a\,{\rm tr} M/2-Tb,\qquad L_C(M,0,0)=bI/2,\qquad L_J(M,0,0)=0 .
```

Here $a,T>0$ and $H=a+T$. The transverse torus has unit area and the background material gradients have unit winding. In a fixed flat metric fluctuate the zero modes $X_i=x_i+r_i(t,z)/\sqrt H$ and $\psi_\alpha(t,z)$. These four axial fields have canonical quadratic terms. All Gram variations start at quadratic order in these axial modes. In particular there is no cubic vertex. Denote the **arbitrary** vacuum mixed Hessian by

$$
 B_{i\alpha,j\beta}=L_{J_{i\alpha}J_{j\beta}}(I,0,0).
$$

Assume these are the full light fields in this sector, with the stated local coefficients matched to the leading tree amplitudes. No extra exchange of gravitational, clock or transverse modes at that order is included. A physical identification requires asymptotic states and a mode-resolving detector. In a moving geometry even the material modes may cease to be massless. These conditions must be checked before using the result. In particular a gapped material mode cannot be substituted for the massless external leg in §3.

For a unit transverse direction $m$ and unit signal polarization $n$ the vacuum squared-speed quadratic is

$$
 c^2(m,n)=1-B[m\otimes n,m\otimes n].
$$

Indeed the linear mixed variation under a transverse signal gradient is the negative of that gradient in material coordinates. The vacuum strain conditions remove rod mixing. Eigenvalues give the squared speeds. Assume the strictly positive floor $\mu=\min_{m,n} c^2(m,n)>0$. Throughout, $\mu$ is a **squared** speed.

## 2 · A universal four-point coefficient

Define the covariant axial contractions $X_{ij}=\partial r_i\cdot\partial r_j$, $Y_{\alpha\beta}=\partial\psi_\alpha\cdot\partial\psi_\beta$ and $Z_{i\alpha}=\partial r_i\cdot\partial\psi_\alpha$. Expanding the calibrated action gives

```math
 L_4^{rrrr}=\frac{T}{8H^2}\left(2{\rm tr}(X^2)-({\rm tr} X)^2\right),
 \qquad
 L_4^{rr\psi\psi}=-\frac{{\rm tr} X\,{\rm tr} Y}{4H}
 +\frac{B[Z,Z]}{2H}.
```

The strain derivative of $b$ fixes the cross term. Three-rod one-signal vertices vanish by $L_{MJ}=0$. A three-signal vertex cannot contribute to a two-vertex graph with exactly two external signals unless the other vertex contains three rods and one signal. The pure signal quartic cannot contribute either.

Use $u=t-z$, $v=t+z$ and denote derivatives by $R=\partial_u$, $D=\partial_v$. Thus $`\partial f\cdot\partial g=2(Rf\,Dg+Df\,Rg)`$ in this local notation. Strip off the signed momenta from a vertex with two right and two left legs. In each entry the first pair is right-moving and the second left-moving. Differentiating the two quartics gives the tensors

```math
 {\cal V}_{ik;jl}=\frac{8T}{H^2}\delta_{ik}\delta_{jl},\qquad
 {\cal V}_{i\alpha;j\beta}=\frac4H W_{i\alpha,j\beta},\qquad
 W_{i\alpha,j\beta}=B_{i\beta,j\alpha}-\delta_{ij}\delta_{\alpha\beta}.
```

Latin labels are material and Greek labels signal. The exchange of the two signal indices in $B$ matters. With $B=\eta I$ the mixed coefficient is $4(\eta-1)/H$. In the two-body scattering normalization $S=I+i{\cal M}/(2s)$ this gives the swap element $i(\eta-1)s/(8H)$.

## 3 · A physical channel with no six-point contact

Use an incoming right material mode $j$ of energy $k$ and left material mode $1$ of energy $p$. Set $s=4kp$. Select the following output.

| Direction | Species | Energy |
|---|---|---|
| right | signal $\alpha$ | $xk$ |
| right | signal $\gamma$ | $yk$ |
| right | material $i$ | $zk$ |
| left | material $2$ | $p$ |

Here $x,y,z>0$ and $z=1-x-y$. In the collision formulas $z$ denotes a fraction, replacing the earlier longitudinal coordinate. All momenta are on shell and conserve energy and momentum. The left particle changes label. It cannot be an untouched spectator.

Let $U_{i\alpha,\beta}=W_{i\alpha,1\beta}$, $V_{i\alpha,\beta}=W_{i\alpha,2\beta}$, and put

$$
 \Omega=UV^{\mathsf T}-VU^{\mathsf T},\qquad
 \Omega^\tau_{i\alpha,j\gamma}=\Omega_{i\gamma,j\alpha}.
$$

The regular leading invariant amplitude in the convention above is

```math
 \boxed{
 {\cal M}_{i\alpha,j\gamma}
 =-\frac{s^3}{16H^2}\,xyz\left(
 \frac{\Omega_{i\alpha,j\gamma}}{1-y}
 +\frac{\Omega_{i\gamma,j\alpha}}{1-x}\right) .}
```

**Derivation.** Count all momenta as incoming. Four of the six legs are right-movers and two are left-movers. Every local sextic built from three axial contractions needs three of each, so no such contact contributes. This includes arbitrary changes in the third derivatives of $L$.

For a partition into two vertices with two right legs and one left leg at each, let $q_R,q_L$ be the signed sums at the first vertex. The internal endpoint at each vertex supplies its left component. Including the opposite endpoint signs, the two factors give $-q_L^2$. The propagator and the two vertex factors give $-1/(4q_R q_L)$ in the invariant amplitude. The net factor is $q_L/(4q_R)$, multiplying the tensors and the signed product $k^4p^2xyz$ of the six external energies.

Place right legs $i,\alpha$ together. Their sum is $q_R=-(1-y)k$. The left leg can be the incoming $1$ or the outgoing $2$, giving $q_L=p$ or $-p$. The internal species must be a signal. Summing it and taking the signed difference gives $16\Omega_{i\alpha,j\gamma}/H^2$. Interchanging the two outgoing signal legs produces the second fraction. The remaining pairing groups the two signals together. Its two assignments cancel because the pure rod tensor pairs the two right rods by $\delta_{ij}$, and the other vertex is symmetric in its two left rod labels. The singular partitions require their own check.

### Collinear poles and the definition of the result

The other partitions have three external right-movers at one vertex. The internal momentum there is null. With a propagator $1/(q^2+i\epsilon)$ and strictly chiral external legs, the three-right vertex vanishes identically at every positive $\epsilon$.

For an independent prescription add a small common free mass $m$ and keep the derivative vertices. Use light coordinates $(r,l)$ with $q^2=4rl$. A right leg with signed dominant component $r_i$ then has $l_i=m^2/(4r_i)$. For three such legs,

$$
 q^2-m^2
 =m^2\left[\left(\sum r_i\right)\left(\sum 1/r_i\right)-1\right]
 =m^2\frac{(r_1+r_2)(r_2+r_3)(r_3+r_1)}{r_1 r_2 r_3}.
$$

No pair sum vanishes at fixed interior fractions. The coefficient therefore has a nonzero limit. Each contraction at this vertex is $O(m^2)$ including those with the internal momentum, so the vertex is $O(m^4)$ and the graph vanishes at least as $m^2$. The contact also vanishes in this limit. The other denominators have nonzero limits. The script solves both incoming mass shells from the total outgoing momentum at each mass and checks the limit on the partial determinant.

This establishes agreement of these two prescriptions in the open physical region. It leaves distributional endpoint terms, different asymptotic dressings and loop effects outside the claim. For the general subtleties of massless two-dimensional tree scattering see [Hoare, Levine and Tseytlin](https://arxiv.org/abs/1812.02549) and [the alternative asymptotic prescription of arXiv 2408.03673](https://arxiv.org/abs/2408.03673). The result excludes exact absence of production **under this matching**. It does not exclude classical integrability on its own.

## 4 · A sharp lower bound without assuming internal symmetry

The six-leg coefficient cannot be tuned to zero by changing the ten entries of the symmetric Hessian $B$ while retaining a positive speed floor. In fact

```math
 \boxed{\|\Omega\|_F^2\ge4\mu^4,\qquad
 \text{equality precisely for }B=(1-\mu)I.}
```

The norm sums squares over all ordered labels. This is a coefficient bound. The integrated event weight has additional momentum factors.

**Proof.** For every real pair $m=(m_1,m_2)$ and vector $n$, the projection of $(m_1U+m_2V)n$ on $m\otimes n$ equals $B[m\otimes n,m\otimes n]-|m|^2|n|^2$. Cauchy–Schwarz therefore gives

```math
 \|(m_1U+m_2V)n\|\ge \mu |m|\,|n| .
```

In particular the smallest singular value of $U$ is at least $\mu$. Write $U^+=(U^{\mathsf T}U)^{-1}U^{\mathsf T}$, $P=UU^+$, $A=U^+V$ and $S=(A+A^{\mathsf T})/2$. A direct multiplication gives

$$
 V-US=-(I-P/2)\Omega (U^+)^{\mathsf T}.
$$

Apply the preceding lower bound to the two orthonormal eigenvectors of $S$ with $m=(-\lambda,1)$ for each eigenvalue $\lambda$. In the reverse direction use the operator norm of $U^+$ and the fact that $(U^+)^{\mathsf T}$ takes values in the range of $P$. This gives

```math
 \mu^2(2+\|S\|_F^2)
 \le\|V-US\|_F^2
 \le\mu^{-2}\|(I-P/2)\Omega P\|_F^2
 \le\frac{\|\Omega\|_F^2}{2\mu^2}.
```

The final step uses skew symmetry. In a basis split by $P$ the two off-diagonal blocks have equal norm, and the squared norm of the upper diagonal block enters the middle expression with weight $1/4$. This proves the floor.

If equality holds then $S=0$, $P\Omega P=0$ and consequently $A=A^{\mathsf T}=0$. Thus $U^{\mathsf T}V=0$ and $`\|V\|_F^2=2\mu^2`$. Both singular values of $V$ must equal $\mu$. Since $`\|\Omega\|_F^2=2\,{\rm tr}(U^{\mathsf T}U V^{\mathsf T}V)`$ in this case, both singular values of $U$ also equal $\mu$. The initial projection inequality saturates for $m=(1,0)$ and $m=(0,1)$ for every $n$. This forces $Un=-\mu e_1\otimes n$ and $Vn=-\mu e_2\otimes n$. Undoing the index exchange gives the stated Hessian. Substitution proves the converse.

**A hidden interaction.** Adding $\lambda\det J$ changes no vacuum transverse speed since every single wave samples a rank-one mixed matrix. For the isotropic action with that addition, $\Omega_{1\alpha,2\alpha}=(1-\eta)^2+\lambda^2$. The previously invisible coefficient can increase that output. It cannot cancel it.

## 5 · What to count

Use one-particle normalization $2k(2\pi)\delta(k-k')$, so the incoming flux is $2s$. For the ordered outgoing momenta the massless phase space is

```math
 d\Phi_4=(2\pi)^2\delta^2(P_{\rm in}-P_{\rm out})
 \prod_{l=1}^4\frac{dk_l}{(2\pi)2k_l}
 =\frac{dx\,dy}{32\pi^2 s\,xyz}.
```

Here the two conservation deltas supply $1/2$ on separating right and left sums. Sum over both incoming right material labels in separate runs, keeping left label $1$ fixed, and over the specified outgoing labels. This is a **sum** of probabilities over two inputs. Divide by two for the two orderings of the signal momenta and their labels. Let $\Omega_\pm=(\Omega\pm\Omega^\tau)/2$ and $d_\pm=(1-y)^{-1}\pm(1-x)^{-1}$. Orthogonality under the index sum gives the leading regular yield

```math
 \frac{dP_{\rm sum}}{dx\,dy}
 =\frac{s^4 xyz}{32768\pi^2 H^4}
 \left(d_+^2 \|\Omega_+\|_F^2+d_-^2\|\Omega_-\|_F^2\right).
```

Two interior bins with distinct ratios of the integrated shape factors suffice to infer both coefficients. For example use disjoint neighborhoods around $(x,y)=(1/4,1/4)$ and $(1/6,1/2)$ or symmetrize both bins under exchange. The first shape ratio tends to zero for $d_-^2/d_+^2$, the second to $1/16$. A single bin separated from $x=y$ and the three soft edges already gives a strictly positive floor by replacing both squares with $d_-^2$ and using §4. This avoids requiring an infrared extrapolation of detector efficiency.

For the full open simplex integrate the **regular leading density**, taking the interior limit first. Its two shape integrals are

```math
 I_\pm=\int xyz\,d_\pm^2\,dx\,dy
 =\frac1{18}\ \pm\ \left(\frac{10}{3}-\frac{\pi^2}{3}\right)>0 .
```

Indeed each diagonal term integrates to $1/36$. For the cross term use $xy/[(1-x)(1-y)]=1-z/[(1-x)(1-y)]$. Integrating $z^2/[(1-x)(1-y)]$ in $y$ first leaves $1/2-3x/2-x^2\log x/(1-x)$, whose integral is $\pi^2/6-3/2$. Hence the integrated regular term is at least $s^4\mu^4 I_-/(8192\pi^2 H^4)$. This weaker lower bound need not be sharp.

### A parameter-free comparison for the partial determinant

For the partial determinant, $B=\eta I$ and $\mu=1-\eta$. Select just the incident pair $(j,1)=(2,1)$ and the output with $i=1$, $\alpha=\gamma$ fixed. Then $\Omega_{1\alpha,2\alpha}=(1-\eta)^2$. In a different run collide one material and one signal quantum at the same $s$ and measure the two-body swap. The leading swap probability is $P_{\rm swap}=(1-\eta)^2s^2/(64H^2)$. Therefore

$$
 \boxed{\frac{P_{\rm selected}}{P_{\rm swap}^2}
 =\frac{I_+}{8\pi^2}
 =\frac{61-6\pi^2}{144\pi^2}\simeq0.00125411 .}
$$

This compares the regular **leading terms**. In a finite interior bin replace $I_+$ by that bin's shape integral, with symmetric counting. An instrument needs the ability to separate quanta moving in the same direction by mode and label. A list of arrival times alone is insufficient. A swap probability of one percent gives a formal leading estimate of about $1.25\times10^{-7}$ for the selected output, so the predicted event can be rare. The approximation must be validated at the energies of any proposed trial.

## 6 · A different output vanishes at a specific coupling

Specialize to the partial determinant

$$
 \mathcal L=-\frac a2{\rm tr}M
 -b\sqrt{\det(TI-C-\eta J^{\mathsf T}M^{-1}J)},\qquad 0\le\eta<1 .
$$

Choose distinct species $A,B$ in the same group and $C$ in the other group. Here letters refer to particles. Prepare incoming $C_R(k),B_L(p)$ and look for

$$
 A_R(xk),\qquad A_R(yk),\qquad B_R(zk),\qquad C_L(p).
$$

For this arrangement the only nonzero regular partitions group the two $A$ legs together. An $AB$ pairing cannot contribute because these distinct species belong to the same group, whose pure determinant quartic needs equal right labels. With $A$ and $B$ material and $C$ a signal, the $AA$ vertex gives $8T/H^2$ when its two left legs are $B$ and $8\eta/H$ when they are $C$. The other vertex gives $4(\eta-1)/H$ in both assignments. The opposite signs of the left momenta make the first two numbers subtract. Interchanging groups replaces $8T/H^2$ by $8/T$. This yields

```math
 \mathcal M=\frac{s^3}{8H^2}(1-\eta)(d-\eta)\frac{xyz}{x+y},
 \qquad d=
 \begin{cases}T/H & A,B\text{ material},\\ H/T & A,B\text{ signals}.\end{cases}
```

The regular leading probability over the full open simplex is $(1-\eta)^2(d-\eta)^2s^4/(294912\pi^2 H^4)$. The factor $1/36$ from the integral of $xyz/(x+y)^2$ follows by setting $u=x+y$, $v=x/u$. The resulting measure is $`u(1-u)v(1-v)\,du\,dv`$.

For $a>0$ the signal-rich output has no zero in the permitted interval. The material-rich output vanishes throughout the interior precisely at

$$
 \boxed{\eta=T/(a+T),\qquad c_{\perp}^2=1-\eta=a/(a+T)=c_{\rm shear}^2 .}
$$

To measure the last quantity, perturb one transverse label along the other label's axis by $q(t,x)$. Then $\det M=1-q_t^2$, while $`\mathrm{tr}\,M=2+q_x^2-q_t^2`$. The material quadratic term is $(Hq_t^2-aq_x^2)/2$. Thus a vacuum shear measurement predicts exactly where this leading six-leg channel goes dark. Conversely, requiring that cancellation as additional input selects one mixed coefficient. The equality is falsifiable by two independent types of measurement. The material–material process of §3 remains nonzero at this value. The result gives no reason for all observers to demand the cancellation.

## 7 · Scope and checks

The obstruction is to an **exactly production-free** leading sector with positive transverse signal stiffness under the stated calibration and matching assumptions. It follows without imposing a Yang–Baxter or collision-order axiom. Extra light fields, a different vacuum, modified matching at leading order or a finite curved detector without free in and out channels would require a new calculation. Unitarity itself permits additional final states.

[production.py](production.py) uses only the Python standard library. It contracts all covariant derivative slots and sums all ten propagator partitions independently of the reduced amplitude formula. It tests 288 rational instances of the general channel, hidden interactions, the on-shell common mass limit including the direct determinant contact, 60 comparisons with the second channel, 101 speed-certified Hessians and both shape integrals. An auxiliary balanced check on the same determinant uses incoming right rod and left signal with outgoing two right signals and one left rod plus a different left signal from the incoming one. Its amplitude for the assignment in the script is $s^3(1-\eta)^2 x(1-x)y(1-y)/(8H^2)$. The finite cases corroborate the calculations. The general bounds and the asymptotic assumptions are separate arguments.
