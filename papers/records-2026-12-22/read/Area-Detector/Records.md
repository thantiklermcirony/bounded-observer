[All studies](../../ORDER.md) · [Original source](../../collection/Area-Detector/Records.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Two finite receivers, one pulse and the same gravity equations

[Guide](README.md) · [Action and pulse](Room.md) · [Logarithmic geometry](Metric.md) · [Arithmetic and mode sums](../../collection/Area-Detector/records.py) · [Results](../../collection/Area-Detector/records.txt)

**Joint result within the reduction.** Launch a sign by a local momentum displacement. Before the wave can arrive, every field measurement in the receiver region has identical statistics for the two signs. On a later time interval, two disjoint field regions each carry a record. Even with a unit of independent readout variance at each, the probability that either sign is wrong is below $5\cdot10^{-9}$. The spatially averaged change in logarithmic lapse due to the fields has root mean square below 0.00196 on this same preparation in [Metric](Metric.md). Its full distribution is identical for the two signs.

These numbers are model predictions. They refer to the area clock and a detector that extends around both symmetry orbits. The final probes are specified measurement operations. A quantum model of the electronics that assemble their readings is outside this result.

## 1. One quantum evolution

Use precisely the action, glide, sign convention and normalization in [Room](Room.md). Put $W=1+t/6$, $h=W'/W$, $Z=WF$ and $u=t-1$. In the area gauge the time cross term in $(Z_t-hZ)^2/2$ removes the $h^2Z^2/2$ term by one integration by parts since $h'=-h^2$. After the boundary term, the reduced Hamiltonian for both fields is the sum of two massless Neumann Hamiltonians. The stress for the metric still contains $Z_t-hZ$. This is exact on the stated sector, with no prescribed coordinate-time switch. It is a quantization after reduction.

For either field expand in $e_0=1/\sqrt\pi$, $e_n=\sqrt{2/\pi}\cos nx$, $n\ge1$. A mode coordinate evolves as
$$
 q_0(u)=q_0+u p_0,\qquad
 q_n(u)=q_n\cos nu+p_n\sin(nu)/n .
$$
The commutators are $[q_n,p_m]=i\delta_{nm}$ in each sector. Prepare independent centered pure Gaussian modes with symmetrized cross covariance zero, zero-mode variances $1/2$ for both quadratures, and variances $(1/(2n),n/2)$ for positive $n$. The zero mode is a freely spreading packet. This construction uses the full countable Fock space for nonzero modes and two free particles. No spatial frequency cutoff enters the result.

The unitary $\exp(i s A(g))$ uses the launch smearing $g$ of Room with $A=(Y+Z)/\sqrt2$ at $t=1$. It translates each velocity by $s g/\sqrt2$ and leaves all centered covariances intact. It commutes with the initial $B,\Pi_B$ algebra even in the source. The state has finite displacement norm and a finite excess free energy 3072. These statements follow by Parseval since $g\in L^2$. The free energy here is the conserved generator of reduced evolution relative to the reference state. A separate invariant total energy of the expanding spacetime is not assumed.

The time-evolved field displacements are exactly the functions in Room. Microcausality follows from the Neumann propagator by even reflection and the full wave equation. Before the first possible arrival, the Weyl kick commutes with every receiver Weyl operator. This implies equality on the generated local field algebra. Opposite sign states are related by the simultaneous reversal of both fields. The stress and reconstructed logarithmic metric are even operators. Their laws agree, including for joint operations built only from these even observables. A signed linear calibration is necessary.

## 2. An error bound without discarding short wavelengths

Take $w=1/5$ and intervals $I_1=[\pi-w,\pi]$, $I_2=[\pi-1/2,\pi-3/10]$. On each choose the nonnegative unit-integral shape $f_j=(1-\cos(2\pi z/w))/w$ where $z$ is distance from its left edge, zero elsewhere. Thus $\int f_j^2=15/2$. At a common time with $3.95\le u\le4$, use the smeared field
$$
 Q_j=B(f_j)=\big[Y(f_j)-r Z(f_j)\big]/\sqrt2,\qquad r=7/(7+u).
$$
The two observables commute. A receiving region is an interval of field data on a specified slice. Its spatial average needs local readouts and a later comparison. Instantaneous availability at a central point is not assumed.

Add centered Gaussian read noise of variance 1 independent of the fields and take the sign. Equivalently the two effects at one region are $\Phi(\pm Q_j)$ where $\Phi$ is the standard normal distribution function. For $f_{jn}=\int f_j e_n$ the noisy variable has signed mean $sG(1-r)$ and variance
$$
 V_j=1+\frac{1+r^2}{2}
 \left[\frac{1+u^2}{2\pi}+\sum_{n\ge1}\frac{|f_{jn}|^2}{2n}\right].
$$
These are two readings on one quantum preparation. Their field fluctuations can be correlated.

For $n\le5$ use $|f_{jn}|\le\sqrt{2/\pi}$. For all $n\ge6$ bound the sum by $`\|f_j\|^2/12=5/8`$. Then $r^2<0.41$ and
$$
 V_j<1+0.705\left(\frac{17}{2\pi}+\frac{137}{60\pi}+\frac58\right)<3.862 .
$$
The magnitude of the mean exceeds $11.54$. Its ratio to the standard deviation exceeds $5.86$. The one-sided tail is at most $\exp(-5.86^2/2)/(5.86\sqrt{2\pi})$. By the union bound the error anywhere is below $5\cdot10^{-9}$, with no independence assumption on the two field readings. Timing uncertainty within the indicated interval independent of the fields also obeys the bound by conditioning. It does not describe a coherent superposition of read times.

The [script](../../collection/Area-Detector/records.py) checks the inequalities in rationals, evaluates the cosine coefficients and computes actual marginal error estimates for comparison. It shows the rise of the sign through the two sites using the retarded solution. A finite mode sum is used only for the illustrative noise figures. Its missing variance is at most $(15/2)/(2(N+1))$ for a cutoff $N$, before the prefactor. Exact early silence follows from the full equation.

## 3. Cost of the last observation

An ideal sharp sign projector need not leave finite kinetic energy. For the stated effects choose the two operations $k_\pm(Q)=\sqrt{\Phi(\pm Q)}$. The sum of the squares is one. For a real scalar argument $z$,
$$
 \sum_\pm |k_\pm'(z)|^2
 =\frac{\varphi(z)^2}{4\Phi(z)\Phi(-z)}\le\frac14,
$$
where $\varphi$ is the normal density. Indeed the covariance of a standard normal variable with its indicator above $-z$ equals $\varphi(z)$. Apply Cauchy–Schwarz to the centered variables.

For the nonselective measurement the averaged momentum is unchanged. In the square of a momentum with $[Q,p]=i d$, the added term is $d^2\sum |k_\pm'(Q)|^2$ by the product rule and $\sum k_\pm k_\pm'=0$. The commutator coefficients are $f/\sqrt2$ and $-r f/\sqrt2$ for the two momentum densities. The coordinate and gradient terms commute with $Q$, as does the $hZ$ correction in the physical momentum. Thus the field energy increase per reading is nonnegative and at most
$$
 \frac{1+r^2}{16}\int f^2<0.661 .
$$
The calculation holds by finite mode projection and passage to the energy form since the gradients of the operations in mode coordinates have uniformly summable squares. The local mean flux is unchanged. The two operations commute and their supports are disjoint, so the costs add. The bound concerns the change in field energy with reference subtraction held fixed. It excludes manufacturing a readout apparatus.

The record already resides in the two regions before either operation. The measurement model is a terminal instrument. A physical implementation must supply its energy, propagate comparisons and include its own stress if subsequent geometry is to be predicted. We do not continue the gravity solution through an unmodelled apparatus or treat the regional operation as an instantaneous interaction among points. These sign records are recoveries of a classical message. They imply no cloning of unknown quantum states.
