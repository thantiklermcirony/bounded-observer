# A missing time is an observable with a cost

**Daniel John Murray · R481 · [Main paper](Main.md) · [Multiple hidden operations](Capacity.md) · [Checks](worst.py) · [Results](worst.txt)**

## 1. A finite adversary and a decoder that works at every age

Let $J:\mathbb C^d\to\mathcal H$ be an isometric launch into a finite device. Include any pure clock in that launch. The total step is $U=\sum_k z_k P_k$ with distinct eigenvalues indexed by $k$ and arbitrary multiplicities. The device may be read at **any** nonnegative integer age. The reader knows $U,J$ and can act on the entire output, without the true age. There are no intermediate interventions. Define
$$
     B_k=P_k J,\qquad E_k=B_k^\dagger B_k,\qquad \sum_k E_k=I .
$$
There are two distinct optimal guarantees.

* **Perfect on success.** Use one operation that must return every arbitrary input, including its entanglement with a reference, exactly on its flagged success branch at each age. Maximize the smallest success probability over ages.
* **Always return a qudit.** Use one deterministic decoder. Maximize its smallest entanglement fidelity with half of a normalized maximally entangled input over ages.

The answers are

```math
  \boxed{p_*=\sum_k\lambda_{\min}(E_k),\qquad
   F_*=\frac{1}{d^2}\sum_k(\mathrm{Tr}\,\sqrt{E_k})^2.}
```

The same bounds apply against all input-independent classical laws for the reading time. This is a fixed encoding. One cannot switch to a different launch after discovering the measurement time.

**Proof.** For each pair of phases choose an independent finite integer increment killing that phase difference, by the three-atom construction in [R480](../Draft-R480/Invariant.md). Their sum realizes the channel $\rho\mapsto\sum_k B_k\rho B_k^\dagger$ exactly. Any worst-age guarantee is bounded by performance for this finite law. Conversely, the decoder can measure the spectral projectors at every age and obtain precisely these unnormalized blocks, independently of the age. This reduction also applies with every external reference untouched.

For exact recovery write $L_b$ for the success Kraus matrices. On this averaged channel the required Choi matrix has rank at most one. Thus $L_b B_k=c_{bk}I_d$ and $\sum_b |c_{bk}|^2 I_d\le E_k$ by trace nonincrease. Sum the smallest eigenvalue bounds. To attain the sum, on each full-column-rank block apply $\sqrt{\lambda_{\min}(E_k)}$ times the left pseudoinverse of $B_k$ and flag the rest as failure. Each filter is a contraction. Ignore deficient blocks. Its success probability is the same at every age.

For deterministic recovery, expand $B_k=\sum_i s_i|u_i\rangle\langle v_i|$ in its positive singular values. The contribution multiplied by $d^2$ is

```math
 \sum_b|\mathrm{Tr}(L_b B_k)|^2
   =\left\|\sum_i s_i(\langle v_i|L_b|u_i\rangle)_b\right\|^2
   \le\left(\sum_i s_i\right)^2 .
```

Each vector indexed by $b$ has norm at most one by trace preservation. Conditional on $k$, map each $u_i$ back to $v_i$ by one partial isometry and complete the operation on the unused input complement. This attains the bound at every age. These arguments use the measurement reversal and fidelity calculations underlying [Cheong and Lee](https://arxiv.org/abs/1203.4909) and [Banaszek](https://arxiv.org/abs/quant-ph/0003123). The step here is to identify a finite law that realizes the limiting obstruction and to meet the bound pointwise in time.

In particular exact success is positive iff one $E_k$ is invertible. It is certain iff **all** effects are scalar, since $`\lambda_{\min}(E_k)\le\mathrm{Tr}\,E_k/d`$ with equality precisely there. For simple spectrum and $d>1$ the exact probability is zero and the best Bell fidelity is $1/d$.

## 2. A qubit tradeoff with a readable sign

For $d=2$ write $E_k=w_k(I+r_k\cdot\sigma)$ and omit zero weights. Then

```math
 p_*=1-\sum_k w_k|r_k|,\qquad
 F_*=\frac{1+\sum_k w_k\sqrt{1-|r_k|^2}}2 .
```

Suppose only the frequency **label** $k$ is read. Choose a uniformly random direction $n$ on the Bloch sphere and one of its two antipodal states with equal probabilities. Reveal the direction to the guesser. Given $n$, the best probability of guessing the sign from that label is $1/2+\sum_k w_k|r_k\cdot n|/2$. Averaging over directions gives

```math
        4G_{\rm sign}+p_*=3,\qquad
       \frac{1+p_*}2\le F_*\le\frac{1+\sqrt{p_*(2-p_*)}}2 .
```

The first identity uses the average absolute cosine $1/2$. The bounds follow from the chord and concavity of $\sqrt{1-x^2}$ on $[0,1]$. This sign score differs in normalization from the mean state-estimation fidelity in [Cheong and Lee, Eq. 18](https://arxiv.org/pdf/1203.4909). It expresses the same singular-value tradeoff for a binary task. It excludes any additional measurement on the quantum state within a degenerate frequency block. The directional average is a chosen test distribution, with no assumption of physical spatial isotropy.

## 3. What if the clock is almost right?

Take one system qubit with step $\mathrm{diag}(1,e^{i\theta})$ and an independent clock qubit with step $\mathrm{diag}(1,e^{-i\theta+i\delta})$. Use a clock with populations $1/2$ and real off-diagonal $v/2$, where $0\le v\le1$. Assume the only collision of the four phases at exact tuning is between $00$ and $11$, so $\theta$ is neither zero nor $\pi$ modulo $2\pi$.

At $\delta=0$ projection onto the equal-bit subspace succeeds with probability $1/2$ for every input. Its normalized output after relabelling is the input with coherence multiplier $v$. The two unequal-bit blocks contain only populations after the adversarial time average. Thus

```math
                 F_*=\tfrac12+\tfrac v4,\qquad
   p_*=\begin{cases}1/2&v=1,\\0&0\le v<1.\end{cases}
```

For the fidelity bound the equal-bit channel is a mixture of identity and a $Z$ flip. Its largest Bell weight is $(1+v)/2$. A deterministic operation cannot improve it. Indeed for Kraus matrices $K_b$ the sum of $|\mathrm{Tr}(K_b P)|^2$ over $b$ and the four Pauli matrices $P$ is four by orthogonality and trace preservation. Weighting the terms proves the bound. The unequal-bit blocks permit a perfect population read, contributing Bell fidelity $1/2$ on their combined normalized part. The two strategies apply at every age. Exact success for $v<1$ fails since a full-support clock can be removed by [the support test](Clock.md), leaving a simple-spectrum system. At any detuning giving four distinct phases the adversarial channel is a complete dephasing, so $`p_*=0`$ and $`F_*=1/2`$ for any $v$.

**Finite-window robustness.** Keep the equal-bit filter and ask for the best worst-age *conditional* Bell fidelity of a fixed deterministic decoder after it. Restrict to ages $0,\ldots,N-1$ and reduce the known per-tick phase error to $|\delta|\le\pi$. Write $L=(N-1)|\delta|$. The exact answer for this restricted protocol is
$$
 F_{\rm cond}=\frac{1+v\cos(\min(L,\pi)/2)}{2}.
$$
If $L\le\pi$, rotating back by the midpoint angle attains the stated value. An equal mixture of the endpoints leaves multiplier of magnitude $v\cos(L/2)$, so the preceding Pauli bound proves optimality. If $L\ge\pi$, the phases through the first crossing of $\pi$ have the origin in their convex hull. A mixture then destroys the entire coherence and discarding phase always meets the bound. The filter probability remains $1/2$. With only a bound $|\delta_t|\le\epsilon$ at each step and either sign allowed, the corresponding exact worst-case conditional fidelity is
$$
       \frac{1+v\cos(\min((N-1)\epsilon,\pi/2))}{2}.
$$
Indeed rotations up to either endpoint of that symmetric interval are possible at the final tick by a constant choice of drift. Their equal mixture bounds the fidelity. Leaving the phase untouched attains the bound before $\pi/2$ and discarding phase works afterwards. The formula does not optimize over other projections or promise a fidelity for each individual unknown input.

These examples separate two physical costs. Long windows require phase control on the scale of the reciprocal elapsed time. Perfect recovery at arbitrary times requires exact support conditions that can disappear under arbitrarily weak noise. For a higher-dimensional explicit device see [the 26-age certificates](Rate.md). For bounded reference frames and alternative decoders see [Bartlett et al.](https://arxiv.org/abs/0812.5040) and [finite-clock coding](https://arxiv.org/abs/1902.07725).
