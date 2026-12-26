# What does it cost to narrow an instrument?

**R211 · A condition on energy, equivalent to [the growth bound](Growth.md) in four dimensions**

Choose one interior time direction $e$ of [the reconstructed cone](Contacts.md). Use linear coordinates $t,X$ with time generator $H=H_e\ge0$, and write $E=p(e)$. Interior means $`\|p\|\le C E`$ on the spectrum. No choice of spatial inner product matters for the growth powers.

Take a real compact smooth pulse $f$ with nonzero integral. Use the convention

$$
f_R(t,X)=R^{5/2} f(Rt,RX),\qquad R\ge1 .
$$

It has a fixed time integral of the spatial $L^2$ norm. For a product pulse this keeps the spatial squared strength of the time-integrated drive fixed as both width and duration shrink. The power is a declared comparison convention. Changing the convention changes the numerical exponent below.

The weak excitation cost is

```math
K(R)=\|H^{1/2}F(f_R)\Omega\|^2
=R^{-3}\int E\,|\widehat f(p/R)|^2\,d\mu(p).
```

This is the energy in the linear response vector at unit squared amplitude. It is also the leading mean energy coefficient for a pulse $e^{i\lambda F(f_R)}\Omega$ if this vector is differentiable at zero in the form norm of $H$. Indeed the vacuum has zero energy, so squaring the first-order term gives the limit of mean energy divided by $\lambda^2$. The statement is per fixed $R$. It does not promise a uniform linear range, a finite-energy controller, or a bound on the energy of every outcome.

**Equivalence.** The following conditions are equivalent for a positive tempered spectrum in this cone.

```math
K(R)=o(R^2)
\qquad\Longleftrightarrow\qquad
M(R)=\mu\{E\le R\}=o(R^4).
```

For the forward direction, $|\widehat f|\ge b>0$ near zero. Choose a fixed $A>0$ large enough that $|\widehat f(p/(AR))|\ge b$ on $R/2\le E\le R$. Then

```math
\mu\{R/2\le E\le R\}\le 2 A^3 R^2 K(AR)/b^2=o(R^4).
```

Sum dyadically, using any prescribed small coefficient above a fixed threshold and finite mass below it. For the reverse direction split the integral at $E=R$. Below it the numerator is at most $`R\|\widehat f\|_\infty^2 M(R)=o(R^5)`$. On $`2^j R<E\le2^{j+1}R`$, the squared transform is bounded by $C_L 2^{-Lj}$ for any $L$. Use $M(S)\le\epsilon S^4$ for all $S\ge R$ once $R$ is large, and sum the resulting geometric series for $L>5$. Divide by $R^3$. This proves the claim for any such pulse and establishes independence of pulse shape at the level of the little-oh test.

## A stronger, physically familiar example

Suppose the time-zero fields exist and for every spatial smear $g$ the weak cost satisfies $`\|H^{1/2}F(0,g)\Omega\|^2\le C\|g\|_2^2`$. Then the cost of the spacetime smear above is **bounded** in $R$ by $`C(\int\|f(t,\cdot)\|_2dt)^2`$, by translation in time, the triangle inequality and the chosen normalization. Here time smearing is understood as a form-norm integral. Equivalently under suitable domains one may evaluate the time-zero cost as

```math
2\|H^{1/2}F(0,g)\Omega\|^2
=\langle\Omega,[F(0,g),[H,F(0,g)]]\Omega\rangle .
```

For a canonically normalized field with $\dot F=i[H,F]$ and $`[F(0,g),\dot F(0,g)]=i\|g\|_2^2 I`$ this gives $C=1/2$. Those commutators are extra dynamics. No canonical normalization has been inferred from the existence of an observer.

For an exact scale comparison, a homogeneous spectrum with $M(R)=M(1)R^\beta$ under simultaneous scaling of all momenta has $K(R)=K(1)R^{\beta-2}$. The ordinary massless scalar has $\beta=2$, its time derivative has $\beta=4$, and a constant density in the future cone also has $\beta=4$. The latter two have the same cost **power** and disagree on scalar symmetry. The strict subquadratic condition is a sufficient route. A sufficiently costly probe can measure derivatives of a perfectly covariant system. Excluding such probes from a generating set is a substantive assumption.

[Calculation](scaling.py) · [Numerical results](scaling.txt)
