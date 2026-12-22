[All studies](../../ORDER.md) · [Original source](../../collection/Material-Time/Kick.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reverse the pulses and watch the branch phase change

[Guide](README.md) · [Quantum limit](Quantization.md) · [Visibility](Visibility.md) · [Calculation](../../collection/Material-Time/kick.py) · [Run log](../../collection/Material-Time/kick.txt)

At pulse area two, reversing four kicks changes a phase from $+0.66$ to $-0.66$ radians on **both** branches. Their relative phase is unchanged. Meanwhile the two branches push the clock oscillator in opposite directions, and tracing over it reduces the observed contrast. A direct number-basis evolution reproduces all three effects.

This check uses two oscillators with chosen coefficients in the limiting interaction generator of [Quantization, equation (2)](Quantization.md). It isolates the time ordering and the observable. It does not simulate the preceding Einstein evolution or determine its coefficients.

## 1. A pulse sequence with noncommuting clock contributions

The signal pair is $Q,P$ and the clock pair is $X,Y$, with $[Q,P]=[X,Y]=i$ and all other commutators zero. Use four successive intervals. The integrated generators on branch $\sigma=\pm1$ are
$$
 \sigma\frac{\theta}{2}K_j,\qquad
 K_j=a_j Q^2-\tfrac12 w_j+u_jX+v_jY .
$$
The clock coefficients include the noise coupling. Each interval can use any nonnegative smooth envelope of integral one with the same coefficients throughout that interval.

| First to last | $a_j$ | $w_j$ | $u_j$ | $v_j$ |
|---|---:|---:|---:|---:|
| 1 | 0.18 | 0.25 | 0.9 | 0 |
| 2 | 0.27 | 0.25 | 0 | 1.2 |
| 3 | 0.31 | 0.25 | −0.5 | 0 |
| 4 | 0.24 | 0.25 | 0 | −0.9 |

Apply the first exponential first, so
$$
 V_\sigma=e^{-i\sigma\theta K_4/2}e^{-i\sigma\theta K_3/2}
 e^{-i\sigma\theta K_2/2}e^{-i\sigma\theta K_1/2}.
$$
The sum of the $K_j$ is $M=Q^2-1/2+uX+vY$ with $(u,v)=(0.4,0.3)$. For $`j<l`$ the commutator $[K_j,K_l]=i(u_jv_l-v_ju_l)$ is scalar. Thus the Weyl relations give

```math
 \Gamma=\tfrac12\sum_{j<l}(u_jv_l-v_ju_l)=0.66,\qquad
 V_\sigma=e^{i\Gamma(\theta/2)^2}e^{-i\sigma\theta M/2}.
```

Reversal changes the sign of $\Gamma$. Changing $\sigma$ leaves the scalar phase unchanged because it contains $\sigma^2$. Consequently $`V_+^*V_-=e^{i\theta M}`$ for either ordering. A comparison of a single branch against the exponential of the sum can see the extra phase. A comparison of the two branches cancels it.

## 2. The back action is still present

The same unitaries give the Heisenberg transformations
$$
 X\mapsto X+\sigma\theta v/2,\qquad
 Y\mapsto Y-\sigma\theta u/2,\qquad
 P\mapsto P-\sigma\theta Q,\qquad Q\mapsto Q .
$$
On signal number input $n$, the initial symmetrized moment $\langle(QP+PQ)/2\rangle$ is zero. It becomes $-\sigma\theta(n+1/2)$. This is a direct test of the momentum shear even for zero-mean input. At $\theta=2$ the numerical evolution gives

| Branch | Change in $\langle X\rangle$ | Change in $\langle Y\rangle$ | Symmetrized signal moment for $n=1$ |
|---|---:|---:|---:|
| $+$ | +0.3 | −0.4 | −3 |
| $-$ | −0.3 | +0.4 | +3 |

Use the clock vacuum and a squeezed vacuum whose squeezed direction is $0.8X+0.6Y$. For squeeze $r_s=0$ or $\log 2$, the variance of $uX+vY$ is
$$
 z=(u^2+v^2)e^{-2r_s}/2=1/8\ \text{or}\ 1/32 .
$$
The predicted clock overlap is $e^{-\theta^2 z/2}$. The predicted complete complex overlaps for signal levels zero, one and two have the common factor $e^{-i\theta/2-\theta^2 z/2}$ multiplying
$$
 w^{-1/2},\qquad w^{-3/2},\qquad
 (3w^{-5/2}-2w^{-3/2}+w^{-1/2})/2,\qquad w=1-i\theta .
$$
These follow by integrating the three oscillator position densities. Given the overlap $\chi_n$, compute the click probability $p_n=[1+\mathrm{Re}(e^{-i\varphi}\chi_n)]/2$ at $\varphi=(5/2)\arctan\theta-\theta/2$. The contrast $C=p_1-(p_0+p_2)/2$ should agree with [Visibility, equation (2)](Visibility.md) at unit gain.

| Area | Clock input | Forward branch phase | Clock visibility | Click contrast |
|---:|---|---:|---:|---:|
| 2 | Vacuum | +0.66000 | 0.77880078 | 0.15624464 |
| 2 | Squeezed | +0.66000 | 0.93941306 | 0.18846701 |
| 1.3 | Vacuum | +0.27885 | 0.89976200 | 0.16552183 |
| 1.3 | Squeezed | +0.27885 | 0.97393935 | 0.17916762 |

The computed values and predictions agree to the shown precision at 160 levels. Reversing the sequence negates the phase column and leaves the last two columns unchanged. The gentler pulse helps the vacuum input here and reduces the contrast for the squeezed input. The dependence on pulse area is examined in [Weak](Weak.md).

## 3. Direct evolution and truncation checks

Run [kick.py](../../collection/Material-Time/kick.py) with Python 3 and NumPy. The code forms the projected generators and diagonalizes each kick. It multiplies the ordered exponentials separately for each branch. Signal and clock matrices act on different factors, so two small matrix evolutions suffice for each product input. The overlap uses the evolved vectors directly. The closed formulas enter only in the comparisons. For the branch phase check, compare the evolved clock vector to the vector obtained by a single exponential of $uX+vY$. The recorded phase is the argument of their inner product, with the single exponential on the bra side.

With $d$ levels, compress $Q^2$ itself. Squaring the compressed $Q$ would lose $d/2$ from the last diagonal entry. Moreover the compressed clock commutator is $i(I-d|d-1\rangle\langle d-1|)$. An exact scalar commutator identity at finite $d$ would be incorrect. The computation checks convergence on the given states. The table shows absolute errors at area two, maximized over orders and relevant inputs. The first column of errors is the clock vector norm after subtracting the predicted phase times the single-exponential vector. The overlap column tests the full complex number before taking a real part.

| Levels per oscillator | Branch vector | Signal moment | Complex overlap | Contrast |
|---:|---:|---:|---:|---:|
| 8 | 0.263 | 5.52 | 0.651 | 0.207 |
| 16 | 0.0540 | 1.62 | 0.208 | 0.0430 |
| 32 | 0.00156 | 0.0332 | 0.00356 | 0.000601 |
| 64 | $1.18\times10^{-6}$ | $2.77\times10^{-6}$ | $2.27\times10^{-7}$ | $3.51\times10^{-8}$ |
| 96 | $8.08\times10^{-10}$ | $1.15\times10^{-10}$ | $7.91\times10^{-12}$ | $1.19\times10^{-12}$ |
| 160 | $<10^{-12}$ | $<10^{-12}$ | $<10^{-12}$ | $<10^{-12}$ |

There is a simple convergence argument for these particular tests. Each exact kick translates a variable or multiplies the position wavefunction by a linear or quadratic phase. The input vectors and their exact intermediate evolutions remain Schwartz with bounded seminorms on each fixed interval. Their number-basis tails therefore decrease faster than any inverse power uniformly through the sequence. If $\Pi_d$ is the projection and $G$ a generator, the projected exact equation differs from the finite one by $\Pi_d G(1-\Pi_d)$ applied to the exact state. The matrix connects at most two nearby levels, with entries at most of order $d$ there. Duhamel's inequality and finite-dimensional unitarity transfer the rapid tail bound through the four intervals. The tested first and second moments cost at most one more power of $d$. The numerical errors eventually reach floating-point precision. The [log](../../collection/Material-Time/kick.txt) records both areas, both orders and the comparison thresholds.
