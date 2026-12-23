# A static response fixes what a timed probe can see

## 1. Model and conservation law

Use the two active visible qubits of [R43, pp. 2–4](../../R43/Paper.tex), its common data term already cancelled and no extra hidden Hamiltonian. Retain its $B$ but change the field. Write

$$
B=\tfrac12[Z_1(S+T)+Z_2(S-T)],\qquad H=B/2+gX_1,\qquad
C=(ST+TS)/2,\qquad U=(I-C)/2.
$$

Here $S,T$ are finite Hermitian involutions. $C$ commutes with both and has spectrum in $[-1,1]$. Thus $0\le U\le I$. Let $E$ average its eigenvalues $u$ with hidden multiplicities divided by dimension. Assume $EC=0$ as in R42 with maximally mixed hidden state. Then $Eu=1/2$. R43 with its **original** opposite fields, resonant duration, aligned input and fresh maximally mixed memory gives

$$p=\Pr(\text{two flips})=E(1-C^2)=4E[u(1-u)],\qquad 4\mathrm{Var}(u)=1-p.$$

Every sector projector of $U$ commutes with $H$ and all visible operations. Coupling to a bath through visible operators preserves every sector probability because the projector tensored with bath identity commutes with the enlarged generator. Visible trace-preserving operations have the same property by Kraus completeness. Conditioning on an outcome can change a posterior sector probability.

## 2. Two explicit preparations

Put $a=1/4+g^2$. Since $B^2=I$,

$$H^2=aI+gD,\qquad D=X_1 Z_2(S-T)/2,\qquad D^2=U.$$

In each sector, $D$ has equal positive and negative multiplicities when $u>0$ by conjugation with $Z_1$. Conjugation by $Y_1X_2$ negates $H$ and preserves $D$. Therefore the normalized sector partition function at $\beta>0$ and its polarization are

```math
f(u)=\tfrac12\sum_{\pm}\cosh\!\big(\beta\sqrt{a\pm g\sqrt u}\big),\quad
G(u)=\partial_g f(u)/\beta,\quad h(u)=G(u)/f(u).
```

The formula also covers $u=0$ and zero energy by continuity. Differentiating the trace exponential by its series and cyclicity gives $h=-\langle X_1\rangle_u$. At $g=0$ all $f$ agree, so the global Gibbs weights are just the normalized ranks. Compare two preparations, each Gibbs within a sector.

1. Fixed weights retain those ranks as the field changes. Their polarization is $m_F=Eh$.
2. Global Gibbs weights are tilted by $f/Ef$. Their polarization is $m_G=EG/Ef$.

These are assumptions on states. Conservation alone gives no convergence theorem. No bath acting solely through the visible sites can perform the second reweighting starting at the first distribution when $f$ varies across occupied sectors.

## 3. Opposite extremizers at every positive field

For $g,\beta>0$ let $t_k=(\pi(2k+1)/(2\beta))^2$ for $k\ge0$. Factor the sum of two hyperbolic cosines into a product at the half-sum and half-difference of their arguments. The squared half-sum and half-difference divided by $\beta^2$ add to $a$ and multiply to $g^2u/4$. The product for $\cosh$ gives

```math
f(u)=\cosh(\beta\sqrt a)\prod_{k\ge0}(1+c_k u),\quad
c_k=\frac{g^2}{4t_k(t_k+a)},\qquad
h(u)=h(0)+\sum_k\frac{c'_k}{\beta}\frac{u}{1+c_k u}.
```

For completeness, the even-degree polynomials $[(1+z/n)^n+(1-z/n)^n]/2$ converge to $\cosh z$. Their zero pairs are $\pm i n\tan((2k+1)\pi/(2n))$, $`0\le k<n/2`$. Factoring with constant term one and using $n\tan x\ge nx$ for these angles gives the product $\prod_{k\ge0}(1+4z^2/[\pi^2(2k+1)^2])$ by summable bounds on compact sets. The $c_k$ and their field derivatives are $O((k+1)^{-4})$ on bounded field intervals. Termwise differentiation is justified. Each $`c'_k`$ is strictly positive.

It follows that $h$ is increasing and strictly concave, with positive third derivative in $u$. The chord and Jensen bounds give

$$[h(0)+h(1)]/2\ \le\ m_F\ \le\ h(1/2).$$

For the global case put $P_k=\prod_{j\ne k}(1+c_j u)$ and $x_k=E[uP_k]/EP_k$. In the series for $m_G$ replace $u/(1+c_ku)$ by $x_k/(1+c_kx_k)$. The covariance of $u$ with strictly increasing $P_k$ is nonnegative by averaging the product of their differences on two independent draws. Also

$$x_k\ge 1/2,\qquad
\frac{x_k}{1-x_k}=\frac{E[uP_k]}{E[(1-u)P_k]}\le\frac{P_k(1)}{P_k(0)}.$$

The upper bound uses $Eu=1/2$ and is attained by equal mass at 0 and 1. Hence

$$h(1/2)\ \le\ m_G\ \le\ [G(0)+G(1)]/[f(0)+f(1)].$$

Equality at the shared value $h(1/2)$ requires $u=1/2$ everywhere, equivalently $ST=-TS$. The other extrema require $`u\in\{0,1\}`$, equivalently $ST=TS$ since the unitary $ST$ then has real spectrum. These statements identify algebraic relations. Inferring physical site count also needs R42's interaction restrictions.

## 4. Sharp bounds from one polarization

Fix $p\in[0,1]$ and let $w=1/(2-p)$. The following laws share $Eu=1/2$ and $Eu^2=1/2-p/4$.

$$L_p=(1-w)\delta_0+w\delta_{1-p/2},\qquad
R_p=w\delta_{p/2}+(1-w)\delta_1.$$

For either prescription $j$, write $m_j(\nu)$ for its polarization evaluated at a law $\nu$. Then

$$m_j(L_p)\ \le\ m_j(\nu)\ \le\ m_j(R_p).$$

The fixed-weight bound holds for all positive $\beta,g$. The following global proof assumes $\beta g\le4$.

For fixed weights interpolate $h$ by the quadratic matching its value at 0 and its value and derivative at $b=1-p/2$. The remainder at $u$ is $h'''(\xi)u(u-b)^2/6\ge0$ by repeated Rolle. Interpolating at $1$ and twice at $p/2$ gives the reverse sign. The quadratic expectations use only the fixed moments. This proves the bounds.

For global weights put $m=m_G(\nu)$ and $q=G-mf$. Then $Eq=0$. With $F(s)=\cosh(\beta\sqrt s)$,

$$ f(u)=\sum_{n\ge0} b_n u^n,\qquad b_n=g^{2n}F^{(2n)}(a)/(2n)!.$$

All derivatives of $F$ are positive for $s>0$ by its entire series. Hence $g b_n'>2n b_n$ for $g>0$. For $n\ge2$ the coefficients $b_n'/\beta-m b_n$ are positive because $m\le1$ and $\beta g\le4$. Thus $q''$ and $q'''$ are positive. The same interpolation sandwiches zero between the two expectations of $q$. Dividing each by its positive mean $f$ proves the ratio bounds.

Both bounding curves increase strictly in $p$ for fixed weights and decrease strictly for global weights. Indeed on either two-point family, moving the interior node toward the mean reduces the expectation of any strictly convex function by the chord inequality. Apply this to $-h$ or to $q$ chosen at the previous global ratio. This justifies bisection with measurement intervals in [check.py](check.py). Mixtures of the two laws with the same moments realize all intermediate polarizations by continuity. Sharpness is over probability laws. For tracial finite matrices arbitrary real weights are limits of rational ones. A two-dimensional block with $S=Z$, $T=(1-2u)Z+2\sqrt{u(1-u)}X$ realizes each node. Rational node approximations in the extremizers retain the mean exactly.

## 5. Negentropy and a dynamical cross-check

Since the states have identical normalized blocks, their quantum relative entropy in nats is the classical one between sector weights,

```math
D(\rho_F\Vert\rho_G)=\log Ef-E\log f
=\beta\int_0^g(m_G-m_F)\,ds.
```

It equals $\beta$ times the excess of $\langle H\rangle-S/\beta$ in the fixed-weight state by substituting the Gibbs logarithm. This is a free-energy difference. Actual extractable work depends on the allowed controls.

Write $A=F''(1/4)/(2F(1/4))=\beta^2/2-\beta\tanh(\beta/2)$. The expansion $f(u)/f(0)=1+Ag^2u+O(g^4)$ gives

$$
D=\tfrac12 A^2g^4\mathrm{Var}(u)+O(g^6)
=\frac{A^2g^4}{8}(1-p)+O(g^6),\qquad
p=1-\frac{\beta(m_G-m_F)'''(0)}{3A^2}.
$$

The prime here differentiates in field. The small-field prediction requires both preparations or a calibrated model for the unavailable one. The one-polarization bounds in section 4 require only one.

## 6. What an exact response curve identifies

With the field on site 2 instead, $U$ is replaced by $I-U$. Under either prescription, the two positive response slopes at zero add to $\beta+2\tanh(\beta/2)$, from the series above. This is strictly increasing, so thermal scale can be calibrated in the fixed energy units. At $Eu=1/2$ either slope is half the sum.

For global weights, integrate $\beta m_G$ to recover $\log Ef$ from its known zero-field value. In the series of section 4 the coefficient of $g^{2n}$ first contains $Eu^n$ with nonzero multiplier $F^{(2n)}(1/4)/(2n)!$. Subtract the already determined lower moments.

For fixed weights, integrate $\beta m_F$ instead to recover $E\log f$. Expanding the product of section 3 shows that the corresponding multiplier is
$$
\frac{(-1)^{n-1}}{n}\sum_k[4t_k(t_k+1/4)]^{-n},\qquad n\ge1,
$$
also nonzero. Both expansions converge locally around zero. The moments uniquely determine the finite central law, since polynomial interpolation on the union of two candidate supports isolates each atom.

The laws $\tfrac13\delta_0+\tfrac23\delta_{3/4}$ and $\tfrac13\delta_1+\tfrac23\delta_{1/4}$ give the same distribution of $4u(1-u)$, hence the same repeated R43 double-flip histories. Their polarizations differ as shown in [results.txt](results.txt). Neither reconstruction fixes hidden coordinates, invisible multiplicities or all possible extra hidden generators. Higher derivatives may be poorly conditioned. This is an exact identification theorem under specified thermal and interaction assumptions.
