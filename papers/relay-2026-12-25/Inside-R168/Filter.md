# How much endpoint contrast can survive at any tick?

**R168 · A uniform estimate for the noisy wire**

[Overview](README.md) · [Wire](Wire.md) · [Checks](Checks.md)

The reader may choose the best possible tick. A short time gives little opportunity to travel. A long time allows the response to spread. We show how to use both restrictions in the same bound, without choosing a time at which to switch estimates.

For the wire of length $d\ge2$ and independent pinching probability $`0<r\le1`$ per layer and site, put $\gamma=1-(1-r)^4$. The endpoint occupation contrast satisfies

```math
\boxed{\displaystyle
\sup_{t\in\mathbb Z_{\ge0}} (W^t E_{00})_{dd}
\ \le\ \min\left(1,\frac{C}{d\sqrt{\gamma}}\right)}
\tag{1}
```

for an absolute constant $C$. In particular at fixed positive noise the best contrast is of order $1/d$, since the eventual contrast is $1/(d+1)$. We do not assert a matching lower bound for all noise levels varying with $d$.

## 1. Inputs from the wire

The matrix units $E_{ij}$ are on the $(d+1)$-dimensional one-body space. Use the inner product $\langle X,Y\rangle=\mathrm{Tr}(X^\dagger Y)$. The [wire calculation](Wire.md) gives $W=KGK$ with $K=D+(1-r)^2(I-D)$, where $D$ keeps only the diagonal. We use the following properties.

* $W$ is self-adjoint with spectrum in $[0,1]$ as an operator on matrices. Separately, it maps positive semidefinite trace-one matrices to positive semidefinite trace-one matrices.
* Reflection of the wire interchanges $U=E_{00}$ and $V=E_{dd}$ and commutes with $W$. Each application moves either matrix index at most one position, since every matching is disjoint and $K$ only rescales entries. Hence $\langle V,W^k U\rangle=0$ for integers $`0\le k<d`$.
* For every positive semidefinite trace-one matrix $X$ the terminal row estimate is

$$
X_{dd}\le \frac2d+B\sqrt{\mathcal E(X)},\qquad
\mathcal E(X)=\langle X,(I-W)X\rangle .
\tag{2}
$$

Here $z=1/[4(d-1)]$ and for any integer $1\le h\le d-1$ we may use

$$
B=4\left(4\sqrt d+\sqrt{1+1/z}
             +\sqrt{2(h-1)/z}\right)+\frac{1}{\sqrt{hz\gamma}} .
\tag{3}
$$

The distinction between nonnegative spectrum and preservation of state positivity matters. The first gives scalar moment comparisons. The second lets us apply (2) throughout the evolution. There is no assumption that $W$ has nonnegative entries in the basis of matrix units.

## 2. Bound the return to one endpoint

Let $a_n=\langle V,W^n V\rangle$. The finite spectral theorem writes $`a_n=\int_0^1 x^n\,d\mu(x)`$ for a probability measure $\mu$ because $`\|V\|_F=1`$. By reflection this is also the spectral measure at $U$. Apply (2) to $X=W^n V$ and observe

```math
\mathcal E(W^n V)=a_{2n}-a_{2n+1}
=\int x^{2n}(1-x)\,d\mu(x)
\le a_n-a_{n+1}.
```

For $`b_n=(a_n-2/d)_+`$ this implies $b_n^2\le B^2(a_n-a_{n+1})$. While $b_{n+1}>0$, monotonicity gives

$$
\frac1{b_{n+1}}-\frac1{b_n}
=\frac{b_n-b_{n+1}}{b_nb_{n+1}}\ge\frac1{B^2}.
$$

Once $b_n=0$ it stays zero. Therefore

$$
a_n\le 2/d+B^2/n\qquad(n\ge1).
\tag{4}
$$

We also need a bound on the amount of spectral weight near 1. The polynomial $J_n(x)=n^{-1}\sum_{j=0}^{n-1}x^j$ satisfies, for $0\le x\le1$,

$$
J_n(x)\ge (1-e^{-1})\min\left(1,\frac1{n(1-x)}\right).
$$

This follows from $x^n\le e^{-n(1-x)}$ and concavity of $1-e^{-u}$ on $0\le u\le1$. At $x=1$ all such minima below have value one. Squaring and integrating gives

```math
\begin{aligned}
\int\min\left(1,\frac1{n^2(1-x)^2}\right)d\mu(x)
&\le \frac{1}{(1-e^{-1})^2 n^2}
       \sum_{i,j=0}^{n-1} a_{i+j}\\
&\le \frac{2/d+n^{-2}+3B^2/n}{(1-e^{-1})^2}.
\end{aligned}
\tag{5}
```

For the last inequality use $a_0=1$ and (4). At $\max(i,j)=l\ge1$ there are $2l+1$ terms with $1/(i+j)\le1/l$, contributing at most 3 before division by $n^2$.

## 3. A polynomial too short to reach the other end

Assume $t\ge d\ge4$, write $t=4n+j$ with $0\le j<4$, and let $k_0=\lfloor d/4\rfloor$. Thus $1\le k_0\le n$. For $x=(1+\cos\theta)/2$ with $0\le\theta\le\pi$,

$$
x^n=\cos^{2n}(\theta/2)
    =\sum_{k=-n}^n p_k e^{ik\theta},\qquad
p_k=4^{-n}\binom{2n}{n+k}.
$$

Keep just $`|k|<k_0`$ to form $P(x)$. Pairing opposite frequencies gives cosines of integer multiples of $\theta$, hence a polynomial in $2x-1$ of degree at most $k_0-1$. In particular

```math
Q(x)=x^jP(x)^4,\qquad
\deg Q\le j+4(k_0-1)\le4k_0-1<d.
```

Consequently $\langle V,Q(W)U\rangle=0$ exactly.

We need an approximation that becomes better away from $x=1$. Set $m_n(x)=\min(1,[n(1-x)]^{-1/2})$. We claim

$$
|P(x)|,\ x^n\ \le 2m_n(x),\qquad
|x^n-P(x)|\le 2 e^{-k_0^2/(2n)}m_n(x).
\tag{6}
$$

First, the positive-index coefficients decrease and

$$
p_0=\prod_{i=1}^n(1-1/(2i))\le (n+1)^{-1/2},\qquad
\frac{p_k}{p_0}
=\prod_{i=1}^k\left(1-\frac{2i-1}{n+i}\right)
\le e^{-k^2/(2n)}\quad(0\le k\le n).
$$

The first bound uses $\sum_{i=1}^n 1/i\ge\log(n+1)$, and the second uses $n+i\le2n$. For $0\le l\le m\le n$ and $\theta>0$, multiplying a partial sum by $1-e^{i\theta}$ and summing the coefficient differences gives

$$
\left|\sum_{k=l}^m p_k e^{ik\theta}\right|
\le \frac{p_l}{\sin(\theta/2)}=\frac{p_l}{\sqrt{1-x}} .
$$

The same holds with the sign of $\theta$ reversed. Split at zero and use $p_0$ for the full or truncated series, or $p_{k_0}$ for the two omitted tails. These estimates give the inverse-square-root terms in (6). The full and truncated series are also bounded by one by summing the coefficients.

For the remaining tail bound let $H$ have probabilities $p_k$. Its exponential moment is $\mathbb E e^{uH}=\cosh^{2n}(u/2)\le e^{nu^2/4}$ by $\log\cosh v\le v^2/2$. Applying Markov's inequality with $u=2k_0/n$ to both tails gives $\Pr(|H|\ge k_0)\le2 e^{-k_0^2/n}$. This also covers $\theta=0$ and proves (6).

Taking four factors is useful because the resulting error is integrable against the return estimate (5). Factor the difference of fourth powers and apply (6) to obtain

$$
|x^t-Q(x)|\le
64 e^{-k_0^2/(2n)}\min\left(1,\frac1{n^2(1-x)^2}\right).
\tag{7}
$$

## 4. Combine travel and spreading

For any real function $F$ on the spectrum, Cauchy–Schwarz on the spectral projections gives

```math
|\langle V,F(W)U\rangle|
\le\sqrt{\langle V,|F|(W)V\rangle\langle U,|F|(W)U\rangle}
=\int|F(x)|\,d\mu(x).
```

Use $F(x)=x^t-Q(x)$, the vanishing of the polynomial contribution, (7) and (5). We get a bound at each tick $t\ge d\ge4$,

```math
0\le (W^t E_{00})_{dd}\le
\frac{64}{(1-e^{-1})^2}e^{-k_0^2/(2n)}
\left(\frac2d+\frac1{n^2}+\frac{3B^2}{n}\right).
\tag{8}
```

Earlier ticks give zero. Since $B\ge1$ and $n\ge1$, the last two terms are at most $4B^2/n$. The elementary bound $u e^{-u}\le 1/e$ gives $n^{-1} e^{-k_0^2/(2n)}\le2/(e k_0^2)$. With $k_0\ge d/7$ this proves a uniform bound by an absolute constant times $1/d+B^2/d^2$.

When $\gamma^{-1/2}\le d-1$ choose $h=\lceil\gamma^{-1/2}\rceil$. Then (3) gives $`B\le38\sqrt d\,\gamma^{-1/4}`$ using $h-1<\gamma^{-1/2}$ and $z^{-1}=4(d-1)$. Substitution proves (1). If $\gamma^{-1/2}>d-1$, then $d\sqrt\gamma<2$, so the trivial bound one suffices after adjusting the constant. The same trivial bound handles $d=2,3$. At $r=0$ the use of $\gamma^{-1/2}$ is inapplicable and (1) makes no small-contrast claim.

For completeness, at $r>0$ any fixed matrix $X$ must be diagonal since the first $K$ contracts every nonzero off-diagonal part strictly and the other factors are contractions. Then $`\|GX\|_F=\|X\|_F`$ by equality throughout the chain of contractions. In this wire $G$ is a convex mixture of isometric conjugations including the identity and each individual edge reflection with positive probability. Equality of the norm of the mean with the common norm forces all images to coincide. The identity image is $X$, so $X$ commutes with each reflection. Each reflection has a nonzero off-diagonal pair entry, forcing equality of the two neighboring diagonal values. Thus the fixed space consists of scalars. Since $W$ has spectrum in $[0,1]$, its powers converge to the orthogonal projection onto that space, giving the lower bound $1/(d+1)$ on the supremum.

The constants here prioritize a uniform estimate over accurate finite-size predictions. The finite examples in [Wire](Wire.md) use the channel directly. The spectral approach has precedents in [Peyre's discussion of Carne's bound for reversible chains](https://www.normalesup.org/~rpeyre/pro/rech/carne.pdf). The broader passage from return estimates to spatial decay is studied for analytic operator families by [Coulhon and Sikora](https://arxiv.org/abs/math/0609429). The proof above uses only finite matrices, the stated wire estimate and elementary polynomial bounds.
