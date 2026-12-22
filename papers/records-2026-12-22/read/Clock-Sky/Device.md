[All studies](../../ORDER.md) · [Original source](../../collection/Clock-Sky/Device.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A clock that writes, sends and corrects a record

[Guide](README.md) · [Reduced dynamics](Sky.md) · [Four-wire calculation](../../collection/Clock-Sky/cross.py) · [Ten-wire correction](../../collection/Clock-Sky/repair.py) · [Outputs](../../collection/Clock-Sky/repair.txt)

**[D] A homogeneous existence model.** Can a phase become a reliable physical record without silently omitting the control pulses from the gravitational energy? We use a finite register inside the reduced expanding model. There is no prescribed laboratory time parameter. The volume is the clock. The Hamiltonian profiles are programmed functions of it. This is a substantial resource. A mechanism that builds the programme or makes local spacetime signals between distant observers is outside this model.

## 1. The signal pays for its own energy

Set $F(\rho)=2\sqrt{\rho/3}=c\sqrt\rho$ in the units of [Sky](Sky.md), with zero constant vacuum term. Use two binary registers $A,B$ with occupation sum $n=0,1,2$ and a common profile. For $1\le V\le2$ let

$$\rho_n(V)=E_n(V)/V^2,\quad E_n=S^2[1+V+n\delta b(V-1)],\quad
b(t)=64t^3(1-t)^3,\quad\delta=10^{-3}.$$

Extend the bump by zero outside the unit interval. All four branches coincide in energy before and after, including the first derivatives at contact. There is no direct $n_A n_B$ term in the density. The reduced generator contains the square root of the total density, giving a strictly negative joint increment.

For the signal interval each occupied branch obeys simple homogeneous-fluid inequalities. For energy in volume $V$ equal to $V\rho$, pressure $p=-d(V\rho)/dV=\rho-E'/V$. Hence $|p|\le\rho$ follows from $0\le VE'\le2E$. The derivative along the curve is

$$\frac{dp}{d\rho}=\frac{2E-2VE'+V^2E''}{2E-VE'}.$$

The elementary bounds $0\le b\le1$, $|b'|\le12$ and $|b''|\le120$ follow by writing $b=64[t(1-t)]^3$. They give a strictly positive denominator and numerator, and $E'\ge VE''$, hence the ratio lies between zero and one. This checks a branchwise background condition. It gives no relativistic completion, dynamical stability proof or control-pulse stress calculation.

**Numerical check.** For $S=1$ the single increment is about 0.000113313324 and the joint increment is about $-1.6918290\times10^{-8}$. Both scale exactly with $S$. For numerical stability, with $a,b_1,d$ the square roots of the three bracketed terms and $j=\delta b(V-1)$, use

$$a-2b_1+d=\frac{-2j^2}{(a+b_1)(b_1+d)(a+d)}.$$

The very large $S$ needed for the following examples is part of their cost. These are dimensionless models calibrated to chosen phases.

## 2. Actual readout in the reduced model

In disjoint earlier and later volume windows add one gate at a time. For any real orthogonal reflection $U$ use its negative projector $P=(I-U)/2$. Set the **full** density at that gate to

```math
\hat\rho=\left(\sqrt{\rho_b}\,I+q(V)P/c\right)^2,\qquad \rho_b=S^2(1+V)/V^2.
```

The reduced generator is exactly $F(\rho_b)I+q(V)P$ for nonnegative $q$. A smooth pulse of integral $\pi$ implements $U$ up to a common phase. For example on a unit-width interval use $q=(35\pi/16)b$. A phase correction uses its own projector and area modulo $2\pi$. No externally operated switch is required once the profiles and ready states are given. Their calibration uses the assumed law. No free source, spontaneous low-entropy state or repeatable erasure is claimed.

1. Start two blank bits. Apply a Hadamard to each to produce equal superpositions.
2. Run the joint interval. Remove each known single phase using its own later pulse. The four amplitudes are proportional to $(1,1,1,e^{-iD})$.
3. Apply a Hadamard to the second bit. Copy each computational label to a blank memory with a controlled flip. The probability that the reported labels agree is $(1+\sin^2(D/2))/2$. A single agreement is not an entanglement witness and this one statistic loses the sign. Measuring the second bit in both quadratures conditioned on the first being one recovers cosine and sine with a calibrated convention.
4. For protection replace each single copy with three records. Send each triple to a majority reader that toggles a blank destination if two or more received bits are one. The source, copies and any error information are retained. Each operation is reversible. No arbitrary unknown quantum state has been cloned.

| Chosen scale S, rounded | Joint phase | Pure concurrence before reading | Equal final records |
|---:|---:|---:|---:|
| 46,423,023 | $-\pi/4$ | 0.382683 | 57.32% |
| 92,846,045 | $-\pi/2$ | 0.707107 | 75% |
| 185,692,090 | $-\pi$ | 1 | 100% |
| 371,384,181 | $-2\pi$ | 0 | 50% |

The [state-vector run](../../collection/Clock-Sky/cross.txt) includes a direct pulse check. The [ten-bit run](../../collection/Clock-Sky/repair.txt) verifies every gate on all 1,024 basis states. All 16 patterns of zero or one flip per triple preserve the final labels for each tested input. Two flips in one triple defeat its decoder. This tests correction of computational-basis errors on the copies, leaving quantum phase errors and source errors outside the guarantee.

## 3. [F] The existence of this whole observer selects one dynamics

Here is a stronger counterexample than simply changing the apparatus to suit a different background.

Keep the same density hardware, states, errors, pulses and read operations. Add the hidden conserved label $u=1/V$ of [Sky](Sky.md) in a fixed charge sector. Write $b_0(u)$ for the baseline density and $h(u)$ for the load increment in one comparison gate. During that gate only $b_0$ and $b_0+h$ are occupied. Consider

$$\widetilde F(\rho,u)=F(\rho)+k(\rho-b_0)^2(\rho-b_0-h)^2.$$

The extra term, its density derivative and its derivative with respect to $u$ vanish on both branches. The spectrum, expansion rate and reduced gate evolution coincide exactly. But at simultaneous loading $b_0+2h$ the extra rate is $4kh^4$. A comparison between distinct programmed gates is being replaced by a new overlapping operation. This assumes that adding the loads independently is possible. The [sample check](../../collection/Clock-Sky/repair.txt) uses $S=1$ and $k=10^{-8}$ for this gate test, independently of the large signal example.

One can multiply the added term by a smooth bump supported just inside the gate and set it to zero on every other window. In particular it need not change the original two-bit signal. Choose $k$ small on a compact positive density range so the derivative stays positive. A nonzero finite overlapping pulse gives a nonzero extra phase that can be kept below a full turn. No replacement of the original detector is needed. If the hidden variable is kept in a sharp charge sector, its conjugate coordinate is outside the declared readings.

**General finite-spectrum obstruction.** If all permitted operations in a finite schedule have finitely many smooth density branches $b_j(u)$ on a common open subinterval, and if there is an accessible further load there, then

```math
\delta F(\rho,u)=\epsilon\,\chi(u)\prod_j (\rho-b_j(u))^{2m}
```

preserves the entire programmed evolution and all partial derivatives up to order $2m-1$ on each branch. Use a compactly supported smooth $\chi$ inside the subinterval, with nonzero sign at the additional load. The spectral theorem gives zero change of the generator on each occupied eigenspace, even for noncommuting gates at distinct times. Equality of the instantaneous generators along the run implies equality of the evolution. On a compact load range invertibility persists for small enough $\epsilon$. The construction can be fine-tuned and is confined to homogeneous constraints. It does not classify all covariant field theories.

**What would remove this freedom?** Dense independent access to loads at fixed $u$ and continuity would determine the response there, up to the common offset left by phase differences. A finite-dimensional law fixed in advance may require fewer tests. Needing reliable copies and correcting errors in a particular device supplies neither premise. An unrestricted observer capable of overlapping the loads is a physically stronger apparatus than one which can only execute the original programme.
