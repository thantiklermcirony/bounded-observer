# What happens near a blind time

**Daniel John Murray · Bounded Observer R434 · 30 December 2026 · Written result for review**

[Guide](README.md) · [Main theorem](Gate.md) · [Check](alias.py) · [Transcript](alias.txt)

The strongest universal constant in $p\ge C\sin^4(2gt)\eta^2$ is **$1/16$**. The fourth power is necessary even for one active qubit, one copy, a full swap and zero proposed Hamiltonian. A particular wrong Hamiltonian can be completely invisible at a positive time and nearly invisible throughout a narrow interval around it.

## The scalar bound

Use normalized trace on matrices, $J=J^\dagger=J^{-1}$, $g>0$, $\theta=2gt$ and
$$
 L(X)=\frac{(A+gJ)X-X(A-gJ)}{2g}.
$$
Let $\mu$ be the spectral measure of $I$ for this self-adjoint map. Since $LI=J$,
$$
 4p=\int |e^{-i\theta x}-\cos\theta+ix\sin\theta|^2d\mu(x),
 \qquad
 \eta^2=\int\frac{(x^2-1)^2}{1+x^2}d\mu(x).
$$
The product order matters in deriving this formula. For $L$, the matrix $e^{-i\theta L}I$ is $e^{-it(A+gJ)}e^{it(A-gJ)}$. For the echo $e^{it(A-gJ)}e^{-it(A+gJ)}$ use $`L'(X)=[X,A]/(2g)+\{J,X\}/2`$ directly. Taking adjoints $X\mapsto X^\dagger$ intertwines $L$ and $L'$, fixes $I$, and preserves the real spectral weights. Both orders therefore give the displayed scalar integral.

Put $c=|\cos\theta|$, $s=|\sin\theta|$, $y=\sqrt{c^2+x^2s^2}$. The reverse triangle inequality bounds the squared integrand from below by
$$
 (1-y)^2=\frac{s^4(x^2-1)^2}{(1+y)^2}.
$$
Since $(1+y)^2\le4(1+x^2)$, the constant $1/16$ follows. The stronger denominator estimate $(1+y)^2\le2(1+x^2)$ fails for small $x$ near a node.

A useful time-dependent refinement is

```math
 p\ge\eta^2
 \begin{cases}
 (1-c)^2/4 & c\ge1/2,\\
 (1-2c^2)/8 & c\le1/2 .
 \end{cases}
```

For $s>0$ maximize $(1+y)^2/(1+x^2)=s^2(1+y)^2/(1-2c^2+y^2)$ over $y\ge c$. Its derivative has the sign of $1-2c^2-y$. The maximum occurs at $c$ in the first case and $1-2c^2$ in the second. At $s=0$ the bound holds directly.

## A physical swap with a false negative

Use one active qubit with $H=aZ$, one inert copy with $K'=0$, $A=aZ\otimes I$ and $J$ the full swap. Write $r=\sqrt{1+(a/g)^2}>1$. The states $00,11$ commute with the swap and contribute only $x=1$. On the remaining subspace $01,10$, the pair $A,J$ becomes $aZ,X$. There $A\pm gJ$ each have eigenvalues $\pm gr$, hence $L$ has frequencies $0,\pm r$. Since $\langle I,LI\rangle=0$ and $`\|LI\|_2^2=1`$ in the normalized two-dimensional block, the full measure and defect are
$$
 \mu=\tfrac12\delta_1+\tfrac12\left[(1-r^{-2})\delta_0+
            (2r^2)^{-1}(\delta_r+\delta_{-r})\right],
 \qquad \eta^2=\frac{r^2-1}{r^2+1}.
$$
In particular
$$
 8p=2-2\cos\theta\left[1-r^{-2}+r^{-2}\cos(r\theta)\right]
       -2r^{-1}\sin\theta\sin(r\theta).
$$
At $r=3/2,\ \theta=4\pi+\pi/6$, the right side is

```math
 2-\frac{\sqrt3(5+2\sqrt2)}9-\frac{\sqrt2}3
 <\frac{5}{208}=\sin^4\theta\,\eta^2 .
```

The strict inequality follows already from $\sqrt3>1.7320$ and $\sqrt2>1.4142$. This rules out $C=1/8$ by a finite example.

Take any rational $r=m/q>1$ with positive integers $m,q$. At $\theta_0=2\pi q$ every spectral phase equals one, so $p=0$. With $\epsilon=\theta-\theta_0$, the scalar amplitude is $(1-x^2)\epsilon^2/2+O(\epsilon^3)$. Its squared modulus is even in $\epsilon$. The finite measure above therefore gives
$$
 p=\frac{r^2-1}{32}\epsilon^4+O(\epsilon^6),
 \qquad
 \lim_{\theta\to\theta_0}\frac{p}{\eta^2\sin^4\theta}
 =\frac{1+r^2}{32}.
$$
Taking $m=q+1$ and then $q\to\infty$ proves sharpness of $1/16$. The same limiting ratio occurs on approach to time zero for every fixed $r$. Even one fixed $r=3/2$ rules out any positive uniform constant with a smaller power of $|\sin\theta|$. The active error stays maximal at the fixed free time $T=\pi/(2a)$ for $a>0$, since $X$ evolves to $-X$ while the proposal leaves it unchanged. A time window allowing concentration at the blind time cannot yield a positive uniform detection floor for that free error.
