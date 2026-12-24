[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R103/Window/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Can the observer keep the answer after the clock passes?

[R103](../README.md) · [Moving reader](../Carrier/README.md) · [Original constraint](https://github.com/thantiklermcirony/bounded-observer/blob/971555ab80befa53dc4dec4a5db85d62d68847a5/papers/return-2026-12-24/R101/Choice/README.md) · [Calculations](../../../../papers/observation-2026-12-24/Inside-R103/Window/check.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R103/Window/results.txt)

The eight-step cursor of R101 could reach its final site and then return. The [scattering reader](../Carrier/README.md) has a different property. Once the reader has overtaken the eight carriers, its memory approaches a fixed record. A timing signal can become a persistent mark without an external pulse telling a cursor to stop.

## A single reduced constraint

Let $H=G H_0 G^\dagger$ be the time-independent packet Hamiltonian in Carrier. Keep its fixed-mass tag code throughout. In the expanding branch of the R101 **homogeneous** model choose the matter coefficient and positive generator

$$
D=\gamma g^2 H^2,\qquad \sqrt{D/\gamma}=g|H|=gG|H_0|G^\dagger,\qquad
i\partial_x\Psi=\sqrt{D/\gamma}\Psi,\qquad \gamma=6\pi G_{\rm N}.
$$

Here $g>0$ sets the ratio of apparatus time to the geometric clock $x$. It is a calibration, not a derived constant. The reduced generator is bounded below. On the dressed positive sector it is $gH$. The full absolute value need not be spatially local. Squaring the summed energy to get $D$ introduces cross terms. These facts matter when asking what sort of gravity this describes.

Use the free product packet $\psi$ specified in Carrier, centred on the common encounter at free time zero. Choose the initial centre offset $T_0>0$ at the bounce $x=0$. For the dressed initial state $G e^{iT_0 H_0}\psi$, the solution is exactly

$$
\Psi(x)=G e^{-i(gx-T_0)H_0}\psi,
$$

since the packet is on the positive free branches. The dressed preparation already has a small tail in which the reader has interacted. If an exactly blank reader at launch is required, use $e^{iT_0 H_0}\psi$ instead. Unitarity bounds the difference at **every** later reading by $2\sqrt{\delta_-(T_0)}$. This latter version need not reside entirely on the dressed positive subspace. Both use the positive reduced generator.

Total momentum commutes with the constraint. Spectral variation in $D$ is retained. For the dressed preparation the spectral support of $D/\gamma$ is contained between $g^2(\Omega-9b)^2$ and $g^2(\Omega+9b)^2$, where $\Omega$ is the sum of the nine central free energies. Each packet's energy differs by at most its momentum half-width $b$ because the group speed is bounded by one. The [example](../../../../papers/observation-2026-12-24/Inside-R103/Window/results.txt) deliberately pays a large cost, around $2.22\times10^{20}$ in these dimensionless units. Neither the spatial matter distribution nor a physical origin for this stiff-fluid scaling has been derived.

## A stable mark

Let a completed record mean that one of the slots is occupied. For $T_0\ge10^8$ and $|gx-T_0|\ge10^8$ the error norm relative to blank before passage or complete after passage is at most the incoming and reading tail bounds added together. For a negative reading time use the incoming region a second time. Both bounds decrease at larger magnitudes because $L_i(t)/t$ decreases and $`(v_*-v_j)-R/t`$ increases. Thus in the [chosen example](../../../../papers/observation-2026-12-24/Inside-R103/Carrier/results.txt) the probability of the wrong completion bit is below $10^{-4}$. The outgoing estimate holds for every later $x$. This is a bound on the probabilities of separate readings. It does not assume repeated measurements of one system leave it undisturbed.

In R101 the calibrated density fraction is $y=\mathrm{sech}^2 z$ with

```math
x_c(z)=\int_0^z\frac{du}{1-c\,\mathrm{sech}^2u},\qquad
c=\frac{4q}{(1+q)^2},\qquad -1<q<1 .
```

The parameter $q$ is the hopping tail of the earlier model. We compare the family before imposing its second one-channel assumption. Take $g=2.5\times10^8$. Run separate preparations with $T_0/g=2.5,4$ and inspect at $z=\pi$. The two-bit patterns below use two separate experiments. Zero means blank and one means complete.

| $q$ | Clock $x_c(\pi)$ | Expected pattern | $x_c(\pi/2)/x_c(\pi)$ |
|---:|---:|:---:|---:|
| $-1/3$ | 2.012134 | 00 | 0.314574 |
| 0 | 3.141593 | 10 | 0.500000 |
| $+1/3$ | 4.952588 | 11 | 0.670029 |

The nearer threshold margin remains above $0.4$ clock units even with $0.05$ clock uncertainty. For this specified common apparatus the two bits together have error probability below $2\times10^{-4}$ by the union bound. The density comparison is a **conditional observable**. This is a calculation under three hypotheses, with no measurements of cosmic expansion.

## What if nobody knows the clock speed?

At just one density an arbitrary constant change of $g$ can mimic any other $x_c(z)$. Multiple initial distances can bracket the effective elapsed apparatus time $g x_c(z)$ because completion changes as the distance passes that time. Even an unknown launch offset cancels by using successive intervals. For any three fixed calibrated density positions $`z_0<z_1<z_2`$ on the expanding branch take

$$
R_c=\frac{x_c(z_1)-x_c(z_0)}{x_c(z_2)-x_c(z_0)}.
$$

**The ratio increases strictly with $q$ throughout the family.** Let $c_2>c_1$, $f_c(u)=1/(1-c y(u))$. For $u$ in the first interval and $v$ in the second, multiply $f_{c_2}(u)f_{c_1}(v)-f_{c_1}(u)f_{c_2}(v)$ by the four positive denominators. The numerator is $(c_2-c_1)(y(u)-y(v))>0$ except on a set of measure zero. Integrate over both intervals and cross multiply. The derivative of $c$ in $q$ is $4(1-q)/(1+q)^3>0$. Thus one ideal ratio identifies $q$ uniquely within the specified family. Finite accuracy gives an interval of candidate values.

**A remaining ambiguity.** Permit a density-dependent tick rate $g(z)$ and the substitution $g_2(z)=g_1(z)(1-c_2 y)/(1-c_1 y)$ makes every elapsed time identical. An independently justified matter coupling and a density marker are essential. The conditional latch solves a retention problem. It does not turn a coordinate into an independently measured density, derive universal clock coupling, or establish a local gravitational field equation.
