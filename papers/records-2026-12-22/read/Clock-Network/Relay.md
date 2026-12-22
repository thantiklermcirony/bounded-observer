[All studies](../../ORDER.md) · [Original source](../../collection/Clock-Network/Relay.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A single bit assembled in the common future

[Guide](README.md) · [Finite clocks](Clock.md) · [Pulse geometry](../Local-Clock/Curvature.md) · [Error calculation](../../collection/Clock-Network/budget.py)

This comparison evolution uses a prescribed schedule. [Clock](Clock.md) turns the **entire** schedule into one time-independent Hamiltonian with finite-dimensional control systems. Every sign is retained. Signals carrying local signs use a second field independent until after the laboratories have interacted with the first field.

## 1. Spatial encoding

Use dimensionless time $s=t/\ell$ and positions $\mathbf X=\mathbf x/\ell$ as in chapter 21. The primary field is linearized tensor radiation or the deliberately matched scalar. The record field is a separate real massless scalar. Both start in vacuum. Put the sender's precursor at $-36$ as in [Angular §4](../Local-Clock/Angular.md), so its support lies in $-40\le s\le-32$, $25\le|\mathbf X|\le50$. Receiver offsets $0,3,6,9$ and delays $1/2,1,\ldots,26$ use radius at most 17 and $-25\le s\le2$. The centered entanglement experiment uses delay $3/2$.

Partition each of the three drives with [compact cubic windows](Patches.md) on a mesh $h=1/m$, integer $m\ge1$. Keep only grid centres whose windows can meet the corresponding profile. All are within radius 54. With $N=(100m+5)^3$ there are at most $K=3N$ sites counting the two receiver profiles separately. Use empty slots to keep the time budget fixed. Each site has one stationary finite clock, a two-level sender or three-level receiver register and a sign memory. A collector at $(0,0,64)$ has its own clock, communication qubits and final memory.

Encode each logical register by $|i\rangle\mapsto|i\rangle^{\otimes k}$ on its $k$ sites. The initial states are equal positive coherent sums of logical labels within each laboratory, with no shared entanglement between the two laboratories. This preparation assumes a coherent resource across each device, distributed before the experiment. The setting registers share a classical random choice independent of both laboratories and all clocks and fields.

In a sender patch the label controls its portion of the precursor with signs $\pm1/2$. In a receiver patch of arm $i$ only label $i$ acts. The field couples to the sum of the profiles. On the code each branch has exactly the original source, including the cross terms of the time-ordering phase within one drive. Multiplying separately computed patch propagators in arbitrary order would generally be wrong. The common phase of the two opposite sender drives drops out. At $[3,4]$ cancel the known receiver phases by a diagonal rotation at one receiver site. Reduce the angles modulo $2\pi$. This comparison uses the radiation Hamiltonian of chapter 21. [Constraint](Constraint.md) treats the contact correction for a covariant source action.

## 2. Reading a distributed register

Under compression to the code each of the following logical observables is a product of local Hermitian contractions.

* For $|i\rangle\langle i|$ use that projector at every site. For a diagonal sign or the identity use the sign at one site and the identity elsewhere.
* For $X_{ij}(\alpha)=e^{i\alpha}|i\rangle\langle j|+e^{-i\alpha}|j\rangle\langle i|$ use this quadrature at one site and $X_{ij}(0)$ elsewhere. The off-diagonal entries multiply and all others vanish.

Read each contraction $M$ into a ready binary register with effects $(I\pm M)/2$. A unitary for the effect $F$ of one has blocks $\sqrt{I-F},\sqrt F,\sqrt F,-\sqrt{I-F}$ in row order. It is a Hermitian involution. Use Hamiltonian $\pi(I-U)/2$ times $p(s)=1-\cos(2\pi s)$ over a unit interval starting at the gate time. All local readings occur at $[5,6]$. A diagonal correction is likewise a logarithm of norm at most $\pi$ times $p$. The mean product of site signs is the expectation of the logical product, even when zero eigenvalues require a fair coin. The state need not remain encoded after measurement.

Use the [eight-product decomposition](../Local-Clock/Test.md) of $O=(vv^\dagger)^\Gamma$ with $v=(1,-1,i)/\sqrt3$ at $(+,2),(-,0),(-,1)$. Three diagonal products and one pair with a shared sender label have absolute weights $1/3$ each. The remaining four products have weights $1/6$ each. Put their signs and phases into the factors just described. Draw the setting with probability equal to absolute weight divided by two. This avoids decoding a superposition projector at a single site. If $`q=\mathrm{tr}\,\rho O`$, the ideal sign product has mean $q/2$.

For the angular test the two correlations after phase calibration are receiver $X_{01}$ and $(\Pi_- -\Pi_+)\otimes Y_{01}$, with Pauli matrices zero on level 2. A simpler test uses the second correlation alone at offset 3. An extra fixed minus at one site changes whether the collector writes the positive or the negative product.

## 3. One field transmits all the signs

Take radius $a=1/(4m)$. At each site use the spatial profile

```math
 u(\mathbf x)=\frac{15}{8\pi a^3}(1-|\mathbf x|^2/a^2)_+,\qquad \int u=1,\quad
 \int u^2=\frac{15}{14\pi a^3}.
```

Use the normalized temporal envelope $f(s)=(1-\cos(\pi s/2))/4$ on $[0,4]$ and zero outside. For site $j$ at $\mathbf X_j$, distance $D_j$ to the collector in $[10,118]$, start at $t_j=10+512(j-1)$. Let $A_j$ be the smearing of the scalar with shape $fu$ at this site and $B_j$ the same at the collector starting at $t_j+D_j$. The delay is programmed into the collector clock.

For $[\varphi,\Pi]=i\delta$, the future null-cone kernel of $-i[\varphi(\text{earlier}),\varphi(\text{later})]$ is $\delta(\Delta s-r)/(4\pi r)$. Put $J_j=-i[A_j,B_j]$. For every spatial pair $|r-D_j|\le2a\le1/2$. Over sender time $[1.5,2.5]$ inside the pulse each temporal envelope is at least $1/4$. Thus
$$
 J_j\ge1/[64\pi(D_j+1/2)]>1/25000 .
$$
All pairs in different slots are strictly timelike even including the spatial radii. The mixed commutators **between slots** vanish by sharp massless propagation in three space dimensions. This would need rechecking in curved spacetime. It does not assert independence of vacuum fluctuations.

With $L=\lceil\sqrt K\rceil$ set

```math
 b=1/(1000m L),\qquad a_j=\pi/(2bJ_j),\qquad A_* = 40000000mL .
```

Then $`a_j<A_*`$. The sign $\sigma$ controls $W(\sigma a_j A_j)$ at the transmitting site. A collector qubit starting in $|+x\rangle$ controls $I,W(b B_j)$. Use $W(C)=\exp(i C)$. The sign-independent source phase is irrelevant and the collector removes each qubit's self-phase at $[t_j+130,t_j+131]$. Its upper right entry conditional on the sign is

```math
 \tfrac12 \exp(-b^2\|B_j\|^2/2)\exp(-i\sigma a_j b J_j).
```

Here $`\|\cdot\|`$ denotes vacuum standard deviation. Measuring **positive** Pauli $Y$ returns mean $`\sigma\exp(-b^2\|B_j\|^2/2)`$. The commutator has the opposite sign to the derivative pulse in [the ring calculation](../Local-Clock/Test.md).

For the instantaneous spatial smearing $c$ in annihilation coefficients, $k=|\mathbf k|$, split the norm integral at $k=1/a$. Use $|\widehat u|\le1$ below the split and Parseval above it. This gives

```math
 \|c\|^2\le\left(\frac1{8\pi^2}+\frac{15}{28\pi}\right)a^{-2}<4m^2,\qquad
 \|k^{-1/2}c\|^2\le\left(\frac1{4\pi^2}+\frac{15}{28\pi}\right)a^{-1}<m .
```

Also $`\|k^{1/2}c\|^2=\|u\|_2^2/2`$. Since $\int f=1$, $`\|B_j\|\le2m`$. The single sign error is at most $`b^2\|B_j\|^2/4\le10^{-6}/K`$. Conditional on the signs, operations in any other slot commute with the entire qubit experiment in this slot. Summing over other outcomes preserves its marginal. The union bound gives probability of **any** error at most $10^{-6}$ without a product-noise assumption. Treating the stored signs as classical here is valid because they are retained and all later controls are diagonal in their basis.

At $[10+512K,11+512K]$ each negative $Y$ eigenvalue controls a flip of the same initially zero bit. The Hamiltonians $\pi P_{Y,-}^{(j)}\otimes P_{X,-}^{\rm bit}$ times the common unit envelope commute. They implement the parity exactly. Use $[12+512K,20+512K]$ for reading the stable ideal memory. The collector occupies a finite neighbourhood and has many finite internal degrees of freedom.

This prescribed comparison has finite emitting, receiving and recording costs. No physical communication has been performed. The [clock estimate](Clock.md) applies to the whole schedule including unwanted tails when clock readings are inaccurate.
