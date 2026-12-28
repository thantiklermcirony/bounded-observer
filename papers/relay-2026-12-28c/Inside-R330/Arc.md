# How close must a nearly perfect transfer stay to its arc?

**R330 · Daniel John Murray · Finite vector comparison for review**

[Lean source](Arc.lean) · [Compiler report](Arc-log.txt)

Use the real inner product, taking the real part in a complex Hilbert space. Let $L=\pi/2$. A unit trajectory $x=(a,b)$ starts at $(v,0)$ and ends at $(f,rw)$ with $v,w$ unit, $r\ge0$, $`t=\|f\|`$ and $r^2+t^2=1$. Choose any unit $w$ if $r=0$. The transfer probability is $r^2\ge1-\varepsilon$.

## The pointwise estimate

At $u\in[0,L]$ suppose the spherical distances to start and end are at most $u$ and $L-u$. This holds for speed at most one by the sphere length bound. Put $c=\cos u$ and $s=\sin u$. The cosine comparisons give

$$
 \langle a,v\rangle\ge c,\qquad
 \langle a,f\rangle+r\langle b,w\rangle\ge s.
$$

The first comparison implies $`\|b\|\le s`$. For the second put $`A=\|a\|`$ and $B=\langle b,w\rangle$. Then $A^2+B^2\le1$ and $tA+rB\ge s$. Rotating the two coordinates gives

$$
 (tA+rB)^2+(rA-tB)^2\le1,\qquad
 B=r(tA+rB)-t(rA-tB)\ge rs-tc .
$$

Keep the factor $r$ on the first term. The simpler lower bound $s-t$ can fail. For instance set $t=0.4$, $s=0.35$, $f=tv$, $a=(rc+ts)v$, $b=(rs-tc)w$. These unit vectors satisfy both angular comparisons but $rs-tc<-0.05$.

With $y=(cv,sw)$, expansion gives

```math
 \|x-y\|^2
 =2c(c-\langle a,v\rangle)+2s(s-\langle b,w\rangle)
 \le 2s(tc+(1-r)s)
 \le 2s(c+s)\sqrt{\varepsilon}.
```

The last step uses $1-r\le t\le\sqrt{\varepsilon}$. At zero error $x=y$ at every time. The angular premises, rotation, norm estimates and rigidity are formalized through the theorem `exact_transfer`.

## From a trajectory to a mismatch of couplings

Assume differentiable motion with $C(u)$ a linear isometry at each time, $C a'=-b$ and $b'=C a$. These equations give unit speed. Write $A_0,B_0,D_0$ for the integrals on $[0,L]$ of $`\|x-y\|^2,\|x'-y'\|^2,\|Cv-w\|^2`$, respectively.

Integrating the first estimate gives $A_0\le t+L(1-r)$. Since $y''=-y$, the second integrand minus the first is $-2$ times the derivative of $\langle x,y'\rangle$. Evaluation at the endpoints gives $B_0=A_0+2\langle f,v\rangle$.

The vector identities

$$
 s(Cv-w)=C(a'+sv)+(b-sw),\qquad
 c(Cv-w)=-C(a-cv)+(b'-cw)
$$

imply $D_0\le2(A_0+B_0)$ by squaring and adding. Let $m$ be the time average of $C(u)v$. Then

```math
 D_0=2L(1-\langle m,w\rangle)
 =L(1-\|m\|^2)+L\|m-w\|^2 .
```

Consequently $`\delta=1-\|m\|^2`$ satisfies

$$
 L\delta\le8t+4L(1-r)\le(8+4L)\sqrt{\varepsilon},
 \qquad
 \varepsilon\ge\left(\frac{L\delta}{8+4L}\right)^2.
$$

For a finite weighted mean of unit vectors with nonnegative weights summing to one, twice this deficit equals the mean squared distance of two independent draws. In the real space of complex matrices with inner product $`\mathrm{Re}\,\mathrm{tr}(X^\dagger Y)/d`$, each $d$-dimensional unitary is a unit vector. The same identity then measures disagreement of their real normalized trace overlaps. Comparing only their action on one input instead constrains that input alone.

The 29 Lean statements include the pointwise differential algebra, isometry estimate, mean identities, finite weighted sums and final scalar budget. The sphere length bound, calculus, choice of physical dynamics and matrix interpretation are written arguments. The formal budget takes the corresponding integral inequalities as premises.
