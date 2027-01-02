# What finite precision can buy

**Bounded Observer R587 · Deterministic bounds**  
[Measured graph](Graph.md) · [Numerical examples](precision.py) · [Results](precision.txt) · [Supporting algebra](Signal.lean) · [Axioms](Signal-log.txt)

## 1. Exact finite settings

For complete rank-one labels, $D=2^n$. Use the two-delay grid $T$ in [Split](Split.md). The ordinary product mean of $Z_i$ before and after a single wait is the normalized trace overlap of $Z_i$ and its translate. Differences of sample times give all Gram entries of the translated signs, by using a positive wait of the absolute difference. A negative difference gives the same real value. Take a basis of their real span from $T$. Include one further shift by each of the two delays in the overlap tests. The Gram data determine the two shifts on this span. Their joint complex eigenphases identify the real frequencies uniquely since the delay ratio is irrational. This argument assumes exact reals and compatible dynamics. There is no uniform bound on the frequency search or on sensitivity to errors without additional information.

For each midpoint projection $P$ of [Graph](Graph.md), gather the four signed means for independent wait pairs in $T\times T$. This supplies the bilinear form between backward and forward translates on two spanning lists. In the reconstructed representation the backward translates use the inverses of the two shifts. Thus the continuously generated return and both Taylor coefficients are determined by finitely many exact settings. This is an identifiability statement. It does not provide exact expectations from finitely many specimens.

## 2. A direct noisy test at two elapsed times

Choose units so that the operator norm of $H$ after subtracting a scalar is at most one. An upper bound in clock units is required here. Denote Taylor coefficients by $a=[t^4]E$, $b=[t^6]E$. The commutator norm on normalized Hilbert–Schmidt space is at most two. By convolution of the two exponential series and evenness, for $t>0$

$$
 |E(t)-a t^4-b t^6|\le R(t)=e^{4t}(4t)^8/8!.
$$

Given absolute errors $\epsilon_t$ on the four-setting contrasts, set $Y_t=\widehat E(t)/t^4$ and $q_t=(R(t)+\epsilon_t)/t^4$. With waits $h$ and $2h$ estimate

$$
 \hat a=(4Y_h-Y_{2h})/3,\qquad \hat b=(Y_{2h}-Y_h)/(3h^2).
$$

Absolute error radii are $(4q_h+q_{2h})/3$ and $(q_h+q_{2h})/(3h^2)$. A strictly positive lower endpoint for $a$, or exclusion of zero for $b$, certifies an edge under the error model. A strictly negative upper endpoint for $a$ contradicts the premises or the error bounds. Intervals including zero do not establish a missing edge.

For $N$ independent samples of a sign product per setting at each time, a simultaneous bound for the eight settings of one pair at error probability $\delta$ is $\epsilon_t=4\sqrt{2\log(16/\delta)/N}$ by Hoeffding and a union bound. Add bounded systematic errors separately. Allocate error across pairs before testing the whole graph. The powers of $h$ can make this prohibitive. The [numerical illustrations](precision.txt) use synthetic absolute errors, not achieved instrument precision.

## 3. Small unresolved coefficients bound a physical quantity

Suppose intervals imply $0\le a\le A$ and $|b|\le B_0$. Let $X(t)=U t^2+W t^3+T t^4+\cdots$ be the projected operator in [Graph](Graph.md). Then

```math
 \|C\|_2=\sqrt a,\quad b=2\langle U,T\rangle-\|W\|_2^2,\quad \|T\|_2\le 2^4/4!=2/3 .
```

So $`\|W\|_2\le\sqrt{B_0+4\sqrt A/3}`$. The nested commutator $[F_j,[V,F_i]]$ has coefficient $a_i(s)a_j(s^i)B(s)$ plus the corresponding coefficient of $C$ times $V(s^{ij})-V(s^j)$, whose magnitude as a multiplier is at most two. The other term $[V,C]$ has norm at most $`2\|C\|_2`$. With both flip magnitudes bounded below by $\mu>0$ throughout,

```math
 \boxed{\|B\|_{\rm rms}\le
 \mu^{-2}\left[3\sqrt{B_0+4\sqrt A/3}+4\sqrt A\right].}
```

Thus an unresolved edge can still be assigned a bound on its route disagreement and mixed diagonal energy. A device with arbitrarily weak flips can conceal a substantial diagonal effect. No graph-wide stability result for the phase reduction follows from this estimate.
