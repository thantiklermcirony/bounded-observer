# The exact cost of hiding a record

**Daniel John Murray · The Bounded Observer · R189 · Continuous budget law**

[Guide](README.md) · [Base model](Budget.md) · [Interactive plot](index.html) · [Lean](LoadClock.lean)

How much of the target record can be copied with an extra allowance $\delta$? Keep the loads fixed. In the ring comparison put $E'=15/4+\delta$, $0\le\delta\le5/4$, and $a=3/4+\delta$. The exact largest stationary score at setting zero is

$$
 \boxed{B(a)=\frac{(2a+1)^2}{5(1+a^2)}
       =1-\frac{(2-a)^2}{5(1+a^2)} .}
$$

This ranges from $4/5$ to 1. Near perfect agreement the remaining deficit is quadratic in the budget shortfall. For a required exact score $f$ between $4/5$ and 1, solve $B(a)=f$ on $[3/4,2]$. This gives the minimum budget $3+a$. Equivalently $a=(5f-1)/(2+5\sqrt{f(1-f)})$ by rationalization. The optimum is over all positive clocks in the comparison class. No change to the matter operator is allowed.

## 1. Proof including unresolved energies

Use an unnormalized state $(u,v)$ of norm $n$ with residual $r$ from the specified energy. Write $`V=\|v\|^2`$, $`c=\mathrm{Re}\,\langle u,Uv\rangle`$. The second row gives

$$
 b c\le(a-4t/5)V+nr,\qquad b=1-2t/5 .
$$

For $a\le2$, $a-4t/5\le ab$. Hence $c-aV\le5nr/4$ throughout the setting range. If $`F_*`$ denotes the unnormalized expectation of $F$, direct expansion yields

```math
 5(1+a^2)(B(a)n^2-F_*)
 =(4a-3)\|u-aUv\|^2+2(2-a)(2a+1)(aV-c).
```

The first coefficient is nonnegative. The second lies between zero and $4(1+a^2)$, giving $`F_*\le B(a)n^2+nr`$. The argument needs only the lower row and applies to the density version with its own baseline budget as well.

**Attainment on the ring.** Use $w=e^{-2ix}$ and $h=(E'-3/4-1/a)(p+2)^2$. The coefficient is positive in range. At $t=0$, $(aUw,w)/\sqrt{1+a^2}$ is an eigenvector of $h\oplus h+M$ at $E'$. It attains the bound. The derivative $2(2a+1)(2-a)/(5(1+a^2)^2)$ is positive below 2. At $a=2$ the clock duplicates the target state for all settings and can copy the detector too.

## 2. How the bound propagates

Repeat [the bit proof](Selector.md) with $B(a)$ replacing $4/5$. At joint residual at most $\epsilon$,

```math
 \langle S\rangle\le\min\{1,(1+B(a))/2+5\epsilon/2\}.
```

This is a **sufficient ceiling**, with no claim of sharpness except at the perfect-copy endpoint. The [read head](Readout.md) then gives the upper probability

```math
 \min\left\{1,\left(\frac{d\sqrt{\min\{1,(1+B(a))/2+5\epsilon/2\}}+0.0021}{1-10^{-6}}\right)^2\right\}
```

at the displayed setting of the head and $\epsilon=1/4096$. The interactive plot uses the exact ring example for the stationary curve and conservative inequalities for the observable intervals. Overlapping estimates mean this argument has run out of resolving power. They do not by themselves exhibit a matching detector.
