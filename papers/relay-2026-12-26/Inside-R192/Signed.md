# How many load settings defeat an alias at a single tick?

**R192 working theorem for review. Local derivation, no priority or physical claim.**

Let $X,B$ be finite Hermitian and let $s$ label a calibrated affine control. The target after a tick $\tau>0$ is $e^{is\tau} e^{-i\tau X}$. The actual evolution is $e^{-i\tau(X-sB)}$. A zero of the R191 dark probability means exact equality on the same whole record, including the phase. With $D=B-I$ this is

$$
 e^{-i\tau(X-sD)}=e^{-i\tau X}=U.
$$

## A simple exact paired test with bounded control

If equality holds at any two distinct nonzero settings $s_1,s_2$ with $`|s_i|\|D\|_{\rm op}<2\pi/\tau`$, then $D=0$. No bound on $X$ is used. For $0\le B\le 2I$ one can use opposite $\pi$ phase loads. The target phase is **the same** for either sign. Each sign alone is vulnerable to the exact tilted-axis alias in Quiet192.

Proof. Each generator commutes with its exponential. Hence $D$ commutes with $U$. Every eigenspace of $U$ therefore reduces all three generators. On such a block choose $\theta$ with phase $e^{-i\tau\theta}$ and put $\omega=2\pi/\tau$. The spectra of $X$ and $X-s_iD$ separately lie in $\theta+\omega\mathbb Z$. Their ordered eigenvalues differ by at most $`|s_i|\|D\|`$ by the min-max principle on the common block. Hence they coincide there. Consequently the polynomial $\mathrm{tr}[(X-sD)^2]-\mathrm{tr}(X^2)$ vanishes at three settings including zero. Its quadratic coefficient $\mathrm{tr}(D^2)$ is zero. This proof works with only a width and offset bound on the source, never an assumed gap of the measured phases. At the threshold one can choose $s_1=-s_2=\omega$, $B=I+\sigma_z$ and $X=0$ for failure.

## Three settings for completely unbounded Hermitian controls

Even without a bound on $D$, take the settings $`s_0,-s_0,\sqrt[3]2\, s_0`$, $s_0\ne0$. The same commutation step gives a single decomposition into blocks. Define $\Theta$ by choosing one representative $\theta$ on each block. For each successful setting $s=s_0 t$, the eigenvalues of $(X-\Theta-sD)/\omega$ are integers. Thus

$$
 \frac{\mathrm{tr}[(X-\Theta-s_0tD)^2]-\mathrm{tr}[(X-\Theta)^2]}{\omega^2}
 = b t+c t^2\in\mathbb Z,\qquad
 c=\frac{s_0^2}{\omega^2}\mathrm{tr}(D^2).
$$

At $1,-1$ both $b,c$ must be rational. At $\sqrt[3]2$ this is possible only if both vanish since $z^3-2$ has no rational root and a cubic without rational root cannot factor over the rationals. Hence $B=I$. It is the linear independence of $1,\sqrt[3]2,(\sqrt[3]2)^2$, that matters. Three commensurate settings allow commuting revivals with sufficiently strong $D$.

## Two arbitrary settings cannot certify an unbounded control

For any two distinct nonzero real amplitudes $s_1,s_2$, take a two-level model. In units of $\omega$, write $X/\omega=x\cdot\sigma$, $D/\omega=d\cdot\sigma$. For large integer $m$ put $|x|=m$ and let $r_i$ be the nearest integer to $m\sqrt{1+s_i^2}$. Solve
$$
 s_i b+s_i^2 c = r_i^2-m^2,\qquad i=1,2 .
$$
The coefficient matrix is invertible. Since the right sides are $s_i^2m^2+O(m)$ at fixed settings, $b=O(m)$ and $c=m^2+O(m)$. For large $m$, $c>b^2/(4m^2)$ so take $x=(0,0,m)$ and $d=(\sqrt{c-b^2/(4m^2)},0,-b/(2m))$. Then $|x-s_i d|=r_i$, so the two tick exponentials and the baseline all agree exactly after the phase correction. $D\ne0$. This family needs unbounded control and can be indefinite. Do not use it for a fixed positive normalized density.

## Why exact tests cannot by themselves settle the physical question

Even the two bounded signed loads, or all settings on a compact interval, can be passed to arbitrary nonzero precision by the local rapid-mixing family $X=\Omega\sigma_x$, $B=I+\sigma_z$, $\Omega\to\infty$. The finite window resolution is the missing resource. Use the separate idle comparison in Quiet192 or an independent spectral resource bound.

Next verify the lattice and moment steps in Lean, prove a finite precision alternative and check literature on simultaneous logarithms, Hamiltonian learning, system aliasing, quantum controls and source certification. Preserve the distinction between a single algebraic tick, the continuous idle test and the physically split finite circuit.
