# Two possible comparison laws

**R332 · Written proof · [Main result](Shares.md)**

What happens if neither end of a link is ever allowed to have reading zero? On the open positive domain the comparison rule has **exactly two families**. One gives the shares of a tangent triangle. The other gives normalized inverse square roots. A boundary condition distinguishes them, but the classification does not need one.

## Statement

Write $a_1=a,a_2=b,a_3=c>0$ and $x=\log a,y=\log b,z=\log c$. Take $C^2$ shares $p_i$ on all positive triples, nonnegative, invariant under common rescaling and summing to one. For $i\ne j$ impose

$$
\partial_{a_j}p_i=s(a_j)\frac{F(a,b,c)}{L(a_i,a_j)} .
$$

Assume $s$ is positive. The positive common factor $F$ is the same on all three links. The positive $C^1$ link $L$ is symmetric and homogeneous of degree one. No regularity at zero is used. The main result shows that $a_i s(a_i)$ is constant by applying row and column conservation to the log response matrix. Absorb that positive constant into $F$, so $s(a)=1/a$.

Require also that $p_i\to0$ when its own reading tends to infinity with the other two fixed. Up to multiplying both $L$ and $F$ by one positive constant, all solutions are as follows.

| Link | Common factor | Share at $a$ |
|---|---|---|
| $L(a,b)=a+b$ | $F=\rho/\pi$ | $p_1=2\arctan(\rho/a)/\pi$ |
| $L(a,b)=\sqrt{ab}$ | $F=1/(2W^2)$ | $p_1=a^{-1/2}/W$ |

Here $\rho=\sqrt{abc/(a+b+c)}$ and $W=a^{-1/2}+b^{-1/2}+c^{-1/2}$. The other two shares follow by relabeling.

The optional boundary shortcut $L(a,0)=a$ rules out the second family. The main result instead uses subdivision and derives the own-reading limit. Even a finite strictly positive one-sided limit for a single fixed positive $a$ suffices to select the first up to scale. The share limit alone allows both.

## 1. The condition that mixed derivatives agree

Put $g(x,y)=L(e^x,e^y)$. In log variables the off-diagonal response is $F/g$. It is invariant under common shifts, so $F$ has degree one in the original readings. In particular $F$ is $C^1$ by the response formula. Mixed derivatives of $p_1,p_2,p_3$ imply

$$
\frac{F_x}{g(y,z)}
=\frac{F_y}{g(x,z)}
=\frac{F_z}{g(x,y)} .
$$

Subscripts on $F$ here denote derivatives in the log variables. Their sum $F_x+F_y+F_z$ equals $F$. Write $A=g(y,z), B=g(x,z), C=g(x,y)$ and $S=A+B+C$. Then

$$
\nabla\log F=(A,B,C)/S .
$$

The right side is $C^1$, so $\log F$ is $C^2$. Symmetry and homogeneity give

$$
g(x,y)=e^{(x+y)/2}H(x-y),\qquad
q(u)=H'(u)/H(u),\qquad P(x,y)=1/g(x,y).
$$

The function $H$ is positive and even, and $q$ is odd. Normalize $H(0)=1$ by rescaling $L,F$ together. Equality $\partial_y(A/S)=\partial_x(B/S)$ says

$$
A_y(B+C)-A C_y-B_x(A+C)+B C_x=0 .
$$

Use $g_x/g=1/2+q(x-y)$ and $g_y/g=1/2-q(x-y)$. Divide the last identity by $ABC$ to obtain

```math
\begin{aligned}
0={}&P(x,y)[q(y-z)-q(x-z)]\\
    &+P(x,z)[q(y-z)+q(x-y)]\\
    &+P(y,z)[q(x-y)-q(x-z)] .
\end{aligned}
\tag{1}
```

### Regularity at equal readings

Differentiating (1) would require $q$ to be $C^1$. This follows even when only $C^1$ regularity of $L$ is given. Substitute $(x,y,z)=(h,0,-u)$ and solve (1) for

$$
q(u+h)=A_0(h,u)q(u)+B_0(h,u)q(h),
$$

where

$$
A_0=\frac{P(h,0)+P(h,-u)}{P(h,0)+P(0,-u)},\qquad
B_0=\frac{P(h,-u)+P(0,-u)}{P(h,0)+P(0,-u)}>0 .
$$

Integrate over $0\le u\le1$. The left side becomes $`\int_h^{h+1}q(v)\,dv`$, continuously differentiable in $h$ because $q$ is continuous. The integrals of $A_0q(u)$ and $B_0$ are continuously differentiable in $h$ by continuity of the respective derivatives on compact rectangles. The second integral is strictly positive. Solving for $q(h)$ proves the required regularity.

## 2. Two ordinary differential identities

Differentiate (1) in $x$ at $(x,y,z)=(0,0,-u)$. Write $\ell(u)=g(0,-u)=e^{-u/2}H(u)$ and $k=q'(0)$. The three differentiated terms are respectively

$$
-q'(u),\quad
\frac{-(1/2+q(u))q(u)+k}{\ell(u)},\quad
\frac{k-q'(u)}{\ell(u)} .
$$

Consequently

$$
(1+\ell(u))q'(u)=2k-(1/2+q(u))q(u).
\tag{2}
$$

This also gives $q\in C^2$. For $u>0$ put

$$
s_0=2\sinh(u/2),\qquad Z=s_0H(u),\qquad
\eta=s_0'/s_0=\tfrac12\coth(u/2).
$$

Subtract the version of (2) at $-u$ from the one at $u$, using $\ell(-u)-\ell(u)=Z$ and the evenness of $q'$. This gives $Zq'=q$. Substituting $\ell q'=q/(e^u-1)$ into (2) gives a second identity. Together they are

$$
q'=q/Z,\qquad q'+q^2+\eta q=2k.
\tag{3}
$$

The first is a homogeneous linear equation for $q$ with a continuous coefficient on every compact subinterval of $(0,\infty)$ once $H$ is fixed. Thus either $q$ vanishes on that whole half-line or it never vanishes there. No division by $q$ at zero is needed.

## 3. The two cases

If $q=0$ on the half-line then $H=1$ everywhere by evenness and normalization. This gives $L(a,b)=\sqrt{ab}$.

Otherwise use $Z'/Z=\eta+q$ and differentiate (3) in both forms:

$$
q''=\frac{q}{Z^2}-(\eta+q)q',
\qquad
q''=-(2q+\eta)q'-\eta' q .
$$

Subtract and divide by the nonzero $q$. Since $\eta'=-1/s_0^2$,

$$
\frac{1}{Z^2}+q'=\frac{1}{s_0^2},
\qquad
1+q Z=H^2,\qquad
q=\frac{H-1/H}{s_0}.
$$

Differentiate $\log |q|$ using the last expression and $H'=qH$. The first identity of (3) now implies

$$
\frac{1}{s_0 H}=\frac{q'}q
=\frac{H+1/H}{s_0}-\eta .
$$

Hence $H=s_0\eta=\cosh(u/2)$. This extends to all real $u$ by continuity and evenness. It gives $L(a,b)=(a+b)/2$ in the normalization $H(0)=1$. Doubling $L$ and $F$ gives the first link in the table.

## 4. Recovering the shares and the exact freedom

For the additive link the log gradient of $\rho$ is $(A,B,C)/S$. Differentiation gives $\partial_y[2\arctan(\rho/a)]=\rho/(a+b)$. The three angles sum to $\pi$ as shown in the [main result](Shares.md). For the geometric link $A/S=a^{-1/2}/W$ and $\partial_x\log(W^{-2})=a^{-1/2}/W$. Also

$$
\partial_y\left(\frac{a^{-1/2}}W\right)=\frac{1}{2W^2\sqrt{ab}} .
$$

Thus both rows solve every equation. For each fixed link the prescribed log gradient determines $F$ up to a positive constant on the connected domain. All off-diagonal derivatives of the shares are then fixed to that same multiple of the table derivatives, and their row sums determine the diagonal ones. Without the own-reading limit the full freedom is

$$
p_i=\lambda p_i^{\mathrm{table}}+\beta_i,\qquad
F=\lambda F^{\mathrm{table}},\qquad
\lambda>0,\quad \beta_i\ge0,\quad \sum_i\beta_i=1-\lambda .
$$

Here nonnegativity of the biases follows by taking each own-reading limit. Requiring those limits to be zero gives $\beta_i=0$ and $\lambda=1$.

The two laws can be separated at ordinary positive readings. At $a=b=c$ all shares are $1/3$ in either normalized model. The cross response per unit log change is $1/(2\pi\sqrt3)$ for the additive law and $1/18$ for the geometric one. This test assumes the same input calibration and normalized shares. The common-factor condition is a substantive dynamical assumption. The argument does not derive it from finite observation.

## 5. If the link has a different positive scale degree

For homogeneity degree $d>0$, use the transformed readings $a^d,b^d,c^d$. The transformed link $L_d(A,B)=L(A^{1/d},B^{1/d})$ has degree one. Derivatives in $\log A$ bring in a factor $1/d$, so the transformed common factor is $F/d$. All other assumptions on the open domain, including the own-reading limit, survive. Thus up to the joint scale of link and factor the original links are $a^d+b^d$ and $(ab)^{d/2}$. Evaluate the table shares on the transformed readings and multiply the corresponding table factor by $d$. The boundary calibration $L(a,0)=a$ fixes $d=1$ as well as the additive choice. Without a calibration, a single response measured at equality need not distinguish the families if $d$ is also allowed to vary.
