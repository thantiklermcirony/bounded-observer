# How far could a disturbance travel, given a single return signal?

**Daniel John Murray · Bounded Observer R399 · 30 December 2026 · Written proof**

[Why this matters for the cube](Local.md) · [A channel for messages](Relay.md) · [Reconstruction](reach.py) · [Checks](reach.txt)

**The largest possible influence at each distance and time has an exact formula from a local two-time experiment.** A nearest-neighbour spin chain attains all of those maxima simultaneously for any admissible finite return spectrum. The same return by itself gives no positive lower bound on propagation. This answers a question about what a local record can exclude.

## 1. Physical assumptions and definition of influence

Use a finite tensor product, a time independent Hermitian $H$ and the graph joining any two sites that occur together in a term of a specified interaction decomposition. Let $S$ be a local Hermitian sign at the starting site. Write $\tau$ for normalized trace, $`\|X\|_2^2=\tau(X^\dagger X)`$, $\mathcal L X=[H,X]$ and $S(t)=e^{-it\mathcal L} S$. Measure

```math
 C(t)=\tau(S S(t))=\int e^{-it\omega}\,d\mu(\omega).
```

For example $C$ is the mean product of two Lüders sign reads separated by $t$ in the tracial state. In an energy basis the measure places weights $|S_{jk}|^2/\dim\mathcal H$ at $E_j-E_k$. It is a symmetric probability measure, including any atom at zero.

Let $B$ be a unitary supported at graph distance at least $d\ge1$ from the launch. Define

```math
 I_B(t)=\tfrac12\|[B,S(t)]\|_2 .
```

This measures change of the evolved observable under conjugation using a normalized Hilbert–Schmidt norm. Its square equals $`(1-\mathrm{Re}\,\tau(S(t) B^\dagger S(t) B))/2`$. Exact zero for every local unitary excludes causal influence on the sign in the time-reversed experiment. A positive value need not mean that a message is decodable in a given background. [Relay](Relay.md) treats actual message success. No embedding of the interaction graph in space is required.

## 2. Optimal upper bound

For any positive integer $d$,

```math
 \boxed{\ I_B(t)^2\le R_d(t)^2=
 \min_{\deg p<d}\int |e^{-it\omega}-p(\omega)|^2\,d\mu(\omega)\ } .
```

Each commutator with $H$ enlarges support by at most one step, so $p(\mathcal L)S$ commutes with $B$. Subtract it in the commutator and use $`\|[B,X]\|_2\le2\|X\|_2`$. The spectral theorem for the self-adjoint operator $\mathcal L$ in the trace inner product gives exactly the displayed minimization. An equivalent calculation uses orthogonal projection onto the first $d$ Krylov vectors. The measured $C$ gives the moments and cross terms by differentiation at zero and at $t$.

If $\mu$ has $N$ distinct atoms then $R_N$ vanishes identically by interpolation. **An influence across $d$ steps requires at least $d+1$ distinct frequencies counting both signs and any constant term.** In particular a pure cosine allows only one step. There is no assumption about clearance, graph regularity, minimal capacity or binomial weights in this statement.

## 3. A single device attains the whole bound

Take any symmetric $N$-point probability measure with positive weights. Orthogonalize $1,\omega,\ldots,\omega^{N-1}$ in $L^2(\mu)$ with positive leading coefficients. Multiplication by $\omega$ has a real symmetric tridiagonal matrix $J$ by degree and symmetry of the operator. Reflection makes the diagonal zero and ratios of leading coefficients give positive off-diagonals $b_j$. The cyclic first vector has measure $\mu$. Therefore

```math
 R_d(t)^2=\sum_{j>d}|(e^{-itJ})_{j1}|^2
```

in one-based indices.

On $N$ qubits use

```math
 H_*=\tfrac12\sum_{j=1}^{N-1} b_j Y_j X_{j+1},\qquad
 c_j=Z_1\cdots Z_{j-1}X_j,\qquad S=c_1=X_1.
```

These strings are orthonormal in trace. Since $ic_jc_{j+1}=Y_j X_{j+1}$, direct commutation gives $S(t)=\sum_j v_j(t)c_j$ with $v(t)=e^{tA}e_1$, $A_{j,j+1}=b_j$, $A_{j+1,j}=-b_j$. Conjugating $-iJ$ by the diagonal phases $(-i)^{j-1}$ gives $A$. Thus $v_1=C(t)$ and the squared magnitudes of the amplitudes are unchanged. At distance $`d<N`$ choose **the single-site test $B=Y_{d+1}$**. It commutes with all $c_j$ for $j\le d$ and anticommutes with every remaining string, including the one ending at the test site. The squared half-commutator is exactly the tail above, simultaneously for all distances and times. Longer distances have zero bound. The construction can be extended by idle sites if needed.

This proves optimality over finite systems with the given autocorrelation and the specified locality of the test. No coupling strength constraint was supplied. In the opposite direction one can group the whole simulated device inside a single site, append a spectator factor there and connect the spectator to a chain without coupling it to the sign dynamics. This reproduces $C$ with zero influence at every other site, even on a connected graph. That rival uses additional local capacity. It does not settle a comparison with all local dimensions and all couplings fixed.

Even in the maximizing chain the single-string launch gives no remote tracial message. Every term $c_j$ includes a nonidentity at site one, so its partial trace there vanishes. The two signs of the perturbation in $(I\pm S)/\dim\mathcal H$ have identical reduced states at the receiver. This is why the two-way protocol in [Relay](Relay.md) uses a different encoding.

## 4. A family with a closed expression

For $C(t)=\cos^k(bt)$ with $b>0$ the measure has $k+1$ binomially weighted atoms at $(k-2j)b$. The tridiagonal entries are $b_j=b\sqrt{j(k+1-j)}$. Indeed on the permutation-symmetric part of $k$ bits, $b\sum_i X_i$ maps the uniform weight-$`j`$ state to its neighbours with these amplitudes by counting flips. From weight zero the product evolution gives

```math
 R_d(t)^2=\Pr\{\mathrm{Binomial}(k,\sin^2 bt)\ge d\}.
```

The same binomial expression that describes motion among alternative answers in [Common](Common.md) now gives the **maximum possible spread** of a local observable with this autocorrelation. These are different experiments. For example the local bit of the minimum cube has sign autocorrelation $\cos(2gt)$, even though return to a complete word has probability $\cos^{2m}(gt)$. Confusing these records would incorrectly assign that bit a much larger range.

## 5. A test with errors

A single harmonic need not be certified exactly. For a candidate frequency $\nu>0$ put

```math
 \epsilon^2=\int(\omega^2-\nu^2)^2\,d\mu=C^{(4)}(0)+2\nu^2 C''(0)+\nu^4.
```

For all $d\ge2$,
$$
 I_B(t)\le R_2(t)\le\epsilon\min(t^2/2,|t|/\nu).
$$
Use $p(\omega)=\cos(\nu t)-i\omega\sin(\nu t)/\nu$. The error has zero initial data and solves the forced harmonic oscillator with source $(\nu^2-\omega^2)e^{-it\omega}$. Bounding the sine kernel by the smaller of elapsed time and $1/\nu$ gives the result.

For a strictly finite check assume an independent bound $|\omega|\le\Omega$. At spacing $h$ define $x=2(1-\cos(\omega h))/h^2$. Then $|x-\omega^2|\le h^2\Omega^4/12$. With readings $\widehat C(h),\widehat C(2h)$ each accurate to $\delta$, form
$$
 U=\frac{6-8\widehat C(h)+2\widehat C(2h)}{h^4}
       -\frac{4\nu^2(1-\widehat C(h))}{h^2}+\nu^4
       +\delta(10/h^4+4\nu^2/h^2).
$$
The first three terms estimate $\int(x-\nu^2)^2d\mu$. Triangle inequality gives $\epsilon\le\sqrt{\max(0,U)}+h^2\Omega^4/12$. A negative $U$ violates the promised error model. A lower confidence bound for an independently measured $I_B(t)$ above the resulting ceiling rejects the joint assumptions. Extremely small spacings amplify measurement noise. Without a frequency cap a single equally spaced grid can hide arbitrarily large harmonics. Numerical checks use explicitly bounded synthetic errors.

## 6. Relation to previous results

The operator recursion, connections between autocorrelation and operator growth, and upper bounds for out-of-time-order commutators have established antecedents. See [Parker, Cao, Avdoshkin, Scaffidi and Altman, especially Section V and Appendix E](https://arxiv.org/pdf/1812.08657). The projection argument belongs to this line of work. For the polynomial approximation perspective compare [R398 on reliable arrival](../Draft-R398/Front.md), where the spectral measure was a design variable. What matters here is the fixed measured return, a bound at each specified distance, its simultaneous attainment with single-site tests, and the counterexample for usable messages. No priority or experimental claim is made.
