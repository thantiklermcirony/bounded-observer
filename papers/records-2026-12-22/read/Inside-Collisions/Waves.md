[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Collisions/Waves.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can the same comparison drive both relaxation and waves?

[Guide](README.md) · [Rate selection](Selection.md) · [Source matrix](../../collection/Inside-Collisions/Coupler.lean) · [Frequency proof](../../collection/Inside-Collisions/Dispersion.lean) · [Calculation](../../collection/Inside-Collisions/waves.py) · [Transcript](../../collection/Inside-Collisions/waves.txt)

**Result.** Fix the fastest population update in the two-bit supply model. A coherent detector that never fires on the two valid product records, preserves the distinction between parity sectors and has the specified sensitivities has a unique matrix of inner products between its response amplitudes. Add a reversible sign operation and prohibit transitions between different flags during a contact. The coherent frequencies on observable spin modes are then the square roots of the rates of the classical process in calibrated units.

The same equality can be tested in a device. A hidden energy shift that leaves the initial acceleration unchanged breaks the frequency law. The equilibrium data alone cannot distinguish the two.

## 1. Build the coupling from the two sources

Take $x=1/n,y=1/m$, with $`2\le n<m`$. Let $v=2xy/(x^2+y^2)$, $a=(1+v)/2,b=(1-v)/2,s=(1+v^2)/2$ and $g=2(x^2+y^2)$. A column labels an incoming pair $00,01,10,11$. The first output row is a flag reporting an even input and the other two are flags reporting an odd input. Use the real coupling

```math
C_{\rm raw}=
\begin{pmatrix}
(x-y)^2&0&0&-(x+y)^2\\
0&x^2+y^2&-(x^2+y^2)&0\\
0&2xy&-2xy&0
\end{pmatrix}
=g C,\qquad
C=\begin{pmatrix}
b&0&0&-a\\
0&1/2&-1/2&0\\
0&v/2&-v/2&0
\end{pmatrix}.
```

Before restriction to the neutral source spaces, replace $x,y$ by the commuting Hermitian exchange responses $G_n,G_m$ on separate sources. The [two-pair identity](../../collection/Inside-Cycles/Cycle.lean#L45) makes the displayed polynomial act with these scalar entries on that space. This uses real coefficients fixed independently of the sizes, plus products and squares of the source interactions. It assumes access to those products. The [linear clock alternative](Clock.md) uses different hardware.

Direct multiplication gives

```math
C^\dagger C=s h,\qquad C^\dagger C\,S=S\,s L,
```

where $h$ is the [pair projector](../Inside-Comparison/Witness.md), $S=\mathrm{diag}(a,\sqrt{ab},\sqrt{ab},b)$ and $L$ is the negative backward generator of the conditional redraw. The diagonal is $(b^2,s/2,s/2,a^2)$. [Coupler.lean](../../collection/Inside-Collisions/Coupler.lean) checks both factorizations for the source matrix, the null vectors and a complex inner-product identity.

### How much of this choice is forced?

Let the response columns of any replacement map be $u_{00},u_{01},u_{10},u_{11}$ in a complex flag space. Require the following.

1. The two coherent records $(\sqrt a,\pm\sqrt b)^{\otimes2}$ never excite a flag. Adding and subtracting these equations gives $a u_{00}+b u_{11}=0$ and $u_{01}+u_{10}=0$.
2. An even flag is orthogonal to every odd flag.
3. After dividing by the common gain, $`\|u_{11}\|^2=a^2`$ and $`\|u_{10}\|^2=s/2`$, the two calibrated sensitivities.

The first equation fixes the other even column and its phase. The second pair is opposite. Orthogonality then fixes every entry of the Gram matrix to $s h$. More explicitly, for every linear combination of columns its squared norm is now fixed. Sending the columns of one such map to those of another is therefore an isometry between their ranges. Extra unused flag directions remain arbitrary. Two independent directions suffice if square roots of the rates can be set directly. The three rows above avoid a size-dependent square root. Without parity separation the even and odd columns can be tilted towards each other while preserving the two null records and diagonal weights.

This constrains a detector within quantum theory. In particular the no-firing test uses coherent superpositions that a classical population test never probes.

## 2. Use one coupling in two distinct experiments

In units with $\hbar=1$ let $\Omega=\kappa g$ be a positive calibrated frequency. The interaction strength $\kappa$ still has to be supplied. Introduce an input sector and a flag sector. For the dimensionless operator and sign reversal write

```math
\mathcal D_V=\begin{pmatrix}0&C^\dagger\\ C&V\end{pmatrix},\qquad
J=\mathrm{diag}(I,-I),\qquad H=\Omega \mathcal D_V .
```

Take $V=V^\dagger$. The reversal condition $J\mathcal D_V J=-\mathcal D_V$ is equivalent to $V=0$. More generally both same-sector blocks of a Hermitian generator must vanish in the chosen energy convention. [Echo.lean](../../collection/Inside-Collisions/Echo.lean) proves this algebra. With an arbitrary scalar energy offset one tests reversal up to a global phase after subtracting that offset. A single accidental revival is insufficient. Exact reversal for an interval of times implies the generator identity by differentiation at zero.

**Recorded experiment.** Use one contact with $V=0$. Copy the incoming basis value into an archive and let the pair interact for time $t$. The chance to be anywhere in the flag sector is

```math
P_i(\text{flag})=\frac{(C^\dagger C)_{ii}}{s}\sin^2(\Omega\sqrt{s}\,t).
```

Indeed $h^2=h$, so the odd powers in the unitary series sum to $-iC\sin(\Omega\sqrt{s}t)/\sqrt{s}$ from the input to the flags. Write the archived value into a new output, flipping both bits exactly on a flag. Keep all work registers. At $\Omega\sqrt{s}t=\pi/2$ this is a full conditional redraw. Choosing $\sin^2(\Omega\sqrt{s}t)=s$ reproduces the per-ready-pair [population law](Selection.md). For a common unknown exposure every transition acquires the same factor, which cancels in the [one-bit test](Discriminate.md). The archive, decoding, timing and repeated preparation are extra operations. This construction does not assert conservation of the two-bath occupation cost by the coherent apparatus.

**Coherent experiment.** Leave the input unrecorded. On $k$ bits let $A$ stack all $k-1$ copies of $C$ on adjacent bits, with separate orthogonal flag spaces for their positions and with spectators unchanged. Put $A$ in place of $C$ in the same block formula. Then

$$
\mathcal D_0^2=\mathrm{diag}(A^\dagger A,AA^\dagger),\quad
A^\dagger A=s\sum_i h_{i,i+1}.
$$

The common input sector and the flags admitting a single active position are part of the design. Each response reads just two bits. Implementing the common constraint with a strictly local many-body Hamiltonian is a separate question. Extra flag zero modes decouple. The two input null states stay fixed.

## 3. The frequencies and their operational meaning

On each parity sector fix the two end spins in the wall representation. Let $\xi_i$ be the interior sign minus its stationary mean. The [linear drift](../../collection/Inside-Collisions/Contact.lean) at one Poisson contact per edge per unit time gives $L_{\rm back}\xi_i=v(\xi_{i-1}+\xi_{i+1})/2-s\xi_i$, with centred endpoints zero. Hence for $`q_j=j\pi/k,\ 1\le j<k`$ the function $f_j=\sum_i\sin(q_j i)\xi_i$ has decay rate

$$
\lambda_j=s-v\cos q_j.
$$

The square root of the sector's probability weights times $f_j$ is an input eigenvector $u_j$ of $A^\dagger A$ by the diagonal similarity. Normalize it. The span of $u_j$ and the orthogonal flag vector $A u_j/\sqrt{\lambda_j}$ is a two-state system with off-diagonal element $\sqrt{\lambda_j}$. Its angular frequencies in the full evolution are $\pm\Omega\sqrt{\lambda_j}$. Starting at $u_j$, flag probability is $\sin^2(\Omega t\sqrt{\lambda_j})$. [Flags.lean](../../collection/Inside-Collisions/Flags.lean) verifies the block-square and mode identities. Preparing these centred coherent modes is a meaningful extra demand. This calculation does not identify a generic spin measurement with that preparation.

**A test eliminating two clock calibrations.** For homogeneous contacts, compare ratios of two decay rates $\Gamma_j,\Gamma_l$ and two first flag maxima $T_j,T_l$. The prediction is

$$
\frac{\Gamma_j}{\Gamma_l}=\left(\frac{T_l}{T_j}\right)^2
=\frac{s-v\cos q_j}{s-v\cos q_l}.
$$

For discrete random single-edge attempts use the one-step fractional losses of the centred means in place of continuous rates. Using a fitted exponential decay per attempt without converting back to one-step loss changes this equation. At $n=3,m=4,k=12$ the first two values of $\lambda$ are 0.0335112 and 0.1294156. The first flag maxima have $\Omega T_1=8.58074$ and $\Omega T_2=4.36643$. The predicted ratio of losses is about 0.259. Measure the contrast on independent copies. Keep failures and test the common calibration by changing exposure. The ratio alone cannot prove the microscopic construction.

### From a correlation length to wave motion

In units $E=\sqrt{2}|\omega|/\Omega$, [Dispersion.shell](../../collection/Inside-Collisions/Dispersion.lean) gives the identity

$$
\boxed{E(q)^2=2\lambda(q)=(1-v)^2+4v\sin^2(q/2)
=|1-v e^{iq}|^2.}
$$

For the unconditioned product of wall bits, the correlation of two signs at separation $j$ is $v^j$. Put $\mu=-\log v$ in inverse lattice steps. Thus

$$
\frac{E^2}{v}=4\sinh^2(\mu/2)+4\sin^2(q/2).
$$

The exponential correlation, the relaxation spectrum and the permitted wave spectrum are constrained by the same $v$. In a scaling limit choose spacing $d$, $q=pd$ and $v=\exp(-M d)$ with $p,M$ fixed. Dividing by $d^2$ gives $E^2/(vd^2)=M^2+p^2+O(d^2)$ on bounded $p,M$. Equivalently, after rescaling time the centred mode amplitudes obey the one-dimensional Klein–Gordon dispersion in the limit. The exact discrete spectrum is periodic in $q$ and is quadratic in $q$ for the decay rate at $v=1$. At $v=1$ the stationary odd sector is singular. Use the limit through $v<1$.

At the [first count split](../Inside-Comparison/Potential.md) for adjacent sizes, $k=n(n+1)$, $v=2k/(2k+1)$. With length scaled to one, $k\mu\to1/2$ and $kE(\pi/k)\to\sqrt{\pi^2+1/4}$. The coherent hardware above has $g=2(n^{-2}+m^{-2})\sim 4/k$. For fixed $\kappa$ the lowest positive angular frequency therefore falls as $k^{-2}$ even though the **gain-normalized** value falls as $k^{-1}$. A finite physical wave speed in chosen continuum units needs a corresponding time calibration. This matters if the same sources have to supply the clock.

The scalar frequency relation does not select a relativistic quantum field, a spin, three spatial dimensions, a universal speed or Einstein dynamics. A dimensionless ratio cannot fix an absolute particle mass. The [earlier spinor walk](../The-Ninth-Tick/README.md) and [common propagation conditions](../Common-Cone/README.md) require additional premises. The full many-body positive eigenvalues of $A^\dagger A$ are sums of individual $\lambda_j$ by [the chain spectrum](../Inside-Comparison/Gap.md). The coherent frequencies take the square root **after** summing. One cannot infer a collection of free relativistic particles with additive one-particle energies from that construction.

## 4. Two explicit ambiguities

**A detuned flag.** Take $V=\Delta I$. All no-firing states still pass, and the input block of $\mathcal D_V^2$ is unchanged. The two dimensionless eigenvalues now satisfy $w(w-\Delta)=\lambda_j$. The flag probability is

```math
\frac{\lambda_j}{\lambda_j+\Delta^2/4}
\sin^2\!\big(\Omega t\sqrt{\lambda_j+\Delta^2/4}\big).
```

The initial quadratic term is unchanged. At finite times the peaks and frequency ratios move. Implement the operation $J$ between two equal periods of evolution and again at the end. For $\Delta=0$ the product is identity. A numerical three-bit example at $\Omega t=1.4$ gives operator distance 1.06237 from identity when $\Delta=0.4$. The calculation uses the full unitary. An experimental test needs accessible initial states and measurement of their return, allowing for irrelevant global phase.

**A reversed edge.** Restrict to the $k-1$ centred spin modes in orthonormal sine coordinates. The normalized squared frequency matrix is tridiagonal with diagonal $1+v^2$ and adjacent entries $-v$. A local factor $T$ on this effective line has $k$ rows, $k-1$ columns and entries $-r,l$ in rows $i,i+1$ of column $i$. Both $(l,r)=(1,v)$ and $(v,1)$ give the same $T^\dagger T$. These are the only positive homogeneous two-entry choices, by [Dispersion.ambiguity](../../collection/Inside-Collisions/Dispersion.lean). The rectangular map has a left null vector proportional to $(r/l)^i$ with indices starting at zero. At $k=12,v=0.8$ its weight on the left end is 0.361708 or 0.002669. This is an alternative realization of the **effective** mode sector. A boundary test additionally requires an identified physical edge on the flag side. Frequencies alone cannot identify it.

## Prior work

Square-root spectra for frustration-free Hamiltonians have a general treatment in [Somma and Boixo](https://arxiv.org/abs/1110.2494). Incidence-matrix quantum propagation of classical waves is developed in [Costa, Jordan and Ostrander](https://arxiv.org/abs/1711.05394). Here the question is how to obtain the inputs from a fixed source operator, how much of the detector is determined by the record constraint, and which measurements could falsify the connection. The [code](../../collection/Inside-Collisions/waves.py) checks the unnormalized source, local flag probabilities, full squared spectra in 35 chains, individual modes in both parity sectors, detuning and the inverted boundary. These are predictions and numerical checks.
