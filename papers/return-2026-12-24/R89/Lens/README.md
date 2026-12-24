# Which changes of a clock reading preserve its shape?

Daniel John Murray · Bounded Observer programme · R89

[Overview](../README.md) · [Clock theorem](../Clock/README.md) · [Lean algebra](Lens.lean) · [Approximate readings](Robust.md) · [Two-probe test](../Witness/README.md) · [Experiment](../Demo/index.html)

Imagine being allowed to keep or discard each photograph of a moving dial. You want the photographs you keep to look exactly as if they had been taken at a different stage. One fixed device must work across the entire outward journey, and the two ends must stay put. Can a device that sees the full quantum state change the dial in a way that merely selecting pictures could never achieve?

**For this clock, the answer is no if all times must work exactly.** The permitted changes form the bounded addition law. If the device is calibrated at only two times, the answer can change. The distinction can be measured by counting rejections.

## 1 · The claim with its quantifiers

Take the saturated clock with $h\ge1$ and a fixed initial work state. Use the outbound chart

$$
s=\tan(\pi t/2T),\qquad p=\frac{s^2}{1+s^2},\qquad z=2p-1.
$$

On its occupied span the input vector is $v(s)/(1+s^2)^{h/2}$ with components $v_j(s)=\sqrt{\binom hj}(-is)^j$. Give a fixed detector a **single copy**, no label revealing $s$, and any ancillary state independent of $s$. Its effects for successful outputs $j=0,\ldots,h$ are $E_j\ge0$, with $\sum_j E_j\le I$. Failure combines all other outcomes.

Require positive acceptance at every $`0<s<\infty`$. Given acceptance, the output count must be exactly binomial of the **same** depth $h$ with some parameter $p'(s)$ in $(0,1)$. Require $p'(s)\to0$ as $s\to0$ and $p'(s)\to1$ as $s\to\infty$. No functional form, continuity beyond these limits or pure output state is assumed.

Then for constants $\lambda>0$ and $`0<c\le1/\max(1,\lambda)^h`$,

$$
\boxed{
\frac{p'}{1-p'}=\lambda s^2,\qquad
E_j=c\lambda^j|j\rangle\langle j|,\qquad
P(\mathrm{accept})=c(1-p+\lambda p)^h .
}
$$

The effect identity holds on the occupied span in the dressed layer basis. It specifies probabilities. Many different state updates can produce them. In particular the same data can be obtained by reading the ordinary position and accepting it with probability $c\lambda^j$.

## 2 · The endpoint proof

Set $Y_j(s)=v(s)^\dagger E_jv(s)$. Each is a real polynomial of degree at most $2h$, nonnegative for **all** real $s$ since each is a squared norm. They are nonzero on the open positive ray. Put $g=p'/(1-p')$. The required shape says

$$
Y_j=\binom hj Y_0 g^j,\qquad g=\frac{Y_1}{hY_0}.
$$

Every nonzero polynomial nonnegative on the line vanishes at zero to even order if it vanishes there. Thus the order of the rational function $g$ at zero is a positive even integer, at least two. It follows that

```math
2h\ge \deg Y_h\ge \mathrm{ord}_0 Y_h
=\mathrm{ord}_0 Y_0+h\mathrm{ord}_0 g\ge2h .
```

All inequalities are equalities. In particular $Y_0(0)>0$ and $Y_h$ is a positive multiple of $s^{2h}$. Apply the same argument to the reversed polynomials $s^{2h}Y_{h-j}(1/s)$ with odds $1/g(1/s)$. This makes $Y_0=c$ constant. Taking the positive $`h`$th root in $Y_h/Y_0=g^h$ gives $g=\lambda s^2$. This works also at $h=1$.

Each squared norm $`\|E_j^{1/2}v(s)\|^2`$ is now one monomial of degree $2j$. The lowest and highest nonzero powers of a vector polynomial give twice their exponents in its squared norm, with strictly positive coefficients at those extremes. Both exponents must be $j$. Thus $E_j^{1/2}$ kills every other layer vector, and the coefficient determines the diagonal entry. Summing the effects gives the bound on $c$ at the two endpoints. It is attained simultaneously at all times. A coherent realization uses the diagonal success operator with entries $`\sqrt c\,\lambda^{j/2}`$.

The [Lean file](Lens.lean) checks the endpoint divisibility step given the nonzero constant and quadratic zero, the positive-root identification, the coordinate change and acceptance inequality. The effect argument and rational order reduction are written proofs. The [replay](../Witness/check.py) checks rational examples. Diagonal gains are familiar from probabilistic quantum amplification. [Ralph and Lund](https://arxiv.org/abs/0809.0326) [Ideal amplifier analysis](https://arxiv.org/abs/1211.3794)

## 3 · The return to the original law

Write $b=(\lambda-1)/(\lambda+1)$. In normalized count coordinates the entire change reads

```math
z'=\frac{z+b}{1+zb},\qquad
\mathrm{atanh}\, z'=\mathrm{atanh}\, z+\tfrac12\log\lambda .
```

The proof uses the project's original definitions of bounded addition and rapidity. The rapidity here is log amplitude ratio $\log s$. Ordinary forward time changes $s$ by the tangent addition formula. It does **not** in general multiply $s$ by a constant. A nontrivial change preserving the endpoints cannot succeed deterministically. In particular $\lambda=4$ sends a halfway dial from $p=1/2$ to $4/5$. The largest fraction retained there is $(5/8)^h$, about **0.05421%** at $h=16$.

One can invert the coordinate change exactly. Applying the best filter and then the best inverse physically retains only $\min(\lambda,1/\lambda)^h$ of the original runs. The product of their diagonal success operators is a scalar multiple of the identity. Knowing how to undo a reading does not retrieve a discarded specimen.

The limited-information case can be made precise. If a specified $\lambda$ is tested **exactly** at $2h+3$ distinct interior values, then

$$
(j+1)Y_{j+1}-(h-j)\lambda s^2Y_j=0
$$

holds identically by degree. The endpoint monomials and diagonal conclusion follow whenever some success occurs. With unknown gain, $4h+1$ exact interior samples of binomial shape make the quadratic identities $h(j+1)Y_0Y_{j+1}=(h-j)Y_1Y_j$ polynomial identities. Endpoint conditions and nondegeneracy still matter. Finite counts with uncertainty cannot certify exact polynomial zeros. [The proposed test](../Witness/README.md) instead uses inequalities with margins.

## 4 · Which geometry is being measured?

The binomial score in $p$ is $(j-hp)/(p(1-p))$. Its variance gives the Fisher line element on the outward branch

```math
d\ell^2=\frac{h\,dp^2}{p(1-p)}
=\frac{h\,dz^2}{1-z^2}
=h\frac{\pi^2}{T^2}dt^2 .
```

This has finite total length $\pi\sqrt h$. The additive filter coordinate $dr=dz/(1-z^2)$ has infinite length to either endpoint. A straight time ruler, the bounded count and the unbounded log ratio answer different questions about the same state. The same marginal count occurs at $t$ and $2T-t$. A phase-sensitive observation or a separate directional record can distinguish cases a position-only report merges.

These equations supply no evidence for negative spatial curvature, privileged observers, universal optimization or mental dynamics. They identify precisely which assumption makes a hyperbolic composition rule unavoidable in this finite experiment. The gain law also has a classical explanation by reweighting. To distinguish information access, the [two-input problem](../Witness/README.md) deliberately relaxes the all-times condition.
