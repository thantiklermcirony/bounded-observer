# How far can input populations locate entanglement?

**Daniel John Murray · Bounded Observer · R344 · Sharp boundary for the scan mean and top harmonic**

[Guide](README.md) · [Model](../Inside-R344/Probe.md) · [Earlier four-event test](../Inside-R343/Locate.md) · [Exact examples](sharp.py) · [Replay](sharp.txt)

An observer can sometimes locate entanglement using only the ordinary scan and the chances of four input strings. At the precise limit of this inference, even knowing **every input string probability and every proper subsystem density matrix** can leave the answer undecided. Two devices can differ only in a coherence spanning all the input spins and in the reader that looks for it.

## 1. What information is being tested?

Use two banks of $N\ge1$ spins and the one-pass phase scan with a fixed, common-rotation invariant yes effect $E$. The input is $\rho$. Write $O,F$ for all spins empty and all full, $A$ for full signal and empty reference, and $B$ for its reverse. Put

$$
r_i=\rho_{ii},\quad d_i=r_i E_{ii},\quad
a=\sqrt{r_O r_F},\quad b=\sqrt{r_A r_B},\quad
u=\sqrt{d_A d_B},\quad v=\sqrt{d_O d_F}.
$$

For the response $p(\phi)=\sum_k c_k e^{ik\phi}$ use **half the mean** $m=c_0/2$, top magnitude $c=|c_N|>0$ and ratio $x=c/m$. This convention for $m$ differs by a factor of two from the earlier four-event paper. In the application $N=60$.

**Theorem.** Fix $c,m>0$ with $2m<1/2$. There exist two devices with those summaries, the same entire ordinary scan and identical computational-basis input probabilities, with a separable source and nonseparable yes effect in I and a nonseparable source and separable binary measurement in II, **if and only if**

$$
\boxed{x^2+x\le1\quad\text{and}\quad 4c\le1-x.}
$$

Necessity needs only a positive partial transpose (PPT) input in I, a PPT yes effect in II, and common $a,b,c,m$. It holds at every mean. Consequently for $x>1/2$ the result applies without the mean restriction, since $4mx\le1-x$ then implies $m<1/4$. For $x\le1/2$ the construction covers every mean below $1/2$.

This is an existence result for given summaries. It does not prescribe all lower harmonics or all populations in advance. In particular the examples below are not fits to the 122 data rows.

## 2. Necessary inequalities and a decision from the input

Only the exchange of $A,B$ achieves order $N$ while conserving the total count, so $c=|\rho_{AB} E_{BA}|$. Positivity gives $c\le u$, hence $b>0$. The phase-averaged probability contains the four diagonal contributions and a nonnegative remainder. Indeed, averaging resolves signal count, and the reader respects total count. Each of these four strings is alone in its joint count sector. Arithmetic and geometric means now give $u+v\le m$.

Partial transposition on the reference bank moves the $A,B$ exchange to $O,F$. A positive two-by-two minor bounds its magnitude by the geometric mean of the corresponding diagonals. Applying this observation to each proposed PPT operator gives

```math
\begin{aligned}
\text{PPT input}&\ \Longrightarrow\ cb\le a u\ \Longrightarrow\ a/b\ge x,\\
\text{PPT yes effect}&\ \Longrightarrow\ ca\le b v\ \Longrightarrow\ a/b\le (1-x)/x .
\end{aligned}
```

For the second implication use $|\rho_{AB}|\le b$ and $v\le m-c$. There is no division by $a$. Thus $`a/b<x`$ rules out a PPT input and $a/b>(1-x)/x$ rules out a PPT yes effect. The thresholds cross at $g=(\sqrt5-1)/2$. Above $g$ every ratio rules out at least one, and some rule out both.

There is also an **absolute scale** constraint. Since $0\le E\le I$, the centered operator $E-I/2$ has norm at most $1/2$. In particular $|E_{AB}|\le1/2$. A PPT input forces $2c\le a$. A PPT yes effect requires $a\le(1-x)(a+b)$, and normalization gives $a+b\le1/2$. Thus a shared pair requires

$$
2c\le a\le(1-x)/2.
$$

This argument also supplies a decision when $4c>1-x$. Small $a<2c$ excludes a PPT input. Large $a>(1-x)/2$ excludes a PPT yes effect. Both necessary bounds are independent of the other harmonics.

## 3. Two logical qubits attain the boundary

For the converse take $`0<x\le g`$, $4c\le1-x$ and $m<1/4$. In each bank use the empty and full strings as a logical qubit. Define

$$
a=\max\left(2c,\frac{x}{2(1+x)}\right),\quad b=\frac12-a,\quad
y=\frac ca,\quad z=\frac cb,\quad h=\frac{m-by}{a},\quad k=\frac{m-az}{b}.
$$

Both choices in the maximum are at most $(1-x)/2$, by the two assumed inequalities. Both are strictly below $x/2$, the first by $m<1/4$. Hence $`0<a<b`$ and $`0<z<y\le1/2`$. Now $a\ge xb$ gives $h\ge0$ and $`a<x/2`$ gives $`m<y/2`$, hence $`h<y`$. Also $b\ge x/2$ gives $m\ge z/2$, hence $k\ge z$. Finally

$$
k+z=\frac{m+(b-a)z}{b}
<\frac{1/4+(b-a)/2}{b}=1.
$$

In the order $O,A,B,F$ write $M(p,q,t)$ for the matrix with diagonal $(p,q,q,p)$ and the only off-diagonal entries $M_{AB}=M_{BA}=t$. Outside this four-dimensional space assign zero to the source and yes effect, with the no effect always $I-E$.

| Device | Input | Yes effect |
|---|---|---|
| I | $M(a,b,a)$ | $M(h,y,y)$ |
| II | $M(a,b,b)$ | $M(z,k,z)$ |

The inputs have trace one. The eigenvalues of $M$ are $p,p,q+t,q-t$. The bounds above prove positivity and $E\le I$ in both cases. Both readers commute with total count. The scan mean is $2(ah+by)=2(az+bk)=2m$, and $ay=bz=c$. Thus the entire scan for either device is

$$
p(\phi)=2m+2c\cos(N\phi).
$$

Partial transposition gives eigenvalues $q,q,p+t,p-t$. The yes effect in I has a negative eigenvalue $h-y$, and input II has a negative eigenvalue $a-b$.

For a direct proof of separability let $D_0=M(1,0,0)$, $D_1=M(0,1,0)$ and $W_\pm=M(1,1,\pm1)$. Each $W_\pm/4$ is the uniform mixture of product projectors onto

```math
\frac{|0\rangle+\lambda|1\rangle}{\sqrt2}
\otimes\frac{|0\rangle\pm\lambda|1\rangle}{\sqrt2},
\qquad\lambda\in\{1,i,-1,-i\}.
```

On the four-dimensional subspace the following decompositions have only nonnegative weights.

```math
\begin{aligned}
\rho_{\rm I}&=aW_+ +(b-a)D_1,\\
E_{\rm II}&=z W_+ +(k-z)D_1,\\
I-E_{\rm II}&=zW_- +(1-2z)D_0+(1-k-z)D_1,\\
I-E_{\rm I}&=yW_- +(1-h-y)D_0+(1-2y)D_1 .
\end{aligned}
```

The extra no effect outside the logical space is a sum of computational-basis product projectors. This proves the stated assignments including the complementary outcomes.

## 4. What even a complete list of populations misses

At $x=g$ the inequalities force $a=(1-x)/2$, $b=x/2$, $a/b=x$, $h=0$ and $k=z=2m$. The construction works up to and including $m=(1-x)/(4x)$. Thus equality at the ratio threshold genuinely allows opposite answers. A reduced ratio alone is not the only obstruction. For instance $x=3/5$ and $m=9/50$ pass the ratio condition yet violate the scale bound.

The difference of the input matrices is $(a-b)(|A\rangle\langle B|+|B\rangle\langle A|)$. The strings differ at every physical spin, so tracing out **any single spin** kills that difference. Every proper input subsystem has the same density matrix in both devices, even after ordinary count rotations. A trusted measurement of the exchange $|A\rangle\langle B|+|B\rangle\langle A|$ on the full input would instead have means $2a$ and $2b$.

This restriction concerns input measurements alone on fresh copies, with no access to the remaining spins or a later reader outcome on those copies. We do not assert agreement under [rewirings](../Inside-R344/Rewire.md) or the [coherent pointer protocol](../Inside-R344/Probe.md). For the earlier 122-row fit the existing bound $x\ge 2(0.06541990)/0.20191930>g$ already places admissible devices on the separating side.

Run **python -B sharp.py** with the standard library. The replay checks exact examples including the irrational boundary, both complementary effects, partial transposes and full scan coefficients. The proof above covers the continuous family.
