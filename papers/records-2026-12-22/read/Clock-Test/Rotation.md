[All studies](../../ORDER.md) · [Original source](../../collection/Clock-Test/Rotation.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Same thermal spectrum, different clock histories

[Guide](README.md) · [Earlier equilibrium prediction](../Measurement/Response.md) · [Coupled calculation](../../collection/Clock-Test/rotation.py) · [Full output](../../collection/Clock-Test/rotation.txt)

Give two proposed systems the same energies at every size and temperature. Their partition functions, mean equilibrium pressures and initial clock accelerations then agree. **Will their clocks stay together once the systems are allowed to expand?**

They can separate. In a homogeneous model a two-level system can change the direction of its energy eigenstates as the longitudinal length changes. Every static energy level misses the rotation. An isolated state initially keeps its old orientation, so its pressure changes. A phase clock and the transverse area of the same expanding system can register the difference.

For three specified couplings, at the same phase reading of 0.20, the initial unit area has grown to **1.492, 1.562 or 1.747**. A change of notation for the quantum states leaves the result at 1.492. The largest example subsequently violates a pressure bound. A second family respects that bound and still separates. These are simulated geometries. The two-level model tests what an equilibrium argument can establish in principle. It does not supply the stress operator of the earlier spin lattice.

## 1. Two releases of the same matter

Take the [homogeneous Einstein and phase equations](../Scattering/Inverse.md) with $K>0$, no extra sources and zero cosmological constant. Define

$$
 x=\log(L/L_0),\quad y=\log(\mathcal A/\mathcal A_0),\quad V=L\mathcal A,\quad
 u=\dot x,\quad h=\dot y/2,\quad w=\dot\chi,\quad d=y-2\chi .
$$

Dots denote proper time. Primes denote differentiation with respect to an increasing, continuously tracked phase $\chi$. The phase is a classical material degree of freedom with equal density and pressures $2Kw^2$. Its normalization corresponds to $c=1/2$.

In one fixed finite-dimensional sector take a twice continuously differentiable Hermitian matter Hamiltonian $H(x,y)$, with $\hbar=1$. Assume a fixed physical identification of the Hilbert space as the geometry changes, without velocity-dependent interactions. Prepare the Gibbs state $\rho=e^{-\beta H}/Z$ at the initial geometry, with finite $\beta>0$. At release isolate the matter and evolve $\dot\rho=-i[H,\rho]$. Mean stress from geometry variation gives

$$
 \epsilon_m=\langle H\rangle/V,\qquad p_{\parallel,m}=-\langle H_x\rangle/V,\qquad
 p_{\perp,m}=-\langle H_y\rangle/V,\qquad D=H+H_x .
$$

Here a subscript on $H$ means a partial derivative at fixed material state. Both transverse directions change together. With this prescription $d\langle H\rangle/d\tau=-V(up_{\parallel,m}+2hp_{\perp,m})$ follows by taking the trace. The metric is classical and responds to the mean stress. That is an additional physical assumption.

The phase momentum $P=Vw$ is conserved. The clock equation $`2K\,d(V\dot d)/d\tau=\langle D\rangle`$ gives

```math
 d''=\frac{V}{2KP^2}\langle D\rangle,\qquad
 J=\frac{2KP^2}{V}\left[d'''-(x'+y')d''\right]_{0}
   = x'_0\langle D_x\rangle_0+y'_0\langle D_y\rangle_0 .
```

Indeed $V\dot d=P d'$, and $`\rho'_0=0`$ since the initial state commutes with its Hamiltonian. The expression for $J$ applies at release. Later the state generally evolves.

Repeat with the same initial matter, length and area but two different positive values of $h=w$. The phase energy changes accordingly. Both preparations satisfy $\dot d_0=0$ and $`y'_0=2`$. The Einstein constraint $h^2+2uh=(\epsilon_m+2Kw^2)/(2K)$ fixes the other expansion rate. Write $`v=x'_0`$. Then

```math
 v=\frac{\langle H\rangle_0}{4KVh^2},\qquad
 J=\langle H\rangle_0\,\frac{d'''-(v+2)d''}{2v},\qquad
 R=\frac{J_1-J_2}{v_1-v_2}=\langle D_x\rangle_0 .
```

This needs nonzero initial matter energy and distinct $v$ values. Even when transverse expansion is unavoidable the subtraction removes the transverse derivative. It uses the same clock law on both runs. The absolute scale of $R$ still requires an energy calibration.

## 2. What the change in clock acceleration reveals

Compare $R$ with a derivative along a sequence of separate equilibrium preparations at fixed area,

```math
 S=\left.\frac{d}{d\alpha}
 \mathrm{Tr}\big[\rho(\beta e^\alpha,x+\alpha,y)D(x+\alpha,y)\big]\right|_{\alpha=0}.
```

This is a local scale derivative. A single finite doubling on its own gives an integral and cannot measure this derivative. Write $\delta D=D-\langle D\rangle I$. Then

```math
 \boxed{R-S=\beta\int_0^1
 \mathrm{Tr}\!\left(\rho^{1-s}\delta D\,\rho^s\delta D\right)ds\ \ge 0 .}
```

**Proof.** Along the equilibrium family the derivative of the exponent $-\beta e^\alpha H(x+\alpha,y)$ at zero is $-\beta D$. For any differentiable finite matrix $B$, differentiation of its exponential series gives $`\partial e^B=\int_0^1 e^{(1-s)B}(\partial B)e^{sB}\,ds`$. Differentiating the normalization subtracts the mean. The explicit observable derivative contributes $\langle D_x\rangle=R$. The state derivative contributes the negative of the displayed covariance. Each integrand is the squared Hilbert–Schmidt norm of $`\rho^{s/2}\delta D\,\rho^{(1-s)/2}`$. Because the Gibbs state has full rank, equality requires $D$ to be scalar in the sector. The covariance is the established [thermal perturbation identity of Kliesch et al., Eqs. 2–3](https://arxiv.org/pdf/1309.0816#page=2). The application here is to the two releases of a gravitating clock.

**A sharper test.** Write $E_i$ for the release energies and $p_i$ for their Gibbs probabilities. Within each degenerate eigenspace choose a basis diagonalizing the restricted $H_x$. The corresponding first-order level slopes are $\partial_x E_i$. Removing the ordinary variance of the level contributions leaves

```math
 \boxed{W=R-S-\beta\,\mathrm{Var}_{p}(E_i+\partial_x E_i)
 =2\sum_{E_i<E_j}\frac{p_i-p_j}{E_j-E_i}
 \left|\langle i|H_x|j\rangle\right|^2 .}
```

To obtain the sum, expand the integral in the energy basis. Diagonal entries yield the variance term. For distinct energies the integral of $\beta p_i^{1-s}p_j^s$ is $(p_i-p_j)/(E_j-E_i)$. Each unordered pair occurs twice. **$W=0$ holds exactly when $[H,H_x]=0$ at release.** A positive value measures coupling between distinct energy eigenspaces by longitudinal strain. The value alone does not recover all the matrix elements. An additive scalar depending on geometry cancels from $W$ when the initial constraint and calibrations are recomputed. The absolute geometry can still change.

The sharper test requires the split into energy levels and their slopes, beyond a few thermal costs. Thermal preparation, isolation after release, the identification of physical states, stress coupling, and an ideal phase readout enter the result. Violation of either inequality beyond controlled errors would reject this combination of assumptions.

## 3. A physical rotation and a rotating basis

Choose $L_0=\mathcal A_0=K=1$, $\Delta=2$, $\beta=\log(3)/2$, and

$$
 H=M I+\frac{g}{2}(I+\mathbf n\cdot\boldsymbol\sigma),\qquad
 g=\Delta e^{-a x-b y},\qquad
 \mathbf n=(\sin kx,0,\cos kx).
$$

The two levels are $M$ and $M+g$ at every size for all $k$. The initial Bloch vector is $(0,0,-\eta)$ with $\eta=\tanh(\beta\Delta/2)=1/2$. The initial mean matter energy is $M+1/2$. Put $\mathbf e=(\cos kx,0,-\sin kx)$. In the physical model $\dot{\mathbf r}=g\mathbf n\times\mathbf r$, and

```math
 E=\tfrac g2(1+\mathbf n\cdot\mathbf r),\qquad X=\tfrac {kg}2\,\mathbf e\cdot\mathbf r,\qquad
 V p_{\parallel,m}=a E-X,\qquad V p_{\perp,m}=b E,\qquad
 \langle D\rangle=M+(1-a)E+X .
```

With $a=1,b=M=0$ the initial $\langle D\rangle$ and every equilibrium $\langle D\rangle$ vanish. At release $\langle D_x\rangle=k^2\Delta\eta/2$ and $\langle D_y\rangle=0$. Thus $S=0$, the variance of the level contributions vanishes, and $W=k^2\Delta\eta/2$. For this scaling spectrum $W/\langle H\rangle$ can be obtained entirely from the geometric and phase readings in §1. At $h=w=0.25$ one has $u=0.5$, $v=2$ and $d'''=8k^2$. Therefore the discrepancy first appears at cubic order in phase. Its sign and magnitude cannot reveal the sign of $k$.

For a pure change of basis start with $k=0$ and transform the state and operators by $U=e^{-ikx\sigma_y/2}$. In these coordinates the matrix of the energy is the displayed rotating matrix. The state evolution gains the angular velocity $`ku\,\mathbf e_y`$, so $`\dot{\mathbf r}=(g\mathbf n+ku\,\mathbf e_y)\times\mathbf r`$. The physical stress uses the covariant derivative $\partial_x H-[U_xU^\dagger,H]$, removing $X$. Both changes are essential. The state remains $-\eta\mathbf n$ and $d=0$ in the scaling model. This control checks that a choice of basis cannot create a clock signal.

## 4. Proper-time test

The [calculation](../../collection/Clock-Test/rotation.py) integrates the state, lengths, phase and the spatial Einstein equations with **total** pressures,

$$
 2\dot h+3h^2=-p_\parallel/(2K),\qquad
 \dot u+\dot h+u^2+h^2+uh=-p_\perp/(2K),\qquad
 \dot w=-(u+2h)w.
$$

The integration uses the pressures above. The clock discrepancy is read from $y-2\chi$ after evolution. Neither the thermal covariance nor the target clock derivatives are used to generate the trajectory. This checks consistency within the same assumed stress prescription. It gives no independent empirical verification of that prescription.

For $h=w=0.25$, initial $x=y=\chi=0$, and the scaling spectrum with $M=0$,

| Coupling | $d'''(0)$ | $d(0.10)$ | $d(0.20)$ | Area at phase 0.20 | Proper time at phase 0.20 |
|---|---:|---:|---:|---:|---:|
| Fixed | 0 | 0 | 0 | 1.49182 | 1.27059 |
| Physical $k=2$ | 32 | 0.00590 | 0.04572 | 1.56161 | 1.28229 |
| Physical $k=4$ | 128 | 0.02279 | 0.15817 | 1.74746 | 1.31389 |
| Pure basis $k=2,4$ | 0 | 0 | 0 | 1.49182 | 1.27059 |

Repeat at $h=w=0.5$ to measure $R$. A second spectrum, $a=1/2,b=1/4,M=0$, checks the subtraction when pressure depends on area and the static slope is nonzero.

| Material case | $R$ | $S$ | $\beta$ times level variance | $W$ |
|---|---:|---:|---:|---:|
| Scaling, fixed or pure basis | 0 | 0 | 0 | 0 |
| Scaling, physical $k=2$ | 2 | 0 | 0 | 2 |
| Scaling, physical $k=4$ | 8 | 0 | 0 | 8 |
| Second spectrum, fixed | −0.125 | −0.22799 | 0.10299 | 0 |
| Second spectrum, physical $k=2$ | 1.875 | −0.22799 | 0.10299 | 2 |

**A failed bound and a control.** At phase 0.26 in the first physical $k=4$ example, total longitudinal pressure divided by total density reaches 2.17470. This violates the dominant energy condition. We keep the example and test a common rest term $M=4$ for all three scaling couplings. For $x\ge0$ one has $|X|\le |k|g/2\le4$, so $|V p_{\parallel,m}|\le E+4$ for every state. The matter transverse pressure vanishes. The phase itself saturates the pressure bound. This proves the bound in this domain for the combined source.

At $h=w=0.75$, which restores $v=2$, the three areas at phase 0.20 are now **1.64435, 1.65430 and 1.67969**. The effect is smaller and survives. A second release at 1.5 recovers $W=0,2,8$ as before. This rest term is an explicit additional input. It does not establish local causality or a microscopic field realization.

## 5. Reproduction and limits

Run the script with Python 3, NumPy and SciPy. Compare with [the saved rows](../../collection/Clock-Test/rotation.txt). Forward interpolation through nine phase ticks at spacings 0.001 and 0.002 checks derivatives against the formulas within $4\times10^{-5}$. The two-release covariance check uses the 0.002 estimates and a separate 24-node quadrature, with tolerance $10^{-5}$. The static derivative uses a centered step of $10^{-5}$. Halving the maximum proper-time integration step from 0.03 to 0.015 changes the sampled states and times by less than $2\times10^{-9}$. The Einstein constraint, phase momentum and squared Bloch radius are checked at 241 points per run, with absolute tolerance $2\times10^{-10}$. The fixed and basis controls also obey $y=2\chi$ and $x=E_0(e^{2\chi}-1)/(8Kh_0^2)$ with $E_0=1/2$. These are numerical checks with ideal readings. Third derivatives amplify measurement noise.

The clock test identifies information missing from an entire equilibrium spectrum. It needs the physical rule for transporting the state between sizes. A local quantum theory coupled to an evolving geometry must supply that rule and a renormalized stress. The homogeneous construction leaves both requirements open for the actual spin model.
