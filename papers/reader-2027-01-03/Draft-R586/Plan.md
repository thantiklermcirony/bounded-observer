# A complete 43-setting readout through the end of the chain

**Bounded Observer R586 · Exact finite inverse and ideal circuit check**  
[Hidden directions](Hidden.md) · [Plan](plan.json) · [Rational inverse and decoder](plan.py) · [Check](plan.txt) · [Site simulation](sensor.py) · [Replay](sensor.txt) · [Example means](sample.json)

Knowing that the five-mode chain is stationary is much weaker than knowing that it is thermal. There may even be coherence between different occupation lists with the same total energy. Can a single end switch recover all of this? Under the control assumptions of [Hidden](Hidden.md), **yes**. The supplied plan uses 43 real expectations, including exactly four that require a fifth visit. There is no assumption of perfect agreement on the shorter experiments.

## 1. Why the two counts are necessary

Use the five-mode spectrum $\lambda_j=1+2\pi j/5$, $j=0,\ldots,4$ with uniform endpoint weights. Index the occupation basis by five-bit integers, mode zero in the least significant bit. The energy of a bit set $I$ is $|I|+(2\pi/5)\sum_{j\in I}j$. By irrationality of $\pi$, two sets have equal energy if and only if both integer labels agree. Six pairs of basis states are degenerate. There are twenty singleton levels and no larger degeneracies.

A stationary density therefore has 31 free diagonal coordinates and twelve more for the real and imaginary coherences of the six pairs. There is an open neighborhood of the completely mixed state in this 43-dimensional affine space. Fewer than 43 fixed real linear measurements have a kernel meeting this neighborhood. [Hidden](Hidden.md) proves that *all* shorter experiments combined leave a four-dimensional ambiguity even here. At least four additional independent real coordinates must involve a fifth or later visit. These are counts of scalar expectations. They are not counts of specimens or of general multiple-outcome instruments.

## 2. The actual experiment

The [machine-readable list](plan.json) contains six signed phases $(a,b,h)$ in chronological order. Set $z=(a+ib)/h$ and choose the time $0\le t<5$ satisfying $e^{-2\pi i t/5}=z$. The times in ticks are approximately

~~~text
0   0.86010435   1.98791809   2.5   3.01208191   4.13989565
~~~

Define $c=1+4\pi/5$. In the energy-mode basis with the phases of the first site chosen positive, form

$$
 b(t)=5^{-1/2}\sum_{j=0}^4 z^{j-2}c_j,\quad
 X(t)=b(t)+b(t)^\dagger,\quad
 Y(t)=-i(b(t)-b(t)^\dagger),\quad
 Z(t)=I-2b(t)^\dagger b(t).
$$

Here $c_j$ annihilates mode $j$. The common phase has been removed. In the site circuit implement each transverse operation by applying $R_z(ct)$ to the first site, the controlled Pauli, then $R_z(-ct)$ to that site. A $Z$ contact needs no rotation.

A string uses the first six characters as chronological instructions, with I denoting no contact. Prepare an independent sensor in the plus state. Apply the selected Pauli only on the sensor's one arm. Leave the free drift running between contacts. The last letter R means read sensor $X$ and J means read sensor $Y$. This gives the real or imaginary part of $\mathrm{tr}(\rho W)$, respectively, where $W$ is the ordered product with the latest contact on the left. For example ZZXIXZJ skips time 2.5 and reads the imaginary part. Use fresh specimens. Do not measure the individual site answers along the way.

The plan consists of seven two-visit expectations, thirteen with three visits, nineteen with four and four with five. The four longest settings use a different grid from the simple unit-spaced comparison of [Experiment](Experiment.md). The rational phases here make the inversion check exact.

## 3. Certificate of sufficiency

Use the normalized trace $\tau=\mathrm{tr}/32$. Choose 31 nonidentity diagonal Pauli words and, for every degenerate pair $`i<j`$, the matrices $4(E_{ij}+E_{ji})$ and $4i(E_{ij}-E_{ji})$ with $i$ in the prefactor denoting the imaginary unit. These 43 matrices $B_k$ are orthonormal for $\tau$. Write

$$
 \rho=(I+\sum_k x_k B_k)/32,\qquad y=u+Mx .
$$

For each setting take the designated quadrature of $\tau(W)$ for $u$ and of $\tau(W B_k)$ for the corresponding row of $M$. Each transverse factor contributes $1/\sqrt5$ times Gaussian rational entries. There are an even number in every selected word. Thus the resulting real $M$ has rational entries. A numerical selection step was used to find a good list. The rank certificate does not rely on that selection procedure.

[plan.py](plan.py) constructs real and imaginary numerators with Python integers, inverts $M$ with exact fractions and verifies all $43^2=1849$ entries of $M^{-1}M$. The [transcript](plan.txt) gives rank 43. The same calculation bounds the maximum absolute row sum of $(M^{-1})^\mathsf T M^{-1}$ by less than $17.5^2$. The operator norm of the inverse is therefore below 17.5. With $\widehat\rho$ the trace-one linear reconstruction, Cauchy-Schwarz gives

```math
 \frac12\|\widehat\rho-\rho\|_1
 \le\frac12\|\widehat x-x\|_2
 \le 8.75\|\widehat y-y\|_2 .
```

This bound covers simultaneous errors on the **mean signs**, including calibration and any model discrepancy accounted for in those errors. It presumes the target state is stationary for the specified Hamiltonian. A uniform error of $10^{-4}$ gives an upper bound below 0.00574. That example is demanding. With independent ideal sign trials a conservative 95% simultaneous guarantee by Hoeffding and the union bound would use $\lceil2\log(86/0.05)/10^{-8}\rceil$ repetitions per setting. No sample-efficiency claim follows from the minimum setting count.

## 4. Reproduction and a failed check

Run from the extracted directory with assertions enabled.

~~~text
python -B plan.py
python -B plan.py --decode sample.json
python -B sensor.py
~~~

The first two use NumPy. The last uses the separate Qiskit environment described in the [guide](README.md). To decode new data use a file **outside** the sealed directory with the same settings in order, 43 mean signs in the interval from minus one to one, and a simultaneous absolute error radius, scalar or per setting. The decoder prints real and imaginary matrices, their minimum Hermitian eigenvalue and an error bound. The calculation of the bound coefficient is rational, while the decoded entries and norms use floating point. A negative eigenvalue can indicate data error or model mismatch. No projection onto valid states is silently applied. The example file uses simulation means with a numerical allowance, without shot noise.

The [independent implementation](sensor.py) simulates the five physical sites, a purification register and a single pointer with interventions only at site zero. It uses exact site propagators as ideal gates. An initial test incorrectly flattened the purification with the visible register on the slow index. This produced the conjugated input, a fault missed by real state fixtures. The corrected implementation checks the reduced matrix before evolution and keeps the wrong-order calculation as a negative control. The selected complex input was recovered from the 43 local Aer expectations to a trace distance below $10^{-11}$. Twenty further stationary inputs were checked directly. These are synthetic tests and the exact rank statement is specific to the given linear model.

A stationary reconstruction cannot by itself establish stationarity. A fully independent control can measure all $4^5$ unit-spaced words as in [Hidden](Hidden.md) or check additional predictions at held-out settings. A failed prediction is evidence against the combined preparation, dynamics and instrument model.
