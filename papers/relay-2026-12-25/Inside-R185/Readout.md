# Who prepares the alternatives and reads the signs?

**Daniel John Murray · Bounded Observer · R185 · Explicit finite control model**

[Guide](README.md) · [Free evolution](Return.md) · [Test program](readout.py) · [Transcript](readout.txt)

A degeneracy at one exact volume permits a change of basis at that instant. It does not provide a finite interval in which to carry out a physical measurement. Here is one explicit completion at the level of the homogeneous Hamiltonian. It has a price. The apparatus needs deliberately chosen interactions that depend on the volume. The free kinetic terms of Return do not supply these interactions by themselves.

## 1. Keep the bare degeneracy open

Use the same two logical registers and notation as [Return](Return.md). Include two blank local pointers and a setting register, all degenerate. Write $n_i=|1\rangle_i\langle1|$. On the free interval $1\le a\le2$, use precisely the Hamiltonian of Return. On the two control intervals $3/4\le a\le1$ and $2\le a\le9/4$, include the counterterm

```math
 -\frac ga\,d(a)(n_A+n_B).
```

This cancels the local detunings separately. The coefficient vanishes at the two joins. The full energy on the code during either interval, before gate terms, is now $(g/a)q_0(a)I$. The energy stays strictly positive, with $q_0(a)>16$ throughout. The controls are defined on the logical sector. They can act trivially on unused states by projecting each local term onto its local code. In these intervals $d(a)\ge0$, and cancellation leaves every participating local energy positive.

The counterterm is a physical change of the apparatus. It is continuous at the joins, with a possible jump of the scale derivative there. The energy and pressure of a specified additional matter term must be included in the constraint and scale equation. These controls have only been specified in the homogeneous reduction. No locally covariant field mechanism for sensing the total volume is asserted.

## 2. A finite pulse in the constraint

A Hermitian unitary gate $U$ is $I-2P$ for a projection $P$. Choose a scale interval $[b,b+w]$ of width $w=1/10$ in a control region, put
$$
 r(a)=\frac{\pi}{\lambda w}\left(1-\cos\frac{2\pi(a-b)}w\right)
$$
on that interval and zero elsewhere. Add the **matter** term

```math
 \frac ga [2\sqrt{q_0(a)}\,r(a)+r(a)^2]P
```

to the constraint. Use only one pulse at a time. In the reduced equation the dimensionless scale generator on that interval becomes
$$
 \lambda\sqrt{q_0(a)}I+\lambda r(a)P .
$$
Since $`\lambda\int r\,da=\pi`$, the gate is exactly $I-2P$ up to a common phase. The extra energy is nonnegative and is accounted for by the same square root as every other term. Scheduling is encoded in scale-dependent coefficients of the constraint. It requires a monotone expanding branch and no external time switch during the run.

Use these four disjoint intervals, with both registers initially zero.

| Start $b$ | Local operation |
|---|---|
| 0.75 | Hadamard on A |
| 0.875 | Hadamard on B |
| 2.00 | Copy the chosen sign of A into its pointer |
| 2.125 | Copy the chosen sign of B into its pointer |

For an observable $O=X$ or $Z$, copying a sign uses the gate
$$
 U_O=\frac{I+O}2\otimes I+\frac{I-O}2\otimes X_{\rm pointer}.
$$
It is a Hermitian unitary and implements a projective read of $O$ with an initially blank pointer. No pointer is consulted by the other side. Two private, correlated setting bits may be supplied from the beginning if independent of all other preparations and wholly inert until readout. They choose $XZ$ or $ZX$ as in Return. They do not encode either answer. A later joint reading at any $a\ge2.225$ in the specified interval gives the same signs. When subsequent terms ignore the pointers the recorded probabilities stay fixed. The cost of their initial purity and reset has not been derived.

The four gates preserve each pair's total shift charge and act only within one code and its local pointer or setting. There is no shared readout interaction in this design. Applying the two read gates simultaneously inside the same square root could itself entangle them. Sequential operation on exactly degenerate plateaus prevents that loophole.

## 3. How fair is the comparison?

Use the **identical matter Hamiltonian** in the mean-source prescription of [Main](Main.md). In a pulse with projection weight $0\le z\le1$, the rate for the relative phase divided by the reduced rate is

```math
 \frac{2\sqrt{q_0}+r}{2\sqrt{q_0+z(2\sqrt{q_0}\,r+r^2)}} .
```

This follows by taking the tangent of the square root at the instantaneous mean. Its deviation from one is bounded by $r/(2\sqrt{q_0})$. Since $\lambda=165325$ and $w=1/10$, $r<1/2500$, so the phase error per pulse is less than $\pi/20000$. The bound also holds if the mean is formed over a mixture of inputs. Each actual pulse acts locally along the given solution.

Any state prepared by such local pulses followed by common-rate free evolution is separable before readout, starting from the stated product or any classical mixture without side information about the future setting. Preparation errors can change the trajectory but cannot evade the separable bound. For the two read pulses, the norm distance to the ideal gate product, up to phase on a given run, is at most $2\pi/20000<0.000315$. The probability of a specified event changes by at most this, by the pure-state trace distance bound and purification. It fits inside, and consumes part of, the 0.01 systematic allowance in Return.

This is a calculation with explicit controls, not an experimental calibration. State-dependent histories of the classical scale, leakage beyond the chosen code, phase noise and unknown gate terms require separate treatment in an implementation. The quadratic-constraint comparison in [Order](Order.md) concerns the free interval. [Ports](Ports.md) extends the estimates to include these four noncommuting pulses and both pointer reads.

## 4. Sensitivity to changes of the model

For two Hermitian dimensionless scale generators $H,\widetilde H$, integrating the derivative of the relative propagator gives

```math
 \|\widetilde U-U\|\le\int \|\widetilde H-H\|\,da.
```

Subtract any common scalar offset before applying the bound. This gives a direct sufficient tolerance on integrated generator errors, including smoothing a join. It can be stringent because $\lambda$ is large. Keeping the phase model fixed and varying only $\lambda$ by $\pm 10$ changes $L$ by less than $0.086$ and $\Delta$ by less than $0.0002$ in the free test. The two-setting win rate stays above 0.96 there using the bounds in Return. A calibration error in the controls has to be added separately.

Ordinary time evolution with a separately engineered diagonal two-body phase can reproduce the same measured records without the postulated geometry. Such an interaction violates the additive matter hypothesis. The experiment distinguishes two specified dynamical rules conditional on controls and the absence of unmodelled interactions. It cannot establish that the gravitational field is quantum by itself.
