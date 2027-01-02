# Why integrating the layer angle matters

Independent check for R565. I use the scalar polynomial $F=C-aX+bY$ from [R564](../Draft-R564/Sign.md). The coefficient of $\log F$ at $(1,1,0,-1,-1)$ **exceeds $0.001$ at $c=1$**. The corresponding coefficient of the actual $g=2\int\log F$ **is below $-0.002$**. Thus a proof requiring a uniform sign before integration would fail. The other three nonconstant orbits of root length at most two also have averaged coefficients below $-0.002$. These are finite coefficient checks.

Run [fixed_slice.py](fixed_slice.py) with Python 3. All sign comparisons use integers and rational numbers. The last printed intervals use decimal approximations only for display.

## Bounds for the certificate

Set $s=1-\cos t$ and $x_{ij}=|z_i-z_j|^2$. Sum $x_{ij}x_{kl}$ over the 15 unordered disjoint pairs of unordered edges to get $M=60-6X+2Y\ge0$ by expansion. Then

$$
 F=22.5625+95.5s+21s^2+
 (13.125+19.5s+4s^2)(20-X)+3.125M .
$$

Thus for real $s\in[0,2]$, $C-20a+30b\le F\le C+5a+30b$ since $-5\le X\le20$ and $Y\le30$. Also $0\le\partial_s\log F\le5$ by bounding the derivatives of the two quadratics by five times their values. The script replaces $s$ at $t=j\pi/16$ by $p/10^6$ using the degree-24 cosine polynomial, with absolute error below $10^{-6}$ by the next term, the indicated rational bound for $\pi$ and rounding.

For complex $t$ with $|\Im t|\le0.4$, $\Re s>-.082$, $|\Im s|<.412$, $|s|<2.1$. Both displayed quadratics have real part greater than ten, so the principal logarithm is analytic. The original formula gives $|F|<4000$ by the triangle inequality. Hence $|\log F|<10$ throughout that strip. Moving the integration contour gives a Fourier bound $10e^{-0.4|k|}$ in t. Summing multiples of 32 outside zero bounds the trapezoid error by $20/(e^{12.8}-1)<20/349999$. All these bounds persist after taking a spatial Fourier coefficient.

At a rational node, scale F by $16\cdot10^{12}$ to an integer Laurent polynomial P, which changes only the constant term of its logarithm. Enclose $P\in[l^2,h^2]$ with positive integers and set

$$
 U=(h^2+l^2-2P)/(h^2-l^2),\qquad r=(h-l)/(h+l).
$$

Since $P=(h+l)^2(1-2rU+r^2)/4$, the nonconstant coefficients of $-\log P$ are those of $\sum_{k\ge1}2r^k T_k(U)/k$ for Chebyshev polynomials $T_k$. Uniform truncation error is bounded by $2r^{n+1}/((n+1)(1-r))$. The script uses the Chebyshev recurrence on integer coefficients after clearing the denominator at each order. Each exponent changes by at most one per coordinate per multiplication. Permutations and global sign reversal identify equivalent coefficients. This calculation incurs no spatial aliasing.

