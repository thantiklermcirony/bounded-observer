# Reading the fluctuations without measuring the matrices

**R567 · Deterministic route theorem · Written proof for review**  
[Original statistic](../Draft-R566/Fluctuations.md) · [Matrix law](Matrix.md) · [Cost lower bound](Limits.md) · [Paired version](Pair.md) · [Finite checks](pulse.py) · [Transcript](pulse.txt)

The derivative in R566 looked as though the observer needed a knob on every matrix element. Here the reader needs coherent choice of routes, the original reversible doors, a mixed carrier and one control bit. It implements a phase experiment on the force. There is a substantial price in time and control. The gates and the stability of the doors are assumptions.

## 1. Precise statement

Use the R566 polynomial regime $b=3/4$, $\beta=q^{96}$, $a=m^{-1/10}$, $t=\lfloor m^{1/3}\rfloor$, $m=O(\log\log q)$ growing as in [Polynomial](../Draft-R566/Polynomial.md). Put $D=\sqrt{\beta/q}$. Take an R566 test $f$ supported in a fixed compact annulus $`0<c_0\le |p|\le C_0`$. Thus $f$ is smooth with $f(-p)=\overline{f(p)}$. The annulus keeps all selected wavelengths on comparable scales.

For every fixed real $s$ there is a deterministic, tuple-independent closed route $P_{f,s}$ with

```math
 \|P_{f,s}(U)-\exp(i s B_f(U))\|_{\rm op}=o(1),
 \qquad B_f=M_f/\sqrt q,
 \qquad \mathrm{length}(P_{f,s})=O_f(|s|D/a).
```

The error is uniform on $S\le Cq^2\log(q)/\beta$ for any fixed $C$. This event has probability tending to one under the full equilibrium. Count each use of a fundamental door or its inverse as one step. The circuit preserves the relative phase of two paths. Each route is invariant under multiplying any of the five doors by a scalar phase. A change of bases at the two sites conjugates the final word at home.

The readout is a trace. Put the control in $|+\rangle$ and use a maximally mixed home carrier. Branch one executes this word while branch zero does exact out-and-back trips of the same length. An $X$ or $Y$ measurement gives the real or imaginary part of $\tau_q(P_{f,s})$, where $\tau_q=\mathrm{tr}/q$. Fixed products are allowed. In this formula the branch convention is $|0\rangle I+|1\rangle P$ on a balanced input. With a paired carrier the same experiment gives $|\tau_q(P_{f,s})|^2$ exactly. No eigenbasis, frozen pure reference of size $q$ or fractional power of an unknown door is used. The control and route counter are additional systems.

## 2. A force is a sum of closed loops

Write $\mathcal A_W T=WTW^\dagger$ and $`\mathrm{Im}\,W=(W-W^\dagger)/(2i)`$. For $`i<j<k`$ use

```math
 A=U_iU_j^\dagger,\qquad B=U_kU_j^\dagger,\qquad L=ABA^\dagger B^\dagger,\qquad H=\mathrm{Im}\,L.
```

Here $A,B$ are two trips and $L$ is the original six-step ring after cancellation. We reserve $`A_0=[r_1\,r_2\,r_3\,r_4]`$ for the coordinate map of the paper. With $Y_i$ in the left tangent frame, put $u=Y_i-\mathcal A_A Y_j$, $v=Y_k-\mathcal A_B Y_j$. Exactly,

```math
 d(q-\mathrm{Re}\,\mathrm{tr}L)[Y]=
 \mathrm{tr}\,H\{(1-\mathcal A_B)u+(\mathcal A_A-1)v\}.
```

Indeed $`dL\,L^\dagger/i=u+\mathcal A_Av-\mathcal A_{ABA^\dagger}u-\mathcal A_L v`$. Since $ABA^\dagger=LB$ and $L$ fixes $H$ under conjugation, the trace gives the formula. Inserting the four-component operator test $Y_f(T)$ from R566 gives a linear map $T\mapsto G_{ijk}T$ in braces, and hence

```math
 B_f=D\sum_{i<j<k}G_{ijk}^*H_{ijk}.
```

We need only a sum of signed conjugations of the Hermitian loop parts. All coefficients are real. Expanding the exact R566 return sum gives total absolute coefficient bounded by $C_f t/a$ and conjugating words of length $O(m+t)$ before the factor $D$. This direct construction already works. The saving below uses the area of a longer loop.

## 3. The error allowed in changing order

On the cutoff write $\eta=\sqrt{2S}=O(q\sqrt{\log q/\beta})$. Every $`\|L-I\|_F\le\eta`$. The relative unitaries $V_i=U_iU_5^\dagger$ therefore commute up to an error $\eta$ in Frobenius norm by taking a triple containing 5. The same holds for inverse letters. Sorting $n$ letters changes the word by at most $n^2\eta$ in operator norm by telescoping. Conjugation on a matrix $H$ of norm at most $\eta$ thus changes the result by at most $2n^2\eta^2$ in operator norm. We can therefore do Laurent algebra on the conjugating words at an error $P_m\eta^2$ before the factor $D$, whenever the lengths and total absolute coefficients are bounded by a polynomial $P_m$ in $m$. Neither the number of summands nor a spectral gap assumption is needed for this bound.

A rectangle with sides $R$ is the word $L_R=A^R B^R A^{-R} B^{-R}$. The identities for group commutators give it as an ordered product of the $R^2$ conjugates of $L$ by $B^vA^u$, $`0\le u,v<R`$. Indeed first expand the second power using $[X,YZ]=[X,Y]\mathcal A_Y[X,Z]$ and then use $[XY,Z]=\mathcal A_X[Y,Z][X,Z]$. For a product of $n$ unitaries at distance at most $\eta$ from identity the difference between its increment and the sum of their increments is at most $\binom n2\eta^2$, by telescoping twice. Thus, with $D_R(z)=\sum_{u=0}^{R-1}z^u$,

```math
 \mathrm{Im}\,L_R=D_R(\mathcal A_B)D_R(\mathcal A_A)H+O(R^4\eta^2).
```

In particular $`\|L_R-I\|\le R^2\eta`$. A single loop of length $8R$ accumulates the leading effect of $R^2$ small loops.

## 4. Matching the measurement with rectangles

After sorting, write $z_i=e^{i\theta_i}$ with $z_5=1$, $x=z_i/z_j$, $y=z_k/z_j$, $K=25-|\sum z_i|^2$, $\lambda=1-K/25$. Let $f_m$ be the R566 Fourier truncation of $f(A_0\theta/a)$. The commuting multiplier of $G_{ijk}$ is

```math
 g_m=(1-y)b_i+(y-x)b_j+(x-1)b_k,\qquad
 b=\frac{\sqrt{|\det A_0|}}{2a}\frac{4(1-\lambda^t)}{K}\,O^T f_m .
```

Here $b$ is a vector of five coefficients, unrelated to the stack parameter. The ratio extends by the geometric sum. Write $g$ for the same smooth function using the untruncated test. The adjoint multiplier is $\bar g_m$.

Choose $R=\lfloor c/a\rfloor$ with $c>0$ fixed sufficiently small that $R|\theta_i-\theta_j|<\pi$ on the untruncated support for every pair. There $|D_R(x)|,|D_R(y)|\ge 2R/\pi$. Define

$$
 h=\bar g/(D_R(y)D_R(x))
$$

on a neighborhood of the support and zero elsewhere. Then $h(-\theta)=\overline{h(\theta)}$. In rescaled coordinates all fixed derivatives of $h$ are bounded independently of $m$. Indeed on the support $K\asymp a^2$ and $1-\lambda^t$ has bounded rescaled derivatives by $t a^2\to\infty$ and exponential decay of $\lambda^t$. The differences $1-x,1-y$ are $O(a)$ with all rescaled derivatives. Thus $g=O(a^{-2})$ in these norms. Each $D_R/R$ and its inverse have bounded rescaled derivatives there.

By integration by parts $|\widehat h(n)|\le C_j a^4(1+a|n|)^{-j}$ for every fixed $j$. In particular the absolute sum is bounded and its first length moment is $O(1/a)$. Let $h_m$ be its truncation to the same box as $f_m$. Define a second, finite polynomial

$$
 r_m=\bar g_m-h_m D_R(y)D_R(x).
$$

Its absolute Fourier sum decreases faster than every inverse power of $m$. Use the tail bounds for both $h$ and $f(A_0\theta/a)$ and the absolute sum bounds $R^2$ for the two Dirichlet sums and $4t/25$ for the return sum. All other factors cost at most a fixed power of $m$ and $ma\to\infty$ as a power. Importantly, **retain** this residual. A superpolynomially small tail in $m$ alone would not cover the amplification in $q$.

Implement each Fourier term of $h_m$ by conjugating $L_R$ by the ordered word $V_1^{n_1}\cdots V_4^{n_4}$. Implement each term of $r_m$ with $L$ in place of $L_R$. After sorting, the exact polynomial identity recovers $\bar g_m$. Sections 2 and 3 give a list of unitary words $W_j$ of lengths $\ell_j$ and signed real coefficients $c_j$ with

```math
 \left\|B_f-D\sum_j c_j\,\mathrm{Im}\,W_j\right\|\le D P_m\eta^2,\qquad
 \sum_j |c_j|=O_f(1),\qquad
 \sum_j |c_j|\ell_j=O_f(1/a).
```

The last bound uses $`\ell_j\le8R+4\|n\|_1`$ for the rectangles and the small residual for the others. There are $O(m^4)$ distinct labels since the polynomials are supported in a box of side $O(m+t+R)$. Each word differs from identity by $O(R^2\eta)$.

## 5. Integer trips and a finite clock

Divide the exposure into $N=q^2$ identical cycles. In one cycle perform each $W_j$ exactly $\lfloor |s|D|c_j|/N\rfloor$ times, using its inverse when $s c_j<0$. A compilation from approximate coefficients only needs the signed counts correct to one or two units, so ties do not require an exact comparison of real numbers. For computable tests with computable integration bounds this is finite classical precomputation. Choose counts conservatively, or allow $O(N P_m)$ extra steps, negligible at any fixed nonzero $s$. For $s=0$ use the empty word.

To bound the error use $`\|W-I-i\,\mathrm{Im}\,W\|\le\|W-I\|^2/2`$. The sum of the distances of the factors of one cycle from identity is $O_f(|s|D R^2\eta/N)$ with ideal floors. The deviation of their product from the exponential of the sum of the skew parts is bounded by a constant times the square of that sum of distances, by telescoping and the integral exponential remainder for skew generators. Thus after $N$ cycles the total error is bounded by

$$
 C_{f,s}P_m\left(D\eta^2+N\eta+\frac{D^2\eta^2}{N}\right)=o(1).
$$

The first term is sorting and linearization, the second integer rounding, the third the within-cycle product. Indeed $\eta=O(q^{-47}\sqrt{\log q})$, $D=q^{47.5}$ and the last term before $P_m$ is $O(\log(q)/q)$. Errors accumulate linearly because the products are unitary. Total length is at most $|s|D\sum_j |c_j|\ell_j$. This proves the claim.

A read-only table of $O_f(m^4\log q)$ bits is sufficient for the words, powers and signs. Position, repetition, cycle and label counters require $O(\log q)$ working bits at fixed test and exposure, beyond the mixed carrier and the single coherent path bit. To see a reversible clock explicitly, order the valid tuples of these counters cyclically. Advancing to the next valid tuple is a permutation, extended by identity on unused bit strings. A tick applies the scheduled step conditioned on the current tuple and branch, then advances the permutation. In the direct sum of the two sites each door and its reverse form one unitary swap. Both branches have the same site at every tick. The last return restores the initial counter. A distinguished return flag can trigger measurement. No feed from unknown eigenvalues or from an external sequence of real-valued gate angles is required.

This is a finite controller construction. It assumes a program, a clock transition, a prepared path bit, stable doors, direction reversal, and control of which path is taken. It counts door queries and memory. It makes no claim about the physical work of building, operating or resetting those resources. At worst-case per-query unitary error $\delta$ the product error is at most length times $\delta$. Thus $\delta=o(a/D)$ suffices for this construction. With the stated growth law this is extremely demanding.

## 6. Testable content

With both positive and negative exposures the control can compare any fixed ordered product. A bounded mean of the bit can be estimated to fixed additive error at fixed confidence by a constant number of independent preparations. The stronger [matrix result](Matrix.md) predicts the limiting trace laws. [The lower bound](Limits.md) asks if another reader can get this information in fewer queries in a specified comparison problem. An observer told the theoretical distribution could of course report its expected value without measuring anything. That is why the comparison uses unknown alternative tuples.

The finite checks test the differential formula, rectangle signs and empirical error scaling, and a small pulse compilation. No large equilibrium has been simulated.
