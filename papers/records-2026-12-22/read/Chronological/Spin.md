[All studies](../../ORDER.md) · [Original source](../../collection/Chronological/Spin.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A spin that reaches the finite-memory exponent

[Guide](README.md) · [Lower bound](Pass.md) · [Growing dimensions](Growth.md) · [Computation](../../collection/Chronological/spin.py) · [Output](../../collection/Chronological/spin.txt)

Take $d=n+1$ and represent a spin $n/2$ by the symmetric subspace of $n$ two-level factors. It has exactly $n+1$ dimensions, with one normalized basis vector for each number of spin-up results in a fixed direction. All operations below preserve that subspace. The product notation computes the one-spin probabilities. It does not supply $2^n$ addressable states.

## 1. Signal and action

Use the unit relative windows from [the linear qubit](../Finite-Memory/Meter.md), physical length scale $L$ and $\mathcal A=R^2/(\Gamma\hbar)$ where $\Gamma=4\pi G_{\rm N}$. Put $s=u/L$. Let $C(s)=L c(Ls)$ equal $\Delta=q\sqrt{\hbar\mathcal A}$ on $(1,2)$, $-\Delta$ on $(3,4)$ and zero elsewhere. The alternative reverses both. Let $h$ rise linearly from zero to one in $(0,1)$, remain one during the write and fall linearly to zero in $(2,3)$. Thus $B=J(h)$, with the smear pulled back to $u$, is Gaussian under either sign with mean $\pm\Delta$ and variance $\hbar G/(4\pi)$, $G=9\log3-8\log2$. The same smear and its radiation formula were derived in [chapter 15](../Finite-Memory/Meter.md).

Start all factors up along $z$ and apply
$$
 U=\exp[-i b J_y B],\qquad J_y=\tfrac12\sum_{\ell=1}^n\sigma_y^{(\ell)},\qquad
 b=\frac{\pi}{2\Delta}.
$$
This is a single allowed gate. Conditioned on the field coordinate, the angle is $\pm\pi/2+\delta$, where $\delta$ is centered Gaussian with

```math
 \mathrm{Var}\,\delta=B_0/\mathcal A,\qquad B_0=\pi G/(16q^2).
```

Read the sign of $J_x$ and randomize an exact tie. In the symmetric subspace this is a binary diagonal effect. The conditional probability of an incorrect result on any one factor is $p=\sin^2(\delta/2)$. The factors share the same random angle. Treating their unconditional errors as independent would give the wrong coefficient.

## 2. Error

Put $k=\lfloor d/2\rfloor$. The majority error conditioned on $\delta$ is
$$
 f_k(p)=\sum_{j=k}^{2k-1}\binom{2k-1}{j}p^j(1-p)^{2k-1-j}.
$$
This is immediate for odd $n=2k-1$. For even $n=2k$, discard one uniformly random result. A tie before removal becomes a fair coin and a strict majority stays a majority. Thus the error is identical. The leading coefficient as $p\to0$ is $\binom{2k-1}{k}$ times $p^k$. Since $p\le\delta^2/4$ and the polynomial is bounded by a fixed multiple of $p^k$, dominated convergence with the standard normal $Z$ gives

```math
 \boxed{\displaystyle
 \lim_{\mathcal A\to\infty}\mathcal A^k\epsilon_{\rm spin}
 =\binom{2k-1}{k}(2k-1)!!\,(B_0/4)^k.}
```

We used $\mathbb E Z^{2k}=(2k-1)!!$, by integration by parts. Combining with [Pass](Pass.md) proves the exact exponent of the optimal finite-dimensional reader in this access class. The leading coefficient displayed is for this design.

## 3. Charge the outgoing radiation

The input spin has $\langle J_y\rangle=0$, $\langle J_y^2\rangle=n/4$. Each $J_y$ sector displaces the current by $\hbar b J_y h'(u)/2$. The cross term vanishes after the unconditional trace. The normalized optical equation $-y''=P/(\mathcal A y)$ for the radius fraction uses $P=L^2 j_{\rm out}/\hbar$. Its forcing coefficient $P/\mathcal A$ equals
$$
 (v,q^2,v,q^2,0),\qquad v=\frac{\pi^2 n}{64q^2\mathcal A^2}
$$
on the five successive unit intervals. The input alone omits both $v$ terms. At a hypothetical first crossing of $y=1/2$ the loss from the unit initial value is bounded by $2(5q^2+7v)$ by double integration. Hence $5q^2+7v<1/4$ suffices to stay above the floor for both tests. The preparation and outgoing profiles are charged on separate sections. The spin is treated as a degenerate memory with a supplied coupling. This does not pay for its manufacture, clock or control hardware in the metric.

## 4. Finite numbers

At $q=0.2$, the independently [checked examples](../../collection/Chronological/spin.txt) give the following unconditional errors.

| Reader dimension | Area 1,000 | Area 10,000 | Error reduction |
|---|---:|---:|---:|
| 2 or 3 | 0.00530055 | 0.00053260 | 9.95 times |
| 4 or 5 | 0.00024671 | 0.00000255 | 96.88 times |
| 6 or 7 | 0.00002070 | 0.0000000225 | 920.52 times |
| 8 or 9 | 0.00000249 | 0.000000000291 | 8,538.40 times |

Equal errors within a pair come from this tie rule. The two members consume slightly different amounts of outgoing radiation. The theorem establishes a shared exponent for every such pair of optimal readers, without asserting identical finite optima.
