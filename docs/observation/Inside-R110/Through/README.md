[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R110/Through/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# One initial preparation, two possible records and a gravitating quantum clock

[R110](../README.md) · [Write and probe](../Main/README.md) · [Clock equations](../Quantum/README.md) · [Reference clock](Reference.md) · [Interval verification](../../../../papers/observation-2026-12-24/Inside-R110/Through/check.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R110/Through/results.txt)

**Result.** In a specified continuum model with mean quantum stress, the receiver starts blank. A compact sign seed propagates into the receiver, remains there while its gravitational history is indistinguishable between signs, then triggers different gravitational responses when the probe runs. A two-level clock interacts with the geometry alone and retains an answer. With the stated calibration and ideal coherence its conditional error for either sign is below $8\cdot10^{-8}$. This is a single initial-value construction in a finite domain of dependence. It uses the material preparation below in place of the moving carrier in Main.

The material has two different pressure regimes. This matters because a reader with positive pressureless density before the write would change the area law needed for the undistorted incoming wave. The transition is specified by an energy as a function of physical stretch. No change is made to any field velocity, gravitational datum or spin during evolution.

## 1. The medium

Use $\kappa=3/2$, lapse and longitudinal length $L=e^B$, transverse area factor $A$, and transverse coordinate area $\mathcal A$. The line element is
$$
ds^2=L^2(-dT^2+dx^2)+A(dy^2+dz^2).
$$
Material coordinates are at rest in these solutions. Unit coordinate separations are defined by the material labels and specify the stretches. Equivalently use the inverse spatial norms of the longitudinal label gradient and the transverse label two-form in the rest frame. The stretches are measured relative to the prepared label scales. Transverse labels on the torus are periodic.

Take the same four kinetic fields and initial gradient as in [Main](../Main/README.md), with no null carrier. Use the initial sign seed at $T=1$ and the same $\phi,w,Z$. The medium has $n$ elements per coordinate volume. Each has a two-level spin prepared in the positive Pauli $X$ state and proper Hamiltonian

```math
\mathcal H(L,A)=m\left[(1-s(A))\frac{L_0}{L}+s(A)\right]I+
\frac{\Omega}{2}\,g(A)\,\sigma_z .
```

The spin axes have no relation to the field $X$. Use the proper work law of [Quantum](../Quantum/README.md). At fixed spin state, $\rho=n\langle\mathcal H\rangle/(LA)$, $p_x=-n\langle\partial_L\mathcal H\rangle/A$ and $p_y=p_z=-n\langle\partial_A\mathcal H\rangle/L$. The quantum equation is $i\partial_T\zeta=L\mathcal H\zeta$. All generators commute with $\sigma_z$, so its initially zero mean stays exactly zero.

Here $L_0$ is a fixed material length scale matched to $L$ at activation as described below. Set
$$
m L_0=10^{14},\qquad \lambda=\kappa n m L_0=1/64,\qquad \epsilon=10^{-8}.
$$
Let $S(y)=10y^3-15y^4+6y^5$ on $[0,1]$, continued by 0 and 1 at either end. Put $u$ equal to $(A-4)/\epsilon$ clipped to $[0,1]$. The switches are

```math
s(A)=\tfrac12\sum_{k\in\{100,10000\}}
 S\left(\frac{(1+k)u}{1+ku}\right),\qquad
g(A)=S((A-4)/\epsilon)\,S((5-A)/\epsilon).
```

The first changes the pressure response. The second controls the quantum phase. Both have continuous first and second derivatives at the joins. They are material functions, independent of the stored sign. They require very precise calibration. Their particular shapes are supplied design choices.

## 2. A reader already present before the sign arrives

Take the initial data on the finite tube $|x|\le6$. The inner observation does not need any boundary data on its outer timelike sides. For $A=T\le4$, the spin is frozen up to common phase. Its material stress is
$$
\rho=p_x=\frac{nmL_0}{L^2T},\qquad p_y=p_z=0.
$$
This stress has zero trace and no longitudinal force imbalance, even with spatially varying $L$. Indeed $\partial_x p_x+(\rho+p_x)B_x=0$, and $\partial_T\rho+(\rho+p_x)B_T+\rho/T=0$. The medium can be at rest through both incident fronts. No clock energy is ignored.

The trace-reversed transverse source is zero, so $A=T$ solves the area equation. Relative to Main the pre-activation $B$ has the added term $\lambda(T-1)$ and no $N(u)$ from the null carrier. In detail, with $\Phi,\epsilon_{\rm front}$ the primitive and final value of **one** seed pulse as in Main,

```math
B=B_*+\tfrac12\log T+\tfrac3{40}(T^2-1)+\Phi(T-1-x)+\Phi(T-1+x)
-\epsilon_{\rm front}+\lambda(T-1).
```

The clock adds $\lambda/T$ to both $TT$ and $xx$ Ricci components and zero to $Tx$, exactly the required addition. The wave map evolution remains unchanged. Choose the common initial length normalization $`B_*`$ so the inside of the slab has $B(4)=\log L_0$. Equivalently specify $`B_*`$ first, solve for $L_0$ by this formula with the chosen $\lambda$, then choose $m,n$ by section 1. This uses no information about the sign.

At $x=1.5$ the two possibilities agree on every initial matter value. The sign reaches the station from outside. The measured geometry agrees for either sign up to $T=4$. The local clock has accumulated no relative phase. In particular its blank state does not require a new preparation at 4.

## 3. Let the geometry change

On the entire open interval $|x|<3$ at $T=4$, the data are those of [Quantum section 2](../Quantum/README.md), except that the early stress at the join is still stiff longitudinally. The initial longitudinal constraint agrees exactly because the density at $L=L_0$ is the same for either stress. $A=4,A'=1$ there. In the central characteristic diamond use the homogeneous continuation, with $Z=x$ a uniform gradient. It satisfies the local matter equations, including force balance since there are no spatial pressure or lapse gradients. The initial gradient material and the clock have no direct coupling.

Write $R=A'$, $\ell=L/L_0$, $E=p^2+e^{-\phi}v^2+b^2+H$ as in Main. Use conformal time $T$ and the equations

```math
\begin{aligned}
A'&=R,\qquad R'=\lambda\ell s,\qquad
B'=\frac{3 A E/4+\lambda(1-s+s\ell)}{R}-\frac{R}{4A},\\
\ell'&=\ell B',\qquad J'=\ell,\qquad J(4)=0 .
\end{aligned}
```

The equations for $p,v,b$ in Main now use damping $R/A$ in place of $1/T$. The transverse equation is $A''=\kappa A L^2(\rho-p_x)$ for the reader stress, since the other fields have zero trace-reversed transverse source. The longitudinal formula follows from $A'B'/A+(A')^2/(4A^2)=3E/4+\kappa L^2\rho$. The momentum constraint vanishes. Work balance gives $\rho'+B'(\rho+p_x)+(R/A)(\rho+p_y)=0$ by differentiation, including the $s'$ term. This and $R>0$ propagate the remaining equation. These are the exact equations throughout the pressure ramp. In particular **no dust is inserted at $T=4$**.

The formulas give a solution in the pre-write tube and the interior post-write diamond. With $R\ge1$, $A=5$ occurs no later than $T=5$. The central station lies strictly inside that domain. We assert local existence of this explicitly matched solution. No claim about mechanical stability or uniqueness for general nonsymmetric perturbations of an elastic medium is needed or made. The construction does not give a global exterior for a finite isolated clock. Each compact data patch has finite integrated energy. A continuum medium at density $n$ is an assumption. For instance $\mathcal A=10^{18}$ would allow over 100 mean elements per unit longitudinal coordinate length in this example.

## 4. The switch meets a statewise pressure check

The [interval script](../../../../papers/observation-2026-12-24/Inside-R110/Through/check.py) bounds $`0<d\log\ell/dA<4/5`$ throughout the first ramp, so $0\le1-1/\ell\le0.8(A-4)$. For $y_k=(1+k)u/(1+ku)$ one has

```math
u\,\frac{dS(y_k)}{du}=30 y_k^3(1-y_k)^2
\left(1-y_k+\frac{y_k}{1+k}\right).
```

Its first term is at most $30/64$. Its second is at most $30(16/729)/101$ by maximizing $y^4(1-y)^2$. When $u\le0.001$ the first term for $k=100$ is at most $30/1000$ as $y_{100}<0.1$. For larger $u$ this smaller bound applies to the $k=10000$ term because $1-y_{10000}<0.1$. Thus $`u\,ds/du<0.26`$.

In units $nm/(LA)$, the lowest energy density over spin states is $(1-s)/\ell+s-cg$, $c=\Omega/(2m)$. It dominates the longitudinal pressure $(1-s)/\ell$ because $s\ge g$ and $c<1$. The absolute transverse pressure during the first ramp is bounded by

```math
4.01\cdot0.8\cdot0.26 + 5c\,15/(8\epsilon)<0.87.
```

The minimum energy there exceeds 0.9. After that ramp use just the second term against $1-c$. The last ratio uses the calibration in section 5. This inequality is stronger than just testing the balanced state. It is not a proof of a causal microscopic constitutive law for arbitrary material deformations.

## 5. A reproducible decision

In the short initial layer $0\le r=(\phi-\log4)/d\le2\epsilon$, enclose $s$ by $[0,1]$. The directed arithmetic proves the full ramp ends in that layer because $dA/dr>1/2$. The trial box has radius $24\epsilon$ and the derivative of each component in $r$ has magnitude below 10 there. This proves inclusion without presuming the switch is slow. The enclosure uses the actual initial stress law throughout. The rest of the integration reuses the pressureless interval algorithm once $s=1$.

The normalised durations through area 5 are bounded within $10^{-8}$ of
$$
j_+=1.49332091282,\qquad j_-=1.49290518539 .
$$
The meter $A w_T$ after the interaction is on opposite sides of 0.010 in the two branches. The local spin reads only proper time against area. Let $\Delta=j_+-j_-$. Set $\Omega L_0=\pi/\Delta$. The gated duration $`J_g=\int_4^5 g(A)\ell\,dA/R`$ differs from $J$ by at most $6\epsilon$ since $\ell/R<3$ through the experiment. In the initial layer this follows from the trial box, later from the interval replay.

The two central phases differ by $\pi$. Project the qubit in the equatorial basis at phase $\pi j_+/\Delta$. The probability of assigning either wrong label satisfies
$$
P_{\rm error}\le\left(\frac{\pi(10^{-8}+6\epsilon)}{2\Delta}\right)^2<8\cdot10^{-8}.
$$
The relative phase stops evolving when $A=5$. The equations continue locally with $R\ge1$, so a later reading is possible in the diamond. We assume ideal terminal inspection and coherence. The gap, preparation angle, material scale, area reference and mass law are inputs. The stress in the Einstein equations is an expectation, and the output is one representative qubit. This is not quantized spacetime or a construction of granular matter. [Quantum](../Quantum/README.md) gives the separate comparison using pressureless data directly at 4, including the conditional no-go result for a fixed area.
