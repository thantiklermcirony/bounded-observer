# Can the clock and relaxation both live in a finite reversible system?

**R381 · Exact finite-horizon comparison with the return programme**

[Two response laws](Delay.md) · [Finite checks](returns.py) · [Results](returns.txt)

Suppose a clock samples a fixed reversible device at equal ticks. Can the two proposed settling curves be the return of a single prepared state? The answer depends on what the word “return” means. This calculation applies the earlier R222 and R375 finite moment arguments to a specific dissipative model.

## 1. An exact price for the slow return

For one nonzero mode of the exchange-only dynamics write $r=1-\tau\lambda^2$ with $`0<r<1`$. The missing fraction after $j$ ticks is $r^j$. Demand the complex amplitude $\langle v,U^jv\rangle=r^j$ for $0\le j\le N$, with $v$ a unit vector and one repeated unitary $U$.

The vectors $v,Uv,\ldots,U^Nv$ have Gram matrix $G_{ij}=r^{|i-j|}$. Replacing each vector after the first by itself minus $r$ times its predecessor gives mutually orthogonal innovations, each of squared norm $1-r^2$. Thus $\det G=(1-r^2)^N$ and **exactly $N+1$ dimensions are necessary and sufficient**. For sufficiency take $N\ge1$, $s=\sqrt{1-r^2}$ and an orthonormal basis $e_0,\ldots,e_N$. Send

```math
 e_0\mapsto r e_0+s e_1,\quad e_j\mapsto e_{j+1}\ (1\le j<N),\quad
 e_N\mapsto s e_0-r e_1 .
```

These images are orthonormal. Starting at $e_0$ gives the required amplitudes through tick $N$, followed at $N+1$ by $r^{N+1}+s^2$. Changing the last column phase changes that continuation without changing any earlier reading.

If the observer requires $b$ independent orthogonal probe directions and all their cross amplitudes must vanish throughout, use blocks of these Gram matrices. With distinct $`0<r_i<1`$ or equal ones, the exact minimum is $b(N+1)$. The hypothesis demands all cross comparisons. It is stronger than recording $b$ individual decay curves.

For the model in Delay at side 64, an exact one-direction return through the first half-response needs 1,913,215 dimensions, fitting in 21 qubits before gate, readout and precision costs. This is a Hilbert-space dimension. Implementing an arbitrary unitary on that space is another matter. The construction supplies one coherent trajectory. Repeating measurements on it can change it.

## 2. What finite precision changes

Sample at stride $s_0$ for $m$ samples, so $\rho=r^{s_0}$. The Toeplitz matrix with entries $\rho^{|i-j|}$ has smallest eigenvalue at least $(1-\rho)/(1+\rho)$. To see this, integrate the modulus squared of the coefficient polynomial on the circle against $(1-\rho^2)/|1-\rho e^{it}|^2$. Expanding the two geometric series gives that matrix, and the density is everywhere at least the stated number.

With normalized diagonal and error at most $\epsilon$ on each complex lag, the perturbation norm is at most $(m-1)\epsilon$ by the maximum absolute row sum and Hermiticity. Consequently
$$
 (m-1)\epsilon < \frac{1-\rho}{1+\rho}
 \quad\Longrightarrow\quad \dim\ge m .
$$
At the first half-time stride, $\rho\le1/2$. At error 0.01 this certifies at least 34 dimensions with 34 observations of the amplitudes including the initial value, spanning 33 half-times. It supplies no million-dimensional certificate at that precision. Estimating an amplitude to the required confidence can take many experimental runs.

## 3. Why the fast rule needs a different readout

The current model has sampled missing fraction $g_j=r^j+j(1-r)r^{j-1}$, $r=1-\tau\lambda$, with $g_0=1$. Thus $g_1=1$ and $g_2=1-(1-r)^2$. A normalized unitary autocorrelation with first real part one has $Uv=v$. It cannot give the second value in **any** dimension. This is an obstruction to identifying a step response with that particular autocorrelation. It depends on the discrete update and the readout timing.

For a real-part overlap $c_j$ one has $1-c_2\le4(1-c_1)$ by the triangle inequality on $v,Uv,U^2v$. Uniform error at most $\epsilon$ at the first two lags therefore requires $\epsilon\ge(1-r)^2/5$. A coarse instrument can miss this obstruction.

## 4. A more permissive observer

A linear cross-response of a finite reversible device is a sum of finitely many phases $z_j=\sum_{\ell=1}^d c_\ell u_\ell^j$, $|u_\ell|=1$, with no positivity imposed on $c_\ell$. An expectation under repeated conjugation in Hilbert dimension $d_H$ has at most $d_H(d_H-1)+1$ distinct such phases from energy differences. A constant offset can use the phase one.

If $P(X)=\prod_{\ell=1}^d(X-u_\ell)$, applying $P$ to the forward shift annihilates this sequence. For $r^j$ the result at zero is $P(r)\ne0$. Therefore exact samples through tick $N$ require $d\ge N+1$. For $(1+cj)r^j$ with $c\ne0$, the residual at $j$ is $r^j[(1+cj)P(r)+crP'(r)]$. Vanishing at $j=0,1$ would force $P(r)=0$. Thus $d\ge N$ even when a different observable is allowed. These are exact counts for the sampled response, with fixed free evolution between readouts. They do not apply unchanged to a fresh external controller or a sequence of interventions.

The two arguments meet here. A long-wave law can demand a long observation time. Realizing its entire transient inside a finite reversible world has a separate resource cost. The open problem is a physically calibrated mechanism that supplies the necessary horizon, controls and precision together.
