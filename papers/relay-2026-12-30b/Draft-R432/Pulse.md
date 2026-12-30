# Testing a local law without listing its frequencies

**Daniel John Murray · Bounded Observer R432 · 30 December 2026 · Written theorem for review**

[Guide](README.md) · [Exact test](Filter.md) · [Cost of exact interpolation](Cost.md) · [Calculation](pulse.py) · [Output](pulse.txt)

The [star example](Cost.md) has exponentially many frequencies at bounded energy. Here we remove the need to interpolate them. The price is a calculable positive score even when the proposal is true. The prediction guarantee for an observed small score stays unchanged.

## 1. What must actually be exact?

Look at the proof of the [finite-time test](Filter.md). Only the implication from a correct law to a zero score used interpolation. For **any** real absolutely continuous weight $w$ vanishing at the ends, the operator identity $D_A=L S_A$ holds by integration by parts. The score, its measurement formula and the swap bound therefore still hold. The task is to ensure a correct proposal could achieve a sufficiently small score.

Here is a uniform guarantee. Write the proposed $K$ in real Pauli coefficients $k_P$ with nonidentity supports of size one or two. Remove its scalar term. Suppose

```math
 J=\max_i\sum_{P:\,i\in\mathrm{supp}\,P}|k_P|>0,\qquad h=1/(4J).
```

If $J=0$ the constant law already uses a single frequency. No constraint on powers, interaction strength, size or interaction order of the finite rival is added.

For every integer $d\ge1$, use the following signed delay design of duration $h$. Its absolute masses satisfy $hv\le3d^2$, $u\le hv/2$ as defined in [Filter](Filter.md). On a correct proposal,

```math
 \boxed{\quad \sqrt{Q_{\rm good}}\ \le\
  \sqrt{3n}\,\frac{3d^2}{2}\,2^{-d}
       \sqrt{1+(d+1)^2/4} .\quad} \tag{1}
```

This bound is independent of the number of proposed frequencies. The derivative weight has optimal order among rules exact on the specified time polynomials.

## 2. Construct the waits

Let $a=h/(8d^2)$ and $\ell=h-a$. Draw $s$ uniformly on $[0,a]$. Use the translated nodes
$$
 t_j=s+\ell(1-\cos(j\pi/d))/2,\qquad 0\le j\le d.
$$
Let $p_{j,s}$ be the cardinal interpolation polynomials at these nodes. Give node $j$ signed mass $`c_j(s)=p'_{j,s}(0)`$. Exact polynomial interpolation implies
$$
 \sum_j c_j(s)F(t_j)=F'(0)
$$
for every polynomial of degree at most $d$. Average the signed measures over $s$ to get a density $g$ on $[0,h]$. Each node translates at speed one, so every contribution has a density and there are no atoms. Set

```math
 w(t)=-\int_0^t g(r)\,dr=\int_t^h g(r)\,dr .
```

The two expressions agree by applying the formula to the constant polynomial. Thus $w$ vanishes at both ends and $-w'=g$ almost everywhere. Applying the formula to an antiderivative shows that $`\int w(t)F(t)\,dt=F(0)`$ for every polynomial of degree below $d$.

**Size.** At an evaluation point to the left of the nodes, the signs of the cardinal derivatives alternate. Indeed each numerator is a product of $d$ nonpositive factors before differentiation. Its derivative has constant sign there, while the denominators alternate in sign. The result extends to the endpoint. Hence the absolute sum is attained by the polynomial taking values $(-1)^j$ at the nodes, namely $T_d(1-2(t-s)/\ell)$, where $T_d(\cos\theta)=\cos(d\theta)$. Therefore

```math
 \sum_j|c_j(s)|=\frac2\ell T'_d(1+2s/\ell)
 \le\frac{2d^2}{\ell}\cosh(2d\sqrt{a/\ell})<\frac{3d^2}h.
```

For the bound write the argument as $\cosh r$. Then $r\le2\sqrt{a/\ell}$ and $`T'_d(\cosh r)=d\sinh(dr)/\sinh r\le d^2\cosh(dr)`$ by integration, including its limit at zero. Finally $(16/7)\cosh(2/\sqrt7)<3$. Averaging gives $hv\le3d^2$. Conversely any density representing $F'(0)$ on these polynomials must have $hv\ge2d^2$ by taking $F(t)=T_d(1-2t/h)$. The bound on $u$ follows from $w$ vanishing at both ends.

For sampling, each $c_j$ is a polynomial in $s$ of constant sign inside the interval. Thus $g$ is piecewise polynomial and $w$ is its signed integral. One may sample the absolute densities as in Filter. Another implementation draws a node and shift from the absolute masses and keeps the sign. For an integral against $w$, the identity $`\int w F=\mathbb E_s\sum_j c_j(s)\int_0^{t_j}F(t)\,dt`$ permits one additional uniform wait on that subinterval, weighted by its length. Accounting for the separate node terms may then require the larger absolute-mass allowance $3d^2$ for $u$. Double integrals use independent draws. This is a distribution of real waiting times. A fixed finite table of deterministic delays is not equivalent.

## 3. Why the error decreases

Use $\mathcal L_K=i[K,\cdot]$. A single Pauli string on $r$ sites commutes with all proposed terms avoiding those sites. The sum of the absolute Pauli coefficients of its commutator with $K$ is at most $2rJ$, and its resulting terms have at most $r+1$ sites. Starting from a singleton gives

```math
 \|\mathcal L_K^d A\|_2\le (2J)^d d!,\qquad
 \|\mathcal L_K^d B_A\|_2\le(2J)^{d+1}(d+1)! .
```

This uses the triangle inequality and unit norm of each string. It is the proposal alone that is expanded. At every time the derivative norms are the same as at zero by unitary invariance. Taylor expansion through degree $d-1$ with integral remainder gives for the correct model

```math
 \|S_A-A\|_2\le u(2Jh)^d,\qquad
 h\|D_A-B_A\|_2\le u(d+1)(2Jh)^{d+1}.
```

In the second estimate use $`D_A=\int w(t)\beta_t(B_A)\,dt`$. With $2Jh=1/2$, summing proves (1). Independent spectator motion does not affect the calculation.

## 4. What a finite record buys

Each Pauli term in $K$ contributes to two commutators per occupied site with coefficient magnitude $2|k_P|$. Therefore $\sum_{A,D}|c_{AD}|\le4nJ$. In the estimator of Filter one may use the conservative absolute range parameter
$$
 \Lambda\le3n(6d^2+18d^4)+6nd^2\le78nd^4 .
$$
This also covers the separate-node sampling allowance. At fixed calibration a small true score bounds **every** later normalized trace response. A sufficiently large score rejects the fixed proposal. There can be an inconclusive region.

For instance, choose a desired bound $\epsilon$ on response error for $|T|\le T_0$. Let $C$ be the coefficient of $\sqrt Q$ in the boxed inequality of [Filter, Section 4](Filter.md) evaluated at $T_0$ and put $\theta=(\epsilon/C)^2$. Pick $d$ so (1) squared is at most $\theta/4$. With independent sampling, choose
$$
 N\ \ge\ 32\Lambda^2\log(2/\eta)/\theta^2 .
$$
Then $|\widehat Q-Q|\le\theta/4$ with probability at least $1-\eta$. On that event a correct law passes the threshold $\widehat Q\le\theta/2$. Any passing law guarantees $Q\le3\theta/4$ and hence the requested bound. Calibration biases must be paid from the same error budget. The range inequality is a sufficient trial count and can be very pessimistic.

As $\kappa\le2nJ$ and $M\le2n\kappa$, $C$ is at most polynomial in $n$ and $JT_0$. A degree of order $1+\log(1+n C/\epsilon)$ suffices for $0<\epsilon<1$. Thus **at fixed tolerance the uniform sufficient trial bound grows at most polynomially in the number of spins and the dimensionless prediction horizon**, with no dependence on the actual hidden frequencies. The star in [Cost](Cost.md) has $J<1/2$. Its exponential cost of exact reproduction at fixed duration does not impose an exponential trial bound for testing predictions to fixed accuracy.

This comparison counts trials under the specified resource assumptions. It omits the cost of preparation, resetting, timing accuracy, sampling the weights and retaining the answer. A further physical test must put those resources inside the model. The distinction between an exact description and a record sufficient for a later question is also the point of the [earlier one-bit test](../Draft-R423/Record.md).
