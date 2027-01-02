# One detector for all nine hidden laws

**R577 · From a binary test to a complete finite decision**  
[Three-tick detector](Internal.md) · [Why nine](Partner.md) · [Matrix tests](nine.py) · [Output](nine.txt)

In our specified family, complete ordinary frequency data still permit nine different dynamics. With an additional reflection about a stored origin and a spin flip, the three-tick programme works twice in succession as a single yes-or-no test for the reference walk. There is a more powerful procedure using direct control of the internal branch. It identifies all nine in five forward calls including the first prescribed launch. No exact test of even the reference against the other eight can use fewer than five such calls under the forward-access convention below.

## 1. The unknown is two independent phases

Let $\omega=\exp(2\pi i/3)$. The [isospectral classification](Partner.md) gives $D=\omega^m e^{-2\pi i nX/3}$. Its two eigenvalues on the $X$ spin lines are

$$
 d_+=\omega^{m-n},\qquad d_-=\omega^{m+n}.
$$

The labels $m,n$ independently range over three choices, and so do the two exponents since two is invertible modulo three. The hidden operation at the start of each tick is $C_D=P_+\otimes I+P_-\otimes D$, using the plus and minus **branch** projections. The spin and branch are different two-state systems. Neither protocol touches the conserved record. The known part of each tick follows $C_D$.

## 2. Use the same spin twice

Number the sites relative to the stored origin $o$. Let $\mathcal R_o$ send $j$ to $2o-j$ modulo three, and set $J=\mathcal R_o\otimes I_{\rm branch}\otimes Y_{\rm spin}$. This reflection and a spin flip commute as a pair with both known ticks $E_I$ and $B_I$. Indeed the reflection reverses the displacement while $Y$ interchanges the two $X$ spin lines. The second mark is implemented by the singlet exchange of [Internal](Internal.md), with no readout of that mark.

Use the same coherent schedules 100 and 111 with weights $1/3$ and $2/3$. Conjugate **only the last tick of 111** by $J$. Keep the same conditional displacement correction and final home-and-programme detector. Conjugating this last tick changes only its input delay, from $D$ to $YDY$.

Consider a spin input on the $s$ line of $X$. The hidden part of the first tick is inactive on the prescribed plus launch. A signed tick flips the spin line. An unsigned tick preserves it. The second hidden phase is therefore $d_{-s}$ in both schedules. In 100 the third hidden phase is also $d_{-s}$. In 111 it would be $d_s$, but the conjugation switches it back. The scalar calculation now holds separately on each input spin column. The successful output always has plus branch and the effective spin amplitude is

$$
 K=f(D)Y,\qquad f(z)=(1+z+z^2)/3 .
$$

Test for success. On success the site and programme are back at their initial values. Use the same spin and run the entire test once more. Require both successes. The combined spin amplitude is

$$
 K^2=f(d_+)f(d_-) I .
$$

Since $f(1)=1$ and $f(\omega)=f(\omega^2)=0$, the two-success probability is one at the reference and zero for all eight others. It remains true for a mixed input or one entangled with an untouched record. No failed trial is discarded. The first failure already means rejection.

The formula also gives the two-success probability $|f(d_+)f(d_-)|^2$ for any unitary diagonal in the same spin basis. Continuously varying delays close to one can be hard to distinguish. The exact yes-or-no conclusion needs the discrete spectral promise. The protocol uses up to six ticks, a recombinable programme, the conditional shift, a matched origin and a known reflection and spin operation. None of those is a cost-free inference from ordinary monitoring.

The [five-call implementation](Five.md) saves one call with a spin-conditioned detector and matches the lower bound below.

## 3. A lower bound allowing much stronger controls

A forward call uses the unknown $C_D$ once with known operations before or after it. There is one walker. The first call has the fixed plus launch. Count later calls even if some branches idle. Allow arbitrary known coherent interleaving, storage, and a final measurement. No inverse of the unknown, independently supplied copy, or access before the prescribed launch is available.

Each informative call inserts at most one factor of $d_+$ or $d_-$ in a path amplitude. Thus after $n$ total calls, every component of a pure output is a polynomial of total degree at most $n-1$ with nonnegative exponents. Measurements with adaptive control can be stored coherently with a finite worst-case call count. An idle path can use the plus branch. Taking the inner product of the output at the reference with the general output preserves the same polynomial bound. For a perfect binary decision the overlap must be one at $(1,1)$ and zero at all other eight inputs, since states giving certain different outcomes are orthogonal.

The nine functions $d_+^i d_-^j$ for $`i,j\in\{0,1,2\}`$ are orthogonal on the nine inputs by summing powers of a cube root. Thus the overlap has all nine coefficients equal to $1/9$ after reducing exponents modulo three. In particular the $(2,2)$ term cannot be omitted. Its smallest total degree is four. Hence $n\ge5$. This lower bound does not establish the optimal cost of the more restricted schedule controls of section 2.

## 4. Attainment with extra access

Allow known swaps into and out of the branch and spin, plus inversion of the **known** untwisted transport $E_I$. Undoing the known part of each forward tick exposes $C_D$ without an inverse of $D$. Store the first prescribed output. Prepare a uniform superposition of nine labels $i,j$. Of the next two calls, feed a minus branch and positive spin to the first $i$ calls and a plus branch to the others. In the final two do the same for $j$ with negative spin. Undo the known preparations each time. The resulting label state is

$$
 \frac13\sum_{i,j=0}^2 d_+^i d_-^j|i,j\rangle .
$$

The nine possibilities are orthonormal by the same finite sum. Measurement in that basis identifies the complete label. This is a forward-query bound for ideal mathematical walks. Clock slots, memories, phase stability and implementation of the controlled swaps must all be accounted for separately.

[The independent implementation](nine.py) constructs the two marked gates from their eight coefficients and tests every origin and phase label, exact recovery on a passive Bell pair, 60 continuous diagonal choices, the label Gram matrix and the minimal character degrees. The calculations use floating point. The necessity proof is algebraic.
