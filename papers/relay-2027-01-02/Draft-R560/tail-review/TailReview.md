# A fixed finite stack cannot protect every Fourier mode

Independent hand check of the five-door functions light, count and shares in check_stack.py. This concerns the commuting, continuous-angle pair potential in that script. The formula for this potential is a premise.

## Claim

Take any fixed integer $L\ge1$, price $r\ge0$ and mass parameter $m<1$. This includes $(L,r,m)=(8,5,1/2)$. Use normalized Haar measure on the four angles, set $\theta_5=0$, $z_j=\exp(i\theta_j)$, and write $N=(n_1,n_2,n_3,n_4,-\sum n_i)$ for $n\in\mathbb Z^4$. For the whole stack the script uses $`V=\mathrm{light}-2\,\mathrm{count}`$. Its true Fourier coefficients satisfy

```math
\widehat V(n) = -\frac{2\sqrt5/\pi^2+o(1)}{\|N\|_2^4}
\quad\text{as }\|N\|_2\longrightarrow\infty .
```

This holds in every direction. In particular, all sufficiently long harmonics are strictly negative. This claim gives no numerical first crossing and no estimate uniform in the stack height.

## 1. The gauge term is exact

Put $`K=25-|\sum_j z_j|^2=\sum_{i<j}|z_i-z_j|^2`$. For a test vector $x$ the signed six steps on a triple $`i<j<k`$ give

$$
c x=\frac{(z_j-z_k)x_i+(z_k-z_i)x_j+(z_i-z_j)x_k}{z_j}.
$$

This is $-1/z_j$ times the corresponding three-row minor of the matrix with columns $\mathbf1,z,x$. By Cauchy–Binet, the sum of squared moduli is its Gram determinant. Orthogonally projecting $x$ away from the first two columns evaluates that determinant as $`K\|P^\perp x\|^2`$. Hence the matrix in light has two zero eigenvalues and three eigenvalues $K$ wherever $K>0$. Subtracting $\log K$ leaves exactly $2\log K$. The single exceptional point is the origin of the torus. The singularity is integrable.

## 2. Why the matter term cannot cancel it

For the blocks $B,C$ of layer, $B\ge(1-m)I$ because $|\sum z_j|\le5$. The transfer matrix $T$ of count is positive definite, since its quadratic form is

```math
(u-Cv)^*B^{-1}(u-Cv)+v^*Bv .
```

Set $S=T^L$ and $g=\mathrm{diag}(I,-I)$. The hyperbolic tangent in the code is $(S-I)(S+I)^{-1}$. Multiplying the end factor on the right by $I+S$ gives

```math
\frac{I-g(S-I)(S+I)^{-1}}2 (I+S)
=\begin{pmatrix} I&0\\S_{21}&S_{22}\end{pmatrix}.
```

The log determinant of $I+S$ in the ring term cancels the denominator. Thus the whole count is exactly $L\log\det B+\log\det S_{22}$. Both determinants are strictly positive, including at zero angle. This function is smooth on the compact torus even through eigenvalue crossings. In the five-door tables the spin matrices are real combinations of $I,iX,iY,iZ$ for Pauli matrices $X,Y,Z$. Conjugating their entrywise complex conjugates by $iY$ restores each matrix. Applying this spin change of basis after complex conjugation therefore takes the blocks at $\theta$ to those at $-\theta$. The count is even, so its Fourier coefficients are real.

## 3. The coefficient and its sign

In local angular coordinates let $A=5I_4-\mathbf1\mathbf1^T$ and $Q=\theta^TA\theta$. Then $K=Q+O(|\theta|^4)$, by expanding the squared differences. The ratio $K/Q-1$ and its derivatives of orders $j=0,\ldots,4$ are $O(|\theta|^{2-j})$ away from zero, by Taylor expansion and homogeneity of $1/Q$. The same bounds hold for $\log(K/Q)$. Fourth derivatives are locally integrable in dimension four. No extra point mass occurs, since the boundary terms on a sphere of radius $\epsilon$ are at worst $O(\epsilon^3\epsilon^{-1})$.

Apply $\mathcal D^2$ with $\mathcal D=\nabla^TA^{-1}\nabla$ to $V$. A smooth cutoff equal to one at zero isolates $2\log Q$ from the integrable remainder. In the variable $y=A^{1/2}\theta$, $\mathcal D$ becomes the Laplacian. In four dimensions $\Delta\log|y|^2=4/|y|^2$, with no atom by the vanishing small-sphere flux. The flux of the derivative of $|y|^{-2}$ is $-2\cdot 2\pi^2$ on every sphere. Consequently, as distributions with respect to ordinary angular volume,

$$
\mathcal D^2 V =-\frac{32\pi^2}{\sqrt{\det A}}\delta_0+f,\qquad f\in L^1.
$$

The normalized Fourier transform divides the atom by $(2\pi)^4$, and the coefficients of $f$ vanish at infinity by the Riemann–Lebesgue lemma. Finally, $\det A=125$ and $`n^TA^{-1}n=\|N\|_2^2/5`$. Dividing by the multiplier $(n^TA^{-1}n)^2$ gives the claimed constant and sign.

## 4. What fails and what remains open

For the mean pair energy $`\iint V(x-y)\rho(x)\rho(y)\,dx\,dy`$ with normalized Haar measures, the positive density $1+\epsilon\cos(n\cdot x)$ for $0<|\epsilon|<1$ changes the energy by $\epsilon^2\widehat V(n)/2$. The uniform density therefore fails local minimality. The perturbation can avoid any prescribed finite list of Fourier tests. In fact a smooth probability bump of width $\eta$ has energy $4\log\eta+O(1)$ by rescaling both variables, so this extrapolated pair energy alone has no finite lower bound over smooth densities.

A finite mesh reporting zero negative modes through ten steps is compatible with the theorem. The effective pair description can lose validity near coincident phases, precisely where this argument obtains its leading term. A regulated gauge term, a truly massless determinant, a joint limit of increasing $L$ and resolution, an entropy term or direct noncommuting dynamics each require a separate analysis. There is no inference of a critical record count, collapse in a simulated trajectory, the dimension of spacetime or the failure of every possible microscopic model.
