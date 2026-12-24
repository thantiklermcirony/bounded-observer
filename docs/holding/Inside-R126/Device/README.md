[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R126/Device/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# The counter, its controls and the final memory

**Daniel John Murray · R126 · 25 December 2026 · Research draft**

[Matched timing controls](Switches.md) · [Constraint and stress](../Cell.md) · [Finite-time proof](../Packet/README.md) · [Matrices](../../../../papers/records-2026-12-25/Inside-R126/Device/check.py) · [Output](../../../../papers/records-2026-12-25/Inside-R126/Device/check.txt)

## 1. A device inside the cell

Sixteen two-state pointers carry a word. Put $`j=(\#\text{ zeros})-8`$ and $M=\sum_i Z_i/16=j/8$, with $Z_i=+1$ for a zero. A separate meter has levels $L|\ell\rangle=\ell|\ell\rangle$, $\ell=-8,\ldots,8$. Take initially clean meter and reporter registers. The apparatus has a bank side and a meter side. The internal material density at every scale is the **sum** of a scalar, a bank operator and a meter operator. The two parts share the dynamical scale. No direct bank–meter operator is put in this density.

The following schedule uses the physical scale $a=\nu^{-1/3}$, determined by the conserved number density. There is no command sent at a value of external time. An identity is allowed in any ordinary slot.

| Scale | Internal operation |
|---|---|
| 2 to 2.5 | Prepare the bank input or the coherent calibration bit on the bank side. |
| 2.5 to 3 | From the clean level $\ell=0$ prepare the uniform meter by the positive Fourier transform. |
| 3 to 4 | Optional source-controlled flip of the bank. The sign can be the exchange eigenvalue of a pair with one excitation. |
| 4 to 34 and 34 to 64 | Two opposite additive energy profiles. |
| 64 to 66 | Correct the known meter phase and change its analysis basis. |
| 66 to 68 | On the coherent test, correct the single variable bit phase and choose its analysis basis. |
| 68 to 70 | Copy the meter basis index by addition modulo 17 to a clean memory. |
| 70 to 72 | Copy the analyzed bit to its own memory if required. |
| 72 to 74 | Flip a completion flag on the meter side. |
| After 74 | No further internal operations in the specified law. Compare beyond scale 100. |

All basis changes in a slot can be combined into one unitary on that side. Preparing a classical distribution may require additional bank-local degrees of freedom, for example an orthogonal purification label, included from the beginning. Only a finite state space is required. The initial blank and settings are inputs. The model supplies neither an unlimited source of pure states nor a free reset.

## 2. Ordinary finite gates

For a prescribed unitary $U$ take a Hermitian spectral logarithm $K$ with $U=\exp(-iK)$, $`\|K\|\le\pi`$. On a slot of width $w\ge1/2$ starting at $l$ let
$$
 b(u)=64u^3(1-u)^3,\qquad f(a)=\frac{35}{16w} b((a-l)/w),\qquad G=2I+\frac{\sqrt2}{P}f K .
$$
Extend the shape by zero outside its unit interval. The shape and two derivatives vanish at the ends. Its integral is $16/35$ and $f$ integrates to one. The shift $z=G/2-I$ has norm bounded by $`g_*=35\pi/(8\sqrt2 P)`$. Its first two derivatives are bounded by $`24g_*`$ and $`480g_*`$, using $|b'|\le12$, $|b''|\le120$ from the polynomial. These bounds also hold for a finite block of program settings.

In the expanding forward phase subtract the free action. For each eigenvalue the linear term of $2P\sqrt2(\sqrt{1+z}-1)$ is $fK$. The second derivative of the square root and $`\int |z|\,da\le\pi/(\sqrt2 P)`$ bound the integrated phase error for one gate by $`\pi g_*/[4(1-g_*)^2]`$. The norm error of the exponential is at most the phase error. The full packet proof accounts for propagation in addition to this phase estimate.

## 3. What the common scale does

On the two long slots take $s(a)=b((a-4)/30)$ followed by $-b((a-34)/30)$. Set
$$
 G=2[I+s(\epsilon M+\lambda L)],\qquad
 \epsilon=2^{-20},\quad J_2=\int s^2 da=\frac{20480}{1001},\quad
 \lambda=\frac{16\pi\sqrt2}{17P\epsilon J_2}.
$$
This is the R125 echo. The maximum fractional load $\delta=\epsilon+8\lambda$ is below $2.52\times10^{-6}$. The two derivatives on this slot are bounded by $12\delta/30$ and $120\delta/900$.

Put $x=\epsilon j/8$, $y=\lambda\ell$ and $`\Phi(z)=2P\sqrt2\int_4^{64}(\sqrt{1+s z}-1)\,da`$. The unitary phase is negative. In the mixed difference $B=\Phi(x+y)-\Phi(x)-\Phi(y)$ the leading linear terms vanish. More precisely

```math
 \Phi''(z)=-\frac{P}{\sqrt2}\int s^2(1+s z)^{-3/2}\,da .
```

The two opposite profiles cancel the first-order correction inside this integral. The second derivative of $(1+t)^{-3/2}$ is $(15/4)(1+t)^{-7/2}$. Average $\Phi''$ on the rectangle, using $`B=xy\int_0^1\int_0^1\Phi''(rx+ty)\,dr\,dt`$. This proves
$$
 |B+2\pi j\ell/17|
 \le \frac{128\pi}{17}\frac{15\delta^2}{8(1-\delta)^4}
 <3\times10^{-10}.
$$
Thus the ideal diagonal for the error proof multiplies each component by $e^{-i\Phi(x)-i\Phi(y)}e^{2\pi i j\ell/17}$. The phase $\Phi(y)$ is removed on the meter. The factor $\Phi(x)$ may be left intact for a count, since it commutes with the bank count. The uniform meter has become the $`j`$th Fourier vector. The negative Fourier transform then reads it deterministically in the ideal comparison. All seventeen Fourier vectors are orthogonal by summing a geometric series.

## 4. Two observable tasks

For the count experiment sample one of the rows below, distribute the correct positions uniformly given their number and apply a global flip for a hidden fair sign. Each row is a probability distribution on the number of correct answers. Each individual accuracy is $3/4$ and all four-position marginals conditioned on the sign are independent. One row sometimes has no correct answers. The other guarantees a strict majority. Check the first four factorial moments against the binomial law.

| Row | 0 | 9 | 12 | 13 | 14 | 15 | 16 |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | 1/9,360 | 521/2,880 | 7/12 | 21/832 | 9/80 | 47/480 | 0 |
| C | 0 | 85/448 | 15/32 | 15/64 | 0 | 3/32 | 3/224 |

Under the hidden flip symmetrize the rows by $h\mapsto16-h$. Their total variation is $37/160$. Thus the ideal meter permits a guess with success $`197/320=61.5625\%`$ at equal priors. The positive-volume model incurs an additional error of at most $2.5\times10^{-17}$ for classical count inputs, including absence. Interpret this as a per-word guarantee, then average, with the same reader in both alternatives. An observer still needs the true sign to turn a raw bit into a correct or incorrect one.

For a separate coherence test hold fifteen bits fixed, eight zeros and seven ones. The remaining bit is in an equal superposition, so $j=0,1$. On this subspace the phase $\Phi(x)$ is a one-bit correction. After the corrections the ideal joint state is
$$
 (|0\rangle|b_0\rangle+|1\rangle|b_1\rangle)/\sqrt2
$$
where the $b_j$ are the corresponding meter Fourier vectors and the first label denotes the value of $j$. Measure matching Z and X bases in separate trials. The meter observables are zero outside the indicated subspace. Assign zero also to missing reports. The ideal sum $W=\langle ZZ\rangle+\langle XX\rangle$ is 2. Every separable state gives at most 1 by the two-component Bloch norm inequality and convexity. The norm bound changes each correlation by at most twice the state error, so $W\ge2-2\times10^{-8}$. This is a prediction for trusted settings. Interpreting it as a witness presumes a common input before those settings, reliable local analysis and no hidden coupling during readout. The error argument compares the complete device in each setting to that ideal.

## 5. Controls that challenge the interpretation

An affine prescribed forward generator with the same additive inputs factorizes into independent bank and meter operations, provided the initial state across the two sides is a product. A meter with no information about A or C then stays at chance. A classical count relay could pass the count test and fail the coherent test. A direct coherent interaction could imitate both. A dynamical quantum scale shared by both sides is a mediating system. This is a homogeneous model with internal degrees of freedom, with no claim about spatially separated systems.

With fixed analyzer settings a 1% increase in the pointer gain changes the largest forward count error to 2.08%. At 5% it reaches 42.62%. The two-state test remains close to 2 because it spans only neighboring counts. These [matrix calculations](../../../../papers/records-2026-12-25/Inside-R126/Device/check.txt) recompute forward phases, including selected ordinary gates and the controlled additions. The exact time-evolution estimate comes from the [packet argument](../Packet/README.md).
