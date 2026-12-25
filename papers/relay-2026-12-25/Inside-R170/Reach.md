# What two finite loads can rule out

**A sharp interval with paid momentum compensation** · [R170](README.md) · [Exact replay](reach.py) · [Numbers](reach.txt)

An instrument can test two specific loads selected by the energy gradient at the baseline. What matters is the relation between its reach and how much energy it spends compensating momentum. At reach $b=4/5$ and compensation price $c=1/5$, the measured inequalities below put every absolute characteristic speed between $5/7$ and $5/4$, with the upper endpoint excluded. At price $4/5$ even a defective zero-speed matrix can pass. These are exact implications of a local model. Validating the premises experimentally is a separate problem.

## 1. Assumptions and result

Use one finite-dimensional active slice in calibrated units. Let $K=K^T=K^{-1}$ have both signs, $Q(v)=v^T K v$ and $j(v)=Q(v)/2$. On an open region let $F$ be $C^2$, with $G=K\nabla F$, Hessian $H=F''$ and $A=DG=KH$. Require the flux identity $Q(G)=Q(x)$ at each point $x$ in that region. All background variables outside the slice are fixed.

Choose a baseline $x$ and $T>0$. Put $b=\tanh T$. Require the entire segment

$$
X(t)=x\cosh t+G(x)\sinh t,\qquad -T\le t\le T
$$

to stay inside the regular region. The parameter labels a path in the controlled variables. The two endpoint loads are $y_\pm=(x\pm bG(x))/\sqrt{1-b^2}$. Assume that for a common upper price $`0\le c<b`$ and **each** endpoint,

$$
w^T H(y_\pm)w\ \ge -c|Q(w)|\qquad\text{for every active } w. \tag{1}
$$

For two identical cells at $y$, perturbations $y\pm h w$ change total $j$ by $h^2 Q(w)$ and total energy by $h^2 w^T H(y)w+o(h^2)$. Inequality (1) follows if the compensated move cannot lower energy and the compensation costs at most $c h^2|Q(w)|+o(h^2)$. All other charges, controls, interface work and preparation restrictions matter. In particular $Q(w)=0$ requires zero cost to second order in this argument. A quadratic cost in the transferred momentum gives $c=0$.

**Finite reach theorem.** Under these assumptions the baseline Hessian is positive definite and $A(x)$ has a complete real eigenbasis with

$$
\boxed{\frac{b-c}{1-bc}\le|\lambda|<\frac1b.} \tag{2}
$$

No comparison at the baseline or between the endpoints is required. Regularity and the flux identity throughout the segment remain essential. Two loads means two Hessian tests, each over all active directions. In finite dimension a symmetric Hessian can be recovered from diagonal and pairwise sum directions by polarization, given exact derivatives.

## 2. Why the interval holds

**Transport.** Write $A=A(x)$ in the rest of this section. Differentiating the flux identity uses $A^TK=KA$ and gives $A(x)G(x)=x$. The residual $G(X(t))-X'(t)$ solves $R'=-A(X(t))R$ with $R(0)=0$. Thus $G(X(t))=x\sinh t+G(x)\cosh t$. Compactness of the segment in the open region permits nearby initial data. Differentiating in them gives

$$
A(y_\pm)(I\pm b A)=A\pm bI. \tag{3}
$$

Both $I\pm bA$ are invertible since a kernel vector would also lie in the kernel of $A\pm bI$ and $b<1$. This is the local version of the calculation in [Orbit.lean](Orbit.lean).

**One multiplier per endpoint.** For any symmetric $H$ satisfying (1), there exists $s\in[-c,c]$ with $H+sK\succeq0$. To see this, write $h(w)=w^THw$. Take any $u,v$ scaled to $Q(u)=1$, $Q(v)=-1$. The roots of $Q(u+t v)=1+2t u^TKv-t^2$ have opposite signs and product $-1$. Weight the two roots positively with total weight one and mean zero. Their mean square is one by the quadratic equation. Averaging $h(u+t v)\ge0$ at those roots yields $h(u)+h(v)\ge0$. Therefore

$$
\sup_{Q<0} h/Q\ \le\ \inf_{Q>0} h/Q.
$$

The left side is at most $c$ and the right side at least $-c$ by (1). Choose $-s$ in the intersection of the intervening interval with $[-c,c]$. This gives positivity on both sign sectors and (1) supplies the null sector. The converse follows by bounding $s Q(w)$.

**A positive scalar product emerges.** Choose the two multipliers $s_\pm$ independently. Set

$$
a=\frac{b+s_+}{1+bs_+},\qquad d=\frac{b-s_-}{1-bs_-},\qquad
\ell=\frac{b-c}{1-bc}.
$$

Both $a,d$ lie in $[\ell,1)$ by monotonicity and $0<\ell$. Pull $H(y_\pm)+s_\pm K$ back by $I\pm bA$ and divide by $1\pm bs_\pm>0$. Using (3) gives

$$
B_+=K(I+bA)(A+aI)\succeq0,\qquad B_-=K(I-bA)(A-dI)\succeq0.
$$

Their sum $B$ is positive definite. A zero of its quadratic form lies in both matrix kernels by semidefiniteness. The two polynomials following $K$ have disjoint roots, all negative for the first and all positive for the second. They cannot annihilate a common nonzero vector by the polynomial Bézout identity. Also $A^TB=BA$, since $A^TK=KA$. Thus $A$ is self-adjoint for the positive scalar product defined by $B$ and has a complete real eigenbasis.

For an eigenvector $v$, the two forms are $Q(v)$ times $(1+b\lambda)(\lambda+a)$ and $(1-b\lambda)(\lambda-d)$. The sum is positive, excluding $Q(v)=0$. A zero eigenvalue gives opposite signs, impossible. A positive eigenvalue forces $Q(v)>0$ from the first form and then $d\le\lambda\le 1/b$ from the second. A negative eigenvalue likewise forces $Q(v)<0$ and $a\le-\lambda\le 1/b$. Invertibility in (3) excludes either upper equality. Distinct eigenspaces are $K$-orthogonal and on each eigenspace $v^TH(x)v=\lambda Q(v)>0$ for $v\ne0$. This proves both conclusions.

## 3. Both ends are sharp

Take one scalar with $x=(q,k)$ and $K$ exchanging the entries. For $\sigma=\pm1$, set

$$
F_\sigma(q,k)=\frac{\sqrt{(1+\sigma q^2)(1+\sigma k^2)}-1}{\sigma}
$$

where both factors are positive. The product of the two first derivatives is $qk$, as required. At $(p,0)$, put $r=(1+\sigma p^2)^{-1/2}$. The Hessian there is $\mathrm{diag}(r^3,1/r)$ and the speeds are $\pm r$. At the two endpoints $q=p/\sqrt{1-b^2}$ and $k=\pm b p r/\sqrt{1-b^2}$. The path is regular precisely for $br<1$. With $U=1+\sigma q^2$, $V=1+\sigma k^2$ the Hessian is

```math
H=\frac1{\sqrt{UV}}
\begin{pmatrix}
V/U & \sigma qk\\
\sigma qk & U/V
\end{pmatrix}.
```

Only the off-diagonal entry changes on adding $sK$. The least price is therefore $\max(0,|H_{12}|-\sqrt{H_{11}H_{22}})$. Substitution gives

$$
c_{\min}=\max\left(0,\frac{b-r}{1-br}\right).
$$

* For $\sigma=+1$, choose $r=\ell$ by setting $p=\sqrt{\ell^{-2}-1}$. Then $c_{\min}=c$ and equality at the lower edge is attained.
* For $\sigma=-1$, take $`1<r<1/b`$ arbitrarily near $1/b$ by choosing $p=\sqrt{1-r^{-2}}$. Then $c_{\min}=0$. At the limiting value the endpoints leave the regular domain. This example shows sharpness for finite regular segments. It does not have a globally smooth extension of this formula.
* If $c=b$, even diagonalizability can fail. Use $F(q,k)=q\sqrt{1+k^2}$ near the segment from $(1,0)$. Its flux is exact and the baseline matrix is $`\left(\begin{smallmatrix}0&1\\0&0\end{smallmatrix}\right)`$. At the endpoints $H_{11}=0$, $H_{12}=\pm b$ and $H_{22}=1-b^2$. The shift $s_\pm=\mp b$ gives semidefiniteness. This local counterexample has energy unbounded below on the whole plane. The positive $F_+$ family alone already allows absolute speeds arbitrarily close to zero at price $b$.

**The limiting price matters.** If the reach increases without bound in $T$ and $c$ stays uniformly below one, (2) closes to unit speed. The same holds with $c=c(T)$ if $(1-c)/(1-b)\to\infty$. In contrast the entire $F_+$ with fixed $`0<r<1`$ satisfies, for $b>r$,

$$
1-c_{\min}=(1-b)\frac{1+r}{1-br}.
$$

Thus a price strictly below one at each finite load can still fail to select a common speed. The gap to one here decays at the same rate as $1-b$, of order $e^{-2T}$. The price is a bound admitted by the inequality. A physical apparatus achieving it needs its own justification.

## 4. How calibration error enters

Here is one conservative variant. Assume an independent certificate $H(x)\succ0$, retain exact (3) on the regular segment, and replace the two endpoint tests by

$$
w_\pm^TH(y_\pm)w_\pm\ge -c|Q(w_\pm)|-\varepsilon v^TH(x)v,\qquad w_\pm=(I\pm bA)v,\qquad \varepsilon\ge0. \tag{4}
$$

This uses the unscaled tangent $I\pm bA$, omitting the factor $\cosh T$ on both sides of the pullback. For example an endpoint deficit $`\delta\|w\|^2`$ suffices for (4) with $`\varepsilon=\delta\max_\pm\|I\pm bA\|^2/m`$ when $H(x)\succeq mI$, $m>0$. The norm and the error bound require calibration. A finite-difference estimate requires a remainder bound. Uncertainty in the reached loads needs its own continuity estimate. With a certified range of $b$ and price bounds, take the union of all permitted intervals. An uncertain flux law or tangent identity needs a separate transport error budget.

The independent positive form makes $A$ diagonalizable since $A^TH(x)=H(x)A$. For an eigenvector, $r=|\lambda|>0$ and $v^TH(x)v=r|Q(v)|$. The regular path implies $r<1/b$ by applying the kernel argument of (3) at each intermediate parameter. Choose the endpoint opposite the sign of $\lambda$. Divide (4) by $|Q(v)|$ and use (3) to get

$$
(1-br)(r-b)+c(1-br)^2+\varepsilon r\ge 0.
$$

Hence, with $L=1+b\ell+\varepsilon/(1-bc)$, we get $br+\ell/r\le L$ and

$$
\frac{2\ell}{L+\sqrt{L^2-4b\ell}}\le r<\frac1b.
$$

At $b=4/5,\ c=1/5$, a normalized deficit $52/625$ lowers the certified floor from $5/7$ to $3/5$. This sensitivity is one reason to report the energy budget together with speed claims.

## 5. A different route when accessible loads are bounded

There is a stronger conclusion if an instrument can identify one entire surface of energies. Consider an active ball $`x^TMx<R^2`$ with $M=M^T\succ0$ and $MKM=K$. Assume regular flux on that ball and measure

$$
F(x)=F(0)+\tfrac12 x^TMx\qquad\text{for every }x\text{ in the ball with }Q(x)=0. \tag{5}
$$

Then the same equation holds **everywhere in the ball**. This is a uniqueness statement for static data. For a single scalar, (5) tests just the two unmixed axes $q=0$ and $k=0$. More generally it needs a continuum of zero directional momentum data and a calibrated $M$. A candidate $M$ can come from the vacuum Hessian when $\nabla F(0)=0$ and that Hessian is positive definite, since the quadratic term in the flux law gives $MKM=K$.

At a nonzero point on $Q=0$, tangential differentiation of (5) implies $G(x)=KMx+\alpha x$. Flux gives $2\alpha x^TMx=0$, hence $\alpha=0$. The involution $KM$ is self-adjoint in the $M$ scalar product. Split $x=x_++x_-$ into its two eigenspaces. The curve $z(t)=e^t x_++e^{-t}x_-$ satisfies $z'=KMz$ and

```math
Q(z(t))=e^{2t}\|x_+\|_M^2-e^{-2t}\|x_-\|_M^2.
```

When both components are nonzero, follow the curve to its unique zero of $Q$. Its squared $M$-norm decreases toward that point since the derivative equals $2Q(z(t))$. The whole segment stays in the ball. From the zero-momentum point the known value of $G$ makes the reverse segment precisely the orbit in §2. Thus $G(x)=KMx$ everywhere with both components nonzero, and everywhere else by continuity. Integrating along rays gives (5) throughout the ball. This alternative exchanges the reach assumption for strong static information. A finite set of samples cannot establish (5) without more control of the energy function.

## Reproduction

Run [reach.py](reach.py) with Python 3 and compare [reach.txt](reach.txt). It evaluates both endpoint matrices directly for rational model and reach pairs, checks the transport and polynomial identities, detects the singular domain boundary, tests the defective example and verifies the finite-error calculation. The general proofs above are written arguments. The numerical examples are synthetic.
