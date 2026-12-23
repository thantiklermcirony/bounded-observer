# A wave that moves charge while the clock runs

**R49 · Local classical solution and controlled quantum reduction**  
[Action](Current.md) · [Sound theorem](Sound.md) · [Closed-charge readout](Reference/README.md) · [Calculations](Wave/check.py) · [Results](Wave/results.txt) · [Formal steps](Wave/Transport.lean)

A single standing wave sources an inhomogeneous stress tensor. In general it cannot be placed on an exactly homogeneous expanding solution and have its energy simply averaged. The construction below pays for additional fields to remove that inconsistency. The background, charge transport and readout are different parts of the calculation.

## 1. The local fields

Use the [separable current action](Current.md) with $\eta=1$, a total-density fluid $Z$, and a compact scalar $\theta$ of kinetic coefficient $F_\theta^2=K/24$. Its charge current in units of $KH_0$ is $Y^\mu=-\partial^\mu\theta/(24H_0)$. Add six free scalars $\chi_{i,c},\chi_{i,s}$ with the **same** coefficient. These fields cost six extra current directions. They can use six more of the commuting block directions described in the action. No direct preparation mechanism or uniqueness of these chosen directions is assumed.

On a unit-coordinate cubic torus of physical side $\ell$, lapse one and volume $V=\ell^3$, take $\theta$ spatially constant and
$$
 \chi_{i,c}=A(\tau)\cos(2\pi x_i),\qquad
 \chi_{i,s}=A(\tau)\sin(2\pi x_i),\qquad i=1,2,3 .
$$
Angles are represented by periodic real lifts, with zero winding. Each wave obeys $\ddot A+3H\dot A+\omega^2 A=0$ with $\omega=2\pi/\ell$. For each pair the sum of squared time derivatives is $\dot A^2$, the squared physical gradient is $\omega^2 A^2$, and the mixed product vanishes pointwise. The three axes give an isotropic gradient tensor. Thus the complete wave stress has zero flux,
$$
 \rho_{\rm w}=\frac{3F_\theta^2}{2}(\dot A^2+\omega^2 A^2),\qquad
 p_{\rm w}=\frac{F_\theta^2}{2}(3\dot A^2-\omega^2 A^2).
$$
Differentiation with $\dot\omega=-H\omega$ gives energy conservation. These fields solve the local scalar equations, all momentum constraints vanish, the stress has no traceless spatial part, and the homogeneous Friedmann constraint with all listed energies plus conservation gives the other Einstein equation on the expanding branch. This is a consistent classical family, with exactly matched amplitudes. Changing just one amplitude generally spoils it.

Let $W_{i,c}^\mu=-\partial^\mu\chi_{i,c}/(24H_0)$ and similarly for the sine fields. Choose the measured species current to be $j_{\rm lab}=Y+W_{1,c}$, with complement $Z-j_{\rm lab}$. This is a specified coupling of a counter to a conserved integer combination. Replacing $(Y,W_{1,c})$ by $(j_{\rm lab},W_{1,c})$ changes the conjugate phases to $(\theta,\chi_{1,c}-\theta)$, a unimodular transformation. The new observable is **not** the originally isolated current $Y$. A detector of $Y$ alone would see no spatial transfer in this solution. The six waves change no integrated species charge. The transformed extra phase $\chi_{1,c}-\theta$ inherits a homogeneous term $-\theta$. Omitting it in that basis would change the state.

Put $Q=\sqrt3 A$, $\Pi=F_\theta^2 V\dot Q$. Reduction of the symplectic term gives the canonical pair $Q,\Pi$, with wave energy
$$
 M=\frac{\Pi^2}{2F_\theta^2 V}+\frac{F_\theta^2V\omega^2 Q^2}{2}.
$$
The cosine-weighted material charge is

```math
 \int d^3x\,V KH_0\,j_{\rm lab}^0\cos(2\pi x_1)=\Pi/(2\sqrt3).
```

A sign change also reverses the excess integrated on the positive cosine half relative to the negative half, whose signed difference equals $2\Pi/(\pi\sqrt3)$. Current conservation gives a spatial flux across the cuts. This is a charge measurement over a finite region. Local charge densities vary while the summed stress stays uniform. A signed scalar charge need not be particle number at every point. Near balance a small classical perturbation keeps both material currents future timelike. We make no positivity claim for the tails of a quantum wave function.

**Why six?** Restrict to real periodic scalar lifts on the first Fourier shell of the cubic torus, equal kinetic coefficients, no homogeneous gradient or other anisotropic source. At any time write the vector of fields as $\sum_i M_i(\cos 2\pi x_i,\sin 2\pi x_i)^T$ for real matrices $M_i$ with two columns. The physical gradient in direction $i$ is $\omega M_i t_i$ with $t_i=(-\sin 2\pi x_i,\cos 2\pi x_i)^T$. Pointwise zero traceless stress implies $M_i^T M_j=0$ for distinct axes by independent variation of $t_i,t_j$. The three squared lengths must agree for all independent arguments. Each matrix thus has $M_i^T M_i=A^2 I_2$ for the same $A$. At any nontrivial slice this requires six mutually orthogonal scalar directions. Our solution attains that count. Other shells, other fields or anisotropic backgrounds are different problems.

Even exact stress leaves an ambiguity. Rotate the first and second cosine fields through a constant angle $\delta$ in field space. The periodic real lifts define new solutions with identical summed stress, geometry and integrated charges. The specified first cosine readout is multiplied by $\cos\delta$, and the orthogonal direction picks up the remaining projection. This constructs distinct solutions without assuming a continuous symmetry of the compact charge lattice. The wave orientation and label seen by the probe must be calibrated.

## 2. Which degrees of freedom were quantized?

Choose log scale $\alpha=\log(\ell/\ell_i)$ as time, $z=e^{-3\alpha}$, $N=KH_0 V_i$ an integer, and the positive expanding root. The integrated total charge is $N$ and the homogeneous clock charge is $k$. Take a fixed total material sector, a balanced spin product with amplitudes $2^{-N/2}$ per bit string and $k$ ones, and a common initial oscillator state. This is a controlled choice of representation. The symmetric amplitudes have squared weights $2^{-N}\binom Nk$. Individual spatial site controls do not follow from this correspondence. With $x=k/N$,
$$
 h_k^2=1+2z+(\tfrac12+2x^2)z^2,\qquad h_c=1+z\quad(x=1/2).
$$
The clock proper energy $12k^2/(KV)$ and the fluid energy are both included here. The additional wave has the same energy as in section 1. Put $`X=\sqrt{F_\theta^2 V_i\omega_i}\,Q`$, $P=\Pi/\sqrt{F_\theta^2 V_i\omega_i}$, $[X,P]=i$, $w=\omega_i/H_0$. In these variables
$$
 E=M/H_0=\tfrac w2(e^{-3\alpha}P^2+e^\alpha X^2),\qquad
 R_k=\sqrt{(12Nh_k/z)^2+24NE/z},\qquad i\partial_\alpha\Psi_k=R_k\Psi_k .
$$
The root follows by solving $p_\alpha=-12KVH$ with $6K H^2=6KH_0^2h_k^2+M/V$. We quantize the consistent classical restriction **after** solving that constraint. The construction need not define an invariant subspace of a quantization that includes arbitrary metric, matter and wave perturbations. An individual Fourier momentum of $\chi_{i,c}$ or $\chi_{i,s}$ pulls back to $3F_\theta^2 V\dot A/6$ for its unnormalized trigonometric function. These six momenta no longer have independent canonical partners. In particular locking six amplitudes before quantization leaves a single zero-point contribution. No missing modes are claimed to be in their quantum ground states.

Write $B_k=R_k-12Nh_k/z$ and evolve the normalized oscillator $\psi_k$ with $B_k$, removing the scalar phase $`F(k)=\int 12Nh_k\,d\alpha/z`$ up to a common constant. The operators at two times need not commute. We next bound their effect directly.

## 3. A bound on charge-dependent disturbance

Use normalized packets with finite required oscillator moments. Since $B_k$ is a function of $E$ at each instant,
$$
 \frac{d}{d\alpha}\langle E\rangle_k=\langle E'\rangle_k\le\langle E\rangle_k,
 \qquad \langle E\rangle_k\le e^\alpha E_i .
$$
Here $E_i$ is the common initial mean. At fixed nonnegative spectral value $E$ and variable $h\ge1$,
$$
 |\partial_h B|=\frac{12N}{z}\left(1-\frac{h}{\sqrt{h^2+zE/(6N)}}\right)\le E/h^2.
$$
Also $|\partial_x h|\le2z^2$ throughout $0\le x\le1$. Thus $|B_j-B_k|\le2z^2 |j-k| E/N$ as a spectral inequality. Differentiate the overlap and use Cauchy–Schwarz on the two $E^{1/2}$ factors. Integration yields

```math
 \boxed{\displaystyle
 |\langle\psi_j,\psi_k\rangle-1|
 \le |j-k|\,D/N,\qquad D=\tfrac25 E_i(1-z_f^{5/3}).}
```

The bound includes the phase of the overlap. It permits significant motion of the wave itself. It controls what the wave can learn about adjacent homogeneous charges.

**Domain check.** Use instantaneous oscillator coordinates $e^\alpha X,e^{-\alpha}P$. In their fixed number representation the diagonal term is $B_k$ evaluated at $we^{-\alpha}(n+1/2)$, plus the generator of coordinate dilation, with matrix elements connecting $n$ to $n\pm2$ of magnitude $\sqrt{(n+1)(n+2)}/2$ on the upward link. Compress both to levels $0,\ldots,J$. For any fixed positive integer $r$, the commutator with $(n+1)^r$ contains only dilation links. Each is bounded by $C_r(n+1)^r$ because the neighboring weight difference is $O((n+1)^{r-1})$. The inequality $2|ab|\le |a|^2+|b|^2$ bounds the derivative of that moment by a constant times the moment, uniformly in $J$ on finite intervals. Extending a smaller solution by zeros costs only the two cut links, of norm $O(J^{1-r/2})$ for bounded $`r`$th moment. Duhamel comparison and initial tail convergence give a common strong limit for rapidly decreasing initial data. The same construction backwards gives unitarity. Higher moments give convergence of quadratic forms and their derivatives on these packets. In the original coordinates differentiation gives the energy and overlap identities above. The Gaussian used below has all required moments.

## 4. Why a weak pair signal survives

Use $Z_s=\mathrm{diag}(-1,1)$, the swap $X_s$ and $`(Y_s)_{01}=i`$, $`(Y_s)_{10}=-i`$. Rotate to $Y_\theta=Y_s\cos\theta-X_s\sin\theta$ where $\theta=4\log[2/(1+z_f)]$. Here the angle denotes a readout setting. Define $T_{yz}=\langle Y_\theta\otimes Z_s\rangle$ on two logical factors. The full symmetric signed observable is accessible as a difference of the squared sums along $(Y_\theta\pm Z_s)/\sqrt2$ divided by $2N$ in separate runs, giving $(N-1)T_{yz}$.

Let $\delta_j=F(j+1)-F(j)$ and $L_j=\langle\psi_{j+1},\psi_j\rangle$. Conditional on $j$ of the other $N-2$ spins being one, the two paths for the first spin are shifted by one more if the second is one. Hence

```math
 T_{yz}=\frac12\sum_{j=0}^{N-2}p_j (b_{j+1}-b_j),\quad
 b_j=\mathrm{Im}\{e^{i(\delta_j-\theta)}L_j\},\quad
 p_j=2^{2-N}\binom{N-2}{j}.
```

Let $T^0_{yz}$ denote the value omitting the wave. The change in each $b_j$ is bounded by $D/N$. Taking an absolute value before using the weights gives a poor bound. Instead extend $p_j$ by zero, transfer the difference to those weights, and use unimodality. The sum of the absolute successive changes is exactly $2\max p_j$. Thus
$$
 \boxed{N|T_{yz}-T^0_{yz}|\le D\max_j p_j .}
$$
For $N-2=2r$ the largest mass is $\prod_{i=1}^r(1-1/(2i))\le(r+1)^{-1/2}$ by the log bound and harmonic sum. One more fair bit cannot increase the maximum. In particular, for fixed $E_i$ the signed large-ensemble signal survives. The bound also permits $E_i=o(\sqrt N)$ at fixed endpoint.

For the undisturbed clock the steps average $`\Phi(x)=8\int_{z_f}^1 x\,dz/h(z,x)`$ over successive cells in $x$. The derivative is

```math
 \Phi'(x)=8\int_{z_f}^1\frac{1+2z+z^2/2}{h(z,x)^3}\,dz .
```

The cells near $j/N=1/2$ concentrate there by the binomial variance. Their angle offsets tend to zero. The difference of adjacent step averages times $N$ tends in probability to $\Phi'(1/2)$ by averaging that derivative over two unit cell offsets. The derivative is bounded and the sine slope tends to one. Therefore $NT^0_{yz}\to\Phi'(1/2)/2=s$, the [acoustic prediction](Sound.md).

## 5. A finite witness with transfer

Take $N=10^{12}$, $z_f=1/2$, $\alpha_f=\log2/3<0.232$. Choose the fundamental wavelength by
$$
 w=\frac{\pi}{\int_{2^{-1/3}}^1 dt/(1+t^3)}<32 .
$$
Indeed $2^{-1/3}<0.8$ and the integral exceeds $0.1$. The side is $2\pi/(H_0 w)$, so fixing both $N$ and $w$ fixes $K/H_0^2=N(w/2\pi)^3$. These are model parameters. At fixed $K,H_0$ changing $N$ changes the fundamental frequency. An alternative large-size sequence with $w$ fixed uses mode index $b$ along each axis, side $2\pi b/(H_0 w)$, and $N(b)=b^3 N(1)$ for integers $b\ge1$. The half-volume excess then refers to the union of positive and negative lobes. A finite observer may be unable to collect those records. Start the wave in a coherent state with $\langle X\rangle=0$, $\langle P\rangle=4$, covariance $I/2$. Its mean $E_i=8.5w<272$ gives $D<109$. We demonstrate two results for the same preparation, with independent repetitions for the readouts.

**The signal.** On this interval $\Phi'\le4$ and $|\Phi''|\le24$ by the formula in section 4. For independent uniform $U,V$ on $[0,1]$, and binomial $J$ with probabilities $p_j$, the variable $(J+U+V)/N$ has mean $1/2$ and variance at most $1/(4N)$. Averaging the derivative over this random cell argument costs at most $12/\sqrt N$ in absolute difference from $\Phi'(1/2)$. Replacing the sine slope by one costs at most $16/N$ before the factor $1/2$. To see this, for the two residual angles $a,b$ use $1-\cos t\le(a^2+b^2)/2$ between them. The mean of that upper bound is at most $4/N$ by Jensen and the same variance calculation with $V$ replaced by a fair bit. Consequently
$$
 |NT_{yz}-s|\le 6/\sqrt N+8/N+109\sqrt{2/N}<0.000161,
 \qquad s=17/36+2\log(4/3)=1.04758636\ldots .
$$
The physical group cross term $(N-1)T_{yz}$ is within $0.000162$ of $s$. This is an ensemble statistic with full access and a phase reference. The [fixed-total alternative](Reference/README.md) uses a different preparation.

**The transfer.** Compare the wave first with the quadratic evolution generated by $E/h_c$. In instantaneous coordinates $\tilde X=e^\alpha X,\tilde P=e^{-\alpha}P$ the linear equations have a rotation rate $w e^{-\alpha}/h_c$ plus a diagonal matrix $(1,-1)$ on the two coordinates. This follows by differentiating the two rescalings. The integrated rotation is exactly $\pi$ by the substitution $t=e^{-\alpha}$. In the rotating frame the perturbation has norm one. The fundamental matrix has norm at most $e^\alpha$ and its distance from pure rotation is at most $e^\alpha-1$ by integration. Thus the final $\tilde P$ in this Gaussian state has mean at most $-4(2-1.26)=-2.96$ and standard deviation at most $1.26/\sqrt2$, since $e^{\alpha_f}<1.26$. Its probability of a nonnegative value is below $0.00053$ by the Gaussian upper tail $e^{-t^2/2}/(t\sqrt{2\pi})$ at $t=3.3$. The sign is unchanged by rescaling.

We must still include the energy inside the exact square root. Pointwise spectral rationalization gives
$$
 |B_k-E/h_c|\le 2|x-1/2|E+\frac{zE^2}{24N}.
$$
For the first term use $|1/h_k-1/h_c|\le2|x-1/2|$. For the second use $B_k=2E/(\sqrt{h_k^2+zE/(6N)}+h_k)$ and $h_k\ge1$.

For the reference state at any intermediate time,

```math
 \|E\psi_{\rm ref}\|<1500,\qquad
 \|E^2\psi_{\rm ref}\|<4\cdot10^6 .
```

To check these loose constants, write $E=w e^{-\alpha}(\tilde X^2+\tilde P^2)/2$. Pull each quadrature back through the Gaussian evolution and the initial displacement. It is a linear combination of the vacuum quadratures with coefficient length at most $e^\alpha$ and constant term bounded by $4e^\alpha$. A normalized quadrature on oscillator levels up to $j-1$ has norm at most $\sqrt{2j}$ into levels up to $j$, by its raising and lowering form. A word of length $j$ on the vacuum therefore costs at most $e^{j\alpha}(4+\sqrt{2j})^j$. Apply this for $j=2,4$ and expand the squares, keeping the $e^{-\alpha}$ factors.

Duhamel comparison on the full spin product uses $\sqrt{E_{\rm bin}(x-1/2)^2}=1/(2\sqrt N)$. The final joint vector error, after including the same scalar phases on both sides, is bounded by
$$
 0.232\left(\frac{1500}{\sqrt N}+\frac{4\cdot10^6}{24N}\right)<0.000349 .
$$
The difference of any one event probability is no larger than the vector error for normalized pure states. Thus the final cosine-weighted charge is **negative with probability greater than 0.9991**. Its initial sign is positive with probability above 0.99999. These are marginal comparisons on separate copies. Measuring the initial quadrature sharply on the same system would disturb it.

Initially the mean weighted excess is $4\sqrt{Nw/24}/(2\sqrt3)$. The transfer moves order $\sqrt N$ signed excess, a vanishing fraction of the total. Its evidence is the final quadrature distribution, with total current charge unchanged. There is no claim that the bulk of all particles changes sides.

### Two signs on the same trial

The initial sign need not be inferred from a separate copy. Choose a smooth nondecreasing $b(P)$ equal to zero for $P\le0$, one for $P\ge0.1$, with derivative at most 20. For instance convolve a linear ramp from 0.01 to 0.09 with a nonnegative smooth unit mollifier supported in $[-0.01,0.01]$. The two initial measurement operators are $M_+=\sin(\pi b/2)$ and $M_-=\cos(\pi b/2)$, acting on the momentum quadrature. Their squares sum to the identity. For the initial Gaussian $\delta=\Pr(P<0.1)<2\cdot10^{-8}$ by the same tail bound, so

```math
 \|M_+\psi\|^2\ge1-\delta,\qquad \|(1-M_+)\psi\|\le\sqrt\delta.
```

Choose a smooth final detector accepting $\tilde P\le-0.01$ and rejecting $\tilde P\ge0$. Without the initial measurement its failure probability is still at most $\epsilon=0.000879$ since $(2.96-0.01)\sqrt2/1.26>3.3$. The final failure amplitude is a contraction after unitary evolution. Inserting $M_+$ at the start increases its norm by at most $\sqrt\delta$. Retain every trial. Thus
$$
 \boxed{\Pr(+\text{ initially and }-\text{ finally})
 \ \ge 1-\delta-(\sqrt\epsilon+\sqrt\delta)^2>0.999112 .}
$$

The nonselective first measurement adds at most $`(w/2)(\pi/2)^2\,20^2\delta<0.00032`$ to the initial dimensionless wave energy. This follows by applying $X=i\partial_P$ to each outgoing wave function. The cross terms cancel by $\sum_i M_i M_i'=0$ and only the transition region contributes. Keeping the extra record as a purification leaves $D<109$, so the signed signal estimate holds with the measurement performed and its two outcomes retained. A final wave-only nonselective measurement leaves the spin state unchanged. The preparation and the instrument maps are specified operations. A local stress tensor and finite gathering time for those instruments have not been implemented.

## 6. What if the only accessible effects conserve charge?

The binomial product is a demanding choice. The [Ramsey experiment](Reference/README.md) uses a sample with charge displacement $j=0,\pm m$, $m=\lfloor\sqrt N/2\rfloor$, and separate reference slots so the global charges stay fixed. Add the common wave during its free evolution. In that experiment $h_j^2=A+2\beta z^2 j/N+c z^2(j/N)^2$ with $A\ge(1+z)^2$, $\beta=1-3/N$, $c=2$ for $\eta=1$. On this range of $j$, $h_j\ge1$ and $|\partial_{j/N}h_j|\le2z^2$. Thus each ideal complex count amplitude acquires an overlap differing from one by at most $Dm/N$. The two-setting product of those complex amplitudes differs by at most $2Dm/N<0.0001091$ at the above $N$, by telescoping. This bounds the free-interval effect on the **complex product**, with instantaneous ideal preparation and recombination. The finite-window calculation in the reference appendix is for its own unperturbed generator. Combining those driven controls and the moving wave in one implementation requires a further gate analysis.

The classical carrier remains timelike near balance for sufficiently small disturbances on the finite interval. Explicitly both labeled currents are future timelike at all spatial positions at a given time if
$$
 V F_\theta^2\sqrt{\dot A^2+\omega^2 A^2}<\min(k,N-k),
$$
by maximizing a sine and cosine combination. This condition is also necessary for strict timelikeness everywhere for this pair. The square on the left has derivative $4H V^2 F_\theta^4\omega^2 A^2$. An indefinite positive-density interpretation is therefore not guaranteed. For the classical wave with the indicated initial means and near-central charges it is satisfied on the interval by the bound on wave energy, since the square is $2VF_\theta^2 M/3\le 2 N E_i e^{\alpha_f}/(72 z_f)$.

## 7. What could fail

* The exact spatial stress cancellation uses three matched pairs. Generic disturbances can source metric modes. Quantizing the reduced manifold cannot settle their effect.
* A detector sensitive to the clock alone misses the spatial motion entirely. The assigned lab current, the internal reference slots, and the ability to prepare and read the chosen charge combinations are physical inputs.
* A classical causal wave can be present on the whole torus at preparation. A measurement across that torus still requires time for records to meet. No instantaneous remote choice follows.
* The local two-cell [matter comparison](Lattice/README.md) produces coherent motion and a signed signal without gravity. The useful target here is the quantitative relation among the energy law, local speeds, charge protocol and phase, under independent calibration.

[Transport.lean](Wave/Transport.lean) checks selected algebra and inequalities. The [replay](Wave/check.py) checks the finite constants, matched stress and symmetry-breaking controls, and a separate numerical propagation at manageable sizes. The numerical calculation uses a midpoint diagonal phase on each side of a dilation step in the moving number basis. It evaluates the half-line event by integrating Hermite functions through their Wronskian. The smaller runs use the unmeasured initial packet, 46 levels and 100 steps compared with 60 levels and 200 steps. The truncation comparison itself is not a rigorous error bound. The large example follows from the bounds. Its trillion-dimensional clock was not diagonalized.
