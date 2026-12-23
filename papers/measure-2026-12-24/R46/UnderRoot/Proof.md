# Proof and audit of the eight-qubit realization

[Main result](README.md) · [Exact arithmetic check](certify.py) · [Numerical construction](body.py)

## 1. The finite system of equations

For the 238 integers $i$ in [levels.txt](levels.txt) use $\lambda_i=(i/50)^2$. For source index $a$ let $K_a$ be the corresponding entry in $(0,33,105,273)$ and $r_{ai}=\sqrt{K_a+\lambda_i}$. Assign unknown spectral weights $w_i$. In the spectral basis the word $v$ has components

```math
\sqrt{w_i}\exp\!\left[-12\pi i_{\rm imag}\sum_a v_a r_{ai}\right]
```

where $i_{\rm imag}^2=-1$. The 19 words in the main statement have 117 distinct nonzero differences up to sign. The script enumerates them. For each representative $d$ require the two rows

$$
\sum_i w_i\cos(12\pi d\cdot r_i)=0,\qquad
\sum_i w_i\sin(12\pi d\cdot r_i)=0 .
$$

With normalization this is necessary and sufficient for orthonormality. Three more rows fix the moments, setting the weighted average of each expression below to zero.

$$
\frac{16r_{0i}-35r_{1i}+24r_{2i}-5r_{3i}}{40},\qquad
\frac{\lambda_i-136}{136},\qquad
\frac{2r_{0i}+3r_{2i}-65}{65}.
$$

The first is the difference of prior means at one level. The third sets the first prior's expansion mean to 13. The middle gives $\langle A\rangle=136$ and both source priors have $\mathbb E K=63$. Thus the second expansion moment is 199 in both cases.

Call the resulting real matrix $C$ with the normalization row first. The exact prescription is $w=C^{-1}e_0$. The certificate below proves this inverse exists and all entries of $w$ lie strictly between $0.0001$ and $0.014$.

**One body in ordinary qubit coordinates.** Pad the 238 levels by 18 copies of 136 and the amplitudes by 18 zeros. Place the word vectors in the computational columns specified by the main table. Complete the columns to a unitary $V$, for example by orthogonalizing the remaining standard basis vectors in order and skipping zero residuals. Set $A=V^\dagger\mathrm{diag}(\lambda)V$. Acting with $V$ takes the physical ready state to the empty word. Evolution multiplies each spectral component by the appropriate phase and thus adds the corresponding word count. Every assignment uses this one unitary, regardless of the source. No physical application of $V$ between stages is required. Unassigned columns do not affect the listed histories.

## 2. Exact positivity despite transcendental coefficients

The certificate uses $D=2^{84}$. It builds an integer array $L$ with

$$
|L_{ij}-D C_{ij}|<4096.
$$

Here are bounds for every rounding step.

1. Each $Dr_{ai}$ is rounded down by integer square root and division by 50. Both defining square inequalities are checked. The three moment rows use only these values, rational operations and one floor per row. Their error is below four units. The normalization row is exact.
2. Machin's identity $\pi=16\arctan(1/5)-4\arctan(1/239)$ and 32 terms of each alternating series bound $\pi$ between rational endpoints with identical floors after multiplication by $D$.
3. In units of $\pi$, reduce the rounded phase $12d\cdot r_i$ modulo two into $[-1,1)$. Compare the exact phase after subtracting the *same* even integer. Since $`\|d\|_1\le6`$, the absolute angle error in radians after multiplying by the rounded $\pi$ and flooring is at most $(4\cdot12\cdot6+2)/D$. This also bounds the sine and cosine error. The rounded angle has magnitude below four.
4. Taylor terms through order 43 are formed recursively by multiplying by the rounded angle and dividing by the term index, rounding down at each step in units $1/D$. An error introduced at one step contributes at most $4^j/j!$ units after another $j$ steps. Each term error is thus bounded by $e^4<81$ units. The sum loses at most $44\cdot81$ units. The omitted Taylor error is at most $4^{44}/44!<1/D$. These estimates give the displayed bound.

Let $N=238$, $B=2^{42}$. NumPy proposes an integer matrix $Z$ approximating $B C^{-1}$. Its accuracy need not be trusted. Form the exact rational number

```math
\epsilon=\max_i
\frac{\sum_j|(ZL)_{ij}-BD\,\delta_{ij}|+
4096 N\sum_j |Z_{ij}|}{BD}.
```

The program uses unbounded integers for every product in this expression. The row-sum norm of $I-ZC/B$ is at most $\epsilon<10^{-7}$. Hence $ZC/B$ is invertible by a geometric series and so is $C$. With $w_0=Ze_0/B$ we obtain

```math
\|w-w_0\|_\infty\le
\frac{\epsilon}{1-\epsilon}\|w_0\|_\infty<10^{-8}.
```

The verifier compares the entire rational enclosure to the positivity bounds. This proves exact cancellation of the specified inner products for the *exact* weights. The numerical replay computes an approximation to those weights. Its small errors are a separate implementation check.

## 3. Why keeping the old resources fails

### The old time and the old spectral band

Suppose $16I\le A\le256I$ and $T=\pi/2$. Distinguishing $K=0$ and $K=33$ with a certain sign requires the two first states to be orthogonal. Their inner product averages complex phases with arguments, up to sign,

$$
\frac{\pi}{2}\left(\sqrt{\lambda+33}-\sqrt{\lambda}\right)
\in[\pi/2,3\pi/2].
$$

The cosine is strictly negative except at the two endpoints. A zero average forces all initial spectral weight to lie at 16 and 256, and imaginary-part cancellation forces equal weights. At those two levels the energy pairs for the four sources are $(4,16),(7,17),(11,19),(17,23)$. Each pair has the same parity. At $2T=\pi$ both occupied components thus acquire the same sign within each source. The entire body returns to ready up to phase. Any auxiliary records included in the body return too.

### Adding a positive term and preserving the old mean

Let $B_K=KI+M_0^2$ with shell levels 16 and 256. Suppose $V\ge0$. For finite positive matrices,

```math
\sqrt{B_K+V}-\sqrt{B_K}
=\frac1\pi\int_0^\infty t^{1/2}
[(B_K+tI)^{-1}-(B_K+V+tI)^{-1}]\,dt .
```

The scalar identity follows by substituting $t=xu^2$ in the integral representation of $\sqrt x$ with integrand $x/[(x+t)\sqrt t]$. Diagonalize each matrix separately and subtract. Every integrand is positive semidefinite by inversion order, seen by factoring out $(B_K+tI)^{-1/2}$ on both sides.

If the original mean is unchanged for one prior, every nonnegative contribution to its mean difference must vanish. Choose any source with positive prior weight. On ready $\psi$, the resolvent difference then annihilates $\psi$ for every $t>0$ by positivity and continuity. Multiplying the resolvent equality by $B_K+V+tI$ gives $V(B_K+tI)^{-1}\psi=0$. The two scalar functions $1/(K+16+t)$ and $1/(K+256+t)$ are independent. Consequently $V$ kills each occupied shell component of ready separately. The clean dynamics on those components remain unchanged for *all* sources. This obstruction assumes the same initial body and old shell operator. It does not apply to the indefinite change used here.

## 4. A tolerance on final words

Suppose the actual common matrix is $A'$ with $`\|A'-A\|\le\delta<0.09`$ in operator norm. Write $Y=\sqrt{KI+A'}$, $Z=\sqrt{KI+A}$. The difference $X=Y-Z$ solves $YX+XZ=A'-A$. Integrating $e^{-uY}(A'-A)e^{-uZ}$ from zero to infinity gives the solution and bounds its norm by $\delta/(\sqrt{0.09-\delta}+0.3)$.

For three waits of lengths $T+\eta_j$, fixed ideal fault operations and no intermediate measurements, Duhamel's inequality and a telescoping product give the following upper bound on the probability of a wrong final computational word,

```math
\min\left\{1,\left[
\sqrt{757}\sum_{j=1}^3|\eta_j|
+\frac{3(T+\max_j|\eta_j|)\delta}{\sqrt{0.09-\delta}+0.3}
\right]^2\right\}.
```

Compare the two generators at each actual duration, then compare the ideal evolutions at the actual and specified durations using $`\|Z\|\le\sqrt{484+273}`$. The ideal final state is a single basis word, so the norm of the orthogonal component is bounded by the state-vector difference. With $\delta$ and all $|\eta_j|$ at most $10^{-4}$, this bound is below $0.000736$. Preparation, fault implementation and readout errors would need separate allowances.
