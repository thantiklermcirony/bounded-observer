# Which clocks fit inside the observation window?

[R504 guide](README.md) · [Central argument](Keeper.md)

Use the score, trial rules and cosine measure of [Motion](Motion.md). Assume the cosine frequencies in the correlation measure satisfy $|\omega|T\le X$. Bound the actual clock by $0\le U\le T$. For a cutoff of **one full turn** $X=2\pi$, the best clock uses $`0.5889810763\,T`$ with probability $0.6341267502$ and $T$ otherwise. Its sharp constant is $1.7069186523$. With no cutoff, every clock supported on the window has constant at least $213/101>2.10$, even if its law is continuous.

## Exact optimum through one turn

Write $V=U/T$ and $d(x)=\sin^2(x/2)$. The reciprocal of the best constant is the largest possible value of

```math
\inf_{0<x\le X}\frac{\mathbb E d(x V)}{d(\min(x,\pi))}.
```

For $`0<X\le\pi`$, $V=1$ gives the optimum one. For $`\pi<X\le2\pi`$, every clock has value at most

```math
\min\{\mathbb E V^2,\ \mathbb E d(XV)\}
```

by taking the limit at zero and testing $X$. Both tests together are sharp.

**Recipe.** Draw $g(y)=d(X\sqrt y)$ for $0\le y\le1$. Take its least concave majorant $G$ and the unique crossing $G(r)=r$ to the right of the peak $(\pi/X)^2$. The optimal constant is $1/r$. If $G(r)=g(r)$, take $V=\sqrt r$. Otherwise $r$ lies on a straight segment from $a^2$ to $1$. Choose $V=a$ with probability $(1-r)/(1-a^2)$ and $V=1$ otherwise. To compute $a$, use

```math
d(Xa)+(1-a^2)\frac{X\sin(Xa)}{4a}=d(X),\qquad \pi/X<a<1.
```

**Proof.** The sign of $g''$ at $y>0$ is the sign of $z\cos z-\sin z$ with $z=X\sqrt y$. This expression starts at zero and has derivative $-z\sin z$, so it changes sign at most once, from negative to positive after the peak. Hence $G$ agrees with $g$ up to a possible final tangent segment. In the nonconcave case the tangent height at $1$ decreases from one at the peak to below $g(1)$ at the inflection, giving the unique nontrivial tangent. The function $G$ decreases after the peak. Jensen's inequality now gives the upper bound $r$ on the value since $\mathbb E d(XV)\le G(\mathbb E V^2)$. The recipe makes both endpoint tests equal to $r$.

For $`0<x\le\pi`$ concavity of sine gives $d(xV)\ge V^2 d(x)$. On $[\pi,X]$ we need the mixture $p d(ax)+(1-p)d(x)$ to have its minimum at an endpoint. This is immediate for a single time, and both terms decrease after $\pi/a$. Before then, $\sin(ax)/(-\sin x)$ decreases on $(\pi,\pi/a)$ since $`1/2<a<1`$. Indeed, putting $f=\sin(ax)$ and $h=-\sin x$, the numerator $f'h-fh'$ of its derivative is increasing there, with derivative $(1-a^2)fh>0$ and negative final value $-a h(\pi/a)$. Thus the mixture derivative can change only from positive to negative. The value at $\pi$ is at least $r$, completing the proof.

The cutoff here is on the **cosine measure**. A bound on imaginary parts of generator eigenvalues alone does not supply this hypothesis. Exponential damping can produce unbounded spectral support.

## Why a hard deadline costs something without a cutoff

For $v\in[0,1]$ put
$$
q(v)=63v^2+\sum_j w_j d(x_jv),\quad
x=(7.8,13.5,19.2,24.9,30.6,36.5),\quad w=(53,41,29,17,8,2).
$$
One has $q(v)<101$. The [rational check](ring.py) proves $q(j/100)<100.5$ for $0\le j\le100$ by bounding cosine below by its Taylor polynomial through degree $121$ minus the absolute remainder bound $|z|^{122}/122!$. Since $|q''|\le126+\sum_j w_j x_j^2/2<21168$, the linear interpolation error is at most $21168/(8\cdot100^2)<0.27$. The zero-frequency limit and the six displayed frequencies therefore force $213/B\le\mathbb E q(V)<101$. This is a lower bound on the unrestricted-frequency optimum under a deadline. Its sharpness is open here.

[Numerical checks](ring.txt) also test the cutoff construction and the majorizing tangents. The proof of the cutoff result uses no frequency grid.

## Why the time comparison works

* A unital completely positive trace-preserving map contracts the real Hilbert space for $\langle A,B\rangle=\tau(A^T B)$ by the Schwarz inequality. For successive sorted times let $A_i=\Phi_{t_i-t_{i-1}}$. Starting with a real random vector of covariance $I$, multiply by $A_i$ and add independent centered noise of covariance $`I-A_i A_i^*`$. This keeps covariance $I$ and gives cross-covariances $\Phi_{t_j-t_i}$ for $j\ge i$. Projection onto $J$ proves positive definiteness of $C(|t|)$. Continuity at zero is needed for the usual cosine measure.
* For the two-exponential clock let $y=(\omega T/2)^2$. Then $1-\mathbb E\cos(\omega U)=y(3+y)/(1+y)^2$. It dominates $y$ up to $y=1$ and one afterwards, proving the factor two. Cesàro averaging of the cosine transform gives the general lower bound two, with strict penalty for an atom at zero.
* For a countable law first carry mass $1-\epsilon$ on finitely many atoms. Simultaneous approximation gives arbitrarily high frequencies with all their phases arbitrarily close to zero modulo $2\pi$, so no uniform finite constant survives. Four dimensions suffice for a single cosine by taking $J,K$ to be left multiplication by distinct quaternion units and conjugating by $\exp(t\omega K/2)$.
