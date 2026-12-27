# When the probe answers back

**Daniel John Murray · The Bounded Observer · R256 · 27 December 2026 · Research draft for independent review**

[Overview](README.md) · [Exact hidden weight](Tail.md) · [Spin realizations](Build.md) · [Checks](Checks.md)

## 1 · Three different questions about sign

An ideal source acts from outside. A physical probe has its own energy levels. When it is coupled to what it measures, both evolve together. Can a hidden sector reduce a measured response?

There are three distinct comparisons.

1. In any finite system with a unique ground state, each spectral contribution to a static susceptibility for a Hermitian linear source is nonnegative. This remains true after including the probe in the Hamiltonian.
2. Adding a coupling changes the spectrum and the weights. Positivity alone gives no ordering between two different Hamiltonians. Even the two responses of a single spin below change in opposite directions.
3. For the specified probe, the measured response along the coupling axis exceeds the isolated value at long observation times. Under exponential time weighting it falls below that value **exactly once** as the weighting shifts to shorter times. Two static measurements give a sharp open interval containing the crossing. Every point in that interval occurs in a nearest-neighbour chain of at most three spins.

This is a finite-system statement. The result deals with a dynamical measuring degree of freedom and an external weak test source. It does not quantize a gauge field or imply a running electromagnetic coupling.

## 2 · Exact identities for a two-state probe

Set $\hbar=1$. Write $X,Y,Z$ for Pauli matrices on a probe coupled to any finite-dimensional environment. Use

$$
H=I\otimes A-X\otimes B-\tfrac{\omega}{2}Z\otimes I,\qquad \omega>0.
$$

Here $A,B$ are Hermitian. Assume a unique ground state and $\langle X\rangle=0$. For example a parity $Z\otimes P$ with $P^2=I$, $P=P^\dagger$, $PAP=A$ and $PBP=-B$ suffices. The results allow arbitrarily strong coupling. The switch from an external field to a dynamical spin is a modelling choice.

For any Hermitian probe operator $O$ define $\chi_O$ by minus the second derivative of the ground energy of $H-fO$ at zero. Differentiating the simple ground eigenvalue equation and projecting its first derivative onto the excited states gives

$$
\chi_O=2\sum_{j>0}\frac{|\langle j|O|0\rangle|^2}{E_j-E_0}.
$$

Let $t_j=(E_j-E_0)/\omega$ and $p_j=|\langle j|X|0\rangle|^2$. Drop zero weights and merge equal energies. These weights sum to one by $X^2=I$ and centering. Denote weighted averages by $\mathbb E$.

The commutator $[H,X]=-i\omega Y$ gives $|\langle j|Y|0\rangle|^2=t_j^2p_j$ and $\langle Y\rangle=0$. Also $XHX-H=\omega Z$. Hence

$$
\mathbb E t^2=1,\qquad
u=\frac{\omega\chi_X}{2}=\mathbb E(1/t),\qquad
v=\frac{\omega\chi_Y}{2}=\mathbb E t=\langle Z\rangle .
$$

A polarization reading therefore calibrates the bare gap as $\omega=2\langle Z\rangle/\chi_Y$ even when the probe is coupled. This requires calibrated sources and the specified Hamiltonian. Equality of the two expressions for $v$ is an independent consistency test when $\omega$ is known.

Cauchy–Schwarz gives $`0<v\le1`$ and $uv\ge1$. Equality in either bound forces a single visible line at $t=1$, so $u=v=1$. This permits invisible environmental degrees of freedom. Otherwise

```math
0<v<1<1/v<u .
```

The isolated spin has $u=v=1$. Along $X$ the static response increases. Along $Y$ it decreases. All the spectral terms are positive in both directions. [The realization proof](Build.md) and [the two-line construction](Tail.md) show these inequalities exhaust the feasible pairs.

## 3 · A change of sign at a finite observation scale

In dimensionless time $\tau=\omega t_{\rm lab}$ the retarded impulse response to the source $-fX$ is $2\mathbb E\sin(t\tau)$ for $\tau>0$, by the spectral expansion of $i\langle[X(\tau),X(0)]\rangle$. For $s>0$ integrate half this signal with weight $e^{-\sqrt{s}\tau}$. The result and the isolated-spin reference are

$$
R(s)=\mathbb E\frac{t}{t^2+s},\qquad R_0(s)=\frac1{1+s}.
$$

The zero setting means the limit from positive $s$. This is a Laplace transform at a real decay rate, equivalently the response on the positive imaginary frequency axis. A real-frequency sweep through resonances or abruptly truncating a recording is a different test.

**Theorem.** In the nontrivial case there is exactly one $`s_*`$ at which $`R(s_*)=R_0(s_*)`$. The difference is positive below and negative above. The possible crossings given only $u,v$ are precisely

```math
\boxed{\frac{1-v}{u-1}<s_*<v.}
```

**Uniqueness.** Multiply the difference by $(1+s)^2$ to give $G(s)$. Polynomial division gives

$$
G'(s)=v-1-\mathbb E\frac{t(1-t^2)^2}{(t^2+s)^2}<0.
$$

The function starts at $u-1>0$ and tends to minus infinity. [The Lean proof](Record.lean) uses finite differences instead of derivatives.

**Lower endpoint.** Take $a=(1-v)/(u-1)$, so $`0<a<v<1`$. At $s=a$, Jensen's inequality for the reciprocal of $t+a/t$ gives

$$
R(a)\ge\frac1{v+au}=\frac1{1+a}.
$$

Equality would require $t+a/t=1+a$ at every visible frequency. The only possibilities are $a$ and 1, incompatible with the fixed second moment unless the line at 1 is the entire spectrum.

**Upper endpoint.** At $s=v$ one has the exact tangent identity

$$
\frac1{1+v}+\frac{(1-v)(t-v)}{v(1+v)^2}-\frac{t}{t^2+v}
=\frac{(t-v)^2((1-v)t+2v)}{v(1+v)^2(t^2+v)}.
$$

The right-hand side has strictly positive expectation, proving $`R(v)<R_0(v)`$.

## 4 · No narrower interval is possible without more information

[The residual construction](Tail.md) permits an atom at $H$ of any weight $p$ strictly between zero and the smaller of the two tail bounds. The other two atoms are then fixed by the moments. As $H$ grows the upper bound equals $(1-v^2)/(H^2-2vH+1)$.

To approach the lower endpoint put $s_0=(1+a)v-a$. It is the second moment of the unique law on $`\{a,1\}`$ with mean $v$, and $`v^2<s_0<1`$. Put $p=(1-s_0)/H^2$. The residual mean, inverse moment and second moment tend to $v,u,s_0$. The quadratic formula in [Tail](Tail.md) then gives limiting residual nodes $a,1$ with their prescribed weights. Their response agrees with the isolated value at $a$.

To approach the upper endpoint use $p=(1-v^2-1/H)/H^2$ for large $H$. The residual variance tends to zero and the mean to $v$. At every fixed $s>0$ the integrand is bounded and continuous, so $R(s)\to v/(v^2+s)$, which crosses the isolated value at $v$. No uniform convergence at zero is needed. In both sequences the sign on either side of the limiting crossing traps the finite crossing arbitrarily close.

For large fixed $H$ each weight between the two constructions is feasible. The residual nodes, weights and unique crossing vary continuously with $p$ by the quadratic formula and strict sign change. For any prescribed interior crossing choose $H$ large enough that the examples straddle it, then interpolate. The [open chain](Build.md) realizes every resulting law with at most three sites. Arbitrarily large couplings and arbitrarily small gaps are allowed in the limiting argument. A resource bound can narrow the answer.

## 5 · A refutable check with a finite record

If half the impulse response is integrated only to dimensionless time $L$, the omitted part has absolute value at most $e^{-\sqrt{s}L}/\sqrt{s}$ by normalization. The analytic reference can be subtracted exactly. Add instrument error, errors in $u,v,\omega$ and numerical integration error separately. To certify disagreement, every admissible interval and measured uncertainty must be accounted for.

At $u=2,v=0.8$ one must have $`0.2<s_*<0.8`$. The [calculation](response.txt) with two different chains gives crossings near 0.26987 and 0.30053. At $s=0.1$ and $s=0.9$ both signs can be distinguished in 35 bare time units in the noiseless simulation. A reliable negative difference below the lower endpoint, positive above the upper endpoint, or two distinct crossings would refute this model and protocol together. Possible failures include a broken centering symmetry, additional probe couplings, thermal populations or a nonlinear source.

### Context

The argument uses familiar tools from linear response and spectral sum rules. See [Taylor and Segal, equations (16)–(18)](https://arxiv.org/pdf/1502.03095#page=4) for a spin-boson sum rule and [Kehrein and Mielke, equation (5.10)](https://arxiv.org/pdf/cond-mat/9607160#page=30) for the inverse moment in a different normalization. The specific claims to review are the single crossing, its sharp two-reading interval and the finite constructions. No historical priority is asserted.
