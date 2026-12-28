# A finite readout of the static discrepancy

**Daniel John Murray · The Bounded Observer · R320 · Wave calculation for review**

[Guide](README.md) · [Clock pattern](Pattern.md) · [Alternative short pulse](Signal.md) · [Calculation](timed.py) · [Output](timed.txt)

We can measure the quantity in [the two-rate test](Pattern.md) using the field's own time evolution, up to a certified error. No mode selection or knowledge of the mixing matrices is needed to design the timing. This is a finite-time protocol for an externally controlled linear array. Building its controls and reference clocks from the underlying theory is still open.

## 1. Two accessible drives

Use the identical free Maxwell fields with canonical electric momenta and magnetic curls on the periodic cubic array. Clock rates vary only along axis 1. There is an even number of cells in direction 2. Keep the alternating sign along axis 2 and the constant profile along axis 3 throughout both experiments. This is a deliberate laboratory-scale choice in the model. The transverse wave number is $\pi$ in lattice units.

Put $z=(p,b_{\rm mag})$ in the physical electric row space and magnetic range of the forward curl $C$. Let

```math
 J=\begin{pmatrix}0&-C^\top\\ C&0\end{pmatrix},\qquad
 \dot z=J(Wz-g(t)j).
```

Here $W$ is the positive block diagonal field multiplier compressed to the physical subspace, $j$ is a unit drive vector, and $g$ is a scalar ramp. This is the original linear Hamiltonian with an imposed term $-g(t)\langle j,z\rangle$. The control over electric momentum and magnetic flux is an assumption. Use separate trials with the same detector $u$.

* Put $j$ along component $p_3$ for the integer-offset response.
* Put $j$ along component $b_3$ for the half-integer response.

In both cases the layer envelope of the drive is constant with amplitude $u/\sqrt L$ in the normalized transverse mode. Every profile along axis 1 supported on that third component is physical. In Fourier space the axis 3 difference vanishes while that of axis 2 is $-2$. Thus neither the applied vector nor its layer-by-layer inverse-weighted value needs a harmonic zero mode. There is no mixing between different spatial components in the energy. At full drive $`z_*=W^{-1}j`$ has reading $`\langle j,z_*\rangle=u^\top\overline{A^{-1}}u`$ exactly. The target is therefore the sum of two deficits, each equal to one minus a reading. The amplitude may be multiplied by a common nonzero number and the readings scaled back by linearity.

## 2. A finite averaging window

Write $a=1/(1+b)$ for the lower multiplier bound at clock contrast $b$. The nonzero singular values of a Fourier curl at these transverse labels are $\sqrt{4+4\sin^2(p_1/2)}$, twice each per field. Hence $J$ restricted to the physical space is invertible, with least singular value at least 2. The skew matrix
$$
 K=W^{1/2}J W^{1/2}
$$
has all its frequencies at least $2a$ since $W\succeq a I$. At full drive and zero initial field the solution to a sudden step in energy coordinates is $(I-e^{tK})W^{-1/2}j$.

Choose $\tau=2/a$ and an integer $n\ge2$. Increase $g$ linearly from zero to one on $[0,\tau]$ and hold it constant. This ramp is the average of unit steps at start times uniform on $[0,\tau]$. Read the signal with time weight given by $\tau$ plus a sum of $n-1$ independent uniforms on $[0,\tau]$. Equivalently use $n-1$ consecutive convolutions of the box density as a single normalized measurement weight. These are averages, so no random change to the model is needed. Every read is after the ramp, with the last at $n\tau$.

For an individual step the elapsed time in this average is distributed as a sum of $n$ uniforms, since subtracting a uniform start time from $\tau$ yields another uniform. The deviation in energy coordinates is thus controlled by the $`n`$th power of the average of $e^{tK}$ over one box. On each frequency $\omega$ the magnitude of its multiplier is
$$
 \left|\frac{\sin(\omega\tau/2)}{\omega\tau/2}\right|
 \le\frac1{a\tau}=\frac12.
$$
Moving back to the scalar output costs $`\|W^{-1/2}j\|^2\le 1/a`$. The two readings together satisfy
$$
 \boxed{|\widehat{\mathcal E}-\mathcal E|\le 2^{1-n}/a.}
$$

There is also a finite energy bound. At any time the field in energy coordinates has norm at most $2/\sqrt a$ by the step solution and convex averaging, so the undriven field energy is at most $2/a$ for a unit drive. A ramp costs work of magnitude at most $2/a$ up to full drive, by integrating $|g'(t)\langle j,z\rangle|$. These bounds omit the cost of preparing the clock array, building the source, maintaining its phase and resetting the apparatus. They bound a normalized distributed mode. They do not assert that a local observer can coordinate arbitrarily distant parts or collect their readings in bounded time.

## 3. A decision with stated tolerances

Fix $b=1/2$, $R=2$, $n=12$. Then $a=2/3$, $\tau=3$, the last read in each trial is at 36 and the total deterministic error bound is $3/4096$. Two sequential trials need 72 units of field evolution plus preparation and reset. The bound $B=1/(16\pi^2)$ from [the spatial test](Pattern.md) applies when the two first moments agree. Compare a zero-deficit prediction with the class $\mathcal E\ge B$ using the midpoint $B/2$. The rule separates them if the additional absolute error in the summed reading is below
$$
 B/2-3/4096\simeq0.002434 .
$$
This statement requires the reference to have the same readout error guarantee or an independently certified static value. The precision needed for laboratory implementation is unknown. With first-moment uncertainty use the reduced floor in the spatial test.

In the specified four-field example at the second detector the [direct evolution](timed.txt) gives the following.

| Layer ordering | Equilibrium deficit | Finite-window deficit |
| --- | ---: | ---: |
| Alternating | 0 exactly | 0.0000000045 |
| Balanced pattern | 0.0452522283 | 0.0452609401 |

The equilibrium number is independently checked by [rational elimination](exact.txt). The bounds are worst-case guarantees. The actual discrepancy of this detector is larger than the floor over the model class. The result tests the **absolute response** against a calibrated target. A different model can fail the alternating test too, so a universal lower bound on the difference between the two orderings is not asserted.

The [code](timed.py) compares a symmetric second-order mode calculation with a direct six-component curl evolution using small integrated Taylor steps. In one transverse sector the two stiffness operators are $4V+D_1^\top H D_1$ and $4H+D_1 V D_1^\top$, where $V,H$ are the integer and half-grid weights of the parity example and $D_1$ is the forward difference. The direct calculation applies the six first-order equations to all channel inputs, integrating powers of the box average without using eigenvectors. The eight comparisons use two and four copies, both ports and both orderings. Nothing here establishes a physical cutoff, an extra photon or a violation of continuum general relativity.
