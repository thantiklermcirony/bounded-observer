# Can the finite controller pay for the three-setting test?

**Daniel John Murray · Bounded Observer · R178 · Finite resource bound**

[Guide](README.md) · [Three settings](Short.md) · [Transport estimates](Drive.md) · [Bound checks](meter.py) · [Output](meter.txt)

A small state error can preserve interference while hiding a tiny transfer of kinetic energy. Multiplying state error by the track's energy ceiling gives a useless estimate. Energy conservation lets us use the much smaller internal energy scale instead. This gives an existence result in a spatially programmed model at extraordinary resource cost.

## 1. The apparatus

Use the settings in [Short §3](Short.md). Take $\hbar=1$, initial squared rate $s=1$, duration $0.1$ and $`q\in\{1/32,257/64,8\}`$. Allow at most ten independent real modes with $`0<k_i\le2`$ and arbitrary finite $b_i\ge0$, fixed across all three settings. This implementation adds a count limit to the hypotheses. No common wavelength list is required.

Use the time-independent track Hamiltonian (1) in [Drive](Drive.md) with one block per chosen setting, selected before launch. The track from $-2$ through $13$ has spacing $a=10^{-45}$, and the packet there has $\sigma=10^{-15}$. Sites in $[1,1.1]$ take the value $q$, all others take value 1. Keep the same 16-state clock and kinetic operator $K$. Compress each oscillator to endpoint levels $0,\ldots,2048$ after forming the quadratic operators. Reset with the normalized visible packet, clock superposition and appropriate product vacuum on each trial.

Write $\omega=k/\sqrt{1+b}$ and $d=(1+b)/(1+bq)$. In endpoint coordinates the oscillator Hamiltonians are $\omega(Q^2+P^2)/2$ and $\omega(Q^2+dP^2)/2$. We have $1/8\le d\le32$, $\omega\le2$ and $`\sqrt d\,\omega\le2`$. Thus the largest plateau angle is at most $0.2$. Read the **loss of mean track kinetic energy** at an elapsed time in $[1.5,2.5]$ after the packet has passed both edges. The launch mean is $1/a$.

## 2. Uniform approximation

Use the comparison and estimates (2)–(4) in Drive for times through 3. The ideal oscillator evolution consists of rotations and a single partial or complete plateau. The symplectic norm is at most $\max(\sqrt d,1/\sqrt d)\le\sqrt{32}$. Consequently the ideal Gaussian satisfies $\langle P^2\rangle\le16$ and $`\|P^2\psi\|\le16\sqrt3`$. The summed switch operator on the ideal state, including the change of clock term, has norm below $10\cdot31\cdot16\sqrt3+12<9000$.

The squeezed-state tail obeys $`\nu/(1+\nu)\le((d-1)/(d+1))^2\le(31/33)^2<r=89/100`$. Only level 2050 can cross into a retained even factor in one quadratic step. Its matrix element is at most $2\cdot31\cdot2050/4$. With $n=1025$, the two packet normalizations, translation, switching, leakage and final tail give a uniform joint state norm error

```math
 \epsilon \le 2a\|f'\|+\tfrac{3a}{2}\|f''\|+4(\sigma+a)9000
 +3\cdot10\,\frac{2\cdot31\cdot2050}{4}\,r^{n/2}
 +\sqrt{\frac{10r^n}{1-r}}
 <4\cdot10^{-11}.
```

## 3. Bounding the energy error

Write $P_q$ for projection onto the programmed sites. The ideal packet misses them throughout the read window, so $\langle P_q\rangle\le\epsilon^2$ on the exact state. The clock generator $Z$ commutes with the total Hamiltonian. By conservation, mean track debit equals the change of the mean endpoint oscillator energy plus the final expectation of

$$
 P_q\left[H_q^{(L)}-H_s^{(L)}+(\sqrt q-1)Z\right].
$$

Here $L=2048$ and the superscript denotes compression. Since $H_q^{(L)}\le32H_s^{(L)}$ and $`\|H_s^{(L)}\|\le40970`$, the absolute correction is below $1.4\cdot10^6\epsilon^2$.

Extend the endpoint energy operator by zero outside the retained space. Its expectation changes by at most $2\cdot40970\epsilon$ between exact and ideal states. For the ideal state the endpoint Hamiltonian is diagonal. The lost expectation from levels exceeding the cutoff is bounded by

$$
 B=10\sum_{j=n}^\infty(4j+1)r^j
       +40970\frac{10 r^n}{1-r}.
$$

The first term counts every omitted mode's own energy, the second covers the remaining retained factors on the event of any omission. Initial energies agree exactly. Hence the absolute difference from the ideal $E_t(q)$ of Short is below $2\cdot40970\epsilon +1.4\cdot10^6\epsilon^2+B<4\cdot10^{-6}$. The track supplies this work without a prescribed time-dependent oscillator drive. Its spatial control law remains an explicit input.

## 4. One finite statistical budget

Assume ideal access to a projective measurement of $K$. Although its ceiling is $2/a$, its variance is considerably smaller in the prepared state. Write $\mathcal H$ for the full time-independent Hamiltonian. The norm $`\|(\mathcal H-1/a)\Psi\|`$ is conserved, and the initial value is at most $`\|f'\|/(1-a\|f'\|)+1.4\cdot10^6`$ by the derivative bound in Drive. The uniform operator bound $`\|\mathcal H-K\|<1.4\cdot10^6`$ then gives

```math
 \|(K-1/a)\Psi\|<2\cdot10^{15}.
```

For $10^{43}$ fresh independent trials per setting, Chebyshev's inequality and a union bound give probability at most $0.012$ of any sample mean differing from its expectation by more than $10^{-5}$. The read time may be fixed or sampled independently inside the window. Combining the errors gives an absolute tolerance of $1.4\cdot10^{-5}$ for each inferred energy. If every measured debit exceeds $0.0005$, this implies less than 3% error relative to the ideal energies on the good event. Otherwise abstain. This is an unconditional bound on the probability of making a wrong declaration under the stated assumptions, with no claim about a conditional error rate among rare accepted runs.

In the two-speed example, even the smallest ideal debit exceeds $0.001$ by the rational lower bound on the zero-duration coefficient and the sinc bound. On the good event the test clears the floor and crosses the threshold 1.15. A one-speed model within the resource assumptions cannot do both on that event. No direct measurement of the hidden modes occurs.

The budget gives a finite upper bound, with no optimality claim. It uses over $10^{46}$ sites, mean launch energy $10^{45}$ in model units, ideal preparation, timing, readout and resets. It excludes fabrication, readout cost, gravitational effects and any other unmodelled channels. It supplies no practical laboratory sensitivity or derivation of a clock from the underlying matter theory. Finding a physically grounded implementation remains open.
