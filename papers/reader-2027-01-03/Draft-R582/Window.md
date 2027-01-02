# One intervention tests whether two records fit

**R582 · Written proof and ideal measurement design**  
[Two orders of evolution](Overlap.md) · [Calculation](window.py) · [Results](window.txt)

Two laboratories know the states on $AB$ and $BC$ and agree on the state of $B$. Can these data belong to a joint state where $B$ screens off $A$ from $C$ in the quantum Markov sense? For faithful finite states, a **single scalar expectation at one chosen setting** answers this exact mathematical question. One can compute the answer from the two matrices or implement a corresponding intervention. Neither method identifies the actual state in general.

## 1. Choose one setting

Use [Overlap](Overlap.md)'s notation $L=\rho_{AB}$, $R=\rho_{BC}$, $`M=\mathrm{tr}_A L=\mathrm{tr}_C R`$. Here we need no prior joint state. Extend operators by spectator identities and define

$$
 X=\log L,\qquad Z=\log M,\qquad Y=\log R,\qquad D=X-Z,\qquad E=Y-Z.
$$

Use natural logarithms. The two differences each subtract the shared contribution once. Pick a nonzero real $s$ satisfying $|s|(\lambda_{\max}(E)-\lambda_{\min}(E))<2\pi$. This avoids identifying different eigenvalues of $E$ by wrapping their phases around the circle.

1. Prepare $\sigma=L\otimes I_C/c$ with $c=\dim C$. This is an auxiliary preparation, obtainable by retaining $AB$ and supplying an independent maximally mixed $C$.
2. Apply $U=\exp(isE)$ on $BC$. Alternatively use the two ordinary clock pulses in section 3 with its slightly stronger width condition.
3. Measure $D$ on $AB$. Compare its mean with the known mean before the intervention. Define

$$
 W_s=\mathrm{tr}\big[(\sigma-U\sigma U^\dagger)D\big].
$$

**Theorem.** $W_s\ge0$. The following conditions are equivalent.

* $W_s=0$.
* $[D,E]=0$ as an operator.
* The marginals admit a joint state with $I(A:C\mid B)=0$.
* $F(t)=L^{it}M^{-it}R^{it}$ equals $G(t)=R^{it}M^{-it}L^{it}$ for all real $t$.

When the conditions hold the unique Markov completion is $\exp(X-Z+Y)$. There can still be other, non-Markov completions. In particular, the three-body parity example in [Overlap](Overlap.md) has a quiet test even though the actual state has nonzero conditional mutual information.

The operator $[D,E]$ is different from $[X,Y]$ and from an average commutator in one state. Also $e^{isE}$ need not be $R^{is}M^{-is}$. Either implementation needs controlled evolutions and a calibrated reading of $D$. Its mean can also be evaluated from separate readings of $X$ and $Z$. If the matrices are independently known, simply computing the commutator may be easier.

## 2. Why the single intervention works

Put $\mu=M\otimes I_C/c$. With $\mathcal D$ denoting quantum relative entropy, unitary invariance gives

$$
 W_s=\mathcal D(U\sigma U^\dagger\Vert\sigma)
      -\mathcal D(U\mu U^\dagger\Vert\mu).
$$

This is the loss under discarding $A$. The equality condition for [Petz's monotonicity theorem](https://arxiv.org/abs/quant-ph/0209053) is pivotal. For precision, the following finite argument applies to any unitary $U$ on $BC$.

Use Hilbert–Schmidt spaces on $ABC$ and $BC$. Define

$$
 T(B)=\sigma B\sigma^{-1},\qquad N(B)=\mu B\mu^{-1},
 \qquad V(B)=(I_A\otimes B\mu^{-1/2})\sqrt{\sigma}.
$$

Partial trace and cyclicity give $V^\dagger V=I$ and $V^\dagger T V=N$. For $u=U\sqrt{\mu}$, $v=Vu=U\sqrt{\sigma}$,

```math
 W_s=\langle u,\log N\,u\rangle-\langle v,\log T\,v\rangle
 =\int_0^\infty\left\|(z+T)^{1/2}
 \big[(z+T)^{-1}v-V(z+N)^{-1}u\big]\right\|_2^2\,dz .
```

This uses $\log T(B)=[\log\sigma,B]$, and the analogous formula for $N$. Expanding the square gives the difference of resolvent expectations, whose integral is the log difference. In particular $W_s\ge0$. If it vanishes, the continuous integrand vanishes everywhere. Expanding both resolvents at large $z$ gives $T^jv=VN^ju$ for every $j\ge0$. Polynomial interpolation on the finite union of spectra gives $T^{it}v=VN^{it}u$ for every real $t$. Cancel the invertible $\sqrt\sigma$ on the right to obtain

$$
 L^{it} U L^{-it}=M^{it} U M^{-it}.
$$

Differentiation at zero gives $[D,U]=0$. Conversely $[D,U]=0$ implies $W_s=0$ by cyclicity. Since the chosen phases are distinct on different eigenvalues of $E$, $E$ is a polynomial in $U$ by interpolation. Thus $[D,U]=0$ is equivalent to $[D,E]=0$, and the displayed conjugation identity holds with $E$ in place of $U$.

## 3. Why the higher orders follow

Putting $-t$ into the conjugation identity for $E$ shows that $E$ commutes with $L^{it}M^{-it}$. Differentiating the three factors in $F$ now gives

$$
 F'(t)=i X F(t)+i L^{it} M^{-it} E R^{it}
      =i(X+E)F(t).
$$

Consequently $F(t)=\exp(it(X+E))=G(t)$, since $G(t)=F(-t)^\dagger$. The [compatibility argument](Overlap.md) now applies. More explicitly, continue to $t=-i/2$. Then $\Theta=L^{1/2}M^{-1/2}R^{1/2}=\exp((X+E)/2)$ is positive definite. The two products $\Theta\Theta^\dagger$ and $\Theta^\dagger\Theta$ coincide. Tracing out $C$ in the first gives $L$, and tracing out $A$ in the second gives $R$. This state has the required logarithm and zero conditional mutual information. Any other completion with zero conditional mutual information has zero relative entropy to it, proving uniqueness.

Conversely the [Markov structure theorem](https://arxiv.org/abs/quant-ph/0304007) decomposes $B$ as a direct sum of left-right tensor factors. Inside each sector the state is a product on $A$ with the left factor, and the right factor with $C$. The common sector weight cancels in each logarithm difference. $D$ acts only on the left side and $E$ only on the right. Hence they commute. Faithful marginals ensure all sectors used here have positive weights and invertible local factors. This also recovers the [normality criterion of Di Giorgio, Mateus and Mera](https://arxiv.org/abs/1902.10087).

There is a short-time interpretation. Direct expansion gives $F(t)-G(t)=-t^2[D,E]+O(t^3)$. For the balanced path test on maximally mixed input of dimension $n$,

```math
 p(t)=\frac{t^4}{4n}\|[D,E]\|_F^2+O(t^6).
```

The squared norm is even by the adjoint relation. A vanishing fourth-order coefficient forces equality at **every** time because the two reductions have the same $B$ marginal. Arbitrary Hermitian triples need not have this property. For example take $Z=\sigma_x$, $`D=\sqrt3\,\sigma_z`$, $`E=\sqrt8\,\sigma_z`$, $X=Z+D$, $Y=Z+E$. Here $[D,E]=0$, yet at $t=\pi/2$ the three factors of $F$ are $-I,-i\sigma_x,-iY/3$. Reversing the order changes the product by $[\sigma_x,Y]/3\ne0$. The partial trace relation is essential.

### Two ordinary clock pulses suffice

The same test works with $U=U_s=R^{is}M^{-is}$, so it is enough to reverse the middle clock and then advance the right one. Choose a nonzero $s$ with

```math
 |s|\big(\mathrm{diam}\,\mathrm{spec}\,Y+
          \mathrm{diam}\,\mathrm{spec}\,Z\big)<2\pi .
```

If the excess vanishes, section 2 gives $L^{it}U_s L^{-it}=M^{it}U_s M^{-it}$ for all $t$. Differentiate this identity at each $t$. Subtracting the two generators shows that $M^{it}U_s M^{-it}$ commutes with $D$. Consequently $[D,U_{ns}]=0$ for every integer $n\ge0$, by induction using

$$
 U_{(n+1)s}=U_{ns}M^{ins}U_s M^{-ins}.
$$

Each entry of $[D,U_t]$ is a sum of exponentials with distinct frequencies from the differences of eigenvalues of $Y$ and $Z$. Their phases at $s$ are distinct by the width condition. The resulting Vandermonde system at integer multiples of $s$ forces every coefficient to vanish. **Only the first setting is tested experimentally.** The remaining equalities are deductions. Differentiating at zero gives $[D,E]=0$. Conversely, in the Markov decomposition the left parts of $R^{is}$ and $M^{-is}$ cancel within each sector. Thus $U_s$ commutes with $D$ and the excess vanishes.

## 4. A three-qubit sign test

Use [Overlap](Overlap.md)'s example with $a=1/2$, $b=\mathrm{atanh}(a)$ and $P=Z_A X_B$. Take $L=(I+aP)/4$ on $AB$, $R=(I+aQ)/4$ on $BC$, $M=I/2$. Compare two model choices of $Q$. The anticommuting pair is [Example 4.3 of *The Markov Marginal Problem for Density Operators*](https://arxiv.org/pdf/2605.19453#page=19) up to a basis change on the first qubit. That paper also studies feasibility and the maximum-entropy extension. The example here illustrates the intervention and its phase ambiguity.

| $Q$ | Relation | Mean $P$ before | Mean $P$ after |
|---|---|---:|---:|
| $X_B Z_C$ | Commutes with $P$ | +1/2 | +1/2 |
| $Z_B Z_C$ | Anticommutes with $P$ | +1/2 | −1/2 |

Up to scalar offsets $D=bP$ and $E=bQ$. Choose $`s_*=\pi/(2b)`$. The intervention is just $Q$ up to phase. In the anticommuting case $W_s=2ab\sin^2(bs)$ and $`W_{s_*}=\log(3)/2`$. At $`2s_*`$ the same incompatible pair gives a spurious zero. That duration violates the strict phase condition.

For these two specified hypotheses, prepare fresh independent copies and record the post-intervention sign 19 times. Call incompatibility if at most nine are positive. Each error probability is

$$
 \frac{\sum_{k=0}^9 {19\choose k}3^k}{4^{19}}
 =0.0089032793\ldots .
$$

This comparison assumes the operation really implements the conditional generator of the supplied pair. It is a prediction for two calibrated settings, with no unknown-device or universal finite-shot guarantee. A small observed excess in a noisy test cannot establish exact compatibility. The [calculation](window.txt) checks the example and 288 matrix cases, including compatible states with noncommuting uncorrected logarithms. No hardware data are used.
