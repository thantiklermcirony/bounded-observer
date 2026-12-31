# A finite information inequality with no spatial metric

[Result](Main.md) · [Quantitative refinement](Depth.md) · [Matrix checks](orbit.py) · [Precedents](Context.md)

The idea is to test the same device against a family of reweighted laws. Nobody has to build a second apparatus. Each uniformly mixed input leaves an exact symmetry of the output density matrix. If that symmetry is carried by only a few sites, a small change of the reference probabilities cannot remove it cheaply. Counting the surviving symmetries limits how far the probabilities can be reweighted.

## 1 · Inequality

Let $q$ be a strictly positive reference law on $d$ symbols, $A(y)=-\log q^{\otimes N}(y)$ and $`P=\Pr_Q\{A/N\le a\}>0`$. Use $A$ also for the diagonal observable with identity on private output. Let $J$ be any subset of input ports, each with its transported algebra supported inside $S_i$. Each $S_i$ contains at most $L$ measured ports. Suppose each **site**, private or measured, appears in at most $B$ of these sets, taking $B$ an integer. No layout or gate assumption is needed for this inequality beyond the unitary and supports.

Define for $0<\lambda<1$, $\alpha=1-\lambda$, $\beta\ge1$, $g=\log(q_{\max}/q_{\min})$,
$$
 \Delta=R-\log d+a+\frac{\log(1/P)}{N\lambda},
 \qquad C=2e^{\lambda Lg}(\beta/\alpha)^2 d^{(\beta/\alpha-1)L}.
$$
Write $q_{\beta,j}=q_j^\beta/\sum_k q_k^\beta$. For $x\ge0$ set $z=\min(x,1-d^{-2})$ and $G_d(x)=h(z)+z\log(d^2-1)$, with $h$ binary entropy in nats. This is concave and nondecreasing.

Then
$$
 \boxed{\frac{|J|}{N}\log d\le R+H(q_\beta)+G_d(C B\Delta).}
$$
[Depth](Depth.md) gives a smaller term for growing cones. All probabilities on the left of the test are ordinary readout probabilities. The reweighting below is an analytical device.

## 2 · Concentrate the test without measuring inside the circuit

Write $\sigma$ for the actual final density, $\tau=q^{\otimes N}\otimes I/m$ for the diagonal reference, and $\tau_s$ for the reference with port law $q_s$. Put

```math
 F=e^{-\lambda A/2},\qquad z_\lambda=\mathrm{tr}\,\sigma F^2,\qquad
 \omega=F\sigma F/z_\lambda .
```

The launch implies $\sigma\le d^{-N}I$. Hence $\omega\le d^{-N}e^{-\lambda A}/z_\lambda$. By operator monotonicity of log, taking a positive regularization for a singular state,
$$
 D(\omega\Vert\tau)\le N(R-\log d)-\log z_\lambda
                   +(1-\lambda)\mathrm{tr}(\omega A).
$$
The derivative of $\log z_\lambda$ is $-\mathrm{tr}(\omega A)$ and the second derivative is a variance. Convexity and $z_0=1$ give $\mathrm{tr}(\omega A)\le-\log z_\lambda/\lambda$. Since $z_\lambda\ge P e^{-\lambda N a}$, we obtain
$$
 0\le D(\omega\Vert\tau)\le N(R-\log d)-\lambda^{-1}\log z_\lambda\le N\Delta .
$$
This is why nonvanishing probability of passing the test suffices. There is no additive penalty proportional to the entire error probability.

Set $D_i=D(\omega_{S_i}\Vert\tau_{S_i})$. Then $\sum_{i\in J}D_i\le B N\Delta$. Indeed pad the cover by singleton sets until every site occurs $B$ times. The log reference terms add exactly since $\tau$ is a product. For each marginal expand entropy in site order by the chain rule. Conditioning on all earlier sites can only reduce each quantum conditional entropy by strong subadditivity. Summing yields the bound for the padded family, then drop the nonnegative padding terms.

## 3 · Transport the input symmetry

Let $T_i$ be the uniform average of conjugations by the $d^2$ generalized shift and phase operators on input $i$, transported through the device. At launch this map replaces the port by $I/d$ independently of its complement. The maps commute, are orthogonal projections for the Hilbert–Schmidt inner product and fix $\sigma$. Every conjugating unitary $V$ acts within $S=S_i$.

For a density $\rho$ on $S$ write

```math
 e_i(\rho)=\|(I-T_i)\sqrt{\rho}\|_2^2
     =\tfrac12\mathrm{avg}_V\|[\sqrt{\rho},V]\|_2^2,
```

with Hilbert–Schmidt norm. Let $`e_i(s)=e_i((\tau_s)_S)`$. The same number is obtained on the full product reference since the unused tensor factor has trace one.

A filtered state need not retain the original symmetry. To recover it, undo the filter only on $S$. The operator

```math
 X=F_S^{-1}\omega_S F_S^{-1}
   = z_\lambda^{-1}\mathrm{Tr}_{S^c}
       [(I\otimes F_{S^c})\sigma(I\otimes F_{S^c})]
```

commutes with every $V$. Thus so does its positive square root.

Put $Y=F_S^{-1}\sqrt{\omega_S}$, $Z=F_S^{-1}\sqrt{\tau_S}$. Then $\sqrt{YY^\dagger}=\sqrt X$ and $`Z/\|Z\|_2=\sqrt{(\tau_\alpha)_S}`$. The squared distance of $Z$ to the fixed space is at most

```math
 \|Z-\sqrt{YY^\dagger}\|_2^2
 \le 2\|Z-Y\|_2^2
 \le 2\|F_S^{-1}\|_\infty^2 D_i .
```

For the middle inequality apply the absolute-value function to the Hermitian block matrices with off-diagonal entries $Y,Y^\dagger$ and $Z,Z^\dagger$. Scalar absolute value is 1-Lipschitz, hence the same holds in Hilbert–Schmidt norm by expanding in the two eigenbases with squared overlaps as weights. Keep only the upper diagonal block of the difference of the absolute values. For the last inequality expand in eigenbases again and use $x\log(x/y)-x+y\ge(\sqrt x-\sqrt y)^2$.

If $S$ contains $l$ ports, $`\|Z\|_2^2=(\sum_j q_j^\alpha)^l`$ and $`\|F_S^{-1}\|_\infty^2=q_{\min}^{-\lambda l}`$. Since $\sum_j q_j^\alpha\ge q_{\max}^{-\lambda}$,
$$
 e_i(\alpha)\le2 e^{\lambda L g}D_i .
$$

## 4 · Vary the reference

Let $`u=(\tau_\alpha)_S`$, $b=\beta/\alpha\ge1$. In the eigenbasis of $u$ the squared entries of the commutator with $\sqrt u$ contain the factors $(\sqrt x-\sqrt y)^2$. For $`\sqrt{u^b/\mathrm{tr}\,u^b}`$ use the derivative of $t^b$ on the two square roots. The ratio of factors for distinct eigenvalues is bounded by

```math
 b^2\max(x,y)^{b-1}/\mathrm{tr}\,u^b
 \le b^2d^{(b-1)L}.
```

The private uniform factor cancels exactly. On the measured factor the numerator before $b^2$ is at most one, and the denominator is at least $d^{-(b-1)l}$ by convexity. Thus $e_i(\beta)\le C D_i$.

## 5 · Count the entropy of the symmetries

The entropy increase $S(T_i\tau_\beta)-S(\tau_\beta)$ is the Holevo information of the uniformly conjugated ensemble. Purify each member using the Hilbert–Schmidt unit vector represented by $V\sqrt{\tau_\beta}V^\dagger$. Discarding the purifying part can only reduce the information. The mixture of those vectors' projectors has rank at most $d^2$. Its top eigenvalue is at least the squared length of the mean vector, $1-e_i(\beta)$, by positivity of covariance. Its entropy is therefore at most $G_d(e_i(\beta))$.

Apply the twirls in $J$ one after another. The gain for a later twirl cannot increase since every earlier twirl commutes with each conjugation of the later one. The later ensemble is the original one passed through a common channel. Summing and padding by zeros up to $N$ terms gives by concavity

```math
 S\!\left((\prod_{i\in J}T_i)(\tau_\beta)\right)-S(\tau_\beta)
 \le N G_d\!\left(\frac1N\sum_{i\in J} e_i(\beta)\right)
 \le N G_d(C B\Delta).
```

Here the product denotes composition. Conjugating the final density back to the input side shows a maximally mixed independent factor on $|J|$ ports. The final entropy is at least $|J|\log d$. The initial reference entropy was $NH(q_\beta)+\log m$. This proves the inequality.

The proof assumes standard finite quantum mechanics, including strong subadditivity and data processing. [Numerical checks](orbit.txt) stress the filtered state and the entropy bounds. They cannot verify the general operator argument.
