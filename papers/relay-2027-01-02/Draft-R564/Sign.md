# A scalar reduction and two moving phases

Put $z_j=e^{i\theta_j}$ with $z_5=1$, $p=\sum z_j$, $`e=\sum_{i<j}z_i z_j`$, $X=|p|^2-5$, $Y=|e|^2-10-3X$. Thus X counts oriented edges and Y counts products with two distinct positive and two distinct negative indices, each once. In the R563 periodic symbol let $c=\cos t$. Then

$$
 \det A=F^2,\quad F=C-aX+bY,\quad
 C=1059.0625-687.5c+101c^2,\quad a=55.375-27.5c+4c^2,\quad b=6.25 .
$$

To derive this, rotate the phases to put $p\ge0$ and use the two site combinations in R560. The Clifford matrices on real and imaginary coefficients are scaled quaternions. A common change of left and right spin bases makes the real matrix $xI$ and the imaginary one $\mathrm{diag}(y,\bar y)$ by first removing the unit quaternion of the real matrix and then diagonalizing the remaining quaternion. Singular cases follow by continuity. In each spin block set $u=p^2$, $T=(5\sum z_j^2-p^2)/4=x^2-|y|^2+2ix\Re y$ and $A_0=31.25-11c$. The two four-dimensional determinants coincide. Expansion with hand-changing block $`\left(\begin{smallmatrix}iy&-x\\x&-iy\end{smallmatrix}\right)`$ gives

$$
 (A_0+u)^2-4u(5.5-c)^2+2A_0(25-u)/4-2u\Re T+|T|^2 .
$$

Use $u^2-2u\Re T+|T|^2=25|e|^2/4$. The determinant at coincidence and invertibility give $F>0$. Thus $`g=2\int\log F\,dt/(2\pi)`$.

**Exact restriction.** Vary any two phases $v,w$, holding the other three equal. Then

$$
 F=K-A_1(\cos v+\cos w)+B\cos(v+w)+D\cos(v-w)
$$

where $K=C-6a$, $A_1=6(a-b)$, $B=6b$, $D=12b-2a$. Write $u_1=A_1/K$. On the whole interval $`0<u_1<1`$, $`D<B`$, $A_1^2>2KB$. Indeed with $s=1-c$ the last difference is $2540.625+8340s+15294s^2+5616s^3+576s^4$ and $K-A_1$ also has positive coefficients. Consequently

$$
 F/K=(1-u_1\cos v)(1-u_1\cos w)-R,\quad
 R=(u_1^2/2-B/K)\cos(v+w)+(u_1^2/2-D/K)\cos(v-w).
$$

The inverse product has strictly positive Fourier coefficients by the geometric series, as do its products with R. The latter ratio has maximum modulus at zero, strictly below one by $F(0,0)>0$. Expanding the logarithm now gives **strictly negative Fourier coefficients for every nonconstant mode on this two-torus**, preserved by integration over t. The same argument by collecting coefficients covers one-dimensional subtori through the identity in that slice. These restricted coefficients sum families of full coefficients, so this argument alone does not settle the four-torus.

[The grid check](fourier.py) found no positive nonconstant modes on 16, 25 and 32 points per axis. At size 25 the largest was about $`-1.9\,10^{-12}`$ with both 44 and 90 integration nodes. At 32 the smallest magnitude was close to floating-point precision. These are aliased signs.

## Why the unresolved signs matter

For $1/8\le\alpha<1/4$ the [partition theorem](Places.md) makes every maximizing group a singleton. The position dependence is then precisely maximization of

```math
 E(\mu)=\iint g(x-y)\,d\mu(x)\,d\mu(y),\qquad
 \mu=q^{-1}\sum_a\delta_{x_a}.
```

The diagonal contributes a constant and g is even by the scalar expression. As q increases every weak limit of maximizing empirical measures maximizes E over all probability measures. Indeed any competitor can be weakly approximated by q equally weighted points by discretization and rounding. Compactness gives subsequences and continuity of the bounded kernel transfers the inequality. This reasoning applies also with positions restricted to a fixed subtorus.

On the full torus, smoothness gives an absolutely convergent Fourier series. With Haar normalization

```math
 E(\mu)-E(\mathrm{Haar})=\sum_{n\ne0}\widehat g(n)\,|\widehat\mu(n)|^2 .
```

Strict negativity at every nonzero index makes Haar the unique maximizer by uniqueness of Fourier coefficients. A positive coefficient disproves Haar optimality by taking density $1+\epsilon\cos(n\cdot x)$ for small nonzero $\epsilon$. If the signs are nonpositive but one vanishes, this same example disproves uniqueness.

Thus the restricted two-phase result proves convergence to uniform measure **for the problem restricted to those two phases**. It makes no assertion that the unrestricted maximizers select this restriction. Even a proof of full uniformity would leave the operational metric and the physical meaning of the coordinates to derive. Four input phases are already present.

The [transcript](fourier.txt) includes direct comparison with the eight-dimensional symbol on 240 inputs. The grid portion is diagnostic. Finite Fourier transforms sum aliased continuum coefficients, and numerical sign checks near zero are especially sensitive to rounding.
