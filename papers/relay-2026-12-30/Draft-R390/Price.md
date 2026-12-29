# The energy range of a reliable reader

**Daniel John Murray · Bounded Observer · R390 · 29 December 2026**

[Clock construction](Inside.md) · [Lean proof](Record.lean) · [Compiler report](Record-log.txt) · [Guide](README.md)

A record should still be there when someone looks again. A device that shows a correct sign at one special instant has a weaker job. This difference makes it possible to prove a constraint on the whole reader, including its internal clock.

## 1. The physical task

Use units $\hbar=1$. Suppose the generator of the source plus the reader is
$$
G_H=H\otimes I+K .
$$
The same fixed $K$ supplies all other dynamics, including coupling to the source. It may act on the entire joint space. Its cost $\kappa$ is half its spectral width. We can subtract a scalar so that $`\|K\|=\kappa`$. We do not require $K$ to commute with the source, or require the pointer to commute with either part. The memory has one fixed test $P$ for reporting plus. Preparation of the reader is the same for all sources and inputs.

Test a two-state subspace in which the desired observable is $X$. This can be the exchange sign on the $01,10$ sector of a pair of qubits. Include among the candidate source dynamics the two choices
$$
H_+=B Z/2,\qquad H_-=-B Z/2,\qquad B>0 .
$$
To calibrate the first reading the reader must give the right answer on both $X$ eigenstates for either drift, with error at most $\epsilon$ at every possible inspection throughout a window of width $W>0$. For an intended first reading at delay $s$ take $Bs$ to be an integer multiple of $\pi$. Both drifts then ask for the same initial sign, up to one known relabelling. This includes reading the launch sign when $s=0$. No restriction is placed on what the reader does between launch and inspection.

**Necessary cost.** For $0<\epsilon<1$,
$$
\boxed{\displaystyle
\kappa\ \ge\ \frac{B}{4\sqrt{\epsilon}}-\frac B2-\frac1W .}
$$
At exactly zero error no finite such device exists. A large number of extra silent states at a fixed energy range cannot evade the bound. If the target is an arbitrary positive first delay, use any allowed $b$ with $bs$ an integer multiple of $\pi$ and replace $B$ by $b$ in this test. A bound obtained with this choice only concerns families including both drifts.

## 2. The conserved quantity that makes the bound work

For one drift let $u,v$ be the Schrödinger trajectories of the two orthogonal inputs with the same prepared reader. Purify its state if necessary. The scalar

```math
h=\mathrm{Re}\,\langle u(t),G_H v(t)\rangle
```

is constant since $G_H$ is fixed and self-adjoint. We use the convention linear in the second argument. Write $k=\kappa+B/2$ and $r=\sqrt\epsilon$. On the inspection window accuracy requires

```math
\|(I-P)u(t)\|\le r,\qquad \|Pv(t)\|\le r.
```

Then $`f(t)=\mathrm{Im}\,\langle u(t),Pv(t)\rangle`$ satisfies $|f(t)|\le r$ and
$$
h+f'(t)=\mathrm{Re}\left(\langle(I-P)u(t),G_Hv(t)\rangle+
\langle G_Hu(t),Pv(t)\rangle\right).
$$
Its right side has absolute value at most $2kr$. Somewhere in the window the absolute slope of $f$ is at most $2r/W$ by the mean value theorem. Consequently $|h|\le 2kr+2r/W$.

Now compare the two drifts at launch. The reader's entire contribution to $h_+-h_-$ cancels, including any coupling already present. The remaining difference is $B$ because $`\langle +_X,Z -_X\rangle=1`$. Thus
$$
B\le4(\kappa+B/2)r+4r/W .
$$
This proves the bound. A fixed two-outcome effect in place of $P$ is also allowed if the two norm bounds hold. They follow for a positive contraction from $P^2\le P$ and the analogous inequality for $I-P$.

## 3. How sharp is this?

For a fixed positive first delay, width, source band and finite interrogation schedule that includes the calibration pair above, [Inside](Inside.md) constructs readers of cost $O(1/\sqrt\epsilon)$, including controls and clock, for all initial states. They permit any finite number of repeat inspections. Together the bounds fix the exponent in the minimum energy range for this task. The constants need not be optimal. The upper bound uses long-range matrix elements on its internal clock. Neither statement imposes a locality constraint or bounds the work required to prepare the device.

One can demand much less. A mechanism that prints a fair coin can match a first sign on a tracial input. It will fail the eigenstate calibration. The bound concerns a reader trusted to carry out the measurement across possible inputs and drifts. It does not apply automatically to any device matching a fixed list of observed frequencies, nor to a device that knows the actual drift and changes its coupling accordingly.

## 4. Formal scope and context

[Record.lean](Record.lean) proves conservation, the slope identity, the endpoint and interior error bounds, the window estimate and the two-drift inequality. The last theorem takes the difference of the launch matrix elements as input. The qubit realization, purification, centering of the spectrum and operational reading of the norm conditions are given on paper. The upper construction is a separate written proof.

Related work includes [Ozawa on measurement limits from conservation laws](https://arxiv.org/abs/quant-ph/0112154), [Miyadera and Imai on distinguishability](https://arxiv.org/abs/quant-ph/0605213) and [Miyadera on measurement duration](https://arxiv.org/abs/1505.03707). This argument uses stable readout over an interval and a common unknown-source interface to constrain an interacting generator. We make no priority claim.
