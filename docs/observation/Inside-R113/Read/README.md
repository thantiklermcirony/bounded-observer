[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R113/Read/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Two finite clocks retain two duration labels

[R113](../README.md) · [Material and load](../Material/README.md) · [Earlier receiver](../../Inside-R112/Receiver/README.md) · [Exact checks](../../../../papers/observation-2026-12-24/Inside-R113/Read/check.py) · [Transcript](../../../../papers/observation-2026-12-24/Inside-R113/Read/results.txt)

**One simultaneous read of two 36-qubit registers suffices in this model.** Both duration errors are at most $10^{-10}$ except with probability below $1.5\cdot10^{-11}$. This includes a phase displacement allowance of $2.5\cdot10^{-11}$ per register and uses a shaped initial amplitude. A uniform initial amplitude also meets the requested joint failure target of $10^{-8}$ with 60 qubits per register. These costs refer to the two clock states. They exclude preparation, measurement equipment and the physical cost of large energy gaps.

## 1. From local expansion to a stored label

Take $\hbar=1$, calibrated period one, $s=\log(V/6)$, $w_1=1/20$, $w_2=23/200$ and $f_j(s)=\max(1-s/w_j,0)^2$. On two local $D$-level registers with number operators $N_j$ of spectrum $0,\ldots,D-1$ use

```math
H=m_0 I+2\pi(N_1 f_1+N_2 f_2),\qquad J_j=\int_0^\tau f_j(s(t))\,dt .
```

Time is proper time along the material. Prepare a product with the same known real amplitudes $`a_n/\|a\|_2`$ in each register. The generators commute. The final amplitudes in register $j$ acquire exactly $e^{-2\pi i nJ_j}$ up to a common phase.

All packets below obey $a_n=a_{D-1-n}$. Each mean level is exactly $(D-1)/2$ at all times. The expectation is $m_0+\pi(D-1)(f_1+f_2)$. With $\beta=1/4096$, $m_0=\pi(D-1)(1-2\beta)/\beta$ and coordinate number density $\mu\beta/[\pi(D-1)]$, the coordinate energy density is precisely $\mu[1+\beta(f_1+f_2-2)]$. Here $\beta$ is the load coefficient called $\epsilon$ in Material and $J_j$ is its integrated clock rate $I_j$. This includes the clock energies directly. It requires expectation-valued stress. No conjugate partner is used.

When the material reaches $s\ge w_2$ and stays there, the Hamiltonian is $m_0I$ and both response derivatives are zero. No later time standard is needed. A read may occur at any such stage. Recompression across a threshold would restart evolution. Protection against external perturbations is a separate assumption.

Use the orthonormal projectors onto
$$
|k_F\rangle=D^{-1/2}\sum_{n=0}^{D-1}e^{-2\pi i nk/D}|n\rangle .
$$
Decode $k/D$ on the signed interval $[-1/2,1/2)$ and optionally clip to $[0,0.31]$. Given $0\le J_j\le0.31$, an accurate circular estimate unwraps correctly, including near zero. With $A(z)=\sum_n a_n z^n$ the exact probability of label $k$ at phase $J$ is
$$
p_k=\frac{|A(e^{2\pi i(k/D-J)})|^2}{D\sum_n a_n^2}.
$$
This is a fixed measurement with finitely many labels. Its basis and decoding require no input of the unknown phase.

## 2. Uniform amplitudes

For $a_n=1$ and positive circular error $r$, the geometric sum gives
$$
p_k=\frac{\sin^2(\pi D r)}{D^2\sin^2(\pi r)}\le\frac1{4D^2r^2}.
$$
On each side the failing labels start beyond $\delta$ and are spaced $1/D$. Bounding the sum by the first envelope value and the remaining integral, then summing two sides and two registers, gives
$$
P_{\rm fail}\le(D\delta)^{-2}+(D\delta)^{-1}.
$$
For $D=2^{60}$ and $\delta=10^{-10}$ this is below $8.674\cdot10^{-9}$.

There is a genuine uniform-packet obstruction at $D=2^{36}$ if arbitrary phases in the interval have to be handled. Hold one register fixed and separate two possibilities for the other by $14.5/D>2\delta$. The overlap magnitude is at least $1/(14.5\pi)$. If both errors were at most $p$, split the inner product using the positive measurement effect for the first acceptance region and its complement. Cauchy–Schwarz gives at most $2\sqrt p$, since the two regions are disjoint. Thus some error exceeds $0.00012$ even with a different measurement. This lower bound concerns arbitrary inputs and need not apply to a restricted set of physical trajectories.

**A resource floor even with a different packet.** Let the target error be $\delta=10^{-10}$ and failure $p\le10^{-8}$ throughout the stated input interval. For one register with the second phase fixed, take $`M=1\,550\,000\,000`$ equally spaced inputs including both endpoints. They are separated by more than $2\delta$. The acceptance effects $E_i$ are disjoint outcomes of one measurement. Thus $M(1-p)\le\sum_i\mathrm{tr}(\rho_i E_i)\le\sum_i\mathrm{tr}(E_i)\le D$ for a $D$-dimensional encoding. At least 31 binary degrees of freedom are needed.

There is also a lower bound independent of Hilbert-space dimension. For a nonnegative phase generator $G=2\pi N_j$ and a pure initial state, two phases separated by $h>2\delta$ have overlap at most $2\sqrt p$ by the same acceptance argument. But $|1-e^{-ix}|\le |x|$ gives $|1-\langle e^{-ihG}\rangle|\le h\langle G\rangle$. Letting $h$ decrease to $2\delta$ gives
$$
\langle G\rangle\ge\frac{1-2\sqrt p}{2\delta}\ge4.999\cdot10^9 .
$$
At fixed load $\mu\beta$ per clock, $\mu=10^{-3}$, this caps coordinate pair density at $4.89\cdot10^{-17}$. Even with a redesigned packet the local count bound in [Material](../Material/README.md) would then be below $7.4\cdot10^{-18}\chi$. This conclusion requires the ability to resolve a continuum of inputs. Discriminating two preselected histories can cost much less.

## 3. A symmetric packet with a certified tail

Take integers $D=N+m$ and $b>1$. Define
$$
P_0=1,\quad P_1=b(1+z)/2,\quad
P_{n+1}=b(1+z)P_n-zP_{n-1},\qquad
A(z)=P_N(z)\sum_{j=0}^{m-1}z^j .
$$
The coefficients are symmetric. At $z=e^{2\pi i r}$ the recurrence gives $P_N(z)=e^{\pi i N r}T_N(b\cos\pi r)$, with $T_N$ the Chebyshev polynomial. If $b\cos(\pi\delta)\le1$, then for $\delta\le |r|\le1/2$ the factor $|P_N|$ is at most one.

For any shift of the $D$ Fourier sample points, the squared moduli of the remaining geometric sum add up to $Dm$ by orthogonality. Also $D\sum a_n^2\ge A(1)^2=m^2T_N(b)^2$. Thus for any $a>0$ with $\cosh a\le b$ the joint failure obeys
$$
\boxed{P_{\rm fail}\le\frac{2D}{m T_N(b)^2}\le\frac{2D}{m\cosh^2(Na)}}.
$$
The factor two is a union bound. Independence of read errors is unnecessary.

| $D$ | $m$ | $b-1$ | $a$ | statistical radius $\delta$ | joint failure including truncation below |
|---:|---:|---:|---:|---:|---:|
| $2^{36}$ | $2^{31}$ | $2^{-65}$ | $2.30\cdot10^{-10}$ | $7.5\cdot10^{-11}$ | $<1.5\cdot10^{-11}$ |
| $`40\,000\,000\,000`$ | $`1\,600\,000\,000`$ | $4.9\cdot10^{-20}$ | $3.13\cdot10^{-10}$ | $10^{-10}$ | $<7.3\cdot10^{-9}$ |

The first row leaves $2.5\cdot10^{-11}$ for systematic displacement of each encoded phase. The second uses fewer active levels with essentially the entire accuracy budget assigned to statistical error. Evaluate $b$ as a rational. Ordinary double precision would round it to one.

## 4. A finite preparation recipe at the stated dimensions

The polynomial need never be expanded by billions of recurrence steps. Put $\rho=1-b^{-2}$. The coefficients $p_j$ of $2P_N/b^N$ are $p_0=p_N=1$ and
$$
p_j=N\sum_{k=1}^{\min(j,N-j)}
\frac{\rho^k}{k}\binom{j-1}{k-1}\binom{N-j-1}{k-1}.
$$
For a derivation take the trace of the $`N`$th power of the matrix with rows $(z,z\sqrt\rho)$ and $(\sqrt\rho,1)$. Its trace and determinant give exactly the scaled recurrence. A closed binary walk with $j$ ones and $2k$ transitions has $k$ positive runs of each symbol. Marking one start of a ones run gives $N$ possible locations and the two composition counts, with $k$ markings per walk.

Keep only $k\le32$ and convolve with the length-$`m`$ vector of ones. This defines the proposed packet using **positive rational terms**. The omitted coefficient sum before convolution is twice
$$
T=\sum_{k>32}\binom N{2k}\rho^k
\le\frac{16^{66}}{66!}\frac{1}{1-256/(67\cdot68)}
$$
because $N\sqrt\rho<16$. There are two starting symbols for each even set of transitions. The discarded vector norm after convolution is at most $`2\sqrt m\,T`$, whereas the full norm is at least $2m/\sqrt D$ from its two constant walks. Normalization costs at most twice the ratio. The two-register norm change is therefore at most $`4\sqrt{D/m}\,T\le24T<1.4\cdot10^{-12}`$. This also bounds the increase in any event probability by the pure-state trace distance inequality.

For exact sampling weights the truncated interior $p_j$ is polynomial in $j$ of degree at most 62. Convolution is a difference of prefix sums with endpoint corrections. On $[0,m-1]$, $[m,N-1]$ and the reflected last piece, the amplitude has degree at most 63. The sum of its squares to any index can be computed by finite differences of degree at most 126 and the identity
$$
\sum_{j=0}^{n-1}\binom jh=\binom n{h+1}.
$$
The check constructs these tables at both full dimensions with integer scaling. The primary squared norm uses 8,486 bits in that scaling. This is working arithmetic, separate from the clock memory.

For the binary design, prepare the lower half by conditional rotations on successive bits. For each prefix split, the two amplitudes are square roots of the fractions of squared mass in its children. These fractions are available from the tables. A final equally weighted high bit and controlled complement of the lower bits produce the mirror half. Exact mirroring keeps the mean level fixed even for imperfect lower-half amplitudes. This specifies a finite preparation, with potentially substantial control and arithmetic costs.

## 5. Retention, resources and failure conditions

* Each primary register can use 36 binary degrees of freedom with level weights $2^j$. The largest individual coefficient in the active Hamiltonian is $`2\pi\,2^{35}`$ in model units. The initial total mean energy per two-register element is $4096\pi(2^{36}-1)$. Reducing the density to maintain the same mean load does not establish a physical continuum of microscopic clocks.
* Two Fourier basis changes and bit readings suffice. A 36-bit Fourier transform admits the usual decomposition into 36 Hadamards and 630 controlled phases, plus bit reversal. For orthogonal label storage a unitary can add $k$ modulo $D$ to a blank register controlled by $|k_F\rangle$. Two such copies use 72 more bits, assuming degenerate storage. On a superposition this correlates the labels with the memory. It does not clone the original state. The gate operations, timing of preparation, and eventual inspection apparatus are supplied.
* For the primary design an additional joint trace-distance or event-probability error budget of $9\cdot10^{-9}$ still gives total failure below $10^{-8}$. Phase displacement is budgeted separately above. These bounds concern the actual encoded history. If a changed occupation mean or clock law alters the gravitational solution, the predicted input intervals require fresh verification. Uncontrolled decoherence, eventual residual splitting of the frozen levels or loss of the period reference can invalidate retention.

Run **python -B check.py**. The standard-library check uses rational series bounds, tests the recurrence against independent walk counts, computes full-size prefix tables and checks normalization and reflection identities. It verifies the readout given the local clock law. It does not establish the physical existence of this preparation or the underlying expansion.
