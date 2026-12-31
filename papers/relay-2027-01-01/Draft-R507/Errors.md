# How much joint disturbance can imperfect memory tests hide?

Let $F$ be a common positive trace-preserving linear map on all Hermitian inputs of $\mathbb C^d\otimes\mathbb C^m$, $m\ge2$. Include entangled inputs in the domain. Prepare the active system in $I_d/d$. For a memory line $P$ let
$$
f(P)=1-\mathrm{Tr}[(I\otimes P)F(I_d/d\otimes P)].
$$
Suppose $f(P)\le\epsilon$ on the following $m^2$ rays,

```math
e_j,\qquad (e_j+e_k)/\sqrt2,\qquad (e_j+i e_k)/\sqrt2
\quad (j<k),
```

where all coordinate rays are included. Write $`E(X)=\mathrm{Tr}_M F(X\otimes I_m/m)`$ and $`D(U,V)=\|U-V\|_1/2`$. The same norm formula applies when a comparison operator need not be positive.

**Joint bound.** Put $h=\sqrt{d\epsilon}$ and $\Delta=(2m-1)(12h+27h^2)$. For every joint density $W$,

```math
D(F(W),(E\otimes\mathrm{id}_m)(W))\le\Delta .
```

For $m\ge d$ there is an explicit completely positive trace-preserving map $T$ with

```math
\boxed{\displaystyle
\sup_W D(F(W),(T\otimes\mathrm{id}_m)(W))
\le\min\left(1,\ 2\Delta+\frac{10(m+1)d\epsilon}{m-1+10d\epsilon}\right).}
```

The exponent $1/2$ is optimal for fixed dimensions. The constants are upper bounds.

## 1. Recover the two missing signs

Write $D_j=e_je_j^\dagger$. For each pair write $P_\pm$ for the rays of $(e_j\pm z e_k)/\sqrt2$, taking $z=1$ or $i$. Only $P_+$ was tested. Set $S=D_j+D_k$, $X=P_+-P_-$ and $Z=D_j-D_k$. Average the failures at the two lines
$$
(S+tX\pm\sqrt{1-t^2}Z)/2,\qquad -1\le t\le1.
$$
The result $p(t)$ is quadratic or lower since the failure is quadratic in the projector and odd powers of the radical cancel. Thus
$$
0\le8p(1/2)=-p(-1)+6p(0)+3p(1).
$$
As $p(0)$ averages the coordinate failures, this gives $f(P_-)\le9\epsilon$. The intermediate lines are used only in the proof.

## 2. Compare the active outputs

Fix any active density $\rho$. Its failure on $P$ is at most $d f(P)$ by $\rho\le I_d$ and positivity. Write

```math
F(\rho\otimes P)=A_P\otimes P+R_P,\qquad
A_P=\mathrm{Tr}_M F(\rho\otimes P).
```

For actual failure $a$, $`\|R_P\|_1/2\le\sqrt a+a`$. Indeed, project a purification of the output onto the passing subspace and normalize. Its trace distance from the original purification is $\sqrt a$ by their overlap. The original active marginal mixes the conditional active states with weights $1-a,a$, so the passing marginal differs from it by at most $a$. Partial trace contracts distance. The bound at $a=1$ is immediate.

Hence $`\|R_P\|_1/2`$ is at most $g=h+h^2$ on tested lines and $u=3h+9h^2$ on the missing signs. By linearity $A_j+A_k=A_++A_-$, with coordinate subscripts denoting $D_j,D_k$. Also
$$
A_j\otimes D_j+A_k\otimes D_k-A_+\otimes P_+-A_-\otimes P_-
$$
has half trace norm at most $s=3g+u$. Contract its memory factor against $Z$ or $X$. Both contractions have trace-norm bound one by duality, so
$$
D(A_j,A_k)\le s,\qquad D(A_+,A_-)\le s.
$$
The coordinate average is $E(\rho)$, hence each coordinate output is within $s$ of it. Each sign output is within $s/2$ of $(A_j+A_k)/2$, hence within $3s/2$ of $E(\rho)$. It follows for $`L=F-E\otimes\mathrm{id}_m`$ that

```math
\tfrac12\|L(H\otimes P)\|_1\le (u+3s/2)\|H\|_1=(12h+27h^2)\|H\|_1
```

for all these lines and all active Hermitian $H$, by splitting into positive and negative parts.

## 3. Include entanglement

By convexity take $W=vv^\dagger$, $v=\sum_j x_j\otimes e_j$, $`a_j=\|x_j\|`$, $\sum_j a_j^2=1$. The diagonal terms cost $\sum_j a_j^2=1$ in the previous estimate. For each $`j<k`$, write $x_jx_k^\dagger=H+iK$ with $H,K$ Hermitian and $`\|H\|_1,\|K\|_1\le a_ja_k`$. The pair of off-diagonal blocks equals $H\otimes X_1-K\otimes X_i$, where $X_z=P_+-P_-$ uses phase $z$. This costs at most $4a_ja_k$. The total factor is

```math
1+4\sum_{j<k}a_ja_k=2(\sum_j a_j)^2-1\le2m-1.
```

This proves the first bound on the full joint state space.

## 4. Obtain a channel when the memory is large enough

Average $F$ over unitary changes of memory basis before the operation and their inverses afterwards, obtaining $F'$. This mathematical average preserves positivity, trace, the active marginal $E$ and the bound $\Delta$ because $`E\otimes\mathrm{id}_m`$ commutes with every basis change. Consequently $D(F(W),F'(W))\le2\Delta$.

The unitaries fixing $P$ force $F'(X\otimes P)$ to have one block along $P$ and equal blocks on its complement. By covariance the active maps are independent of $P$. Thus for positive maps $A,B$ with $A+B=E$,
$$
F'(X\otimes P)=A(X)\otimes P+B(X)\otimes(I-P)/(m-1).
$$
Let $`b=\mathrm{Tr}\, B(I_d)=d\,\mathbb E_{\rm Haar} f(P)`$. The finite tests give $b\le 10d\epsilon$. In fact,

```math
m(m+1)\mathbb E_{\rm Haar} f(P)
=\sum_{j<k}\sum_{z=1,-1,i,-i} f(P_{jk}^z)+(3-m)\sum_j f(D_j),
```

where $P_{jk}^z$ is the ray of $e_j+z e_k$. To check it replace $f(P)$ by $P\otimes P$. The sum on the right expands to $I+\mathrm{Swap}$. The uniform moment on the left gives the same matrix by phase and permutation invariance, since rotating two coordinates by $45^\circ$ makes the fourth moment twice the mixed squared moment and the squared norm is one. This proves the identity for the quadratic failure, using $`\mathrm{Tr}\,P=1`$. Each pair contributes at most $20\epsilon$, and a negative coordinate term can be discarded for the upper bound.

The same signed average applied to $`\mathrm{Tr}_M[(I\otimes(I-P))F(X\otimes P)]`$ gives $B(X)$. Thus one can construct the channel from $E$ and the unnormalized active outputs on memory failure for a spanning set of active inputs and the full list of signs.

Define
$$
C(X)=(m-1)E(X)-mB(X)+\mathrm{Tr}(X)B(I_d).
$$
It is completely positive. Indeed the memory blocks of $(m-1)F'(ww^\dagger)$ on the first $d$ memory coordinates, $w=\sum_{j=1}^d e_j\otimes e_j$, are $C(e_j e_k^\dagger)$ by complex-linear extension of the preceding formula. This positive block matrix factors into outer products, whose vectors reshape into Kraus matrices. For any active density $\sigma$ set

```math
T(X)=\frac{C(X)+m\mathrm{Tr}(B(X))\,\sigma}{m-1+b}.
```

The added term measures a positive functional and prepares $\sigma$, so it too is completely positive. Taking traces verifies preservation of trace.

For joint $W$ with marginals $\rho,\mu$, let $`\nu=((\mathrm{Tr}\circ B)\otimes\mathrm{id}_m)(W)\ge0`$. Direct subtraction gives

```math
(m-1+b)\big[(T\otimes\mathrm{id}_m)(W)-F'(W)\big]
=B(I_d)\otimes\mu+m\sigma\otimes\nu
-B(\rho)\otimes I_m-b F'(W).
```

The first two positive terms have total trace $`b+m\mathrm{Tr}\,B(\rho)\le(m+1)b`$. This bounds the trace of the positive part. Divide, use $b\le10d\epsilon$ and add $2\Delta$ to obtain the boxed result. The construction depends on the law. The survival data alone give the guarantee without identifying the active channel.

## 5. Sharp order and scope

Apply a memory unitary that multiplies $e_1$ by $e^{i\theta}$ and leaves all other coordinates alone. The maximum tested failure is $\epsilon=\sin^2(\theta/2)$. On the balanced first pair the memory output has trace distance $\sqrt\epsilon$ from the input. Discarding the active output gives this lower bound against **every** channel with untouched memory. The active marginal here is exactly the identity.

The bounds concern joint states on the specified two systems. They assume reliable preparation and readout and upper bounds on the true failure probabilities. They do not address a third reference system or sampling uncertainty.
