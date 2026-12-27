# Can a gap detector check the sign of the interval?

**R269 · Prospective test · Daniel John Murray · Paper proof**

[Guide](README.md) · [Calculation](triangle.py) · [Results](triangle.txt)

Converting two clock readings to coordinates by a chosen metric cannot test that metric. Here the experimenter supplies a separate constraint by changing **when the detector stops**. No individual site or arrival time is recorded. Three regions of clock space can exclude every positive definite quadratic alternative within stated bounds. A stronger ideal result uses three time slices to determine even the form of unknown analytic clock rates.

## 1 · Independent information from deadlines

Use the wide detector with launches at $-L,+L$. Subtract the *per-launch* gap-sign means at two programmed deadlines, scoring misses zero. This isolates arrivals between the deadlines because stopping later cannot affect earlier first hits. Divide by the hit mass of that gate. Assume the resulting scans obey

$$
C(h,k)=\mathbb E[\cos(ha)\cos(kb)\mid\text{gate}]
$$

for one common law of nonnegative readings $(a,b)$ independent of settings. This is a limiting model assumption for a rival clock too. It requires unchanged preparation apart from the controls and a stable detector. Full independent scans on bounded gates determine the reading law by cosine completeness. Section 3 needs only finitely many settings.

Write $\tau=t/L$ and let $X$ denote the unseen scaled encounter site. The two average displacements per tick satisfy

$$
u=(X+1)/\tau,\qquad v=(X-1)/\tau,\qquad u-v=r=2/\tau .
$$

This uses translation, launch separation and a common tick count. Adjacent sites differ by $1/L$ in scaled coordinates. It assumes no metric sign. We test stationary single-carrier rates

$$
U=(a/\tau)^2=F_1(u),\qquad V=(b/\tau)^2=F_2(v).
$$

The R268 prediction is $F_i(w)=1-w^2$. Nothing in the scan inversion needs that formula.

## 2 · A triangle with a measurable orientation

At a given $r$ suppose the squared rates are quadratics with positive leading coefficients. Allow different gains, offsets and linear terms. Then $U=A+j(u-z)^2$, $V=B+l(u-z')^2$ with $j,l>0$, absorbing the shift $r$ into $z'$. Consider three supported points with $`U_1<U_2<U_3`$ and $V_1>V_2>V_3$. They must have **positive** orientation,

$$
\mathcal D=(U_2-U_1)(V_3-V_2)-(V_2-V_1)(U_3-U_2)>0 .
$$

Indeed $T=U/j-V/l$ increases through the three points and is affine in $u$. The centres must differ since equal centres preclude opposite ordering. Thus $S=U/j+V/l$ is strictly convex in $T$. Increasing secant slopes give the sign, since the change $(U,V)\mapsto(T,S)$ has positive determinant. Negative leading coefficients give negative orientation by using their absolute values in the change of variables. This tests a spatial sign without assigning a site to any reading. It also excludes positive definite forms with a time-space cross term.

### A finite gate

Take $\tau_0=2/0.9$, $(1-0.002)\tau_0<\tau\le\tau_0$. Assume $|u|,|v|\le1$ and the quadratic rivals satisfy $0\le F_i(w)\le2$ throughout $[-1,1]$. This includes $1\pm w^2$. Use the observable pair $U_0=(a/\tau_0)^2,V_0=(b/\tau_0)^2$. Define

| Interval | Bounds | Target centre |
|---|---|---:|
| Low | $[0.10,0.28]$ | 0.19 |
| Middle | $[0.735,0.865]$ | 0.7975 |
| High | $[0.925,1.075]$ | 1 |

Positive mass in each of **low–high, middle–middle and high–low** suffices. To see this, replace each hidden pair by $F_1(u),F_2(u-0.9)$ at the common separation in velocity. The new second argument lies between $v$ and $u$. The scale correction costs at most $4(0.002)$ per coordinate. In a quadratic bounded between zero and two the linear and quadratic coefficients are bounded by one and two respectively, by evaluating at $-1,0,1$. Hence $|F_i'|\le5$ and the additional shift costs at most $5(0.9)(0.002)/0.998$. Together these cost less than $0.02$. Even after expanding every interval by $0.02$ in both directions, the two orderings hold and

$$
\mathcal D\le(1.095-0.715)^2-(0.715-0.30)^2=-0.027825 .
$$

This is incompatible with the positive quadratic model. The argument needs no probability density, coincidence of events across runs, or estimate of $X$.

## 3 · How finite gap counts can certify the three boxes

Assume $0\le U_0,V_0\le2$. Use settings $`h_i=i\pi/(\sqrt2\,\tau_0)`$, $0\le i\le N=112$ on each carrier. Let $x=\pi\sqrt{U_0/2}$ and use the corresponding $y$ for $V_0$. Thus $C_{ij}=\mathbb E[\cos(ix)\cos(jy)]$. For $\delta=0.076$ set

```math
Q(w)=\alpha\,T_N\!\left(\frac{\cos(w/2)}{\cos(\delta/2)}\right)^2,\qquad
\alpha=\frac1{T_N(\sec(\delta/2))^2},\qquad
K_z(x)=Q(x-z)+Q(x+z)
```

where $T_N(\cos w)=\cos(Nw)$. Use the centre of each interval converted to an angle $z$. The polynomial $Q$ lies between zero and one, and is at most $\alpha$ at circular distance at least $\delta$ from zero. Each centre is farther than $\delta$ from its two transformed edges and from $0,\pi$. Consequently $K_z\le1+\alpha$ on $[0,\pi]$ and $K_z\le2\alpha$ outside its target interval.

The score for a box is $\mathbb E[K_z(x)K_{z'}(y)]$. It is a linear combination of the table. If the box is empty the score is at most $2\alpha(1+\alpha)$. Uniform absolute error $\epsilon$ in the normalized table costs at most $4\epsilon$ in a score. Indeed $Q$ has nonnegative cosine coefficients summing to one with frequencies through $N$. To verify this expand $T_N(\lambda x)$ at $\lambda=1$ for $\lambda\ge1$. At $x=\cos w$ each term has nonnegative cosine coefficients since multiplication preserves this property and $T_j'(\cos w)=j\sin(jw)/\sin w$ is a nonnegative sum of cosine modes. Squaring at the half-angle leaves only integer modes by parity. Reflection about $z$ thus gives coefficient absolute sum at most two.

For the unpolarized R268 law with $c_1=c_2=0.95$, the [synthetic calculation](triangle.py) gives scores $0.02595,\ 0.00838,\ 0.02595$, all above the empty-box ceiling $0.00161$. At those nominal scores a simultaneous error bound of $0.0016$ per normalized entry would suffice. This is an algebraic threshold. The quadrature check gives no certified experimental error bar. The gate probability is only about $0.000163$ per launch and there are 12,769 setting pairs per deadline. Subtraction, normalization, calibration and finite-distance errors must all be included. The design prioritizes a checkable test over economical trial counts.

## 4 · Can three slices force the quadratic form?

Here is a separate exact test. First take the large-distance limit for each fixed gate, then narrow the gates to the indicated times. Assume well-defined conditional laws whose velocity support contains an open interval on each slice with both velocities in $`(-c_*,c_*)`$ for some $`c_*>0`$. This holds for the R268 unpolarized density when $`c_*=\min(c_1,c_2)`$ and $`0<r<c_*`$. Assume the two unknown functions $F_i$ in §1 are real analytic on their respective connected bands containing this common interval. They need not be even or equal.

Choose $`0<r_1<r_2<r_3<c_*`$ with $(r_3-r_1)/(r_2-r_1)$ irrational. The corresponding stopping times are $\tau_j=2/r_j$ in scaled units. Test whether the reading support at each slice satisfies

$$
(U-\rho V)^2-2q r_j^2(U+\rho V-2A)+q^2r_j^4=0
$$

with the **same** real $A$, nonzero $q$ and positive $\rho$ for all three. The predicted values are $A=\rho=1,\ q=-1$. The constants can also be inferred from one nondegenerate slice. Five distinct points of this parabola determine its conic since substitution of its affine and quadratic coordinates into another conic gives a polynomial of degree at most four. Normalize the coefficient of $U^2$ to one. The $UV$ and $U$ coefficients give $-2\rho$ and $-2qr_j^2$. The constant gives $4qr_j^2 A+q^2r_j^4$. Check the other coefficients and all remaining support.

**Rigidity theorem.** Passing these three support tests is equivalent under these assumptions to

$$
F_1(w)=A+q(w-z)^2,\qquad \rho F_2(w)=A+q(w-z)^2
$$

for one real $z$ throughout the respective bands. Thus a negative $q$ requires $A>0$ for nonnegative readings on an interval. The resulting squared duration in the first carrier's units is $A\tau^2+q(\Delta X-z\tau)^2$ with negative determinant. Evenness of either rate fixes $z=0$. Without it a common drift remains undetermined by this conic test.

### Proof

Substitution proves sufficiency. Conversely put $G=(F_1-A)/q$, $H=(\rho F_2-A)/q$. At each $r=r_j$ the conic identity holds on the supported open interval and hence by analyticity for every $`r-c_*<u<c_*`$ with $v=u-r$. It becomes

$$
[G(u)-H(v)]^2-2r^2[G(u)+H(v)]+r^4=0 .
$$

In particular $4r^2G(u)=[G(u)-H(v)+r^2]^2$ and likewise for $H$. The first slice supplies analytic signed square roots $f^2=G$ on $`(r_1-c_*,c_*)`$ and $g^2=H$ on $`(-c_*,c_*-r_1)`$ by those explicit squares. Each conic now factors into four linear factors. On a connected interval one analytic factor must vanish identically, so for some fixed signs on each slice

```math
f(u)=\sigma_j g(u-r_j)+\epsilon_j r_j,\qquad \sigma_j,\epsilon_j\in\{-1,1\}.
```

Differentiate and compare with slice one. For $j=2,3$ let $s_j=r_j-r_1$. Then $g'(y+s_j)=\sigma_1\sigma_j g'(y)$ wherever both arguments lie in its interval. Its length exceeds $s_2$. Repeating this signed shift by $s_2$ extends $g'$ analytically to the real line, with matching values on the overlaps. The $s_3$ identity continues there from a nonempty open interval. Now $2s_2$ and $2s_3$ are periods. Their integer combinations are dense, so $g'$ is constant.

If both roots are constant there are at most two possible positive distances $|f\pm g|$. Otherwise the nonzero slopes force the same $\sigma_j$ on all slices. Absorb it in $g$. Then $f(u)=a_0 u+b_1$, $g(v)=a_0 v+b_2$ and $a_0r_j+b_1-b_2=\epsilon_j r_j$. Two signs coincide, forcing $a_0=\pm1$ and $b_1=b_2$. Squaring and continuing the original analytic rates proves the theorem.

### Why the third slice matters

At $r_1=0.3,\ r_2=0.6$ the common even rate

$$
F(w)=1-[w+0.01\sin(2\pi w/0.3)]^2
$$

is positive on $|w|<0.95$ and passes both predicted conics by periodicity. The [check](triangle.txt) finds a residual above $0.023$ at $r_3=0.3+0.3\sqrt2$. This counterexample concerns conic membership alone. Other features of the scans could distinguish it earlier.

The three slices require exact support information from a family of scans. Integer deadlines can approach the indicated scaled times. Approximate satisfaction at rational settings does not confer exact rigidity. The finite triangle test is the separate robust conclusion. Neither result establishes that nature implements the clock law, that a detector is passive under changes of control, or that this one-dimensional kinematic description supplies a universal spacetime dynamics.
