# A stable average can conceal a less stable individual reading

**Daniel John Murray · Bounded Observer R405 · 30 December 2026 · Working theorem**

[Common ports and exact equality](Ports.md) · [Local deficit](Root.md) · [Synthetic checks](near.py) · [Log](near.txt)

How accurately does the common wave operator predict a later reading when the measured transport bound is only nearly attained? The mean over all starting ports has an error bound linear in the mean slack. An individual port can have an error proportional to the square root of the slack. The distinction survives in a two-port device.

## 1. Setup and bounds

Use the experiment of [Ports](Ports.md) with one visible system, one Hamiltonian and $B$ orthonormal hidden launch labels $|v\rangle$. Let $P$ project onto their span and suppose $K|v\rangle=\kappa_v|v\rangle$ at each port. Retain the isolated reference. Use $m=d^2-1$, $k=1-1/m$, $S=\sum_i V_i^2$ and the positive matrix $M=PSP$ restricted to the ports. Write
$$
 \eta_v=k\mu_v^2-\gamma_v-(1+1/m)\sum_{w\ne v}|M_{wv}|^2,
 \qquad \eta=\sum_v\eta_v .
$$
The sum over $w$ runs over the other launch ports. Each $\eta_v$ is nonnegative by [Root, equation (3)](Root.md). Compare the actual pair agreement $a_v(t)$ after an uninterrupted pulse with
$$
 b_v(t)=\langle v|\cos^2(t\sqrt M)|v\rangle .
$$
The square is a matrix product. The prediction includes returns to every agreeing port.

For $t\ge0$,
$$
 -t^2\sqrt{\eta/2}\ \le\ a_v(t)-b_v(t)\
 \le t^2\sqrt{\eta/2}+2t^4\eta,\tag{1}
$$

```math
 \boxed{\left|\frac1B\sum_v(a_v(t)-b_v(t))\right|
 \le 11t^4\,\frac{\eta}{B}.} \tag{2}
```

Both estimates allow zero eigenvalues of $M$ and have no dependence on a spectral gap. The second controls a signed mean. The first uses the **total** slack because the motion can take a single launch through other ports. These estimates compare with the true compressed matrix $M$. Determining it from experimental data, including any phases, has its own uncertainty.

## 2. A residual measured by the slack

Let $\mathcal A=|\Phi\rangle\langle\Phi|\otimes I$ project onto all agreeing states and $Q=|\Phi\rangle\langle\Phi|\otimes P$ onto the agreeing ports. In the splitting $Q\oplus Q^\perp$ write the full Hamiltonian, with the identity on the reference understood, as

```math
 \mathcal H=\begin{pmatrix}K_0&T^\dagger\\T&L\end{pmatrix},
 \qquad D=\mathrm{diag}(K_0,L),\qquad X=\mathcal H-D .
```

Here $K_0$ is $K$ restricted to the ports. By stationarity and tracelessness, $T=ZQ$ on the port columns, $\mathcal A T=0$, and $T^\dagger T=M$. Identify the $Q$ coordinates with the hidden port labels. Put $R=LT-TK_0$ and $`r=\|R\|_{\rm HS}`$.

To compute $R$, project $([I\otimes K,Z]+Z^2)Q$ onto $Q^\perp$. Its identity coefficient is $(I-P)SP$ after projection. The traceless coefficients are $J_iP$ from [Root](Root.md). The vectors obtained by applying the identity and the $F_i$ to the visible half of $\Phi$ are orthonormal, so

```math
 \|R|v\rangle\|^2=\|(I-P)S|v\rangle\|^2+\sum_i\|J_i|v\rangle\|^2 .
```

The variance term of Root splits into the known transfer $\sum_{w\ne v}|M_{wv}|^2$ and the first squared norm above. Retaining the remaining nonnegative terms gives $r^2\le2\eta$.

**An alternative measurement of the error scale.** With the two extra histories of [Ports, section 1](Ports.md) the residual itself is accessible. Write $V_v(t)$ for the probability of disagreement followed by agreement and $\beta_v$ for the fourth-order loss with the intermediate sign reversal. The amplitude for that history is $\sum_i C_i(t)^2|v\rangle=-t^2S|v\rangle+O(t^3)$ in the notation of Root. Therefore
$$
 r^2=\sum_v\left[\lim_{t\to0}\frac{V_v(t)}{t^4}
 -\mu_v^2-\sum_{w\ne v}|M_{wv}|^2+\beta_v\right].
$$
This expression is phase independent. In the bounds below, using $r^2$ directly can improve on the substitution $r^2\le2\eta$.

In particular, $r=0$ suffices for the agreement prediction even with positive slack. For a qubit take the hidden space to be the ports, $K=0$, $V_1=\sqrt M$, $V_2=V_3=0$ and $F_1$ a Pauli matrix. Then $F_1^2=I$ implies $J_i=0$ throughout. The anisotropic product term gives $`\eta_v=k(M^2)_{vv}`$ while the agreeing amplitude is exactly $\cos(t\sqrt M)$. The three equally weighted directions in the full equality theorem require stronger evidence than these agreement probabilities alone.

## 3. One port

In the interaction picture let $U(t)=e^{itD}e^{-it\mathcal H}$. Its generator $X_s=e^{isD}Xe^{-isD}$ has only off-diagonal blocks, with lower block $T_s=e^{isL}Te^{-isK_0}$. Differentiation gives

```math
 T_s'=i e^{isL}R e^{-isK_0},\qquad
 \|T_s-T\|_{\rm HS}\le sr .
```

Hence $Y_s=X_s-X$ satisfies $`\|Y_s\|_{\rm op}\le sr`$ and $`\|Y_s\|_{\rm HS}\le\sqrt2 sr`$. Integrating the difference of the two unitary evolutions against their own propagators gives

```math
 \|U(t)-U_0(t)\|_{\rm op}\le t^2r/2,\qquad
 \|U(t)-U_0(t)\|_{\rm HS}\le t^2r/\sqrt2,\qquad U_0(t)=e^{-itX}.
```

Squaring $X$ and splitting the exponential into even and odd powers gives
$$
 U_0(t)Q=\binom{C_t}{-iT S_t},\qquad
 C_t=\cos(t\sqrt M),\quad S_t=\frac{\sin(t\sqrt M)}{\sqrt M}.
$$
The zero-eigenvalue value of $S_t$ is $t$, and $`\|S_t\|_{\rm op}\le t`$.

After restoring the frame, $e^{-itD}U_0(t)$ has port probability $b_v(t)$. Its extra agreement amplitude in $\mathcal A-Q$ is bounded over all port columns by

```math
 \|(\mathcal A-Q)e^{-itL}T S_t\|_{\rm HS}
 \le \|(e^{-itL}T-Te^{-itK_0})S_t\|_{\rm HS}\le t^2r .
```

The subtracted term has no agreeing component, and the bound follows from the same derivative as before. For two normalized vectors the difference in the probability of any projection is bounded by their vector distance, by the pure-state trace distance formula. Thus the actual probability differs from the frame-restored comparison by at most $t^2r/2$ at one port. Adding the possible extra probability $t^4r^2$ on the upper side proves (1).

## 4. Why the mean improves

Consider just the sum of probabilities in the agreeing ports,

```math
 F(U)=\|QUQ\|_{\rm HS}^2 .
```

The final rotation $e^{-itD}$ preserves this quantity. For any Hermitian off-diagonal perturbation $Y_s$ of $X$ with lower block $W_s$, put $`J=\int_0^t\|Y_s\|_{\rm HS}\,ds`$. The first-order term in $U-U_0$ is

```math
 U_1=-i\int_0^t U_0(t-s)Y_s U_0(s)\,ds .
```

The Hilbert–Schmidt norm of $U-U_0$ is at most $J$. One further substitution into the integral gives $`\|U-U_0-U_1\|_1\le J^2/2`$, where $`\|\cdot\|_1`$ denotes trace norm. Indeed the ordered double integral is bounded using $`\|AB\|_1\le\|A\|_{\rm HS}\|B\|_{\rm HS}`$, with all propagators unitary. Expanding the square in $F$ and using $`\|C_t\|_{\rm op}\le1`$ gives

```math
 \left|F(U)-F(U_0)-\int_0^t\ell(Y_s)\,ds\right|\le2J^2,\qquad
 \ell(Y)=-2\mathrm{Re}\,\mathrm{Tr}(C_t S_t T^\dagger W). \tag{3}
```

The linear functional has no explicit insertion time. To see this, the root block of the integrand of $U_1$ is
$$
 -S_{t-s} T^\dagger W_s C_s - C_{t-s} W_s^\dagger T S_s .
$$
Multiply by $C_t$, take twice the real trace and use cyclicity together with $C_s S_{t-s}+S_s C_{t-s}=S_t$.

Now specialize to $Y_s=X_s-X$. For each fixed $s$, evolving with the constant generator $X_s$ for the entire interval leaves $F$ exactly unchanged. This follows by conjugation with $e^{isD}$, which commutes with $Q$. Applying (3) to that constant perturbation gives $`|\ell(Y_s)|\le 2t\|Y_s\|_{\rm HS}^2`$ for $t>0$. Substituting into (3) for the actual varying generator gives

```math
 |F(U)-F(U_0)|\le 2J^2+2t\int_0^t\|Y_s\|_{\rm HS}^2 ds
 \le \tfrac73 t^4 r^2 .
```

The actual summed probability in $\mathcal A-Q$ is at most $(1+1/\sqrt2)^2t^4r^2$ by the two Hilbert–Schmidt bounds of section 3 and the triangle inequality before squaring. Combining both estimates, using $r^2\le2\eta$ and dividing by $B$ proves (2). At $t=0$ both sides vanish.

## 5. Two ports exhibit both powers of the slack

Take $`M=\left(\begin{smallmatrix}1&c\\c&1\end{smallmatrix}\right)`$ for $0\le c<1$ and $G=\sqrt M$. Use the two ports and $m$ two-dimensional exterior copies. Let $V_i$ couple the port space to copy $i$ by $G/\sqrt m$ and its adjoint, with zero remaining entries. Set $K_0=0$ and take $K=\epsilon Y$ on each exterior copy with $`Y=\left(\begin{smallmatrix}0&-i\\i&0\end{smallmatrix}\right)`$. Then $V_jV_iP=\delta_{ij}M/m$, the only slack comes from $[K,V_i]$, and $\eta_v=\epsilon^2/2$ at each port.

For a pair launched in agreement the active generator reduces to

```math
 \begin{pmatrix}0&G\\G&\epsilon Y\end{pmatrix}.
```

Indeed the exterior vector accompanying a port coordinate $u$ is $m^{-1/2}\sum_i(F_i\otimes I)\Phi\otimes |i\rangle\otimes u$, which is isometric in $u$ and orthogonal to agreement. The return coupling uses $\sum_i F_i^2=mI$.

The derivative of the root block at $\epsilon=0$ is

```math
 i\int_0^t S_{t-s} GYG S_s\,ds .
```

Since $`GYG=\sqrt{1-c^2}\,Y`$, transposing and changing integration variable shows that this derivative is real antisymmetric. Its entry $21$ begins at $`-\sqrt{1-c^2}\,t^3/6`$, while $`(C_t)_{21}`$ begins at $-ct^2/2$. Consequently

```math
 \left.\partial_\epsilon(a_1-b_1)\right|_0
 =-\left.\partial_\epsilon(a_2-b_2)\right|_0
 =\frac{c\sqrt{1-c^2}}6\,t^5+O(t^7).
```

For $`0<c<1`$ this is nonzero at any sufficiently small fixed positive time. An individual error can therefore scale as $\sqrt\eta$ even when the leading errors cancel in the mean.

For $c=0$ both ports have the same probability. Diagonalizing $Y$ gives the exact difference
$$
 a_v-b_v=\sin^2 t-\frac{\sin^2(t\sqrt{1+\epsilon^2/4})}{1+\epsilon^2/4}
 =\frac{\epsilon^2 t^4}{12}+O(\epsilon^2 t^6)
$$
uniformly for $|\epsilon|\le1$ at small time. This exhibits the linear slack and fourth-order time dependence in (2). The numerical constants in the bounds are conservative.

The [checks](near.py) use the full pair experiment and arbitrary finite examples including singular $M$. The estimates assume the same Hamiltonian and calibrated launch and agreement operations throughout. No laboratory measurements enter these comparisons.
