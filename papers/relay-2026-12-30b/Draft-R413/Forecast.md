# Predicting a long journey from both ends

**Daniel John Murray · Bounded Observer R413 · 30 December 2026 · Mathematical draft for review**

[Study guide](README.md) · [Lean proof](Transport.lean) · [Report](Transport-log.txt) · [Calculation](forecast.py) · [Transcript](forecast.txt) · [Sharp phase case](Timing.md)

The first half of a journey can leak into a direction an instrument barely sees. How much can that change the final scalar reading? To affect a return, that direction must also couple back. Measuring the answer from **both ends** gives a better bound than following the evolving state from one end alone. The argument allows different noncommuting operations at each step.

## 1. A prediction and its error from short data alone

In this note divide by the positive idle mass. The launch $\xi$ has norm one. Let $T_i$ be contractions acting in chronological order for $i=0,\ldots,L-1$, $L\ge1$. The same command has the same action whenever used. Reversal supplies its adjoint. Let $X_0=\xi,\ X_{i+1}=T_i X_i$. The target is $g=\langle\xi,X_L\rangle$, linear on the right. A positive ordinary kernel gives the inner product by quotienting its zero mixtures. [Access](Access.md) states when the contraction premise follows and gives a finite optimization alternative.

Choose **any** two lists $x_i,y_i$ of linear combinations of accessible short word vectors, with $x_0=y_L=\xi$. They may be poor approximations. Form the local discrepancies
$$
 r_i=T_i x_i-x_{i+1},\qquad s_i=T_i^\dagger y_{i+1}-y_i .
$$
The following estimator and error budget only use inner products of short words and their one-step extensions, with adjoints included.

```math
 \widehat g=\sum_{i=0}^{L-1}\langle y_{i+1},T_i x_i\rangle-
              \sum_{i=1}^{L-1}\langle y_i,x_i\rangle ,
 \qquad
 \boxed{|g-\widehat g|\le\sum_{0\le j<i<L}\|r_j\|\,\|s_i\|.} \tag{1}
```

To prove it, $`\|X_i-x_i\|\le\sum_{j<i}\|r_j\|`$ by contraction. The identity
$$
 \langle y_{i+1},X_{i+1}\rangle-\langle y_i,X_i\rangle
 =\langle y_{i+1},T_i x_i\rangle-\langle y_i,x_i\rangle+
 \langle s_i,X_i-x_i\rangle
$$
telescopes. The missing term at $i=0$ cancels against the initial value. This also proves (1) without any finite hidden dimension or exact fitted model. For example a poor forward approximation arising **after** the last backward error costs nothing in the remainder.

**With measurement intervals.** Let $\widehat G$ be a Hermitian table of short overlaps and their one-step extensions with simultaneous entrywise error at most $e$ in modulus. A mixture with coefficient vector $c$ has true squared norm at most $`c^\dagger\widehat Gc+e\|c\|_1^2`$. Use the square roots of these bounds for $r,s$ in (1). A negative upper bound rules out the assumed intervals. If a bilinear term uses coefficients $c,b$, add $`e\|c\|_1\|b\|_1`$ to the error budget for that term in the estimator. Combining repeated entries first can help. These deterministic implications hold even for adaptively selected coefficients on the event of simultaneous coverage. Individual confidence intervals without simultaneous coverage do not supply that event.

## 2. A uniform law for a fitted reference

Let a reference with a unit seed, contractions and adjoints predict $a$ for the same product. In the reference express every prefix state and every backward suffix state exactly using a short dictionary including idle. At cut $i$ these are the states reached by applying the first $i$ operations to the launch, and by applying $A_i^\dagger\cdots A_{L-1}^\dagger$ to the launch, respectively, with $A$ the reference commands. Use idle itself at the two anchors. Suppose the coefficient lists have sum of moduli at most $\kappa\ge1$. Reuse those lists in the actual device to define $x_i,y_i$.

If the two true Gram tables of dictionary words and one-step extensions differ entrywise by at most $\varepsilon$, then

```math
 \boxed{|g-a|\le\min\{2,(2L^2-1)\kappa^2\varepsilon\}.} \tag{2}
```

If the fitted table is within $f$ of measured data of radius $e$, take $\varepsilon=e+f$.

Indeed each residual is zero in the reference with coefficient cost at most $2\kappa$. Its actual norm is at most $\delta=2\kappa\sqrt{\varepsilon}$. Every summand of the estimator before applying its sign equals $a$ in the reference. It differs by at most $\eta=\kappa^2\varepsilon$ in the actual system. Apply (1), paying $(2L-1)\eta+\binom L2\delta^2$. The two true scalar returns each have modulus at most one. The [formal proof](Transport.lean) covers the forward estimate, exact one-step identity and uniform bound in $\delta,\eta$ for finite paths. The conversion from measured overlaps and the nonuniform formula are written here.

**Conditioning.** For $p$ basis words with reference Gram minimum eigenvalue $\lambda>0$, one can take $\kappa=\max(1,\sqrt{p/\lambda})$ by the least singular value and Cauchy–Schwarz. More generally let dictionary vectors $v_j$ with probability weights $p_j$ have frame operator $F=\sum p_j v_jv_j^\dagger\ge\alpha I$ on the required invariant span. The coefficients $p_j\langle v_j,F^{-1}v\rangle$ reconstruct a unit-ball vector $v$ with sum of moduli at most $\sqrt{\langle v,F^{-1}v\rangle}\le1/\sqrt{\alpha}$. One can use smaller costs for particular paths. [Context](Context.md) shows how even a spanning set of short rotations can be badly conditioned.

## 3. When the number of visible directions changes the forecast

Suppose additionally that the dimension of the actual cyclic span is at most $p$ and the reference uses the $p$ basis words above. If $p\varepsilon<\lambda$, the actual basis Gram has smallest eigenvalue at least $\lambda-p\varepsilon$ and already spans the device. Every residual pairs with each basis vector by at most $2\kappa\varepsilon$ in modulus, since that pairing was zero in the reference. Applying the inverse analysis map gives

```math
 \|r_i\|,\ \|s_i\|\le
 D=2\kappa\varepsilon\sqrt{\frac{p}{\lambda-p\varepsilon}} .
```

Use (1) with $D$ or just transport the final state to get
$$
 |g-a|\le \kappa\varepsilon+L D. \tag{3}
$$
The endpoint term compares $\langle\xi,x_L\rangle$ with $a$. The estimator in (1) using **true short data** now has remainder at most $\binom L2 D^2$. The experimental error on the estimator still needs adding.

Here is where two parts of the project meet. In an exact pair account of raw mass $N$, [R411](https://github.com/thantiklermcirony/bounded-observer/blob/813471b14a834754a7b7d99a76dc447299d975b3/papers/relay-2026-12-30/Draft-R411/Pair.md) gives dimension at most $N^2$. If $p=N^2$ well-conditioned directions have been resolved, (3) applies without an extra bound on the size of that account. [Saturation](Saturation.md) already forces the full law at a weaker rank threshold. Establishing that a law holds and identifying its particular dynamics have different costs.

## 4. Two obstructions even when the full law is true

* **An invisible direction.** At raw mass two compare the identity with $\mathrm{diag}(e^{i\theta},e^{-i\theta})$, using the normalized trace and a generator with its reversal. With idle as dictionary, the maximum slot error is $\varepsilon=1-\cos(2\theta)$ for small positive $\theta$. The length-$`L`$ error is $1-\cos(L\theta)$. For $L\theta\to0$ the ratio to $L^2\varepsilon$ tends to $1/4$. Taking $L\theta=\pi$ keeps the error at two while the short discrepancy tends to zero. The reference spans only one direction. The alternative has two.
* **No spare direction.** At mass one compare identity with $e^{i\theta}$. Both cyclic dimensions equal one. Now $\varepsilon=2\sin\theta$ for small positive $\theta$, and the error is $2|\sin(L\theta/2)|$. It grows initially as $L\varepsilon/2$. Again an arbitrarily small error can become two.

Thus the square-root and linear inverse-precision horizons in (2) and (3) are genuine differences in scaling at fixed conditioning. The constants in those general upper estimates need not be optimal. [Timing](Timing.md) gives the exact worst case when the target is a phase and the launch is common. [The code](forecast.py) checks both scalings and tests (1)–(3) on noncommuting examples. The algebraic results concern returns, not every readout of a hidden state. They neither select the commands of nature nor infer microscopic physics from a software example.
