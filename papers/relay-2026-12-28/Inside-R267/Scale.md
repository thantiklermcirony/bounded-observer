# Can two clocks select a common scale?

**R266 · A conditional classification by finite tests**

[Guide](README.md) · [Clock construction](Stay.md) · [Alternative clock](Beat.md) · [Two moving clocks](Contact.md) · [Lean algebra](Record266.lean)

## 1 · A question about instruments

The earlier shared-clock result, R265, required a label to be recoverable at a fixed inspection time despite an unknown arrival time. An update independent of the moving state can satisfy that demand trivially. Here we ask what happens when the internal level changes the motion itself.

The central assumption is testable. Give two carriers different maximum group speeds. After calibration at rest, let them agree at just **one** shared nonzero speed, where their readings differ from the rest value. Does this constrain all the speeds we have yet to try?

In the two-state nearest-neighbour family below it does. The absolute linear response must be

$$
R(v)=\sqrt{1-v^2}.
$$

Velocity is measured in links per tick. The answer uses the fastest possible link, even when neither carrier approaches it. The agreement at one speed is an extra premise. The framework has yet to explain why two physical carriers should meet it.

## 2 · The allowed response before any calibration

Use the unperturbed two-state wave with coin parameter $`0<c<1`$ and let $\lambda$ vary its step in any differentiable, translation-invariant, unitary family of range at most one. Permit both shifts and a stay. A clock measures the change of one eigenphase at **fixed momentum** per unit change of $\lambda$, by comparing weak controls in two coherent arms. The free band can be prepared in principle. Its absolute rate can be probed by varying the accumulated weak control near zero. A single phase measurement modulo a turn is insufficient. This question precedes the choice of first-contact detector.

By [the Laurent argument](Stay.md) the common phase derivative $t$ is momentum independent. After removing the common phase, the imaginary half-trace is real, with constant and first harmonic terms only. Write it as $d(\lambda)+a(\lambda)\sin(k+\phi(\lambda))$, with $d(0)=\phi(0)=0,\ a(0)=c$. Put $s=\sqrt{1-c^2}$, $D=\sqrt{1-c^2\sin^2 k}$ and $\sigma=\pm1$ for the sign of the real part of the unperturbed eigenvalue. Then

$$
v=\frac{\sigma c\cos k}{D},\qquad
r=t+w v+A x+B y,\qquad
x=\frac{\sigma s}{D},\quad y=\frac{\sigma s\sin k}{D},
$$

where $w=\phi'(0)$, $A=d'(0)/s$ and $B=a'(0)/s$. This keeps the possible controlled scalar phase. Direct elimination gives

$$
x^2=1-v^2,\qquad y^2=1-v^2/c^2 .
$$

At rest $(x,y)$ ranges through all four sign pairs by using both bands and both rest momenta. At a fixed interior speed $`0<v<c`$, the same four choices of signs are possible for the two positive square roots. The partner momentum $\pi-k$ in the same band reverses velocity and leaves both $x,y$ unchanged.

## 3 · Three laws and one comparison

**Rest test.** Normalize the four absolute rates at rest to one with one common control scale per species. Thus $(t\pm A\pm B)^2=1$ independently. Adding these equations and taking their three signed sums gives

$$
t^2+A^2+B^2=1,\qquad tA=tB=AB=0.
$$

Exactly one coefficient is nonzero, with magnitude one. The use of absolute readings matters. Requiring equal *signed* readings in one band would already favour one orientation.

**Reversal test.** At an interior moving speed $`v_*`$ compare the absolute readings for $k$ and $\pi-k$ in a chosen band. Equality gives $`4w v_*(t+A x+B y)=0`$. The last factor is nonzero by the rest test. This removes $w$. The remaining three options are

| Nonzero coefficient | Absolute rate | Realization |
|---|---|---|
| $t$ | $1$ | Controlled scalar phase, a spectator clock |
| $B$ | $\sqrt{1-v^2/c^2}$ | Change the scattering angle as in [Beat](Beat.md) |
| $A$ | $\sqrt{1-v^2}$ | Allow a stay as in [Stay](Stay.md) |

**Comparison test.** Choose $`0<v_*<\min(a,b)`$ for two calibrated species of unequal parameters $a,b$. The two angle readings are distinct and both strictly below the stay reading. The latter is strictly below one. Thus agreement between the species at a non-rest reading forces both to select the stay column. The form at every other speed follows within each band. In particular a strictly shifting two-state step cannot pass all three tests. Its trace has no constant Fourier term after determinant normalization, so $A=0$.

This is a classification of the first derivatives of dispersions. It does not identify the eigenvectors, the step at finite control, the dimension of physical space or a unique microscopic theory. For instance conjugation by a control-dependent onsite unitary changes eigenvectors while preserving the test. The theorem needs two distinct carriers. Using two identical coins would allow angular clocks to agree everywhere.

## 4 · What accuracy suffices?

Suppose all four absolute rest readings lie within $\epsilon<1/2$ of one. At each rest corner take the sign of the actual signed reading. The exact corner values satisfy $r_{++}+r_{--}=r_{+-}+r_{-+}$. The corresponding sum difference of signs is an even integer of absolute value at most $4\epsilon<2$. Thus it is zero. These four ideal signs are themselves the corner values of an affine function $t_0+A_0x+B_0y$, which must be one of $\pm1,\pm x,\pm y$ by the exact rest argument. The actual affine function differs from it by at most $\epsilon$ throughout the square, by convex interpolation of the four corners.

At $`v_*`$ let $\rho$ bound the absolute difference of the two mirrored **magnitudes**. Write $M=t+Ax+By$. Since

```math
\big|\,|M+w v_*|-|M-w v_*|\,\big|
=2\min(|M|,|w v_*|),
```

it suffices that the smallest candidate magnitude at $`v_*`$ exceed $\epsilon+\rho/2$. This forces $`|w| v_*\le\rho/2`$. Every magnitude there then differs from its ideal branch by at most $E=\epsilon+\rho/2$.

Let $g$ be the minimum spacing of the **four distinct** candidate readings at the comparison speed. Suppose the two rates differ by at most $\zeta$, at least one reading differs from one by more than $E$, and $`2E+\zeta<g`$. The two underlying ideal readings must agree, and cannot both be one. Only the stay scale remains. The absolute response anywhere in either band then differs from $\sqrt{1-v^2}$ by at most

```math
\epsilon+\frac{\rho |v|}{2v_*}.
```

For $`a=0.6,\ b=0.8,\ v_*=0.48`$ the readings are $0.6,0.8,0.87726849,1$. With $\epsilon=\rho=0.005,\ \zeta=0.01$ the exclusion budget is 0.025, less than 0.07726. This example specifies tolerances on the true rates. Turning finite observations into those inequalities requires additional error bars for phase estimation, packet width, calibration, truncation and finite control. No statistical confidence is attached to the example.

## 5 · An independent reading from counts

For a moving carrier with positive speed $v$ approaching a stationary partner, the R263 limiting velocity kernel is $K=2v/(1+v)$. Equivalently for the negative direction exchange the roles of the two carriers. The selected law has the identity

$$
R(v)=\frac{2\sqrt{1-K}}{2-K}.
$$

This uses the contact coefficient at a prescribed velocity pair, obtained by the limiting velocity selection or by comparing the recorded and free densities. An arbitrary total hit fraction cannot be substituted for $K$. The two sides arise from different operations, phase response and encounter counting. Under the [two-clock theorem](Contact.md) the accumulated squared rates at a scaled record obey

$$
(\tau R(u))^2=\tau^2-(X+1)^2,\qquad
(\tau R(v))^2=\tau^2-(X-1)^2 .
$$

The minus sign in this interval follows from the measured rate law inside the model. These are straight-ray relations in one spatial dimension. A claim about arbitrary accelerations or a common spacetime for all matter would need further reasoning. In particular the unperturbed velocity bands remain bounded by $a,b$, so arbitrary boosts need not preserve available states.

## 6 · A finite-range counterfeit

The restriction to one link matters. Here is a longer-range step passing the same finite tests while changing the answer elsewhere. For any integer $n$ let $H_n$ have zero diagonal and off-diagonal entries $e^{ink},e^{-ink}$. Each $H_n$ is a Hermitian involution. Multiply $U_0$ on the left by three factors $e^{i\lambda b_n H_n}$ for $n=1,-1,-3$ in a fixed order. Each factor equals $\cos(\lambda b_n)I+i\sin(\lambda b_n)H_n$, so the step is exactly unitary and has finite range at most six. At zero control the phase derivative receives contribution $b_n x\cos((n-1)k)$ from each factor by the unperturbed eigenprojector.

Choose $`z_*=\cos(2k_*)`$ for the comparison speed on this carrier. This value is shared by all momentum representatives of that speed magnitude. Put $z=\cos(2k)$. Choose the coefficients in the order above as

```math
1+\eta(1/2-z_*),\qquad \eta(1-z_*),\qquad \eta/2 .
```

Using $\cos(4k)=2z^2-1$, the new signed reading is

```math
x\,[1+\eta(z+1)(z-z_*)].
```

It agrees at both rest momenta and the whole comparison shell. It remains even under velocity reversal. At generic other speeds it differs for sufficiently small nonzero $\eta$. A polynomial with more factors can be arranged to pass any fixed finite list of shells by expanding in cosines of even multiples. This example allows longer propagation within one tick and does not preserve the one-link support condition. A test of spatial range is essential before interpreting the classification as a physical law.

[Numerical and algebraic checks](scale.py) · [Output](scale.txt) · [Formal scope](Checks.md)
