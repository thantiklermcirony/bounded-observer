# Two local probes can remember which change came first

**R48 · Conditional result for a quantum detector on a classical metric**  
[Reproduce](check.py) · [Results](results.txt)

Two expanding geometries can agree on their initial and final expansion rates, elapsed proper time and total growth. In this example they differ by the order of a small and a large drop in expansion rate. **Every single probe in the specified family gives exactly the same final energy statistics in the two histories**, even if one repeats the experiment with different gaps and curvature couplings. Two probes in a shared state can distinguish them using only their final energy readings. Neither probe alone ever carries the answer.

| Preparation and local energy readout | Equal-prior success for the reflected histories |
|---|---:|
| Any input diagonal in the two local energies | $1/2$ |
| Separable input stationary under the total free energy | At most $3/4$, attained in the impulse limit |
| Entangled input with one excitation | $1$ in the impulse limit, above $0.9999777$ for the finite example |

No control is triggered at a specified date or volume. The metric supplies the changing signal. The histories were designed to test the instrument. The result assumes a curvature-sensitive doublet, isolated evolution and an energy measurement. It neither derives the coupling from earlier matter laws nor includes the backreaction of the detector.

## 1. A local covariant coupling

Use proper time $\tau$, signature $-+++$ and $\hbar=c=1$. For unit timelike velocity $u$, let
$$
 D=\frac23\left(R_{\mu\nu}u^\mu u^\nu+\frac14 R\right),\qquad
 i\frac{d\psi}{d\tau}=\frac12(\omega Z+\lambda D X)\psi .
$$
Here $X,Z$ are Pauli matrices, $Z|e\rangle=|e\rangle$, $Z|g\rangle=-|g\rangle$, and $\omega>0$ is the free splitting. $\lambda$ has dimensions of time. A constant multiple of the identity can cover the negative eigenvalue on a bounded signal range. The nonminimal coupling is an assumption. For the doublet Hamiltonian $h$ above the internal action on a given worldline is
$$
 S_{\rm int}=\int d\tau\left[\tfrac i2(\psi^\dagger\dot\psi-\dot\psi^\dagger\psi)-\psi^\dagger h\psi\right].
$$
Both terms are reparametrization invariant since $d\tau^2=-g_{\mu\nu}dx^\mu dx^\nu$ and the internal amplitudes are spacetime scalars. Both probes ride the same freely falling comoving worldline and evolve independently given the metric. This variation treats the trajectory and metric as supplied.

In the spatially flat line element $-d\tau^2+a^2 d\mathbf x^2$, put $H=\dot a/a$. The nonzero connection terms are $\Gamma^0_{ij}=H g_{ij}$ and $\Gamma^i_{0j}=\Gamma^i_{j0}=H\delta^i_j$. With $R_{00}=-3(\dot H+H^2)$ and $R_{ij}=(\dot H+3H^2)g_{ij}$ this gives $D=-\dot H$. Spatial flatness and the comoving frame enter this identification. A moving probe or another geometry can give a different response.

Prepare where $D=0$. If the signal ends with $D=0$, each energy population stays fixed indefinitely in this model. Neither initial waiting nor delayed reading affects the table because the input commutes with the free total Hamiltonian and the readout uses the local energies. Coherence during the signal matters. Nothing here guarantees that an arbitrary cosmology supplies intervals with $D=0$.

## 2. Two histories with the same endpoints

Choose $g=\pi/(2\omega)$, $T=2g$, a drop scale $d>0$, and an even nonnegative unit-area bump $f$ supported on $[-\epsilon,\epsilon]$ with $`\epsilon<g/3`$. Compare
$$
 D_F(\tau)=d f(\tau-g/3)+2d f(\tau-4g/3),\qquad
 D_R(\tau)=D_F(T-\tau).
$$
Both expansion rates decrease. Reflection applies to the drive, not to the direction of time. For either profile set $`H(\tau)=H_f+3d-\int_0^\tau D(t)\,dt`$ with $H_f>0$. Each has area $3d$ and centroid $T/2$. Consequently both start at $H_f+3d$, finish at $H_f$, and give

```math
 \log(a_f/a_i)=(H_f+3d)T-\int_0^T(T-t)D(t)\,dt=(H_f+3d/2)T.
```

All integrals of functions of the instantaneous $D$ alone agree as well. Other observables, including direct time-resolved measurements of the expansion, could distinguish them.

Under a flat Einstein equation with no separate vacuum term the required perfect-fluid density and pressure satisfy $8\pi G\rho=3H^2$, $8\pi Gp=2D-3H^2$ by the curvature formulas above. They obey $\dot\rho+3H(\rho+p)=0$. If $0\le D\le3H^2$, then $|p|\le\rho$. The finite example satisfies this condition. This checks a possible stress history without supplying its microscopic source or proving that either history occurs in nature.

## 3. Exact obstruction and the cost of overcoming it

At each instant the doublet Hamiltonian is real symmetric. Transposing a product of its small time steps reverses their order. Taking the limit gives $U_R=U_F^{\mathsf T}$, including for rounded bumps. In a two-dimensional unitary the off-diagonal entries have equal magnitudes by row and column normalization. Thus the transition probability matrix is identical for both histories. This proves the single-probe obstruction for energy-diagonal preparation and energy readout at every $\omega,\lambda$. It also applies to arbitrary classical correlations between energy-basis inputs for independently evolving probes.

Now allow two doublets with the same $\omega$ and stationary joint input $\rho$. The only possible off-diagonal element up to conjugation is $c=\langle eg|\rho|ge\rangle$. Removing it changes the state by a matrix with eigenvalues $\pm|c|,0,0$. In either history this changes the probability of any decision event by at most $|c|$. Since the dephased histories give identical energies, the success with equal priors is at most $1/2+|c|$.

Positivity gives $|c|\le\sqrt{p_{eg}p_{ge}}$ for diagonal probabilities $p$. If the input is a mixture of product states, $|c|\le\sqrt{p_{ee}p_{gg}}$ too. This follows first for pure products by taking absolute values of the amplitudes and then for mixtures by Cauchy–Schwarz. The two bounds and $\sum p=1$ imply $|c|\le1/4$. This proves the **$3/4$ separable ceiling**. It assumes the two local energy readings. An extra phase reference, a different readout or a direct interaction between probes requires a separate analysis.

### A sharper ceiling with calibration errors

The finite reflected drive puts the larger drop at $2g/3$ and the smaller at $5g/3$. It reverses both bumps and the waiting intervals. For history $h$ define
$$
 r_j^h=\langle g|U_{jh}^\dagger ZU_{jh}|e\rangle,\qquad
 B=r_1^F\bar r_2^F-r_1^R\bar r_2^R .
$$
For local signs $s,t=\pm1$, expanding the two projectors $(I+sZ)/2,(I+tZ)/2$ gives $`p_F(s,t)-p_R(s,t)=st\,\mathrm{Re}(cB)/2`$. The diagonal terms cancel by transposition. Summing the positive differences gives the total variation $|\mathrm{Re}(cB)|$. The exact stationary separable optimum is therefore $1/2+|B|/8$. Choose the relative phase in the product mixture of section 4 to align $c$ with $\bar B$. Each $|r_j^h|\le1$. The finite example gives approximately $0.74999990$.

For a separable input let $`\eta=\|\rho-\mathcal G\rho\|_1/2`$, averaging common free evolution over one period in $\mathcal G$. This preserves separability. Suppose the final binary decision effect is within operator norm $\delta$ of some effect diagonal in both local energies. Then

```math
 P_{\rm success}\le \min(1,\,1/2+|B|/8+\eta+\delta).
```

Replacing the input by its average changes any event probability by at most $\eta$, the sum of the positive eigenvalues of the difference. Replacing the effect changes it by at most $\delta$. Both bounds survive averaging the two success probabilities.

## 4. How the two probes write the bit

Use $\lambda_1=3\lambda_2$, $\lambda_2=\pi/(4d)$, and prepare
$$
 |\Psi_+\rangle=(|eg\rangle+|ge\rangle)/\sqrt2 .
$$
It has a fixed total energy and its two reduced states are maximally mixed forever. The decision is **equal energies for the reflected drop order, unequal energies for the forward order**. No trial is discarded.

First idealize each bump as an impulse with its stated area. Write $X(\theta)=e^{-i\theta X/2}$ and similarly for $Z$. Removing the irrelevant free evolution before and after, the forward unitary for coupling multiplier $j=3,1$ is

```math
 U_j=X(j\pi/2)\,Z(\pi/2)\,X(j\pi/4)
 =\begin{pmatrix}a_j&b_j\\-\bar b_j&\bar a_j\end{pmatrix}.
```

Multiplication gives $a_j=e^{-i(2j+1)\pi/8}/\sqrt2$, $b_1=a_1$ and $b_3=-a_3$. The probability of equal energies in the forward history is
$$
 |a_3 b_1+b_3 a_1|^2=0.
$$
Indeed the $ee$ and $gg$ amplitudes have equal magnitude, each $1/\sqrt2$ times the magnitude inside the bars. Transposition replaces $b_j$ by $-\bar b_j$. The probability becomes $|-a_3\bar a_1+\bar a_3a_1|^2=1$ since the $a_j$ phases differ by $\pi/2$.

Dephasing the prepared pair in its local energies erases the distinction. More generally a preparation with relative phase $\varphi$ in place of the plus sign has impulse equal-energy probabilities $\sin^2(\varphi/2)$ and $\cos^2(\varphi/2)$. The phase between the two sites must be controlled even though no absolute start time is used. A uniform mixture over $\phi=0,\pi/2,\pi,3\pi/2$ of the products $[(|g\rangle+e^{i\phi}|e\rangle)/\sqrt2]^{\otimes 2}$ has weight $1/2$ on $|\Psi_+\rangle$ and the remaining weight split between $ee$ and $gg$. It attains the $3/4$ separable limit under the same decision.

## 5. Finite drives and required resources

In the interaction picture of the free splitting, $X(t)$ now denotes the rotating Pauli operator. Its norm difference from the operator at the bump center $t_i$ is at most $\omega|t-t_i|$ by differentiation. Replacing it by that central value on each bump produces exactly the impulse result, with all free phases included. The difference in final vectors has norm at most the integral of the operator-norm difference of the generators, by differentiating one propagator backward against the other. For the pair this gives

```math
 \|\Delta\psi\|\le\frac{(\lambda_1+\lambda_2)\omega\epsilon}{2}
                     \int_0^T D(t)\,dt
 =\frac{3\pi}{2}\omega\epsilon .
```

The wrong subspace has zero ideal amplitude in each history. The probability of error is therefore at most $(3\pi\omega\epsilon/2)^2$. This estimate does not require resolving the narrow pulse in a simulation.

For the [replay](check.py), in one chosen time unit set $\omega=1$, $\epsilon=10^{-3}$, $d=10^{-4}$ and $H_f=1/2$. Use $f(t)=15[1-(t/\epsilon)^2]^2/(16\epsilon)$ on its support. The maximum drive $D=0.1875$ is below $H_f^2$. The analytic error bound is $2.221\times10^{-5}$, rounded up. The [matrix calculation](results.txt) with 1,024 cells per bump gives equal-energy probabilities about $0.0000001031$ and $0.9999996926$. These are model calculations. The impulse limit is a mathematical reference and need not preserve the fluid inequalities at fixed $d,H_f$.

The gains are large, about $23562$ and $7854$ time units. The stronger transverse splitting at peak exceeds $4400$ inverse time units. The two probes need a prepared relative phase, unequal but calibrated couplings, equal free gaps and coherence across both events. The outgoing bit uses an energy comparison. A further stable memory, the work source for its operation and a preparation mechanism are outside the calculation. A detector with this strength and bandwidth has not been established. The transients can exchange energy with the assumed metric. A prescribed metric does not account for this energy dynamically.

## 6. What one doublet can measure on other histories

For a general integrable drive let $`L=|\lambda|\int |D|\,d\tau/2`$. Starting in $g$, the interaction-picture transition amplitude differs from
$$
 -\frac{i\lambda}{2}\int D(\tau)e^{i\omega\tau}d\tau
$$
by at most $\sinh L-L$. Only odd products of the off-diagonal interaction connect $g$ to $e$, and the ordered term of degree $m$ has norm at most $L^m/m!$. Also $`P_e\le\sin^2(\min\{L,\pi/2\})`$, since the ray speed is at most $|\lambda D|/2$ after removing the free rotation. Thus even for a monotone drop in $H$ complete inversion needs $|\lambda|(H_i-H_f)\ge\pi$. A smooth expansion with no drive-free intervals requires explicit preparation and readout conditions. A static change of unit $\tau\mapsto c\tau$, $D\mapsto D/c^2$, $\omega\mapsto\omega/c$, $\lambda\mapsto c\lambda$ preserves the entire unitary. Without an independently calibrated gap the experiment cannot fix an absolute time scale.

As a control, use two identical rectangular drops of height $h$ and width $w$ separated by a gap $s$. With $\Omega^2=\omega^2+(\lambda h)^2$, $c=\cos(\Omega w/2)$, $(b,z)=(\lambda h,\omega)\sin(\Omega w/2)/\Omega$, direct multiplication gives
$$
 P_e=4b^2[c\cos(\omega s/2)-z\sin(\omega s/2)]^2 .
$$
At $\omega=1$, $w=9\pi/\sqrt2$, $h=1/w^2$, $\lambda=w^2$ this gives zero for $s=2\pi$ and one for $s=\pi$. Symmetric waiting before and after with total waiting plus gap fixed at $4\pi$ keeps both endpoint rates and net expansion identical. Halving the coupling gives about $0.02504$ and $0.59927$. Dephasing between the full-strength drops gives $1/2$ in both. The code also rounds each edge over $[-\epsilon,\epsilon]$ by $3r^2-2r^3$ with $r$ increasing linearly from zero to one. Each edge changes the integrated absolute drive by $3h\epsilon/8$, giving a wrong-amplitude bound $3|\lambda|h\epsilon/4$ over four edges. This spacing test uses different gaps. The reflected-order obstruction applies to exact reversals of the complete driving profile.
