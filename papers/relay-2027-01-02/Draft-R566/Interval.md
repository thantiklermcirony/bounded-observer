# A compatible interval of stack parameters

**R566 · Written proof with an integer certificate**  
[Main paper](paper/SharedPole.pdf) · [R565 proof](../Draft-R565/paper/Uniformity.pdf) · [Certificate](interval.py) · [Output](interval.txt) · [Independent convolution](paircheck.py) · [Output](paircheck.txt)

## 1. Statement and determinant

Fix $1/2\le b<1$. For any nonzero balanced five-index $n$ write $`d(n)=\|n\|_1/2`$ and $J=\max(7,d(n))$. With $\rho=1-(1-b)^2/10$,

$$
 -\widehat g(n)\ge 2000^{-J}/J,\qquad
 \sum_{d(n)\ge \ell}|\widehat g(n)|
 \le 4\rho^\ell/(\ell(1-\rho)),\quad \ell\ge13 .
$$

One may use $\rho=99/100$ throughout $[1/2,3/4]$. At $1/2$ the sharper R565 bound stands. This concerns the periodic bulk. Together with the main paper it gives a compatible interval $[3\sqrt{10}/2-4,1)$ for the two criteria studied. Other choices besides $3/4$ survive.

Use the Laurent sums of R565. Put $p=\sum z_i$, $`e=\sum_{i<j}z_iz_j`$, $X=|p|^2-5$, $Y=|e|^2-10-3X$. Set $h=5+b$, $c=\cos u$, $v=h^2+1-2hc$. The [R564 reduction](../Draft-R564/Sign.md) works with $5.5$ replaced by $h$ and $A_0$ by $v$. Its four-dimensional determinant becomes $v^2+(-5v/2+4(1-c^2))|p|^2+25v/2+25|e|^2/4$. Thus the periodic determinant is $F^2$ with

```math
 F=C-a_0X+\tfrac{25}4Y,\quad
 C=v^2+\tfrac{125}{2}+20(1-c^2),\quad
 a_0=\tfrac52v-\tfrac{75}4-4(1-c^2),\quad
 g=2\int_0^{2\pi}\log F\,\frac{du}{2\pi}.
```

Section 3 excludes zeros. At $z_i=1$ the square root has value $|b-e^{iu}|^2|b+10-e^{iu}|^2>0$, fixing its sign.

## 2. Uniform sign proof

Write $x=2b-1$, $a=11+x$, $A=12+X$, $B=Y+19X/4$. Put

$$
 P=10a^2+151-40ac+64c^2,\qquad
 R=(a^2+4-4ac)^2+1320-320c^2+12P.
$$

Then $16F=R-PA+100B$. With $t=P/R$ and $r=100R/P^2$ the series is the one in R565 §§2–4. The Laurent signs at $r=2$, induction in steps of thirteen and expansion in $2-r$ are independent of $b$. See the [Lean induction](../Draft-R565/Stride.lean). The following checks are parameter-dependent.

* Throughout $-1\le c\le1$, $`0<t<1/16`$, $`0<r<2`$. Both roots of $Ry^2-32Py+12500=0$ are positive, real and smaller than $\rho$. The tests are $P>0$, $R>16P$, $2P^2>100R$, $1024P^2>50000R$, $\rho R>16P$ and $\rho^2 R-32\rho P+12500>0$. The last two put the comparison point above the midpoint and outside the root interval. The last inequality need only hold for $x<1$. The same two tests apply at $99/100$ for $x\le1/2$.
* On $-1\le c\le0$, $40P>R$ and $9P^2>500R$, so $t>1/40$ and $2-r>1/5$.
* The scalar tests use $1-c$, or $-c=z/(1+z)$ on the negative half. Clear denominators after $x=y/(1+y)$, or $x=y/(2+2y)$ for the smaller interval. The degree in $y$ is at most eight. The integer program checks coefficients and necessary endpoints. Interpolation uses the degree bound with two extra nodes.

For the three exceptional orbits in R565 the first twelve terms have numerator

```math
 N_n=\sum_{j=1}^{12}\sum_{i=0}^{\lfloor j/2\rfloor}
 \frac{12!}{j-i}\binom{j-i}{i}(-25)^iP^{j-2i}R^{12-j+i}
 [n]\{A^{j-2i}(4B)^i\}
```

over $12!R^{12}$. Pair $c$ with $-c$. The numerator $N_n(c)R(-c)^{12}+N_n(-c)R(c)^{12}$ is even in $c$, of degree at most 24 in $w=1-c^2$ and at most 96 in $x$. For each coefficient of $w$ interpolate at integers 0 through 96, check nodes 97 and 98, then substitute $x=y/(1+y)$ and multiply by $(1+y)^{96}$. All $3\cdot25\cdot97=7275$ coefficients are strictly positive. Integer arithmetic proves the sign on the entire interval. The columns at $b=1/2$ match R565. At $b=3/4$ independent convolution gives identical integers after multiplying by $2^{96}$.

From degree 13 onward the negative logarithm has nonnegative Laurent coefficients. At each degree $j$ their sum is bounded by $2\rho^j/j$ using the two roots at all $z_i=1$. This gives absolute convergence. Degree $j$ cannot reach $d>j$, giving the tail including the factor two in $g$. Every nonzero $n$ is a sum of $J$ roots of $X$, splitting a root through a third index as necessary. The degree $2J$ correction in $2-r$ from R565 alone supplies $`((2-r)t^2\,19/4)^J/J`$ on the negative half of the layer cosine. Its base exceeds $1/2000$. The half measure cancels the factor two in $g$, giving strictness.

## 3. Uniform inverse away from the origin

The [sector argument](../Draft-R560/Crossover.md) works for each fixed $b$ in this interval. Rotate the phases so $p$ is real nonnegative and put $\delta=5-|p|$. For $b+\delta\ge1.05$ the Hermitian part of the open matrix dominates $0.05 I$. Otherwise $\delta<0.55$. The symmetric site block has least singular value at least $\sqrt{(5/4)\delta(2-\delta)}$ from the imaginary spin coupling. Indeed the sum of the rotated sines is zero and the sum of squared cosine deficits is at most $\delta^2$. In the antisymmetric block the inverse norm is at most $1/(b+10-\delta-1)$. The coupling between these blocks has norm at most $\delta$ by the zero sum of the spin table. Its Schur correction is therefore smaller than half the symmetric lower bound for $0<\delta<0.55$. This proves a uniform $O(\delta^{-1/2})$ inverse bound there, independent of height. With the reference phase fixed, $\delta$ vanishes only at the origin.

The estimates hold with the shift replaced by a unit scalar. At the origin the periodic site scales $b,b+10$ are off the unit circle. Compactness gives a bounded periodic inverse. The open matrix instead has the singular endpoint contribution on page 4 of the paper.
