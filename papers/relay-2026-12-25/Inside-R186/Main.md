# A clock made from the matter it times

**Daniel John Murray · Bounded Observer · R186 · Working paper**

[Guide](README.md) · [Finite certificate](Errors.md) · [Limit](Limit.md) · [Inference](Inverse.md) · [Checks](Checks.md)

Suppose every constituent carries a bit and a blank pointer. The same material that changes density as the world expands supplies the energy, clock signal, preparation and copying operations. Does a rule for gravitational time leave a record in these pointers?

Here is a model in which the answer is yes. Individual readouts become almost completely uninformative in a large system. The count across the system retains a finite difference. Its interpretation depends on which parts of the world share one dynamical scale.

## 1. An explicit matter law

Take a timelike number current of rest density $n$ and a normalized internal state $z\in\mathbb C^2\otimes\mathbb C^2$ for data and pointer. Write

```math
 x=(n_*/n)^{1/3},\qquad
 h(n)=\frac{E}{x}[I+R(x)],\qquad
 \rho(n,z)=n\,z^\dagger h(n)z ,
```

with fixed material constants $`n_*,E>0`$. Adopt metric signature $(-,+,+,+)$, light speed one and flux density $`J^\mu=\sqrt{-g}\,n u^\mu`$. Consider the first-order matter action

```math
 S_m=\int d^4x\,\left[J^\mu(\partial_\mu\varphi+
 i\hbar z^\dagger\partial_\mu z)-\sqrt{-g}\,\rho(n,z)\right],\qquad
 n=\frac{\sqrt{-g_{\mu\nu}J^\mu J^\nu}}{\sqrt{-g}} .
```

Here $\varphi$ has units of action. A change of phase of $z$ is absorbed by $\varphi$. The current formulation adds a transported internal degree of freedom to an isentropic fluid. For background see [Brown, Action functionals for relativistic perfect fluids](https://arxiv.org/abs/gr-qc/9304026). This restricted action suffices for the homogeneous branch.

Variation in $\varphi$ gives current conservation. Varying normalized $z$ gives $i\hbar u^\mu\partial_\mu z=h(n)z$ up to a common phase. Variation in $J^\mu$ fixes the velocity potential gradient plus the internal phase connection to $-\rho_n u_\mu$. Metric variation at fixed flux gives
$$
 T_{\mu\nu}=(\rho+p)u_\mu u_\nu+p g_{\mu\nu},\qquad p=n\partial_n\rho-\rho .
$$
The partial derivative holds the internal state fixed. Its evolution adds zero to the energy derivative at fixed density since $h$ commutes with itself. Activation energies contribute to the source. An initially pure internal state and a low entropy pointer are resources here.

Use the same profile in every window,

```math
 b(t)=\begin{cases}[4t(1-t)]^3&0\le t\le1,\\0&\text{otherwise}.\end{cases}
 \qquad B_j=\int_0^1 b^j\,dt=\frac{4^{3j}[(3j)!]^2}{(6j+1)!}.
```

Let $Y,Z$ be Pauli matrices with $Z|0\rangle=|0\rangle$ and $D=|1\rangle\langle1|\otimes Y_{\rm pointer}$. Use identities on inactive factors. On $j\le x\le j+1$ take $R=b(x-j)$ times the matrix below. Elsewhere it vanishes.

| $j$ | Matrix | Purpose |
|---|---|---|
| 1 | $\beta Y$ | Prepare an equal superposition |
| 2 | $\eta Z$ | Evolve the two alternatives |
| 3 | $-\eta Z$ | Exchange which alternative costs energy |
| 4 | $-\beta Y$ | Reverse the preparation |
| 5 | $2\beta D$ | Copy data into a blank pointer |

Take

```math
 \kappa=8\pi G/3,\quad
 \lambda=\frac{2}{\hbar}\sqrt{\frac{E}{\kappa n_*}}=768768,\quad
 \eta=1/256,\quad \beta=\frac{\pi}{2\lambda B_1}.
```

These are designed couplings. Density sensitivity implements a controller. No measurement of total volume, total particle number, amplitudes or external time is fed into the matter law. A density history outside the active range does nothing. Passage through it in reverse implements a different device.

## 2. The price in stress and timing

Set $\rho_0=nE/x$ and $r=z^\dagger Rz$. Direct differentiation gives

```math
 p=\frac{\rho_0}{3}(1+r-xr'),\qquad
 \left.\frac{\partial p}{\partial\rho}\right|_z
 =\frac{4(1+r)-4xr'+x^2r''}{3[4(1+r)-xr']}.
```

The profile is twice continuously differentiable, including the joins. For $u=2t-1$ its derivatives on the interior are $-12u(1-u^2)^2$ and $-24(1-u^2)(1-5u^2)$. Thus $|r|\le\eta$, $|r'|\le4\eta$, $|r''|\le24\eta$. For $1\le x\le6$, the numerator is positive by $4-964\eta>0$. The denominator exceeds the numerator by at least $8-896\eta>0$. The energy and pressure are positive. The frozen-state longitudinal speed squared is between zero and one. These are constitutive checks. They do not establish stability of every coupled gravity and matter perturbation.

In a general flow $dx/d\tau=x\theta/3$, where $\tau$ is proper time and $\theta=\nabla_\mu u^\mu$. The proper-time phase from an active term is weighted per unit $x$ by $3E/(\hbar x^2\theta)$. A density value by itself does **not** specify this rate. For instance, at the same density and stress on expanding homogeneous initial data, different allowed spatial curvatures change $H^2=\kappa\rho-k/x^2$, with $\theta=3H$ and curvature constant $k$ in this normalization. A solution based solely on relabelling volume as density would miss precisely this ambiguity.

## 3. Where the homogeneous quantum model enters

Restrict to a spatially flat expanding homogeneous cell with a **physical** conserved number $N$ and volume $`N x^3/n_*`$. Take a single uniform internal mode. Its action contains $N i\hbar z^\dagger dz$. Quantize this mode by the symmetric $N$-particle representation with four internal levels. Equivalently start with four bosonic occupations, fix their sum to $N$ and replace $N z^\dagger A z$ by $\sum A_{ij}a_i^\dagger a_j$. This convention fixes the energy zero and is a separate quantization input. It describes occupations of one mode. Labels in a tensor calculation stand for symmetrized particles. Identifying these labels with spatially separated laboratories would require extra structure.

Let $S_O=\sum_{i=1}^N O_i$. With signed coefficient $s$ in the appropriate window, the full matter operator is
$$
 M(x)=\frac{NE}{x}\left(I+s b(x-j)S_O/N\right).
$$
The symmetric sector is invariant because these operations commute with permutations. Every energy eigenvalue is positive. Outside the windows the matter energy is scalar on the internal sector.

The flat gravitational constraint for this physical cell is an input,

```math
 -\frac{\kappa n_*}{4Nx}p_x^2+M(x)=0,\qquad p_x<0 .
```

The shared kinetic term is the reason the cell matters. Adopt ordinary quantum states and measurement probabilities, and compare two prescriptions on the same constraint as in R185.

* **Common rate.** Set the expansion rate from the instantaneous mean energy, and evolve the internal state with $M$ in proper time. In a window the dimensionless generator per unit $x$, up to scalars, is $\lambda s b S_O/(2\sqrt{1+s b\langle S_O\rangle/N})$. The expectation in the denominator is constant there. The motion is a product of identical single-constituent unitaries along its trajectory.
* **Reduced branch.** Solve for $-p_x$ and quantize it by positive functional calculus. In the same units this gives $N\lambda\sqrt{I+s b S_O/N}$. It is linear on amplitudes and nonlinear in the total energy. No choice between all possible constraint quantizations has been established.

Only homogeneous modes are retained. A full field quantization could transfer energy to other modes. Current conservation, a covariant classical action and a symmetric quantum sector do not prove consistency of a single quantum constraint across patches. [Cells](Cells.md) and [Paths](Paths.md) test that issue.

## 4. What the observer can read

Launch all data and pointers in zero before $x=1$, and expand beyond $x=6$. No switch is used after launch. In the common-rate model the first rotation has $\langle S_Y\rangle=0$ and angle $\lambda\beta B_1/2=\pi/4$ in the exponential. The equal superpositions have $\langle S_Z\rangle=0$. The two middle rotations cancel exactly. The reverse preparation takes every data bit to zero. The copy term annihilates the state. Every pointer stays blank.

In the reduced model the two middle operations cancel the linear phase while reinforcing the curvature. For $m$ an eigenvalue of $S_Z$, the extra phase in the exponential $e^{iF_N(m)}$ is

```math
 F_N(m)=N\lambda\int_0^1[2-\sqrt{1+\eta b m/N}-\sqrt{1-\eta b m/N}]\,dt
        =\frac{m^2}{N}+O(\eta^2 m^4/N^3).
```

The coefficient is one since $\lambda\eta^2B_2/4=1$. This is a collective quadratic spin operation, related to the known [one-axis twisting mechanism of Kitagawa and Ueda](https://doi.org/10.1103/PhysRevA.47.5138). It comes here from the assumed common constraint. A material collective interaction could produce the same unitary.

After the last window all pointer occupations commute with the remaining internal dynamics. Read the number $K$ of pointers in state one. In the ideal flat model no exact final volume is needed. Access to this occupation count is a measurement assumption. An actual counter, communication between distant regions and erasure for the next trial have not been derived.

For $N=64$, the [finite proof](Errors.md) gives probability above **0.5539** for $`0<K<N`$ even, and below **0.00000033** for odd $K$. These include the physical copy coupling. The [numerical model](counts.txt) gives 0.5544824 for the first event. The common-rate control predicts zero for both. For large even $N$ the first probability approaches **0.55278594** while observations of any sublinear sample tend to the common-rate prediction. [Limit](Limit.md) derives the distribution and the cost of missing records. [Inverse](Inverse.md) states what can actually be inferred about a law of time.

The distinction is between two models on a calibrated uniform mode. The schedule, gravitational action and symmetric mode are hypotheses. The result shows which features survive when the physical matter supplying the timing is also required to store the answer.
