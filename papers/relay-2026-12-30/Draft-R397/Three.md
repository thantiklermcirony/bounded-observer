# The smallest perfect pointer in the averaged model

**Daniel John Murray · R397 · Endpoint discrimination**

[General theorem](Meter.md) · [Generator classification](Classes.md) · [Calculation](three.py) · [Output](three.txt) · [Internal clock](Clock.md)

Take the two endpoint alternatives $p=0,1$ in the exact two-question model. A three-state register, called a qutrit, is sufficient for a perfect decision in the averaged interaction. Two states cannot do that exactly in this class of meters. With finite coupling the same three-state device gives an explicit, uniform error bound. The register is read once and no external change of the controls occurs between launch and readout.

## 1. Construction

Write $V=Q_1+Q_2$, $b=\pi\sqrt2$, $a=-\cos b/(1-\cos b)$, and set
$$
 D=\mathrm{diag}(-b,0,b),\quad
 |\psi\rangle=(\sqrt{(1-a)/2},\sqrt a,\sqrt{(1-a)/2})^{\mathsf T}.
$$
Here $a\simeq0.21027$. Prepare this state on the meter and install the single Hamiltonian
$$
 \mathcal H=H\otimes I+V\otimes D/T.
$$
At the nominal time $T$ ask only whether the meter remains in its initial state. Agreement indicates $p=0$.

In the averaged model $e^{-i\bar V\otimes D}$ the meter at eigenvalue $x$ of $\bar V$ has overlap
$$
 \phi(x)=\langle\psi|e^{-ixD}|\psi\rangle=a+(1-a)\cos(bx)
$$
with its starting vector. By [the averaging identity](Meter.md), $p=0$ allows $x=0,\pm\sqrt2$, and $p=1$ allows $x=\pm1$. The first group gives $\phi=1$ and the second $\phi=0$. Linear extension gives a perfect decision for every input, including mixtures and correlations with a spectator, within the promised endpoint.

## 2. Why two states do not suffice in that model

Allow arbitrary Hermitian $D$, pure initial meter vector and arbitrary meter-only readout in the averaged interaction. Perfect discrimination requires the two spans of possible output vectors for the two alternatives to be orthogonal. All the listed frequencies actually occur in the endpoint models. A mixed initial register cannot improve a perfect test because every pure state in a convex decomposition must then pass the same test.

In two dimensions each output group would span a line. At least two distinct eigenvalues of $D$ must be occupied to obtain any information. For any two occupied eigenvalues with difference $h$, collinearity of the outputs at $x=0,\sqrt2$ gives $\sqrt2 h\in2\pi\mathbb Z$. Collinearity at $x=-1,1$ gives $2h\in2\pi\mathbb Z$. These conditions imply $h=0$, a contradiction.

Even the integrated strength of the three-state construction is minimal among perfect three-state meters of this form. Every such meter must occupy three distinct eigenvalues. If the $p=1$ outputs spanned a line, the differences of the eigenvalues would be integer multiples of $\pi$. Their three phases at $x=\sqrt2$ would then be distinct, so the three vectors at $0,\pm\sqrt2$ would be independent by the Vandermonde determinant. No orthogonal space for $p=1$ would remain. Thus the $p=0$ outputs span a line. All three eigenvalues lie in a translate of $\sqrt2\pi\mathbb Z$. Their spectral half-width is at least $b$, attained above.

This minimum is for the ideal averaged interaction with no additional reference storage. It says nothing against a two-level device with a small nonzero error, a different interaction, a separate clock or more than one contact.

## 3. Retaining a real answer at finite coupling

Take $T=k\pi/\sqrt2$ for a positive integer $k$. This removes the primitive endpoint in [the error bound](Meter.md). At time $T+\Delta$, a wrong decision lies in a sector with zero amplitude in the ideal output. Projecting the vector error and squaring therefore yields
$$
 \Pr(\mathrm{wrong})\ \le\
 \left[\frac{(2+\sqrt2)b^2}{T}+\frac{2b|\Delta|}{T}\right]^2 .
$$
For $k=1000$ the coupling has norm 0.004. A relative inspection error of at most 0.001 gives a uniform probability bound below 0.00154. Direct calculation of the five endpoint matrices gives a much smaller numerical bound, below 0.000035 on the same window. The latter uses the largest eigenvalue of the wrong-result effect, 51 times and a bound on the rate of change of the interaction-picture vector between times. It is subject to rounding. At the centre the computed worst error is about 0.00000164. Reading 25 percent late raises the computed error for some input to about 0.956. The [log](three.txt) includes failures with short waits and the comparison against direct evolution of the whole twelve-dimensional system.

**A much wider inspection window.** The initial timing of this meter can itself be controlled by [a spin clock](Clock.md). It is sufficient to shut off the weak interaction once. Use the spin clock with $L=2T$ and the jump at $T$. Install the constant matrix
$$
 H_C\otimes I+I\otimes H\otimes I+
 (I-\Pi_T)\otimes V\otimes D/T.
$$
The ideal comparison trajectory still evolves under $H$ after $T$ and the off switch does not alter its recorded answer. The integrated step error in Clock (2), with jump norm at most $2b/T$, is at most $4b\sqrt{8/\pi}/\sqrt N$. The bound at **any first inspection in $[T,2T]$** becomes
$$
 \Pr(\mathrm{wrong})\le
 \left[\frac{(2+\sqrt2)b^2}{T}
       +\frac{4b\sqrt{8/\pi}}{\sqrt N}\right]^2 .
$$
For $k=1000$, $N=10^6$ this is below 0.0035. The million-step scale is an analytic sufficient cost, not the size of a simulated apparatus. The timing requirement has become looser by paying for a prepared clock and an occupation-dependent coupling. The proof makes no claim of a permanent classical record or an indefinitely reusable clock.

The fixed source, linear sign coupling, calibrated time units, starting state of the observer and ability to inspect a memory remain physical assumptions. The endpoint promise is essential. An intermediate parameter can give either answer in this binary test. See [the general meter](Meter.md) for a continuous estimate.
