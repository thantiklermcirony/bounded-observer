[All studies](../../ORDER.md) · [Original source](../../collection/Material-Time/JointLimit.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A simultaneous limit for the recorded bit

[Guide](README.md) · [Uniform classical bounds](Uniform.md) · [Reduction](Reduction.md) · [Ordered proof](Quantization.md) · [Noise](Noise.md)

**Question.** Can the spatial resolution, signal scale, background curvature and quantum fluctuations be varied together with a stated relation? The earlier ordered limit alone does not imply a particular rate. Here is one conservative path. It uses a local extension of the reduced Hamiltonian density and bounds the quantum error without a symbol estimate in a growing dimension. The very large exponent is a proof device. It has no claim to physical practicality or optimality.

## 1. Statement

Use the torus, flat expanding initial geometry, winding rods and positive clock branch of [Reduction](Reduction.md). Fix either original switch design. Use the [proper-volume pulse](Pointer.md) or smooth label-volume pulse with fixed smooth spatial and time profiles. Take real Fourier cutoff $`|n|_\infty\le N`$, and, in model units,

```math
 H=N^{-1},\qquad 0<x\le N^{-4096},\qquad
 D=x^2d_*,\quad d_*=\frac{H^3}{8\pi}d_m(7),\qquad
 \sqrt\eta=\rho_0 H |D|
```

for a fixed $\rho_0>0$. Use the four specified signal inputs in [OnePort](../Local-Gravity/OnePort.md), the independent Gaussian metric and clock widths of [Noise](Noise.md) and ordinary vacuum widths for the other normalized pairs specified below. Use Weyl quantization of the extended density in section 2. The register pulse has a fixed bounded area $\theta$.

The measured overlap at the end of the pulse satisfies
$$
 \boxed{\displaystyle
 \langle U_+^\dagger U_-\rangle_j=
 \langle e^{i\theta(Q^2-1/2)}\rangle_j
       e^{-\theta^2\rho_0^2\mathcal C/2}+O(N^{-1}) .} \tag{1}
$$
Here $\mathcal C$ is the convergent explicit sum in [Noise, equation (4)](Noise.md). The implicit constant depends on the profiles and fixed settings. In particular there is no unspecified instruction to take the signal small enough **after** knowing the quantum error at each cutoff. The formula is for the stated sequence, with no bound on the first usable $N$. It is uniform for the finite set of preparations. A compact interval of pulse areas is allowed. We do not take a fixed-$`\eta`$ continuum limit.

The same proof works with a point evaluation in the **label-volume** variant of [Point](Point.md) and the corresponding point-sampled sum. A delta function inside a proper-volume square root is excluded.

## 2. A local extension with bounded Fourier moments

At one spatial point the reduced density is a function of a fixed list of values and derivatives. Take the twenty canonical components, the three first derivatives of the metric, gravitational momenta and four scalar positions, and the second derivatives of the six metric components. Even counting all ordered second derivatives uses at most $20+48+54=122$ real numbers. Pad with zeros to $m=128$. Denote the linear map from Fourier coefficients to these values by $J_y$. No products have been projected onto a collocation grid.

On the homogeneous orbit the metric and inverse are uniformly bounded, $v$ stays away from zero, $\pi=O(N)$, $P_S=\sqrt2$ and the other point data are bounded. The background is homogeneous in the reduced variables. In a fixed small neighborhood the radicand $\Delta$ and its derivatives of every fixed order are $O(N^2)$ by inspection of [Reduction, section 2](Reduction.md). This uses at most two gravitational momenta, the curvature coefficient $1/(16\pi G)=O(N^2)$, and the square of the spatial momentum constraint. The latter is at most linear in gravitational momenta before squaring. The identity of the rod gradients and bounded smooth switch derivatives matter here.

Use a smooth cutoff in this **fixed-dimensional list**, one within distance $N^{-4}$ of its homogeneous orbit over the slab and zero beyond $3N^{-4}$. For example convolve the indicator of the $2N^{-4}$ neighborhood with a smooth radial probability mollifier of radius $N^{-4}$. Its derivatives of order $j$ cost $O_j(N^{4j})$. For large $N$ the metric stays positive and $\Delta$ stays bounded away from zero on the support. Extend by zero. This choice respects simultaneous inversion of the signal and probes. Use the same cutoff on both branches. The density extension is independent of $x$ and of the input label. Its integral after projection can differ from the compact phase-space extension used in [Quantization](Quantization.md). The two agree near the homogeneous orbit for each fixed regulator.

For the detector term write the branch density as

```math
 h_\sigma=h_0+\eta\,[\sigma (F/D-G/2)+R_{\sigma,x}] .
```

Include $\theta/2$ in $F,G$. The symbols $F,G$ are the point integrands of [Quantization, section 2](Quantization.md). The remainder is a smooth integral Taylor remainder of order $\eta/D^2=\rho_0^2H^2$ times a bounded factor containing $(b(Y)-D/2)^2$. At the background it is $O(\eta)$. It vanishes identically for the additive label option. The square root remains regular since $\eta/|D|$ is small. For the point version the detector term is a single evaluation at the central label.

Every density $f$ among $h_0,F,G,R_{\sigma,x}$ has compact support in a ball of radius $O(N)$ in the $m$ variables, and each derivative through order $j$ costs at most $C_j N^{4j}$. This follows by differentiating on the regular tube, with the derivatives of $\Delta$ just estimated. The constants are uniform in the spatial point and time. Fourier transform only in these $m$ arguments. With constants including Fourier conventions,

```math
 \int (1+|\xi|)^5|\widehat f(\xi)|\,d\xi \le C N^{700}.
 \tag{2}
```

Indeed apply $(1-\Delta_{\rm list})^{68}$ before integration by parts. The $L^1$ bound costs at most $N^{128+4\cdot136}$, and $136>128+5$. A density after the linear substitution $J_y z$ quantizes as an integral of unitary Weyl translations. This gives bounded self-adjoint generators at fixed parameters even though the local extension has no compact support in the full canonical space. At fixed $N,x$ the time dependence is norm continuous by the same bound for time derivatives. No dimension-dependent pseudodifferential constant has been used in (2).

## 3. Follow the unperturbed quadratic evolution exactly

Let $`z_*(s)`$ be the homogeneous trajectory, $S_s$ the unperturbed linearized classical flow. Subtract the Taylor polynomial of the **unperturbed** Hamiltonian through degree two around this moving trajectory by passing to the interaction picture of that exact time-dependent quadratic Hamiltonian. Its propagator implements the affine map $`z\mapsto z_*(s)+S_s(z-z_*(0))`$ by canonical covariance. This follows by solving the Heisenberg equations of linear coordinates, whose commutator with a quadratic is exactly the classical Hamiltonian vector field. The affine displacement follows the background since the linear term is the gradient there. The common scalar action cancels from relative branch overlaps.

Use (1) of [Quantization](Quantization.md) in the initial variables. Choose the first position column $e$ constant and the conjugate $e'$ given by the projected shell with unit integral. In the signal configuration space, append to $e$ an orthonormal basis of the hyperplane annihilated by the conjugate profile, and use the inverse transpose for momenta. This symplectic completion stays bounded since the two profiles have fixed pairing and bounded norms. Use unit vacuum widths for the remaining signal and probe pairs in this basis. Denote by $J_c$ the embedding of all complementary variables, including the clock and metric widths, from reference canonical pairs $Z$ with vacuum variances $1/2$. Its norm is $O(N^2)$ by the specified widths.

The list displacement in these variables is

```math
 J_y S_s\left(x e Q+\frac{\eta}{x}e' P+\sqrt\eta\,J_c Z\right).
```

Each spatial evaluation row of $J_y$ has Euclidean norm $O(N^{7/2})$ or less by counting Fourier modes and derivatives. Use the conservative bound $`\|S_s\|\le C N^{30}`$ from [Uniform](Uniform.md), which proves a smaller exponent. After factoring out the respective scales $x,\eta/x,\sqrt\eta$, every row has norm $O(N^{36})$.

Let $u_s=S_se$. In the moving picture the unperturbed residual in phase units begins at degree three divided by $\eta$. Its pure cubic in $Q$ vanishes by inversion symmetry. Retain

```math
 \begin{aligned}
 A_s&= Q^2 c_s\cdot Z+f_s Q^4 ,\\
 c_s\cdot Z&=\frac{x^2}{2\sqrt\eta}\,
 \mathcal H_0^{(3)}[u_s,u_s,S_sJ_cZ],\qquad
 f_s=\frac{x^4}{24\eta}\mathcal H_0^{(4)}[u_s,u_s,u_s,u_s].
 \end{aligned}
 \tag{3}
```

The derivatives are evaluated on the homogeneous orbit in the projected canonical variables. The two retained terms involve commuting variables and have no ordering corrections. Only geometric and active-clock components of $Z$ appear in $c_s$. For the detector retain
$$
 B_s=\frac{\theta}{2}k(s)(\lambda L_s-1/2),\qquad
 \lambda=\sqrt\eta/D .
$$
Here $L_s$ is the sampled linear clock fluctuation in the initial normalized variables. The pure signal derivatives of the detector numerator through second order at the instantaneous background vanish because a pure $u_s$ displacement leaves $T-s=0$. The dependence on $Q^2$ in the readout is still to be generated by the common evolution (3).

All coefficients of $A_s,B_s$ are bounded in Euclidean norm by $C N^{200}$. Indeed four evaluation rows cost at most $N^{144}$, the fourth derivative of a density at most $N^{16}$, and $x^4/\eta=O(N^8)$. The cubic uses only $x^2/\sqrt\eta=O(N^4)$. The spatial volume, number of local arguments and pulse profiles are fixed.

## 4. Uniform error on the prepared vectors

Let $W_\sigma$ be the evolution generated by $A_s+\sigma B_s$. For each fixed value of $Q$ this is a linear drive of oscillator coordinates plus a scalar polynomial. Its exact propagator is a Weyl displacement with a polynomial phase. It preserves Schwartz vectors at each finite $N$. Under conjugation by $W_\sigma$:

* $Q$ stays fixed.
* The canonical vector $Z$ shifts by a vector polynomial of degree at most two in $Q$ with coefficient norm $O(N^{200})$, by direct integration of the linear Hamiltonian.
* $P$ shifts by a term linear in $Z$ times $Q$ and by a polynomial of degree at most three in $Q$, with coefficients $O(N^{400})$. Indeed its derivative is $-2Q c_s\cdot Z(s)-4f_sQ^3$.

It follows that a product of at most five unit-norm linear forms on the evolved reference vector has norm at most $C N^{2000}$. To see uniformity in the number of modes, conjugate each form separately. The resulting fixed-degree polynomials have a bounded number of terms, each either a polynomial in one oscillator or containing a single scalar product of a vector with $Z$. Moments of products of unit rows of $Z$ in the vacuum are bounded by the fixed-order Gaussian contraction formula, since every two-point contraction has magnitude at most one. The few selected input vectors have uniformly bounded fixed-order moments of $Q,P$. These estimates use no product of constants over the mode count.

For the nonpolynomial remainder use (2) directly. In each Fourier exponential of the density the list displacement pairs with $\xi$ to give **one self-adjoint linear form** $B$. The integral Taylor estimate on any Schwartz vector $\Psi$ reads

```math
 \left\|\left(e^{iB}-\sum_{j=0}^{m'-1}\frac{(iB)^j}{j!}\right)\Psi\right\|
 \le\|B^{m'}\Psi\|/m'!.
```

The ordinary powers give exactly the Weyl-ordered Taylor polynomials by symmetrization. On the $W_\sigma$ orbit, each displacement row is a sum of three terms with factors $x$, $O(x^3N^{-8})$, $O(x^2N^{-4})$ and residual coefficient norm at most $C N^{36}$. At degree five, after division by $\eta$, this gives the uniform remainder bound
$$
 C x^5 N^{180+2000+700}/\eta\ \le\ C' x N^{2888}.
$$
For degree three the only possible weights lower than $x^5$ are $x^3$ (zero by parity) and $x^4$ (retained in (3)). For degree four the only weight lower than $x^5$ is the retained $x^4$. The omitted monomials satisfy the same upper bound by (2) and the row estimates, including in noncommuting products.

For $F/D$ expand through degree two. After the stated zero coefficients and the retained linear fluctuation, the remaining terms cost $O(x^3/|D|)$ times at most $N^{108+2000+700}$. For $G$ and the branch remainder use the constant Taylor term and one derivative. The constant of $R_{\sigma,x}$ costs only $O(\eta)$. All these errors are bounded by $C xN^{3000}$. The point pulse uses the same row bounds without a spatial integral.

Apply Duhamel in the original Schrödinger picture to the approximate vector given by the common quadratic propagator acting on the transformed $W_\sigma$ vector. This vector is differentiable and Schwartz at each finite regulator. The Taylor polynomial through degree two of the unperturbed Hamiltonian cancels its exact quadratic evolution. The residual just bounded therefore gives branch norm error at most $C xN^{3000}$ over the fixed interval by unitarity. This avoids assuming uniform control of the exact nonlinear trajectories or of the exact interacting state outside this preparation family.

## 5. The common displacement generates the clock signal

First propagate by $A_s$ alone, writing this unitary $W_A$. Do not cancel this common part before conjugating the detector. With $\mathbb J$ the canonical Poisson matrix on the complementary pairs,

```math
 W_A^* Z W_A= Z+ Q^2\mathbb J\int_0^s c_t\,dt .
```

Let $w_s$ be the coefficient of $a^2$ in the classical reduced trajectory launched at amplitude $a$, as in [Uniform](Uniform.md). The displacement above satisfies

```math
 \sqrt\eta\,S_s J_c\,\mathbb J\int_0^s c_t\,dt=x^2 w_s .
 \tag{4}
```

Indeed the second variational equation has forcing $\mathbb J_{\rm full}\mathcal H_0^{(3)}[u_t,u_t,\cdot]/2$. It lies in the geometric and clock block by parity. There $J_c$ is a full canonical embedding and $S_t$ is symplectic. Thus $S_s J_c\mathbb J J_c^\top S_t^\top$ acts on this covector as $S_s S_t^{-1}\mathbb J_{\rm full}$. Substitution of (3) gives precisely the Duhamel integral for $w_s$. No quartic phase affects $Z$.

Consequently the remaining signed generator is

```math
 \sigma W_A^* B_s W_A=
 \sigma\,\frac{\theta}{2}k(s)
 \left[\frac{b_{N,H}(s)}{d_*}Q^2-\frac12+\lambda L_s\right] .
```

Its c-number commutator phases now agree in the two branches. They cancel in the relative evolution, as in [Quantization](Quantization.md). The common $Q^4$ phase has been retained in bounding the error. It is absent from the final contrast. For $V=V_{N,H}$ of [Noise](Noise.md) the exact overlap is therefore

```math
 \langle e^{i\theta[(d_{N,H}/d_*)Q^2-1/2]}\rangle_j
 e^{-\theta^2\rho_0^2 H^2 V/2}+O(xN^{3000}).
```

[Uniform](Uniform.md) gives $`d_{N,H}/d_*=1+O(N^{-1})`$. The Fourier tail and the initial noise estimate give $H^2V=\mathcal C+O(N^{-1})$ at $H=1/N$ by [Noise](Noise.md) and [Point](Point.md). Bounded $\theta$ and finite second moments allow replacement of the two coefficients with this error, since $|e^{iu}-e^{iv}|\le |u-v|$. The quantum residual is at most $O(N^{-1096})$ on the stated path. This proves (1).

## 6. What this buys

The same regulator can now be refined while weak signal, expansion and quantum scale change by declared powers. The result keeps a finite noise penalty from the metric and clocks in the limiting register. The estimate uses the specified reference family. The joint rate does not apply automatically to optimized, cutoff-dependent non-Gaussian states or the higher-order control of [Selection](Selection.md). The condition $x\le N^{-4096}$ makes the required normalization and readout gain extremely large. No resource-optimal exponent, finite apparatus certificate, stable global Hamiltonian, or continuum theory at nonzero commutator scale follows.

## 7. A small test of the sign in (4)

The [transfer check](../../collection/Material-Time/transfer.py) isolates the common cubic drive. Let $X,P$ be a vacuum pointer with $[X,P]=i$. Use a shared operation $A=\exp[-i Q^2P-i fQ^4]$ and then branch pulses $B_\sigma=\exp[-i\sigma(X-1/2)]$. Since $A^\dagger X A=X+Q^2$, the correct branch overlap is
$$
 (B_+A)^\dagger B_-A=\exp[2i(X+Q^2-1/2)] .
$$
Tracing out the pointer multiplies the selected characteristic function by $e^{-1}$. Swapping the order makes the common evolution cancel before it can transfer the record. Changing $f$ alone has no effect on the relative observable. The [finite calculation](../../collection/Material-Time/transfer.txt) integrates the selected position by Gaussian quadrature and varies the pointer dimension. The click gap approaches $0.0738047429$ in the specified order and zero in reverse. This checks the transfer algebra. It does not test the full gravitational evolution or the constants in the large-$`N`$ estimate.
