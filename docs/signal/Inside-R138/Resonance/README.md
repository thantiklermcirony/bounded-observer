[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R138/Resonance/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Nine frequency balances determine a full dispersion

[Lean](../../../../papers/signal-2026-12-25/Inside-R138/Resonance/Resonance.lean) · [Axiom report](../../../../papers/signal-2026-12-25/Inside-R138/Resonance/Resonance-log.txt) · [Rational calculation](../../../../papers/signal-2026-12-25/Inside-R138/Resonance/check.py) · [Replay](../../../../papers/signal-2026-12-25/Inside-R138/Resonance/check.txt) · [A concrete realization](../Clock/README.md)

## What is given

One homogeneous spatial line with physical reflection, one continuous time, and exactly three real scalar fields in a neighbourhood of a stationary vacuum. Normalize the positive time kinetic form by a constant change of field coordinates. Assume the linearized field equation

$$
q_{tt}=Gq_{xx}-Kq
$$

with real symmetric constant matrices $G,K$. This allows mixed fields with different propagation speeds and a stiffness that does not commute with the mass matrix. It excludes dissipation, higher derivatives, a mixed time-space term, extra hidden modes and a discrete update. These are physical restrictions. The finite number of observed records alone does not justify them.

A free mode with frequency $\omega$ and signed wave number $k$ requires

$$
\det(\omega^2 I-K-k^2G)=0.
$$

Use two overlapping copies of the upper pattern of R137. A letter stands for a reproducible mode, recognized across measurements. The notation $X=Y+Z$ requires equality of **both** the frequency sum and the signed wave number sum, with positive frequencies. These can arise in sum-frequency generation. Seeing an externally forced tone alone would be insufficient. Verify the free mode as well.

```math
\begin{aligned}
A_i&=R_i+L_i &&(i=0,1,2),\\
H_i&=R_{i+1}+L_i=A_i+R_i=A_{i+1}+L_{i+1} &&(i=0,1).
\end{aligned}
```

The first line supplies three binary sums, the second six. Use a reflected input pair with nonzero wave number and choose separate time and length units so $R_0=(1,1)$ and $L_0=(1,-1)$ in $(\omega,k)$ order. Equal frequencies and opposite wave numbers are physical calibration facts. No further eigenfield assignments or symmetry of moving frames enter.

## The implication

Comparing the first and second ways to make $H_i$ gives $R_{i+1}=2R_i$. Comparing the first and last gives $L_i=2L_{i+1}$. This determines all eleven pairs.

| Record | $\omega$ | $k$ | $\omega^2-k^2$ |
|---|---:|---:|---:|
| $R_0,R_1,R_2$ | 1, 2, 4 | 1, 2, 4 | 0 |
| $L_0,L_1,L_2$ | 1, 1/2, 1/4 | −1, −1/2, −1/4 | 0 |
| $A_0,A_1,A_2$ | 2, 5/2, 17/4 | 0, 3/2, 15/4 | 4 |
| $H_0,H_1$ | 3, 9/2 | 1, 7/2 | 8 |

Put $y=k^2$, $s=\omega^2-y$ and $B=G-I$. This is an invertible change of polynomial variables from $(\omega^2,k^2)$. It does not require an invariant interval. Write

$$
D(s,y)=\det(sI-K-yB)=s^3+(a+by)s^2+(c+dy+ey^2)s+f+gy+hy^2+iy^3.
$$

1. At $s=0$, the degree at most three polynomial in $y$ vanishes at $1,4,16,1/4$. It vanishes identically. Divide out $s$.
2. At $s=4$, the quotient has degree at most two in $y$ and vanishes at $0,9/4,225/16$. Divide out $s-4$.
3. At $s=8$, the remaining affine factor vanishes at $1,49/4$. Its coefficient of $s$ is one.

Thus $D=s(s-4)(s-8)$ everywhere. In particular $`b=-\mathrm{tr}\,B=0`$ and $e$ is the sum of principal two-by-two minors of $B$, also zero. Symmetry gives

```math
\|B\|_F^2=\mathrm{tr}(B^2)=b^2-2e=0 .
```

**Every field has the same principal speed.** $G=I$, and the eigenvalues of $K$ are $0,4,8$. In the calibrated units the two gapped branches have rest frequencies in the ratio $\sqrt 2$. A finite-frequency packet can still have group velocity $k/\omega$ smaller than the principal speed. The values at $L_0,L_2$ were unused in the interpolation. Both entered the physical balance conditions, so they are internal checks.

The Lean theorem **Resonance.fromRows** joins the row equations, calibration, determinant expansion, finite interpolation and symmetry step. The coordinates of a symmetric matrix used there are diagonal entries $u,v,w$ followed by off-diagonal entries $23,13,12$. Deriving the field equation from an action, the physical interpretation of the readings, and the spectral theorem relating the determinant to eigenmodes are separate.

## How much can the data hide?

If $|D|$ at each of the nine specified interpolation sites is at most $\varepsilon$, the inverse linear system bounds $|b|\le479\varepsilon/14175$ and $|e|\le5249\varepsilon/68040$. Hence

```math
\|G-I\|_F\le\sqrt{(479\varepsilon/14175)^2+2(5249/68040)\varepsilon}.
```

At a determinant residual of $10^{-6}$ the bound is 0.000393 rounded up. The square root is necessary in general. Take diagonal $K$ in the displayed order, with only $B_{12}=B_{21}=\theta$ nonzero. The determinant error is $-\theta^2 y^2(s-8)$. Halving the mixing quarters every error. The replay verifies the row norms and their individual extrema over all 512 sign choices. A bound on a frequency measurement is **different**. Converting it to the stated residual requires calibration and bounds on the other eigenvalues and wave number errors.

## Where it breaks

* **One copy.** $D=s(s-4)(s-7-y)$ matches the first seven records. At the next high mode its squared frequency exceeds the target by $45/4$.
* **Four fields.** $D=s(s-4)(s-7-y)(s-15/8-y/2)$ matches all eleven. The two high samples belong to different branches. Cubic vertices to each can supply the same sums. This alternative can be challenged by resolving the branches or using the [extra output](../Spectrum/README.md) at $k=31/4$.
* **Higher derivatives.** Add $y(y-9/4)(y-225/16)/1000$ to the squared frequency on the middle branch. It is zero on all its samples and changes the next one. For $9/4\le y\le225/16$ the negative part has magnitude at most $(225/16)(189/16)^2/4000<0.50$, so the branch remains positive.
* **Finite amplitude.** Altering only fourth-order gradients can change the clock with every entry here intact. See the [six-background test](../Motion/README.md).

The result is conditional identification within the specified class. It supplies no statistical claim about the probability that the physical world lies in this class.
