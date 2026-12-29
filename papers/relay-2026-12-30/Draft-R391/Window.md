# Learning a generator in a bounded time window

**R391 · Daniel John Murray · Written theorem and synthetic tests**

[Starting assumptions](Parts.md) · [Code](window.py) · [Recorded checks](window.txt)

There is a way to run the dynamical test without differentiating readings, resolving a shortest period or taking a limit of very short waits. It uses two averages of the measured sign table and a separate test of the proposed answer. All test waits fit inside the same window. This concerns the wait after preparation. The optional prefix in [Parts](Parts.md) can have arbitrarily many steps.

## The inverse

Assume the static calibration and preparation of [Parts](Parts.md). Keep the original outcome names even if some third axes are reversed. Let $m=4^n$ and $K(t)$ be the resulting $m$ by $m$ table. For any $T>0$ form

```math
B=\int_0^T K(t)\,\frac{dt}{T},\qquad
M=\int_0^T K(t)\,\frac{2(T-t)}{T^2}dt .
```

These are ordinary means with uniformly or triangularly distributed waits. The minimum of two independent uniform draws has the latter law. Neither average needs a timestamp for each trial provided the wait distribution is correct. If $M$ is singular reject exact closure. Otherwise set

$$
A=M^{-1}\frac{2(B-I)}{T}.
$$

Reject exact closure if $A$ is not real skew symmetric. These are tests on population values. For finite samples use the inversion only to suggest a model and reserve independent data for the next test.

**Necessity.** A successful visible Hamiltonian gives $K(t)=e^{tA}$ in a real orthonormal basis, possibly conjugated by a diagonal change of outcome signs. Integration by parts gives $MA=2(B-I)/T$. On an eigenmode $i\nu$ of $A$ the triangular multiplier is one at zero. Otherwise its imaginary part is

$$
2\frac{z-\sin z}{z^2},\qquad z=\nu T,
$$

strictly nonzero since $z-\sin z$ is the oriented integral of $1-\cos x$. Thus $M$ is invertible even when $B$ vanishes on a whole number of oscillations. There is no alias at exact population values. Inversion is poorly conditioned for large frequencies relative to $1/T$. No uniform statistical stability is claimed.

## The independent check

For **any** candidate skew matrix $A$, put $O(t)=e^{tA}$. Choose a uniform wait $t$ and compute

```math
S=\frac1m\,\mathbb E_t\sum_{p,q} O_{pq}(t)K_{pq}(t).
```

With $J$ the isometric inclusion sending the word basis vectors $e_p$ to $F_p$, put $U_t=e^{tL}$. Then

```math
2(1-S)=\frac1m\mathbb E_t\sum_q
\| U_tJ e_q-JO(t)e_q \|_\rho^2.
```

Both vectors have unit norm. The first is a Hermitian involution. The second is a unit vector in the orthonormal word basis. This gives an **if and only if** certification. If $S=1$ every squared norm vanishes throughout the interval by continuity. Differentiate at zero to obtain $LJ=JA$, hence $U_tJ=JO(t)$ at all times. The primitive residuals vanish, so [the structure theorem](Parts.md) gives the Hamiltonian and the component signs. Conversely a closed system passes the inverse and the independent check. The argument allows a nonstationary hidden state.

Checking just the $3n$ primitive columns for exact unit overlap also suffices to establish closure and recover the physical coefficients from those columns. A proposed arbitrary $A$ could still be wrong on the remaining columns. Use the full test to certify $A$ itself.

**Practical statistic.** On a fresh trial draw a uniform column $q$, preselect a uniform wait $t$, and choose $p$ with probability $|O_{pq}(t)|/b$ where $b=\sum_p|O_{pq}(t)|$. Return $`b\,\mathrm{sign}(O_{pq})`$ times the product of the two word readings. The mean is $S$ and the range is inside $[-\sqrt m,\sqrt m]$. On $N$ independent validation trials the two-sided Hoeffding radius is

$$
r=\sqrt{2m\log(2/\alpha)/N}
$$

at failure probability $\alpha$. An upper limit below one rejects the candidate, subject to the static and timing guarantees. Passing a noisy check only bounds the mean-square error above. A failed estimated candidate need not reject every Hamiltonian. This approach can be expensive in $n$.

## From a mean to every delay

For a stationary prepared state $[\rho,H]=0$, in particular a tracial one, define $d(t)$ as the root mean square over all columns in the preceding norm at time $t$. The group law and isometries on both sides give $d(-t)=d(t)$ and $d(t+s)\le d(t)+d(s)$. Indeed split $U_{t+s}J-JO(t+s)$ at $U_tJO(s)$. For $0\le t\le T$, average $d(t)\le d(s)+d(t-s)$ over uniform $s$. Cauchy–Schwarz and the at most double coverage of $[0,T]$ by $|t-s|$ give

$$
\sup_{[0,T]} d(t)\ \le (1+\sqrt2)\sqrt{2(1-S)}.
$$

One column costs at most a further $\sqrt m$. Beyond the window the bound adds over successive intervals. This controls mean word responses conditional on calibration. It gives no worst-case device bound in a rare sector. For nonstationary $\rho$ the earlier integrated identity still holds. Replacing the weighted norm by normalized trace and back gives the uniform bound with an additional factor $\sqrt{\lambda_{\max}(\rho)/\lambda_{\min}(\rho)}$ if known.

## A clock that misses all the motion

Let a single visible qubit couple to a hidden one by $H=\pi Z\otimes Z$ with tracial preparation and units such that samples occur at integers. Every integer wait evolves by a scalar. Every history on that grid is identical to idle motion. Yet $K_{XX}(t)=K_{YY}(t)=\cos(2\pi t)$, with $K_{II}=K_{ZZ}=1$ and other entries zero. At $T=1$ the triangular inverse is singular. The idle candidate has $S=1/2$ on uniform waits, and at $t=1/2$ the $X$ answer always flips. The closed Hamiltonian $\pi Z$ **also** hides on the integer grid. Its off-diagonal sine responses survive triangular averaging and supply the generator exactly. A grid failure therefore cannot by itself diagnose a hidden cause.

The closed model and the leaking model differ only by an inaccessible factor in this example. Continuous randomization of waits and a common clock law are genuine extra resources. A finite digital approximation needs a bandwidth or timing-error analysis of its own.
