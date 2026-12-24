[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R127/Plateau/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# How often is a record there without choosing the time?

**Daniel John Murray · Bounded Observer R127 · 25 December 2026 · Research draft**

[Overview](../README.md) · [Control and propagation proof](Transfer.md) · [Resources](Cost.md) · [Arithmetic](../../../../papers/records-2026-12-25/Inside-R127/Plateau/bounds.py) · [Lean](../../../../papers/records-2026-12-25/Inside-R127/Plateau/Tag.lean) · [Dependencies](../../../../papers/records-2026-12-25/Inside-R127/Plateau/Tag-log.txt)

A count can be nearly certain at a chosen time and rarely visible in the whole stationary history. Here the probability of displaying the right count can be controlled by moving the far wall. A phase pulse applied **before** measurement separates the ready direction from all others. The memory can still be erased on return.

## 1. Residence theorem

Consider the cell and [pulse schedule](Transfer.md) with $s\ge1$, $u=1/s$, $P=2^{40}s^2$, $128\le L\le 2^{20}s$ and trigger centre $80\le c\le120$. Write $j$ for the number of zeros in a fixed sixteen-bit word minus eight. There are 17 possible answers. The reporter has a separate blank, so zero is readable.

Use the normalized band preparation below. Inspect the reporter in the exact stationary history, with **no selection on clock, scale, direction or completion**. Let $f$ be the probability of failure, counting blanks and wrong values. Let $w$ count only nonblank wrong values. Then
$$
 \boxed{|L f-c|\le 0.014/s,\qquad w\le 5.4\times10^{-9}/s^2.}
$$
The word is preserved by the dynamics. Tracing the bank gives a mixture of these uniform bounds. If a filter changes the prior, average with the updated weights. The test concerns recorded counts. It does not return a coherent input state.

| Wall $L$ | Centre $c$ | Scale $s$ | Correct count, rounded outwards |
|---:|---:|---:|---:|
|128|100|1|21.8640% to 21.8860%|
|256|100|1|60.9320% to 60.9430%|
|4,096|80|1|98.0465% to 98.0473%|
|4,096|120|1|97.0699% to 97.0707%|
|1,048,576|100|1|99.990461% to 99.990465%|

The leading term $1-c/L$ has a simple interpretation. A nearly monochromatic wave spends most of its trip in whichever region is longer. Proving this for the stationary state requires controlling the internal direction, reflections and normalization.

## 2. State, clock and probability

Set $\hbar=1$ and light speed one. The cell has volume $a^3$ with scale between 0 and $L$ and Dirichlet conditions. Fix a source word. The meter has 17 levels and the memory 18. Let $e=|0,\mathrm{blank}\rangle$ in their product of dimension $d=306$. Put
$$
 H=\partial_a^2/(4P)+P G(a),\qquad G=2(I+z),\qquad C=q+H .
$$
The [control proof](Transfer.md) specifies the real symmetric matrix law, physical assumptions and free intervals. The Hamiltonian has compact resolvent by the Dirichlet Laplacian on a finite interval and bounded perturbation. At energy $E$ use radiation offset $q=-E$. Set $Q=1024$.

For a unit vector $v$ put $x_v=e^{-2iP\sqrt2 a}h(a-1)v$, with $h(t)=C_h\cos^{20}(\pi t)$ on $|t|\le1/2$, zero elsewhere, and unit norm. The support lies in the initial free interval. The profile matches zero through derivative 19. On the unit interval it is a Fourier polynomial with frequencies bounded by $B=20\pi$. Conjugating $H$ through the carrier leaves $`-i\sqrt2\,\partial_a+\partial_a^2/(4P)`$ on this profile. There are no endpoint distributions through order 20 and the Dirichlet conditions hold through the requisite powers. Bound $`\|H^{10}x_e\|`$ by the Fourier multipliers. The spectral theorem gives

```math
 \|(I-\Pi)x_e\|\le b=\left[(\sqrt2 B+B^2/(4P))/Q\right]^{10}<3\times10^{-11},
 \qquad \Pi=\mathbf1_{[-Q,Q]}(H).
```

Use $`\psi=\Pi x_e/\|\Pi x_e\|`$. Its distance from $x_e$ is at most $2b$. For each distinct occupied energy use a single orthogonal clock level. Then
$$
 |\Omega\rangle=\sum_E|-E\rangle_C\otimes P_E\psi,\qquad (q+H)|\Omega\rangle=0 .
$$
Here $P_E$ keeps the whole eigenspace. Reading a reporter projection $B_0$ gives $`\sum_E\|B_0P_E\psi\|^2`$. Equivalently compress $I_C\otimes B_0$ to the constraint space. This is also its infinite uniform time mean for the evolving state, since unequal-frequency cross terms average to zero. Coherence **within** an energy survives. Neither a finite equilibration time nor a free verifier follows. If filter rejection counts as a failed trial, add at most $Lb^2$ to the scaled failure bound. This term need not be negligible for unbounded $s$.

## 3. A phase at the entrance selects a spectral family

For a nonzero eigenfunction $\phi$ let the free directional amplitudes at the left boundary be $v,-v$ and choose the scale so $`\|v\|=1`$. Zero derivative together with the zero boundary value would give the zero solution. Write $k_0=2P\sqrt{2+q/P}$. The comparison wave is
$$
 y(a)=e^{-ik_0 a}U_a v-e^{ik_0 a}\overline{U_a}v ,
$$
where $U_a$ is the ordered forward excess phase. Both factors act on the **same** $v$. Real symmetric slot generators give the conjugate backward propagator in the original basis. The [transfer estimates](Transfer.md) prove three facts.

* Everywhere $`\|\phi-y\|\le d_p=12\times10^{-6}u`$, and $`\|U'_a\|/k_0\le3\times10^{-6}u`$ almost everywhere.
* At the free right wall the wave error is at most $2r$, where $r<2.6\times10^{-6}u$. The forward unitary $U_L$ is within $5\times10^{-8}u^2$ of $e^{i\gamma}R_jD$. Here $R_j$ is a real permutation and $D$ multiplies $e$ by $i$, fixing its orthogonal complement.
* The same forward action error holds during the final partial write with its corresponding ideal fraction.

Put $p=|\langle e,v\rangle|^2$ and $t=k_0 L-\gamma$. Apply $\phi(L)=0$, undo the common real permutation and divide by two. The ready component has coefficient $i\cos t$, the others $-i\sin t$. Consequently
$$
 p\cos^2t+(1-p)\sin^2t\le (2.65\times10^{-6}u)^2 .
$$
On the good energies $\sin^2t\ge1/2$ this forces $\sqrt{1-p}\le\ell=4\times10^{-6}u$. Up to a phase $v$ is within $5.7\times10^{-6}u$ of $e$, using $2-2\sqrt p\le 2(1-p)$. At all other energies $\sqrt p\le\ell$. The criterion depends only on $E,j$ and the device. It applies to the entire eigenspace, in particular to $P_E\psi$. With no ready phase both components would have the same sine coefficient and this separation argument would fail.

## 4. Why many small overlaps cannot overwhelm the result

For an orthonormal basis vector $\phi_i$ in the bad part of the retained band, the exact wave on the support of every $x_v$ is a scalar multiple of $\sin(k_0a)v_i$. Here $v_i$ is the unit incoming direction for that mode. Complete $e$ to an orthonormal internal basis $e_h'$. Thus
$$
 |\langle\phi_i,x_e\rangle|^2\le\ell^2\sum_{h=1}^{306}|\langle\phi_i,x_{e_h'}\rangle|^2 .
$$
Sum over bad basis states **first**. Bessel's inequality bounds each column by one. Divide by the preparation success to get at most $306\ell^2/(1-b^2)<5\times10^{-9}u^2$ bad probability. Counting all spectral lines separately with the same crude per-line error would have lost the result.

## 5. Integrate the good standing waves

Normalize mass provisionally by $`\frac12\int\|\phi\|^2 da`$, and put $A=c+1\le121$. For any fixed report projection, replacing the true mass on $[0,A]$ by the average of the two directional intensities incurs error at most

```math
 A(2d_p+d_p^2/2)+1/k_0+A\,\sup\|U'_a\|/k_0 < 0.0034u .
```

Indeed $`\|y\|\le2`$. The remaining cross term has frequency $2k_0$, envelope of norm at most one and derivative bounded by $`2\sup\|U'_a\|`$. Integrate by parts. The same proof works for the identity.

Before $c-1$ both unitary paths preserve the blank subspace, giving failure within $\ell^2$ of one for a good direction. During the write, the forward and conjugate paths are within $6\times10^{-6}u$ of the ideal paths up to a phase. A projection probability changes by at most twice this norm. The ideal failure integrates to one over the two-unit write by pulse symmetry. Hence the inner failure mass differs from $c$ by less than $0.0035u$.

The ideal paths have no wrong value anywhere and no blank after the write. Before the write one can use blank preservation on $e$ without approximating the partial echo. Bound each forbidden pointwise mass by
$$
 \tfrac12(d_p+2\cdot6\times10^{-6}u)^2 <3\times10^{-10}u^2 .
$$
This controls wrong mass on the full interval and failure on $[A,L]$. It matters that the latter bound is quadratic in the small amplitude.

On $[A,L]$ the two exact directions are free. Their joint norm is between $\sqrt2(1-r)$ and $\sqrt2(1+r)$. The diagonal mass per length differs from one by at most $2r+r^2$. The integrated interference contributes at most $(1+r)^2/k_0$. Adding the inner error gives total mass $m$ with $|m-L|\le34\times10^{-6}uL$. With $Lu\le2^{20}$ the good failure mass differs from $c$ by at most $0.0039u$. After division by $m$ the good failure probability obeys $|Lf_{\rm good}-c|\le0.008u$ and wrong probability is at most $4\times10^{-10}u^2$.

Average the good estimates with the actual conditional weights. The bad part contributes at most $L\cdot5\times10^{-9}u^2$ to the scaled error since $0\le c\le L$. This proves the two bounds. The [rational calculations](../../../../papers/records-2026-12-25/Inside-R127/Plateau/bounds.txt) include the constants. The [Lean theorem Tag.residence](../../../../papers/records-2026-12-25/Inside-R127/Plateau/Tag.lean) composes the per-mode inequalities, preparation and Bessel inputs. The differential, spectral and integral arguments above remain written proofs.
