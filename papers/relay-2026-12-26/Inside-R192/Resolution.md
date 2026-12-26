# What survives finite energy resolution?

**R192 analytical working result · Daniel John Murray's Bounded Observer programme**

[Working guide](README.md) · [Numerical check](resolution.py)

The exact mass-shell argument can be made stable for a specific five-point design. The additional calibration is modest in form but physical. One can either bound the absolute rest frequencies or check the overlap of the positive bands at opposite momenta. **No measurement of a negative moving branch is required.** The bounds are in operator norm and independent of the number of components.

## Design and guarantee

Use units of mass $m>0$ for energy and momentum with the target speed one. Thus $B$ here is the physical rest matrix divided by $m$. On a line the supplied Hermitian pencil is $H(s)=B+sA$ with $2k$ components. Assume at least $k$ eigenvalues, counting multiplicity, within $\epsilon$ of $E_s=\sqrt{1+s^2}$ at each of

$$
 s=0,\ \pm2,\ \pm10,\qquad 0\le\epsilon\le0.001 .
$$

Use orthonormal columns $U_s$ of $k$ such eigenvectors. Allow a common independent calibration $`\|B\|\le1.02`$. Alternatively, omit this rest bound and verify directly

```math
 \|U_2^\dagger U_{-2}\|\le0.46,\qquad
 \|U_{10}^\dagger U_{-10}\|\le0.11.
```

Only the overlap of the two subspaces at each magnitude matters. Indeed $2U_s^\dagger B U_{-s}=U_s^\dagger(H(s)+H(-s))U_{-s}$ implies the overlap is at most $`(\|B\|+\epsilon)/E_s`$, so the rest bound suffices.

Then

```math
 \|B^2-I\|\le27\epsilon,\qquad
 \|A^2-I\|\le3.5\epsilon,\qquad
 \|BA+AB\|\le28\epsilon.
```

Moreover the other $k$ rest energies are within $13.1\epsilon$ of $-1$. For axes $i,j$ and their unit sum diagonal, $A=(A_i+A_j)/\sqrt2$ on the diagonal. Subtraction gives $`\|A_i A_j+A_j A_i\|\le14\epsilon`$. At a resolution of one part in a thousand of the rest energy, the respective upper bounds are 0.027, 0.0035, 0.028 and 0.014. These are prospective tolerances, with no claim about an actual instrument.

## Proof by recovering two columns of operators at once

Write $D=B^2-I$, $C=BA+AB$, $F=A^2-I$, $U=U_0$, $X=CU$, $Y=FU$. On the measured moving subspaces $H(s)^2-E_s^2I$ has norm at most $(2E_s+\epsilon)\epsilon$. Also $`\|DU\|\le(2+\epsilon)\epsilon`$. Expanding the square therefore gives

```math
 \|U_{\pm s}^\dagger(X\pm sY)\|
 \le (2E_s+2+2\epsilon)\epsilon/s,\qquad s>0 .
```

Let $W_s=[U_s\ U_{-s}]$, $\rho_s$ the stated overlap cap and $J=\mathrm{diag}(I_k,-I_k)$. The Gram matrix bounds every singular value of $W_s$ between $\sqrt{1-\rho_s}$ and $\sqrt{1+\rho_s}$. This is where the dimension $2k$ enters. Stack the last two inequalities and multiply by $(W_s^\dagger)^{-1}$ to get

```math
 \|X+T_sY\|\le d_s\epsilon,\qquad
 T_s=s(W_s^\dagger)^{-1}JW_s^\dagger,\qquad
 d_s=\frac{2E_s+2+0.002}{s}\sqrt{\frac{2}{1-\rho_s}} .
```

The largest singular value of $T_s$ is at most $L_s=s\sqrt{(1+\rho_s)/(1-\rho_s)}$ and the least is at least $l_s=s^2/L_s$. In particular $l_{10}-L_2>5.66$. Subtracting the systems gives

```math
 \|Y\|\le\frac{d_2+d_{10}}{l_{10}-L_2}\epsilon\le1.70\epsilon=f,\qquad
 \|X\|\le d_2\epsilon+L_2 f\le12\epsilon=c .
```

The two positive bands at opposite momenta let us work on a whole square system. The large separation of the two magnitudes makes its inverse well conditioned without knowing how the polarizations rotate.

## Why this controls the missing half

Split the components into the measured rest space and its orthogonal complement. Since the chosen columns are eigenvectors,

```math
 B=\begin{pmatrix}I+R&0\\0&S\end{pmatrix},
 \qquad A=\begin{pmatrix}P&T^\dagger\\T&Q\end{pmatrix},
 \qquad \|R\|\le\epsilon .
```

The top block of $X$ gives $`\|2P+RP+PR\|\le c`$, hence $`\|P\|\le p=c/(2-2\epsilon)`$. The top block of $Y$ gives $`\|P^2+T^\dagger T-I\|\le f`$, so $T$ is square with all singular values in

$$
 [\tau,t]=[\sqrt{1-f-p^2},\sqrt{1+f}] .
$$

The bottom blocks give $`\|TP+QT\|\le f`$ and $`\|(S+I)T+TR\|\le c`$. Consequently

```math
 \|Q\|\le q=(f+tp)/\tau,\qquad
 \|S+I\|\le z=(c+t\epsilon)/\tau\le13.1\epsilon.
```

The lower diagonal block of $F$ has norm at most $f+p^2+q^2$, since $TT^\dagger$ and $T^\dagger T$ have the same spectrum. For $C$ the lower diagonal block has norm at most $2(1+z)q$. Splitting each matrix into its diagonal and off-diagonal blocks now yields

```math
 \|F\|\le 2f+p^2+q^2,\qquad
 \|C\|\le\max(c,2(1+z)q)+c,\qquad
 \|D\|\le\max(2\epsilon+\epsilon^2,2z+z^2).
```

After division by $\epsilon>0$ all these bounding expressions increase with $\epsilon$. Evaluation at $0.001$ gives the constants above. At zero the same proof gives exact identities.

## What can be checked at unused settings?

In one tested direction, every eigenvalue $\lambda$ at any real load $s$ satisfies

$$
 \big||\lambda|-E_s\big|\le
 \frac{\Delta_s}{E_s+\sqrt{E_s^2-\Delta_s}},\qquad
 \Delta_s=\epsilon(27+28|s|+3.5s^2).
$$

This follows by bounding $D+sC+s^2F$. The radicand stays positive in the stated error range, so continuity from rest fixes exactly $k$ eigenvalues of each sign. For arbitrary dimensionless momentum $p$ with all axes and pair diagonals tested, replace $\Delta_s$ by

```math
 \epsilon\left(27+28\sum_i|p_i|+3.5\sum_i p_i^2+
 14\sum_{i<j}|p_i p_j|\right)
```

and $E_s$ by $\sqrt{1+\sum_i p_i^2}$. Use the displayed energy bound only where the radicand is nonnegative. For a sign-count inference it must stay positive on a path from rest.

The hypotheses include an exact affine pencil on a common component space, fixed offsets and units, reliable multiplicity and an independent overlap or rest calibration. Frequency errors must include the calibration budget. Unknown load errors cannot be converted into energy errors without a slope bound. Extra hidden components, missing branches or momentum-dependent preparation biases can defeat the inference. Small algebraic residuals certify these inequalities. They do not establish an exact microscopic field law or a unique particle content.
