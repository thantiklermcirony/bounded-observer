# When do several returns describe one generator?

**Daniel John Murray · Bounded Observer R419 · 30 December 2026 · Written derivation for review**

[Guide](README.md) · [Higher orders](Single.md) · [Local controls](Cross.md) · [No coherent mixtures](Overlap.md) · [Checks](join.py) · [Results](join.txt)

Every local return curve is blind to an additive energy constant. If each preparation comes with its own arbitrary zero, what gives observers the right to put their reports on the same axis? Here **relative zeros come from the measurements**. A second test decides if the reports fit one finite system. The price is a calibrated way of combining preparations.

## 1. One strength, two derivatives

Assume a finite complex Hilbert space, a common Hermitian $H$, a known $n$-dimensional probe space with $n\ge2$, and an isometric embedding $J$. For each chosen unit probe $x$ use the same signed strength $g\ne0$ on the projection $P_x=|Jx\rangle\langle Jx|$. Observe
$$
 C_x(\tau)=|\langle Jx,e^{-i\tau(H+gP_x)}Jx\rangle|^2.
$$
Assume a common time unit, coherent control of relative amplitudes and phases, repeatable preparation and the promised projector. The field follows the ray. Implementing it may cost resources. No ambient size cap, energy origin, nondegeneracy, spatial coordinate system or distance law is needed. Complex Hilbert structure and the time evolution law are explicit inputs.

**Calibration theorem.** The second and fourth derivatives at zero on the probes below determine $M=J^\dagger HJ$ up to a real scalar times identity and then $N=J^\dagger H^2J$ in that origin. Thus they determine whether any accessible state can evolve out of the probe space, even if the outside is unknown.

For each basis pair $`i<j`$ prepare

```math
 x(t)=\frac{e_i+t e^{i\phi}e_j}{\sqrt{1+t^2}},\quad
 \phi\in\{0,\pi/2\},\qquad t\in\{0,\pm1,\pm2,\pm1/2\}.
```

Here $t$ selects a preparation and $\tau$ measures time. Including every basis state gives $n+12\binom n2$ distinct probes. No minimal count is claimed.

Write $m,n_2,q,r$ for the first four raw moments of $H$ in $Jx$. Put $V=n_2-m^2$ and $T=q-3mn_2+2m^3$. As in [R418](../Draft-R418/Static.md),
$$
 C_x''(0)=-2V,\qquad
 C_x^{(4)}(0)=2r-8mq+6n_2^2-4gT+2g^2 V .
$$
Indeed the centered second action on $Jx$ changes from $(H-mI)^2 Jx$ by $-g(H-mI)Jx$. Its squared norm is the centered fourth moment. The return fourth derivative equals twice that moment plus six times the squared variance.

## 2. A calculation at a point that could never be prepared

Set $d=1+t^2$. Each raw moment multiplied by $d$ is quadratic in the real parameter $t$. Call these polynomials $h,b,c,f$, respectively. Interpolate
$$
 Y_2(t)=d^2 C_x''(0)=2(h^2-db),
$$
$$
 Y_4(t)=d^3 C_x^{(4)}(0)
 =d(2df-8hc+6b^2)-4g(d^2c-3dhb+2h^3)+2g^2(d^2b-dh^2).
$$
The degrees are at most four and six. Seven real readings determine both. Evaluate the **polynomials** at $\mathrm i$. Terms containing unknown higher moments disappear because $1+\mathrm i^2=0$. No state is prepared there. Thus
$$
 Y_2(\mathrm i)=2w^2,\qquad Y_4(\mathrm i)=-8g w^3,\qquad
 w=h(\mathrm i)=M_{ii}-M_{jj}+2\mathrm i\mathrm{Re}(e^{i\phi}M_{ij}).
$$
If the first value is zero then $w=0$. Otherwise $w=-Y_4(\mathrm i)/(4g Y_2(\mathrm i))$. The square alone loses orientation. The cube restores it. At $\phi=0$ the imaginary part of $w$ gives twice the real part of $M_{ij}$. At $\phi=\pi/2$ it gives **minus** twice its imaginary part.

Both estimates of each diagonal gap must agree. Gaps must sum to zero around every triangle. Put $M_{11}=0$ and determine the other entries. Then $\langle x,Nx\rangle=V+\langle x,Mx\rangle^2$. To recover a Hermitian matrix from expectations use the basis rays for diagonals and the two $t=1$ rays for off-diagonal parts by subtracting the diagonal average. Compare all predicted values against all supplied rays. Interpolation alone never certifies arbitrary data.

**Conditioning.** If candidate answers $w,v$ differ in square by at most $\alpha$ and cube by at most $\beta$, set $\delta=|w-v|$. The identity
$$
 (w-v)^4=4(w-v)(w^3-v^3)-3(w^2-v^2)^2
$$
gives $\delta^4\le4\delta\beta+3\alpha^2$, hence $`\delta\le\max\{(8\beta)^{1/3},6^{1/4}\sqrt\alpha\}`$. For uniform derivative discrepancies $\epsilon_2,\epsilon_4$ use $\alpha=\epsilon_2\sum_j|l_j|d_j^2/2$, $\beta=\epsilon_4\sum_j|l_j|d_j^3/(8|g|)$ with $l_j$ the interpolation weights at $\mathrm i$. This bounds **compatible candidates** even near zero. Direct division by noisy data can be unstable. Opposite two-level generators $`\pm\epsilon\,\mathrm{diag}(1,-1)`$ give identical second derivatives on every ray. Their fourth derivatives differ by at most a constant times $|g|\epsilon^3$, while the recovered gaps differ by $4\epsilon$. The cube-root scale cannot be improved uniformly in this data model. Estimating derivatives from finitely many trials adds another error.

## 3. How many hidden directions are forced?

Set $L=N-M^2$. For an actual device with probe space first, write

```math
 H=\begin{pmatrix} M&B^\dagger\\ B&C\end{pmatrix}.
```

Then $L=B^\dagger B\succeq0$. It is invariant under a shift in the energy origin. With only the first two raw moments fixed, positivity suffices. Take $B=\sqrt L$ into its range and choose any Hermitian $C$. Thus the least extra dimension for those moments is exactly $`\mathrm{rank}\,L`$. **If $L=0$, the probe space is invariant and its whole dynamics are fixed** up to the common scalar. An orthogonal uncoupled sector is still invisible. Even for $L\ne0$,

```math
 \|e^{-i\tau H}J-Je^{-i\tau M}\|\le |\tau|\sqrt{\|L\|}.
```

Differentiate $e^{-i(\tau-s)H}J e^{-isM}$ and integrate. The derivative has norm $`\|HJ-JM\|=\|B\|`$.

### The full fourth-order compatibility test

Let $Q=J^\dagger H^3J$ and $R=J^\dagger H^4J$. In a one-strength fourth-order check they can be unknown Hermitian matrices. Require their expectations $q,r$ to satisfy the derivative identities of section 1 on every ray. These are linear constraints once $M,N$ are fixed. With a second, zero-strength reading the same equations give $q,r$ separately by subtraction and polarization. Define

```math
 D=Q-M^3-ML-LM,\quad T_*=R-N^2-MLM-MD-DM,\qquad
 K=\begin{pmatrix}L&D\\ D&T_*\end{pmatrix}.
```

**The data through order four admit one finite generator exactly when** the calibration and expectation constraints hold for some $Q,R$ with

```math
 K\succeq0,\qquad \ker L\subseteq\ker T_* .
```

The kernel constraint matters. A formally positive block with $M=N=Q=0$ and $R\ne0$ positive would otherwise accept a zero-variance state with a nonzero fourth moment.

**Proof.** Block multiplication gives $D=B^\dagger C B$ and $`T_*=(CB)^\dagger(CB)`$. Indeed the lower block of $H^2J$ is $BM+CB$. Thus $K$ is the Gram matrix of the two column families $B,CB$ and the kernel inclusion follows.

Conversely factor $K$ as the Gram matrix of $B,F$ in a space of dimension $`\mathrm{rank}\,K`$. The rule $Bx\mapsto Fx$ is well defined by the kernel inclusion. Since $B^\dagger F=D$ is Hermitian, the compression of this rule to the range of $B$ is Hermitian. Relative to that range and its orthogonal complement, keep the prescribed first block column, fill the opposite row by adjoint, and choose any Hermitian lower corner. This gives a Hermitian $C$ with $CB=F$, so block multiplication supplies exactly the requested four moments. The minimum ambient dimension is $`n+\mathrm{rank}\,K`$ for fixed moments, or its minimum over feasible moments if $Q,R$ remain free.

When the four moments are fixed and $`\mathrm{rank}\,K=\mathrm{rank}\,L`$, the image of $F$ lies in the image of $B$. That space together with the probe space is invariant under $H$. The Gram data fix the column families up to an isometry and the rule above fixes $C$ there. Thus in this case **four moments determine the full accessible dynamics**, including the hidden part. If the rank grows there is genuine freedom. In a chain with two unit couplings, diagonal $(0,0,a)$ and first-site launch, the moments from zero through five are $(1,0,1,0,2,a)$. Changing the far end first appears at order five.

## 4. One common spectrum, with no prior energy labels

The [higher-order theorem](Single.md) shows how a **single signed strength** recovers all visible raw moments when $M$ is nonscalar. It may require coherent changes of basis. If $M$ is scalar the same claim fails in general. A second, unmodified reading restores the [R418 decoder](../Draft-R418/Static.md) for every probe, including this case.

In either route suppose the full finite spectral distribution on each measured ray has been recovered about its own mean. Translate it by $\langle x,Mx\rangle$ in the origin chosen in section 2. Form the union of the translated energies and give every absent energy weight zero. For each energy $E$ recover a Hermitian matrix $A_E$ by polarization from the basis and the two mixture types. A full circle also gives these coefficients without a separate basis reading. Check
$$
 A_E\succeq0,\quad \sum_E A_E=I,\quad
 \langle x,A_E x\rangle=p_x(E)\quad\text{on every measured ray}.
$$
Check the reconstructed derivatives or full return data against all supplied records as well. This matters if the records were proposed independently.

These conditions are necessary and sufficient for one joint spectral realization. Necessity follows from $A_E=J^\dagger\Pi_E J$. For sufficiency take the orthogonal sum of the ranges of the $A_E$, embed $x$ by $Jx=\bigoplus_E\sqrt{A_E}x$, and let $H$ multiply each summand by $E$. This is the finite [minimal Naimark dilation](https://arxiv.org/pdf/1809.09935#page=2). The least dimension is $`\sum_E\mathrm{rank}\, A_E`$. The projected probes at each energy have fixed Gram matrix, so any other realization agrees up to a unitary on their joint span, after the common shift. Their orthogonal complement may be arbitrary.

For incomplete lists of independently prepared probes, use the [overlap test](Overlap.md) with free entries. If only local static controls are possible, [oriented loops](Cross.md) may be invisible under every choice of diagonal fields. These differences tell us which shared operations are doing work in the theorem.

## 5. Proof scope and checks

[Seven-point algebra](Rays.lean) · [Compiler](Rays-log.txt) · [Higher-order cancellations](Order.lean) · [Compiler](Order-log.txt) · [Matrix checks](join.py) · [Output](join.txt).

The Lean files check interpolation for degree at most six, the two scalar identities after clearing denominators, the value at the root, inversion, uniqueness, the continuity identity and key cancellations in the higher-order recursion. The analytic expansions, dilation, reconstruction algorithms and physical assumptions remain written arguments. The numerical check derives $M,N$ from biased matrix actions in 96 synthetic systems. To test the extra-dimension construction separately it supplies the third and fourth raw moments directly. [Independent rational checks](single.py) exercise the higher-order decoder.

The general task of [Hamiltonian identification under controls](https://arxiv.org/abs/1102.2717) has a substantial history. That study has different model and observability assumptions. [Learning many-body Hamiltonians](https://arxiv.org/abs/2410.21635) addresses computational and experimental efficiency with other oracles. Here the focal question is exact identifiability with matched return projectors and unknown dimension outside the probe space. No priority or efficient laboratory reconstruction is claimed.
