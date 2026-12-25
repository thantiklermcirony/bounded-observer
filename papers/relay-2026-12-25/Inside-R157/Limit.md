# A hidden branch with a sharp observation cost

**R157 · Written result, synthetic generators**

[Numerical checks](limit.py) · [Transcript](limit.txt)

Take the R156 preparation and readout menu. Fix the starting state. Allow arbitrary intermediate momenta, pulse durations, resolved energy measurements and choices based on every earlier outcome. In the example below, the largest possible total variation distance between the two records after $N$ preparation steps and a final energy measurement is exactly

$$
\sin^2((N+1)\theta),\qquad 0<(N+1)\theta\le\pi/2.
$$

One model has a common quadratic energy law. The other has a fixed, large violation on its cyclic space. Both are irreducible, have a gap of at least one to zero and have bounded coefficients independent of $\theta$. Even infinite energy resolution does not remove the cost. At $\theta=\pi/(2N+2)$ a particular sequence distinguishes them perfectly. Each shorter adaptive experiment falls short.

## 1. Two affine generators

Use three coordinates and four anticommuting Hermitian involutions $\Gamma_j$. Concretely take the Pauli products $Z\otimes I,X\otimes X,X\otimes Y,X\otimes Z$ in that order. Their products generate the full four-by-four algebra, since products of the last three supply the second factor and we can then isolate the first. Write

$$
t=2p_1-1,\quad r=\sqrt{1+t^2},\quad
L=\Gamma_0+t\Gamma_1+p_2\Gamma_2+p_3\Gamma_3,\quad
E^2=r^2+p_2^2+p_3^2 .
$$

The reference generator is $L$. Use $0<\theta<\pi/2$, $c=\cos(\theta/2)$ and $s=\sin(\theta/2)$. The rival acts on three copies of the spin space. Scalar off-diagonal entries multiply the spin identity.

```math
H=\begin{pmatrix}
L&0&\sqrt3\,s(1-it)\\
0&L&\sqrt3\,c(1+it)\\
\sqrt3\,s(1+it)&\sqrt3\,c(1-it)&-L
\end{pmatrix}.
```

Let $m,n$ denote the first two copy axes. Up to a phase, the unit vector

```math
u_t=c\,m-s\frac{1+it}{1-it}n
```

specifies a copy of the reference on which $H$ acts as $L$. Denote the projection onto this copy, including spin, by $P_t$. Direct squaring gives

$$
H^2=E^2P_t+F^2(I-P_t),\qquad F^2=4r^2+p_2^2+p_3^2.
$$

The signed energies are $\pm E,\pm F$. Each pair balances because $H$ restricted to each eigenspace of $H^2$ has trace zero. Thus both models keep a strict sign split. Their norms are at most $\sqrt{104}$ on the R156 settings, since $|t|\le5$ and $p_2^2+p_3^2\le4$. Neither nonconstant pencil is bounded over all momenta.

**A fixed disagreement.** The spatial coefficient of $p_1$ in $H$ has eigenvalues $\pm2,\pm4$ from the leading squared energies and the balanced signs. Its square has distance six in operator norm from the nearest scalar. Even subtracting an arbitrary scalar slope before squaring cannot improve this number. For a shift $a$ the difference between the mean squares of the two outer slopes and those of the inner slopes is always twelve. The reference passes R156 with zero center. The rival fails for every center.

**No disconnected sector.** A matrix commuting with the pencil commutes with $P_{-1}$ and $P_1$. Their two copy vectors are independent and nonorthogonal. The two projections generate the full matrix algebra on the first two copy axes, extended by zero on the third. Indeed their product and its adjoint give the cross terms between the two spanning vectors. A commuting matrix must have form $\mathrm{diag}(A,A,B)$. The coupling requires $A=B$ and the diagonal requires $A$ commute with every $L$, hence be scalar. Thus every nonzero starting vector is cyclic.

Use the same spin vector $\chi$ in every trial, in the reference by itself and in the rival as $u_{-1}\otimes\chi$. These are fixed preparations, independent of the subsequent settings. A constant rotation of copy coordinates can send $u_{-1}$ to the first coordinate if the input coordinate must be fixed throughout the family. The internal dimension need not be known. For a comparison at equal dimension the reference may instead be three identical copies initialized in the same copy vector. That enlarged reference is reducible.

## 2. Upper bound against adaptive choices

A preparation step is one constant-setting pulse of any duration or a complete energy measurement with the usual projection update. The final energy result and every preceding classical outcome are available. Private randomness, stopping early and classical feedback are allowed. Extra operations on spin and laboratory registers that act identically in the two models and leave the copy label untouched are harmless. Direct control of the copy label, arbitrary extra input states and postselection are outside the bound. All outcomes count.

Embed the reference in copy $m$. For each $t$ rotate $m$ to $u_t$ through angle $\theta/2$, coupling only $m$ to one orthogonal direction. In these rotated coordinates $H$ is block diagonal with first block $L$. Therefore a pulse can be factored into two opposite rotations of angle $\theta/2$ surrounding a block diagonal unitary that acts on $m$ exactly as the reference. This is an identity for the proof. The experimenter need not be able to perform the rotations.

The same factorization holds for a complete energy measurement. Store the outcome coherently with orthogonal flags for every energy, then keep a copy of that flag as a record. In the rotated coordinates each spectral projection preserves the two blocks, and the action on $m$ is precisely the reference measurement. Use the same register with unused labels in the reference. Each such isometry can be completed to a unitary within its block. Reading flags and using them as controls reproduces the adaptive experiment. The final rotation after the last readout can be omitted because it has no effect on the stored result.

Charge $\theta/2$ for the initial preparation, $\theta$ per intermediate step and $\theta/2$ for the final measurement. A controlled rotation on disjoint histories costs at most the largest angle, since its generator is a direct sum. Pad shorter histories with identities. The total angle is at most $A=(N+1)\theta$.

**Why the bound is squared.** Use the frame that removes every common block diagonal operation, including the reference evolution. During rotations parametrize by angle so the generator is off diagonal between $m$ and its complement and the coupling norm is at most one. Let $a,b$ be the two parts of the evolving unit vector, with $a(0)=\phi$ the ideal unit vector and $b(0)=0$. The evolution gives

```math
\|\dot a\|\le\|b\|,\qquad
\|\dot b\|\le\|a\|=\sqrt{1-\|b\|^2}.
```

Integration gives $`\|b(x)\|\le\sin x`$ up to $\pi/2$, by differentiating $`\arcsin\|b\|`$ where the norm is nonzero and below one. Hence $`\|a(A)-\phi\|\le1-\cos A`$. Undo the frame. For any record event with ideal probability $z^2$, the rival probability is at least $\max(0,z-1+\cos A)^2$, already from the $m$ component. The record projector preserves copy sectors. The largest possible probability deficit is at $z=1$, giving $\sin^2 A$. Taking complements controls gains too. This argument also covers a mixture of different histories. A measurement directly interfering the copy sectors would invalidate this last step.

## 3. Matching experiment

Set $p_2=p_3=0$. Alternate the settings $e_1,0,e_1,0,\ldots$ for $N$ pulses of duration $\pi/\sqrt2$ each. Use the next setting for the final energy measurement. Here $E=\sqrt2$ and $F=2\sqrt2$, so each pulse equals $I-2P_t$ regardless of the spin.

In the real plane with basis $m,in$ the two reference directions $u_{-1},u_1$ have angles $\theta/2,-\theta/2$. Each pulse reflects the current line across the selected line, up to an irrelevant sign. After $N$ pulses its angle is $(-1)^N(N+1/2)\theta$. Its angle relative to the final reference direction has magnitude $(N+1)\theta$. The rival therefore produces $|E_{\rm read}|=2\sqrt2$ with probability $\sin^2((N+1)\theta)$. The reference never does. This saturates the bound with the original preparation settings. It also gives a perfect test at the stated sequence of angles.

With $R$ independent fresh trials, allowing choices based on earlier classical records, the distance is at most $1-(1-\sin^2 A)^R$. Couple matching histories maximally at each new trial. The displayed protocol attains this bound by recording whether the larger magnitude ever appeared. In particular a target distance $`0<q<1`$ costs at least $\log(1-q)/\log(\cos^2 A)$ trials when $`0<A<\pi/2`$. This is a classical sequence of fresh trials, without coherent storage of multiple rival systems.

For example, take $\theta=\pi/128$. At depth three even the best experiment has distance about $0.00961$. At this depth 311 fresh trials are necessary and sufficient for distance $0.95$. A single depth-63 run is perfect. For equal prior probabilities the best decision succeeds with probability one half plus half the record distance. These are ideal information bounds, before any readout noise.

### Measurements alone

If only complete energy projections are used, the optimum distance for $N$ intermediate measurements and a final one is $1-\cos^{2(N+1)}\theta$ at every depth. Until a larger magnitude occurs, each outcome restores the copy direction $u_t$ at the current setting and gives exactly the reference spin update. The chance of staying on that branch when moving from $u_t$ to $u_{t'}$ is $|\langle u_{t'},u_t\rangle|^2\ge(c^2-s^2)^2=\cos^2\theta$. Thus every reference history retains at least this factor per measurement, including the first step from $u_{-1}$. Alternating the same two settings attains equality. At small $\theta$ the number of measurements for fixed nonzero distance below one grows as $1/\theta^2$. The coherent pulse sequence needs order $1/\theta$ steps.

### A time budget as well as a step budget

For bounded settings, even arbitrarily fast changes of momentum cannot replace evolution time. Relative to copy $m$, the block diagonal part of the generator has first block $L$ and the off-diagonal coupling norm is $`\sqrt3\,s\,r`$. Thus a pulse of duration $\tau$ can instead be charged angle $`\sqrt3\,s\,r|\tau|`$ by removing the block diagonal evolution continuously. Use the cheaper of this charge and $\theta$. If $|t|\le1$, a total pulse duration $T$ and $M$ intermediate complete energy measurements give

```math
A\le (M+1)\theta+\sqrt6\,s\,T .
```

For feedback with variable durations the budget must hold on every history. One can synchronize the controlled evolutions by accumulated angle. Each branch runs at coupling norm at most one in that parameter. Operations of zero charge preserve the blocks and can be inserted at their branch times. A finite decision tree has finitely many such boundaries, and early finishes wait at zero coupling. Classical randomization can then be averaged. The argument extends to piecewise continuous pulses by finite-dimensional unitary continuity. With no intermediate measurements, a perfect test needs $`T\ge(\pi/2-\theta)/(\sqrt6\,s)`$, of the same order as the displayed construction. Without a momentum bound or a cost for arbitrarily many ideal projections, a time-only assertion does not follow.

## 4. What finite precision loses

For the R156 mixture with $N=d=3$, the rival's probability $q_p$ of a larger-magnitude energy at any final setting is at most $\sin^2(4\theta)$ for $4\theta\le\pi/2$. At center zero its second moment and variance of squared energy obey

$$
v(p)-E^2=3r^2 q_p,\qquad w(p)=9r^4q_p(1-q_p).
$$

Every fixed-menu moment difference tends uniformly to zero as $\theta$ decreases. Indeed for any bounded readout function its mean changes by at most its range times the record distance. Yet the rival's global slope-square defect stays at least six, its gap stays open, and the hidden energy magnitude is separated by $\sqrt2$ in the matching experiment. This is a failure of uniform inference about the full cyclic space at finite accuracy. It leaves the exact R156 implication intact. The [checks](limit.txt) concern constructed models, without empirical measurements or assumptions about implementing the controls in nature.
