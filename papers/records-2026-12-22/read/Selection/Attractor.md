[All studies](../../ORDER.md) · [Original source](../../collection/Selection/Attractor.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How much does the growing solution remember about its start?

[Chapter guide](README.md) · [Exact phase equations](../Structure/Scalar.md) · [Earlier bound](../Structure/Bound.md) · [Rational checks and examples](../../collection/Selection/attractor.py) · [Output](../../collection/Selection/attractor.txt)

**The late growth curve needs much less initial information than we assumed.** Allow an arbitrary initial density and phase velocity in the large-scale band of Chapter 29. Suppose today's linear contrast is nonzero and at least as large in absolute value as the initial contrast. Then from redshift two to today, the normalized contrast follows the cold growing curve to a relative error below **0.0035%**. The initial density can even vanish or have the opposite sign.

An exceptional line of initial data survives. On that line the initial contrast is about **595,214 times** the present contrast. The field equations admit both behaviours. Expansion strongly separates their contributions over a finite interval. It does not choose their starting amplitudes.

## 1. Statement and scope

Use [the fixed background](../Return-Field/Repair.md), $m=10^{11}$, $A=0.00080594$, $C=0.00034124$, $Y=10600$, $y=1+z$, $N=\log(Y/y)$. A prime means $d/dN$. Subscripts $i,o$ denote the endpoints $y=Y,1$ respectively. Take one real harmonic of degree $n\ge2$ with $`0<k_0=\sqrt{10^{-7}n(n+2)}\le30`$, $k=k_0 y$.

Consider the first variation of the phase contrast from [Initial](../Structure/Initial.md). Work with zero marker wave, or with the phase remainder after the exact [linear separation](../Structure/Split.md). In the latter case $P,W$ below refer to the remainder. Write $j_e=J/(3Cy^3)$ as in [Bound](../Structure/Bound.md). The contrast is

$$
 \Delta(y)=-\frac{2k_0^2}{3C}\frac{P(y)}{y j_e(y)},\qquad j_e(1)=1 .
$$

The comparison potential solves $p'=-p+\rho(1-p)$ with $p_i=3/5$, $\rho=3Cy^3/[2(A+Cy^3)]$. Thus $`0.30<p\le0.60`$ by comparison at the two barriers. The reference curve is $D_c(y)=p(y)/(yp_o)$. This is the finite-start cold growing solution of [Bound §5](../Structure/Bound.md), which differs negligibly from the regular growing solution used in [Growth](../Structure/Growth.md).

**Theorem.** For every initial pair $(P_i,W_i)$ satisfying $\Delta_o\ne0$ and $|\Delta_i|\le|\Delta_o|$,

$$
 \boxed{\left|\frac{\Delta(y)}{\Delta_o D_c(y)}-1\right|<3.5\times10^{-5}
 \qquad(1\le y\le3).}
$$

The endpoint inequality is a sufficient condition that can be tested on a history. It is not a law imposed by the equations. Section 5 also gives criteria using only initial data.

## 2. An exact change of variables

Use $R,f,g,\eta,K,\omega$ of [Scalar §3](../Structure/Scalar.md). In particular $f=v^2/J$, $g=vs/J$, $g^2=f(1-f)$, $\eta=H/\omega$, $K=k^2/H^2$. Define

$$
 D=1+3g\eta,\quad V=W/D,\quad b=Rf=-H'/H,\quad
 \delta=K\eta^2=k^2/\omega^2 ,
$$
$$
 d=\frac{K g\eta}{D},\qquad
 e=\frac{\delta(1-f)}{D^2}\left(1+3f-\frac{K}{R}\right).
$$

Here $d,e$ are local coefficient names only. The $d$ of Scalar has been eliminated by the constraint. Substitution in Scalar (3), using $D'=3(2f-1)D+3g\eta(-Rf+Rg\eta)$, gives the **exact** system

```math
 \begin{pmatrix}P\\V\end{pmatrix}'=
 \begin{pmatrix}-1-d&b\\1+e&-b+d\end{pmatrix}
 \begin{pmatrix}P\\V\end{pmatrix}.
 \tag{1}
```

This removes the large oscillatory diagonal term from the velocity equation. Two consequences will do almost all the work. Write $X=(P,V)^t$, $T=P+V$, and $h(y)=yH(y)/(YH_i)$. Then

$$
 T'=d(V-P)+eP,\qquad
 \det[X_1(y),X_2(y)]=h(y)\det[X_{1i},X_{2i}].
 \tag{2}
$$

The determinant follows by taking the trace $-1-b$. The system stays invertible at every finite epoch. The area of a pair of solutions in these coordinates shrinks by about $1.585\times10^{-10}$ by today. One direction can retain almost its whole amplitude because the other shrinks so much.

## 3. The almost conserved sum

For **any forward subinterval** with beginning $a$ and end $c$ in expansion time, the following holds with $u=10^{-9}$,

```math
 |T(c)-T(a)|\le u\|X(a)\|_1,\qquad \|X\|_1=|P|+|V| . \tag{3}
```

Here is the error account. [Bound §1](../Structure/Bound.md) gives $|j_e-1|\le8E(y)$ and $`\eta<E(y)=4\cdot10^{-13}y^{3/2}<4.4\cdot10^{-7}`$, with $\cos\alpha>0.9999$. Hence $D\ge1-6.6\cdot10^{-7}$. Using $k_0\le30$ gives

$$
 \delta\le1.02\cdot10^{-11}e^{-2N},\quad
 K/R\le83e^N,\quad |d|\le2.6\cdot10^{-5},\quad |e|\le9\cdot10^{-10}e^{-N}.
$$

For the $d$ bound use $k^2/(2H\omega D)$ and $H^2\ge Cy^3(1-8E)$. The matrix with $d=e=0$ has nonnegative off-diagonal entries and zero column sums. Its flow contracts the sum norm. The other entries give growth rate at most $|d|+|e|$. Over less than ten units this yields $`\sup\|X\|_1\le1.001\|X(a)\|_1`$. Also $`\|X'\|_1\le6.01\|X\|_1`$.

The key cancellation uses $f'=-2gD/\eta$. Thus $d=-\lambda f'$ with

$$
 \lambda=\frac{\delta}{2D^2}\le5.2\cdot10^{-12}e^{-2N},\qquad
 |\lambda'|\le8.1\lambda .
$$

The derivative estimate follows from $\delta'/\delta=-2+2Rg\eta$ and the displayed derivative of $D$. Integrate $-\lambda f'(V-P)$ by parts. The endpoint terms cost at most $`2\sup\lambda\sup\|X\|_1`$. The integral costs at most $`(8.1+6.01)\sup\|X\|_1\int\lambda`$ and $\int\lambda\le2.6\cdot10^{-12}$. Together these cost less than $`5\cdot10^{-11}\|X(a)\|_1`$. Adding the integral of $eP$ proves (3). This cancellation is missed by taking absolute values of the fast terms at the outset.

## 4. Two amplitudes for every preparation

Choose one **comparison** solution $G=(P_G,V_G)$ with $(P_{Gi},V_{Gi})=(0.6,0.4)$. In the old variable $W$ this uses $W_{Gi}=0.4D_i$. No such choice has been made for $X$. Both entries of $G$ remain positive by (1), and $|T_G-1|\le u$.

First estimate $P_G$. For $y\le z$ put $h(y,z)=yH(y)/(zH(z))$, so $h(y,Y)=h(y)$. In $P_G'=-(1+b)P_G+bT_G-dP_G$, replacing $T_G$ by one costs at most $u$ since $`\int b h(y,z)\,d\log z\le1`$ over $y\le z\le Y$. Integrating the $dP_G$ term by parts as in §3 costs less than $7\cdot10^{-11}$. The additional derivative of the propagation factor has magnitude at most $4h(y,z)$. The solution after these replacements is

```math
 1-0.4h(y,Y)-\int_y^Y h(y,z)\,d\log z .
```

Replacing $H$ by $H_c=\sqrt{A+Cy^3}$ here gives $p$. The relative change of each exact kernel from its cold value $h_c$ is at most $4.2(E(y)+E(z))$, since $|H/H_c-1|\le4.1E$. The cold weights sum to $1-p\le0.7$, and $h_c(y,z)E(z)\le1.84 E(y)y/z$. The latter bound integrates, including the $0.4$ endpoint weight, to at most $1.84 E(y)$. Hence

```math
 |P_G-p|<1.1\cdot10^{-9}+11E(y),\qquad
 0<P_G/T_G<0.601 .
```

For the arbitrary solution define

$$
 A_g=T_o,\qquad B=P_i-0.6T_i=0.4P_i-0.6V_i .
$$

The first amplitude is determined to absolute error at most $`u\|X_i\|_1`$ by the **initial sum** $P_i+W_i/D_i$. The second is known exactly from the initial data. Equations (2) and (3) now give

$$
 P=\frac{P_G T+h B}{T_G},\qquad V=\frac{V_G T-h B}{T_G},
$$

```math
 |T-A_g|\le u\|X(y)\|_1
 \le u\left(|T|+\frac{2h|B|}{1-u}\right)
 \le 1.01u (|A_g|+2h|B|).
```

In the last inequality bring the term in $|T-A_g|$ to the left. Substitution proves the uniform decomposition

$$
 \boxed{|P-pA_g-hB|
 \le [3\cdot10^{-9}+11E(y)]|A_g|+3\cdot10^{-9}h|B|.} \tag{4}
$$

For $1\le y\le3$ the first bracket can also be taken as $3\cdot10^{-9}$, since $E(y)<2.1\cdot10^{-12}$ and the unrounded coefficient is at most $1.8u+0.601(1.01u)+11E(y)$. This estimate retains relative accuracy for the decaying solution itself. A uniform additive error of order $10^{-5}$ on the initial state would hide that solution completely by today.

## 5. Selection, exceptions and observable consequences

For $A_g\ne0$ put $r_B=|B/A_g|$. At $1\le y\le3$, $h(y)<1.42\cdot10^{-9}$ and $h_o<1.60\cdot10^{-10}$. By (4),

$$
 \left|\frac{P}{p A_g}-1\right|
 \le\frac{3u+(1+3u)h r_B}{0.30}.
$$

Apply this inequality at both epochs and use $|j_e-1|<1.7\cdot10^{-11}$ there. The resulting relative errors on $\Delta(y)/(\Delta_o D_c(y))$ are checked in [the calculation](../../collection/Selection/attractor.py).

| Condition | Relative error below, $0\le z\le2$ |
|---|---:|
| $r_B\le10$ | $8\cdot10^{-8}$ |
| $r_B\le6400$ | $3.5\cdot10^{-5}$ |
| $r_B\le10^6$ | $0.0053$ |

For example, $|P_i+V_i|\ge0.1(|P_i|+|V_i|)>0$ implies the first row by (3) and $`|B|\le0.6\|X_i\|_1`$. Both $(P_i,W_i)=(1,0)$ and $(0,1)$ qualify, as does the earlier $(0.6,0.4)$. There is no need to tune their ratio.

To prove the opening theorem, $|\Delta_i|\le|\Delta_o|$ gives $|P_i|\le Y j_e(Y)|P_o|<10601|P_o|$. At the initial end (4) implies

$$
 |B|\le |P_i|+0.6|A_g|+5\cdot10^{-6}(|A_g|+|B|).
$$

At the final end $|P_o|\le0.600001|A_g|+1.001h_o|B|$. Combining gives $|B|\le6400|A_g|$. Nonzero $\Delta_o$ then forces $A_g\ne0$. This proves the second row applies even if the initial velocity is unspecified.

**Exact exception.** $A_g=0$ defines one line of nonzero solutions together with zero, since $T_{Go}>0$. On that line $P=h B$ to relative error below $3\cdot10^{-9}$. The initial data obey $`|P_i+V_i|\le u\|X_i\|_1`$. The ratio $|\Delta_i/\Delta_o|$ is between 595200 and 595230 by (4) and the background bounds. The cold value is $H_c(Y)/H_c(1)=595213.785\ldots$. A different line has $P_o=0$, where normalization to today fails. Arbitrarily close to this line, normalized ratios can be arbitrarily large. Invertibility in (2) keeps both possibilities physically distinct. The constraint construction of [Initial](../Structure/Initial.md) allows such tangent data at sufficiently small amplitude.

There is also an exact diagnostic for a zero crossing. Equation (1) gives $(P/P_G)'=-b h B/P_G^2$. The right side has fixed sign for any chosen data and $b$ vanishes only at isolated turns. A nontrivial real mode in this band can reverse its contrast sign **at most once** over the whole interval. Opposite endpoint signs guarantee exactly one reversal. This statement concerns the time history of one mode, whereas the short-scale sign test of Chapter 29 compares different modes at a fixed time.

## 6. Why starting arbitrarily early is a different assumption

At small amplitude the selection is strong already on the finite interval. Extending the same oscillating dust preparation without limit would encounter a physical obstruction. The exact homogeneous phase energy $\mathcal E=(v^2+m^2\sin^2\alpha)/2$ obeys

$$
 \frac{d\mathcal E}{d\log y}=3v^2=6\mathcal E-3m^2\sin^2\alpha .
$$

If it stays below the potential barrier $m^2/2$, it cannot follow an unbounded positive multiple of $y^3$. If it exceeds the barrier at $y_b$, then further into the past

$$
 \mathcal E(y)\ge m^2/2+
 \bigl(\mathcal E(y_b)-m^2/2\bigr)(y/y_b)^6 .
$$

This follows by differentiating the difference from the barrier. In either case a past asymptote proportional to $y^3$ is impossible for this potential. The formal extrapolation $3Cy^3/2=m^2/2$ gives $y\approx2.14\cdot10^8$. This is a scale comparison, not a calculated transition epoch. The controlled interval still ends at $10600$.

The theorem leaves a free amplitude and sign for each harmonic, correlations among modes, an independent marker sector and the initial state of any tracers. It supplies neither an initial spectrum nor a probability that a history belongs to one family. It concerns the calibrated linear density. [Velocity](../Structure/Velocity.md) explains why one cannot infer instantaneous peculiar velocities simply by differentiating an amplitude bound.

Run `python attractor.py` with NumPy and SciPy. It checks numerical inequalities with rational arithmetic, prints cold comparison examples, and checks the change of variables and determinant in the original oscillatory equations at a resolved smaller mass. The derivations here control the large mass. No simulation resolving every large-mass turn is assumed.
