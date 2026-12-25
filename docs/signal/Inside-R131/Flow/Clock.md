[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R131/Flow/Clock.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# A finite energy reader for the sweep

[Assignment and estimator](README.md) · [Fourier state](../Echo/Clock.md) · [Arithmetic](../../../../papers/signal-2026-12-25/Inside-R131/Flow/clock.py) · [Replay](../../../../papers/signal-2026-12-25/Inside-R131/Flow/clock.txt)

A reported energy accurate to $10^{-14}$ was an assumption in the sweep. The following version uses a common finite clock with 74 binary digits in its **energy label**. It replaces a spectrometer of that accuracy with a fixed coherent evolution requirement. The longest delay can approach $2^{58}$ model time units. Additional memory for the knob and the apparatus is separate. The clock plus system satisfy the original additive constraint only approximately.

## A window giving a twenty-fourth moment

For each of the two raw spatial launches in the [sweep](README.md), use the [finite Fourier construction](../Echo/Clock.md) with
$$
 M=2^{74},\quad \delta=2^{-16},\quad R=1/\delta,\qquad
 w_j=\frac{\sin^{12}(\pi j/M)}{\sqrt{M\binom{24}{12}/2^{24}}}.
$$
The squared normalization follows from Fourier orthogonality. All clock energies satisfy $`|q|\le\pi R<P`$, with a wider bandwidth than the original selection at 1024. Read $-q$ and clip to $[-1024,1024]$. This operation requires measuring a finite clock label. It does not condition on a hidden energy or require the source spectrum to prepare the time grid.

For explanation only, couple the output to a draw $E$ from the **raw** spectral measure of the launch. Orthogonality of the system eigenspaces gives precisely this mixture for the clock marginal. Conditional clock amplitudes are the discrete Fourier transform of $e^{-ij\delta E} w_j$. For $1\le k\le12$,
$$
 \mathbb E_E |e^{i\delta(q+E)}-1|^{2k}
 \le (12\pi/M)^{2k}.
$$
To see this, the multiplier before taking the squared norm is a $`k`$th difference. Extend the real window to the line by giving it phase $e^{i m M\delta E}$ on the $`m`$th period. Then multiplication by $e^{-ix\delta E}$ makes it periodic. Its grid differences after removing that carrier are exactly the differences of the phase-extended window. The latter has continuous derivatives through order 11 because the zeros have order 12. Its $`k`$th forward difference is the integral of its $`k`$th derivative over $k$ unit steps, evaluated at the sum of the steps and the starting position. Apply Cauchy–Schwarz on the unit cube and sum over grid positions.

At each common displacement the squared derivative samples sum to the same value as for the unmodified periodic sine power. The possible changes of phase have modulus one and joins have measure zero. On every shifted grid the periodic derivative has squared norm at most $(12\pi/M)^{2k}$ by Fourier orthogonality, since the original normalized trigonometric polynomial has frequencies at most $12\pi/M$. This proves the moment claim including the wrap of the finite grid.

On $|E|\le R$, the [chord bound](../Echo/Clock.md) with $k=12$ gives
$$
 \Pr_E(|q+E|>\sigma)\le(a/\sigma)^{24},\qquad a=36\pi R/M.
$$
For the raw launches the sweep already established $\mathbb E|E|^{24}\le1024^{24}p$ with $p=5\cdot10^{-11}$. Hence the probability beyond $R$ is at most $p/64^{24}$. With $k=1$ in the good band and $|q+E|\le(1+\pi)|E|$ outside it, the squared constraint residual is at most
$$
 a^2+(1+\pi)^2 R^2 p/64^{24} <(4\cdot10^{-16})^2 .
$$
This is a small norm residual. An exact zero eigenvector of this finite-clock constraint need not exist.

## Why clipping still gives the promised test

Clipping is a contraction in distance. With $\sigma=10^{-14}$ the sum of the two exceptional probabilities over the entire $10^{23}+2\cdot10^{19}$ trial budget is below $2\cdot10^{-11}$. For the concentration argument imagine replacing every exceptional report by the true clipped energy on just that trial. This fictitious sequence still has independent errors and satisfies the bounded-error premise. The actual sequence disagrees with it with probability at most that union bound. No conditioning on collective success is needed.

For calibration, clipping the true energy costs at most $1024p$ in the mean by the tail bound. This is smaller than the allowance for conditioning in the original calculation. For the sweep, its triangular kernels and the enlarged kernels vanish at both clipped endpoints. Their exact and enlarged-interval expectations therefore agree with the unconditioned calculation. After a bounded readout error the same Lipschitz argument applies. The [original proof](README.md) explicitly starts from the unconditioned spectrum before charging for conditioning. That latter charge can be omitted here. Thus the total probability budget remains below 0.009 under the same independence and physical input assumptions.

This establishes a finite sufficient design given access to controlled propagation and ideal Fourier transforms. It makes no claim that 74 digits are necessary or that physical clocks have the stated accuracy. Neither this reader nor the [stationary gate](../Gate/README.md) rules out an arbitrarily dark mode without further information.
