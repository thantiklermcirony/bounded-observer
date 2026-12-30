# Recovering a spectrum after the clock reading has been erased

**Daniel John Murray · Bounded Observer · R418 · 30 December 2026 · Research draft**

[Guide](README.md) · [Exact decoder](blind.py) · [Results](blind.txt) · [Four fixed candidates](Settings.md) · [With timings](Static.md)

How much could an observer learn about motion from copies carrying **no record of how long they ran**? In this model the reader can recover the whole visible distribution of energies relative to the mean, including orientation. The reader still needs a signed intervention, fresh copies and a mechanism for loss of phase.

## 1. Data and conclusion

Let $P=|\psi\rangle\langle\psi|$ for a prepared unit vector. The unknown finite Hermitian operator $H$ has $m$ distinct energies $E_i$ of positive weight $`p_i=\|\Pi_i\psi\|^2`$. Work on their cyclic span. Invisible levels and multiplicities are excluded. At each setting leave a known static bias $gP$ on throughout the evolution.

Let $\rho_g$ be $P$ fully dephased in the energy basis of $H_g=H+gP$. Use cyclic permutations of up to $m$ **independently** dephased copies. A $k$-cycle has mean $`\mathrm{Tr}\,\rho_g^k`$. In the eigenbasis only strings with identical letters contribute to the trace. Its Hermitian real part gives the same result and commutes with the sum of the identical copy Hamiltonians. At $k=2$ this is a swap test. Access to these collective measurements is assumed. See [Ekert and collaborators](https://arxiv.org/abs/quant-ph/0203016) for the measurement principle.

**Theorem.** Given $m$, exact cycle means through order $m$ at **any $2m-1$ distinct real biases** determine the visible spectral probability measure up to a common energy translation. These are exact expectations. Finite repetitions estimate them with error. The theorem allows a zero setting. The demonstration uses nonzero rational settings.

## 2. Turning records into a polynomial

Define
$$
 A(z)=\prod_i(z-E_i),\quad Q(z)=\sum_i p_i\prod_{j\ne i}(z-E_j),\quad F(z)=Q(z)/A(z).
$$
The characteristic polynomial on the cyclic span becomes $A_g=A-gQ$ by the determinant lemma. The perturbed resolvent seen by $\psi$ is $Q/A_g$ by the same rank-one calculation. This is the finite [Aronszajn–Krein formula](https://arxiv.org/pdf/1009.1353#page=6) in the convention $(z-H)^{-1}$. The polynomials $Q,A_g$ have no common roots. Every level on this span is simple since the perturbed cyclic vectors $H_g^j\psi$ differ from $H^j\psi$ only by lower powers and still span $m$ dimensions.

Write the roots as $\lambda_i(g)$. Their weights satisfy

```math
 w_i(g)=Q(\lambda_i)/A'_g(\lambda_i)=d\lambda_i/dg
```

by residues and implicit differentiation. Newton identities turn the cycle scores into the unordered weights. Form
$$
 L_g(s)=\prod_{i=1}^m(1-s/w_i(g)).
$$
Every coefficient in $s$ is a polynomial in $g$ of degree at most $2m-2$. Indeed, taking the resultant in $z$ gives

```math
 L_g(s)=\frac{\mathrm{Res}(A_g,Q-sA'_g)}
                   {\mathrm{Res}(A_g,Q)} .
```

The denominator is constant and nonzero by evaluating at the roots of the monic $Q$. The numerator is the determinant of a Sylvester matrix of size $2m-1$ with entries affine in $g$. Its leading column is independent of $g$ because the leading coefficients are 1 and $1-ms$. Hence degree at most $2m-2$. Special $s$ with a drop of degree follow by polynomial continuity. At $m=1$ the answer is immediate. Interpolate to recover $L_g$ for all $g$.

## 3. Finding the orientation

As $g$ tends to positive infinity, one eigenvalue is $g+\langle H\rangle+O(g^{-1})$ and the others remain bounded. This follows from $A_g=0$ or perturbation of the isolated eigenvalue 1 of $P+H/g$. Its weight tends to one. The other weights tend to zero. The root of $L_g$ near **one** is unambiguously the derivative of this distinguished eigenvalue.

Equal data give equal derivatives there. Integrating aligns the two eigenvalues up to a constant, exactly the freedom to translate all energies. Align the means. The equation $F(\lambda(g))=1/g$ identifies the rational function $F$ on an interval and hence everywhere. Its poles and residues give the energies and weights. Reversing the generator would reverse the calibration of $g$. The signed bias supplies orientation.

## 4. A constructive inverse

Set $x=1/g$ and form $x^{2m-2}L_{1/x}(s)$. At zero the polynomial is a nonzero multiple of $s^{m-1}(1-s)$. To check this, the other $m-1$ eigenvalues approach the simple zeros $r$ of $F$, one between each pair of consecutive poles because $F'<0$ there. Each has weight $-1/(g^2 F'(\lambda))$ with a positive leading coefficient of order $g^{-2}$. This establishes the limit.

The root near one therefore has an ordinary power series $w(x)$. Its coefficients follow by substituting one unknown coefficient at a time and dividing by the nonzero slope at $(0,1)$. With the original mean set to zero, write $B(x)=x\lambda(1/x)$. Then $w=B-xB'$. Hence $B_0=1,B_1=0,B_j=-w_j/(j-1)$ for $j\ge2$. With $z=x/B(x)$ the resolvent equation gives
$$
 B(x)=\sum_{j\ge0}\mu_j z(x)^j,\qquad \mu_j=\sum_i p_i(E_i-\langle H\rangle)^j .
$$
Since $z=x+O(x^2)$ this is triangular. Moments through $2m-1$ suffice. Two candidates differ on at most $2m$ atoms, so the ordinary Vandermonde system forces equality. To recover the atoms explicitly solve for the monic polynomial $q$ of degree $m$ with $\sum_i p_i E_i^j q(E_i)=0$ for $`j<m`$ in centered coordinates. The moment matrix is positive definite by distinctness and positivity. Its roots are the atoms and their weights follow by a Vandermonde solve.

[The exact check](blind.py) generates the synthetic cycle data independently. It uses two matrices with entries $`\mathrm{Tr}\,H_g^{i+j}`$ and $\langle\psi,H_g^{i+j}\psi\rangle$ on the cyclic space for $`0\le i,j<m`$. Their generalized eigenvalues are the weights because the same Vandermonde factors cancel. Only the power sums are passed to the decoder. All 34 rational examples recovered the centered moments through order $2m-1$. Interpolation at large bias by extrapolating noisy records may be poorly conditioned. No uniform stability assertion is made.

## 5. One type of collective reading suffices

Even if we know only an upper bound $M\ge2$ on visible size, one can use just the $M$-cycle, at the cost of more settings. Put $d=(2M-2)\lfloor M/2\rfloor$. We claim **$2d-1$ distinct biases suffice** for identification from this single type of output.

Let $D=1/\prod_i w_i$. It is the leading coefficient of $L_g$ up to sign and has degree at most $2M-2$. Each elementary symmetric weight polynomial is a polynomial of degree at most $2M-2$ divided by $D$, by reversing the coefficients of $L_g$. In particular $e_1=1$. In the Newton expression of the $`M`$th power sum every product has weighted degree $M$ assigning weight $j$ to $e_j$. There are at most $\lfloor M/2\rfloor$ nontrivial factors. Thus the score minus one has denominator $D^{\lfloor M/2\rfloor}$ of degree at most $d$. The numerator has degree at most $d-2$ because the difference is $O(g^{-2})$ at infinity. The case of a constant zero difference is included. Cross multiplication makes the difference of any two such responses vanish identically if it vanishes at $2d-1$ distinct settings.

For large positive bias, the other eigenweights contribute only $O(g^{-2M})$ to this power sum. Its positive $`M`$th root therefore supplies the distinguished weight through order $2M-1$. Section 4 now gives all required moments, even with fewer atoms. The [single-order decoder](single.py) solves rational interpolation in the reciprocal bias variable, matching the coefficients of the large-bias expansion using exact arithmetic. Its [13 checks](single.txt) include pairs with strictly fewer visible atoms than the declared upper bound. The separate code in §4 uses the full set of cycle scores.

## 6. What can invalidate the inference?

**Shared time.** If every copy experiences the same unrecorded wait, the state in each trial is a repeated pure vector. Every cycle score is one for every spectrum. A perfectly dephased single-copy average does not certify independent dephasing. This is a case where an apparently ideal reference hides all the information required. A common time translation after independently preparing the mixed inputs, in contrast, leaves the collective observable invariant.

[The two-copy check](dephase.py) gives the same single-copy density on both sides of this comparison and checks 350 further numerical examples. [Results](dephase.txt).

**Finite waits.** For independent uniform waits of width $T$ and smallest visible biased gap $\Delta>0$, let $\sigma=\rho_g+X$ be the actual averaged state. The diagonal of $X$ vanishes and $`\|X\|_2^2\le4(1-\sum w_i^2)/(\Delta T)^2`$ in Hilbert–Schmidt norm by integrating each off-diagonal phase. Along $Y=\rho_g+uX$, the first variation of $`\mathrm{Tr}\,Y^k`$ at zero vanishes. The second derivative is $k\sum_{j=0}^{k-2}\mathrm{Tr}(XY^j X Y^{k-2-j})$. In the eigenbasis of $Y$ each trace is a sum of squared moduli times factors in $[0,1]$. Integrating twice gives

```math
 0\le\mathrm{Tr}\,\sigma^k-\mathrm{Tr}\,\rho_g^k
 \le 4\binom k2(1-\sum_iw_i^2)/(\Delta T)^2.
```

The bound concerns raw data. Without gap control and a stable inverse it gives no universal finite observation time.

A stationary mixed state, signed static control, independent preparations and a joint comparison are real physical premises. This calculation removes the need to read individual durations. It does not explain what prepares the copies or supplies their distinct histories.
