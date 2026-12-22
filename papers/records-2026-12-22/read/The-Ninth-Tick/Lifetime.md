[All studies](../../ORDER.md) · [Original source](../../collection/The-Ninth-Tick/Lifetime.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The lifetime of two returns

**Bounded Observer · Exact residence and trapped weight · 20 December 2026**

A single excitation takes two coherent paths. Some of it can escape whenever it comes back. Which differences of timing lead to permanent confinement? If it escapes, what is its mean time inside? The answer depends on one combination of phases accumulated over a common return time.

[Carrier and intervention](Carrier.md) · [Numerical and exact checks](../../collection/The-Ninth-Tick/lifetime.py) · [Values](../../collection/The-Ninth-Tick/lifetime.json) · [Weighted identity](../../collection/The-Ninth-Tick/Lifetime.lean) · [Four and five tick recurrence](../../collection/The-Ninth-Tick/Carrier.lean)

## 1. A lossless junction with an open channel

Take positive integer return times $n,m$, unit phases $A,B$ and a split $`0<p<1`$, $q=1-p$. In two loop ports set $u=(\sqrt p,\sqrt q)^T$ and $v=(\sqrt q,-\sqrt p)^T$. Adjoin one external port. The junction acts by

```math
J=\begin{pmatrix}uu^*&v\\v^*&0\end{pmatrix}.
```

It fixes the $u$ direction and interchanges $v$ with the external port. It is its own inverse. A loop of time $n$ has $n$ slots. The first is just after the junction and a slot moves one place each tick. The final slot feeds the junction with the indicated phase on the next tick. The external port leads to a directed line with no further incoming excitation. At any prescribed finite deadline a long enough directed ring gives the identical answer. Permanent escape requires a nonreturning lead or an appropriate order of limits.

At tick zero launch a unit amplitude along $u$ in the first two loop slots, meaning one first slot on each loop. Below $a_t$ is the amplitude relaunched along $u$ on tick $t$. Let $b_t$ be the escaping amplitude. Set $a_0=1$, $a_t=0$ for $t<0$, and for $t>0$

```math
a_t=pA a_{t-n}+qB a_{t-m},\qquad
b_t=\sqrt{pq}\,(A a_{t-n}-B a_{t-m}).
```

Escapes at different times occupy distinct slots outside. The probability remaining at the end of tick $H$ is

$$
S_H=1-\sum_{t=1}^H |b_t|^2
=p\sum_{j=0}^{n-1}|a_{H-j}|^2+q\sum_{j=0}^{m-1}|a_{H-j}|^2.
$$

The latter equality counts the occupied slots directly. No measurements inside the loops are needed. For an outgoing time measurement the mean exit tick, including infinite waiting if applicable, is
$\mathcal T=\sum_{H\ge0} S_H=(pn+qm)\sum_{t\ge0}|a_t|^2$.
The boundary of the object is fixed before observing the outcome. The entire system including the line conserves total probability and excitation number.

## 2. The two possible answers

Define

$$
g=\gcd(n,m),\qquad N=n/g,\quad M=m/g,\quad D=pn+qm,
\qquad \Gamma=A^M B^{-N}.
$$

The phase $\Gamma$ compares the two ways of accumulating a time of $nm/g$ ticks. It is unchanged by multiplying the phase of every single tick by the same number of modulus one.

**If $\Gamma=1$**, the limiting retained fraction of this launch is

$$
\boxed{S_\infty=g/D.}
$$

**If $\Gamma\ne1$**, the entire launch eventually leaves and the mean exit tick is

```math
\boxed{\mathcal T=\frac{D^2}{g\,p q\,|1-\Gamma|^2}.}
```

For equal lengths and equal phases the whole launch remains. At distinct lengths some commensurate phases still leave a permanent part. For a balanced split with both phases $-1$ the trap condition is that $N$ and $M$ are both odd. Times 4 and 12 retain one half. Times 5 and 7 retain one sixth. Times 4 and 5 retain nothing permanently, with $\mathcal T=81/4$. A statement that any timing mismatch destroys confinement would be false.

### Bound states and escape

Let $C$ be the compression of one step to the $n+m$ loop slots with no input from the line. It is a contraction. A unit-modulus eigenvector has no escaping component. The first-slot pair must be proportional to $u$ and the two returns must arrive in that same ratio. With eigenvalue $z$, this requires $z^n=A,\ z^m=B$. These equations have a solution precisely when $\Gamma=1$. For sufficiency choose integers $r,s$ with $rN+sM=1$. Then $w=A^r B^s$ has $w^N=A,\ w^M=B$. Every $`g`$th root of $w$ works and there are exactly $g$ such roots.

Each eigenvector with first-slot pair $u$ has squared norm $D$. The remaining slots are just powers of $z^{-1}$ times the appropriate first-slot amplitude. Its normalized squared overlap with our launch is $1/D$. A unit-modulus eigenvector of a contraction also satisfies $`C^*x=\bar z x`$, since $`I-C^*C`$ is positive and has zero quadratic form on $x$. Its span reduces the contraction. Different such eigenvectors are orthogonal. The complementary finite matrix has spectral radius strictly less than one. Its powers decay exponentially, allowing a polynomial prefactor for Jordan blocks. This proves the trapped fraction and ensures convergence of the sums below away from resonance.

It also gives an important obstruction. Under the unchanged junction an incoming bus pulse feeds the direction $v$, orthogonal to every trapped eigenmode at the first slots. No sequence of ordinary incoming pulses can load the permanently confined sector from zero. The physical mechanism that loads it is an extra part of the [carrier construction](Carrier.md).

## 3. Exact summation away from resonance

For $n=m$, $a_{kn}=(pA+qB)^k$ with all other terms zero. The squared ratio is $1-pq|A-B|^2$. Summing gives the result.

Otherwise interchange ports as needed so $M>N$ and put $L=M-N$. Only multiples of $g$ are occupied in the launch sequence. Rotate the rescaled sequence $a_{gj}$ by a phase $\eta^j$ where $\eta^L=A/B$. This leaves its squared norm unchanged. Its two return phases now coincide at $\gamma=A\eta^N=B\eta^M$, with $\gamma^L=\Gamma$. Denote the rotated sequence by $f_j$. Its generating function is

$$
F(z)=\sum_{j\ge0} f_j z^j
=\frac1{1-\gamma z^N(p+qz^L)}.
$$

There are no poles on the closed unit disk. In the interior the term subtracted from 1 has modulus less than one. On the circle equality to 1 would require both phases to agree at 1, hence resonance. In particular all subsequent Fourier series and differentiated power series at the unit circle converge absolutely.

On $|z|=1$, multiplying through by the denominator and its conjugate gives

$$
pq(2-z^L-z^{-L})|F(z)|^2=F(z)+\overline{F(z)}-1.
$$

Let $C_j$ be the coefficient of $z^{jL}$ in $|F|^2$ for $j\ge0$, so $C_0=\sum_{j\ge0}|f_j|^2$. The coefficient at $jL$ for $j\ge1$ reads

$$
pq(2C_j-C_{j-1}-C_{j+1})= f_{jL}.
$$

Multiply by $j$ and sum from 1 to $K$. The result is
$pq[(K+1)C_K-KC_{K+1}-C_0]$.
Exponential decay thus gives $\sum_{j\ge1} j f_{jL}=-pq C_0$.

**Why the whole answer uses a single phase.** To keep just the multiples of $L$ in the series for $F$, expand it geometrically near zero. The term of index $k$ is $\gamma^k z^{Nk}(p+qz^L)^k$. Since $N,L$ are coprime it contributes precisely when $k$ is a multiple of $L$. On replacing $z^L$ by $x$ one obtains

$$
G(x)=\sum_{j\ge0} f_{jL}x^j
=\frac1{1-\Gamma x^N(p+qx)^L}.
$$

Differentiate at $x=1$. Hence

$$
-pq C_0=G'(1)=\frac{\Gamma(N+qL)}{(1-\Gamma)^2}
=-\frac{D/g}{|1-\Gamma|^2}.
$$

Multiplication of $C_0$ by $D$ proves the lifetime formula. [Lifetime.lean](../../collection/The-Ninth-Tick/Lifetime.lean) checks the finite weighted sum, passage to the limit given decay, the final identity given the derivative value, and the finite tail inequality. The Fourier identity, coefficient extraction, derivative evaluation, stability and spectral interpretation are written arguments.

## 4. A finite test that survives small errors

Fix a balanced split. Each phase is within $\epsilon=0.02$ radians of $\pi$, fixed during a run. For matched lengths $d=4$ or $5$, at $H=100$ the retained probability satisfies

$$
S_H=\left(1-\sin^2((\arg A-\arg B)/2)\right)^{\lfloor H/d\rfloor}
\ \ge\ \cos^{50}(0.02)>0.99004 .
$$

For the unequal pair 4 and 5 in either order the total phase mismatch relative to $\pi$ is at most $9\epsilon$. Monotonicity of $S_H$ gives

$$
S_{100}\le\frac{\mathcal T}{101}
\le\frac{20.25}{101\cos^2(9\epsilon/2)}<0.20213.
$$

This is conservative. At exactly the nominal signs the unequal case gives $S_4=3/4$, $S_{24}=983/4096$ and $`0.03004<S_{100}<0.03005`$. [Carrier.lean](../../collection/The-Ninth-Tick/Carrier.lean) checks these values with integer arithmetic directly from the recurrence, storing the last five amplitudes multiplied by $2^t$ and survival multiplied by $4^t$. It also checks nonnegativity and the balance for all $t$.

**Loss of coherence is different from a fixed error.** In a separate noise model damp every matrix element between the two arms by $1-e$ each tick before junction action. Within-arm coherences remain untouched. In the equal-length case, the surviving launch resets to $u$ each lap. At equal phases its remaining weight is
$[(1+(1-e)^d)/2]^{\lfloor H/d\rfloor}$. Even small persistent dephasing destroys the infinite-time guarantee. The direct density-matrix calculation at tick 100 gives

| Damping per tick | 4 and 4 | 5 and 5 | 4 and 5 |
|---:|---:|---:|---:|
| 0 | 1 | 1 | 0.030048 |
| 0.001 | 0.951253 | 0.951265 | 0.028827 |
| 0.01 | 0.608069 | 0.608837 | 0.019886 |
| 0.05 | 0.087743 | 0.090657 | 0.003996 |

No physical noise model is inferred from these values. In particular, unbounded mean lifetime near a resonance should not be confused with robustness to uncontrolled noise.

## 5. Independent calculations and precedents

[lifetime.py](../../collection/The-Ninth-Tick/lifetime.py) builds the full finite loop compression, checks the lossless junction and solves $`W=I+C^*WC`$ for 636 nonresonant examples. The quadratic form of $W$ on the launch gives integrated residence without using the series manipulation. In 579 resonant examples it independently checks the dimension and projection of the confined subspace and its orthogonality to direct external loading. Exact rational propagation is compared with finite matrices. Numerical linear algebra checks use tolerances. See [the saved results](../../collection/The-Ninth-Tick/lifetime.json).

Related work covers [quantum walks with tails and sinks](https://doi.org/10.3390/sym13071169), [resonances in scattering networks](https://arxiv.org/abs/1212.4682), [perturbations of rationally related graph lengths](https://arxiv.org/abs/0912.3936) and [renewal equations for detected quantum walks](https://arxiv.org/abs/1603.02046). This specific directed junction has an outgoing channel with no return. A monitored finite ring or an ordinary differential equation on an undirected metric graph has different boundary conditions. No priority claim is made.
